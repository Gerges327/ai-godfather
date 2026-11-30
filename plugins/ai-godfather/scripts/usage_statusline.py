#!/usr/bin/env python3
"""Claude Code status line: 5-hour and 7-day usage bars, plus context use.

Claude Code pipes session JSON to this script on stdin and shows what it prints.
The 5-hour / 7-day numbers (rate_limits) are only sent for claude.ai Pro and Max
subscribers, after the first reply in a session. Everything else degrades
gracefully. Standard library only, works on macOS, Linux and Windows.

It also saves the latest numbers to ~/.claude/ai-godfather/latest.json (read by the
desktop widget) and, if ~/.claude/ai-godfather/config.json has {"ntfy_topic": "..."},
pushes a phone alert when usage crosses 50%, 80% or 95%.

Docs: https://code.claude.com/docs/en/statusline
Set NO_COLOR=1 to turn colors off.
"""
import json
import os
import sys
from datetime import datetime
from pathlib import Path

BAR_WIDTH = 10


def _num(value):
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def bar(pct, width=BAR_WIDTH):
    pct = max(0.0, min(100.0, pct))
    filled = int(round(pct / 100 * width))
    return "▓" * filled + "░" * (width - filled)


def color(text, pct, enabled):
    if not enabled:
        return text
    code = "32" if pct < 60 else "33" if pct < 85 else "31"  # green / yellow / red
    return f"\033[{code}m{text}\033[0m"


def fmt_reset(epoch, now, weekly):
    if epoch is None:
        return ""
    try:
        when = datetime.fromtimestamp(epoch)
    except (OverflowError, OSError, ValueError):
        return ""
    if when <= now:
        return ""
    return when.strftime("%a %H:%M") if weekly else when.strftime("%H:%M")


def window(label, data, now, use_color, weekly=False):
    if not isinstance(data, dict):
        return None
    pct = _num(data.get("used_percentage"))
    if pct is None:
        return None
    text = f"{label} {bar(pct)} {pct:.0f}%"
    reset = fmt_reset(_num(data.get("resets_at")), now, weekly)
    if reset:
        text += f" · resets {reset}"
    return color(text, pct, use_color)


def mod_live(session_id):
    """True when the ai-godfather plugin's band already shows the meters in this session."""
    if not session_id or not isinstance(session_id, str) or "/" in session_id or "\\" in session_id:
        return False
    return (data_dir() / "mod-live" / f"{session_id}.json").exists()


def render(payload, now=None, use_color=True):
    now = now or datetime.now()
    parts = []

    model = (payload.get("model") or {}).get("display_name")
    if model:
        parts.append(f"[{model}]")

    if mod_live(payload.get("session_id")):
        # The plugin's band above the prompt has the bars; don't draw them twice.
        badge = lean_badge()
        return " | ".join(parts + ([badge] if badge else []))

    limits = payload.get("rate_limits") or {}
    for label, key, weekly in (("5h", "five_hour", False), ("7d", "seven_day", True)):
        seg = window(label, limits.get(key), now, use_color, weekly)
        if seg:
            parts.append(seg)

    ctx = _num((payload.get("context_window") or {}).get("used_percentage"))
    if ctx is not None:
        parts.append(f"ctx {ctx:.0f}%")

    cache = cache_segment(payload.get("prompt_cache"), now, use_color)
    if cache:
        parts.append(cache)

    if len(parts) <= 1 and not limits:
        parts.append("usage: after first reply (Pro/Max)")
    badge = lean_badge()
    if badge:
        parts.append(badge)
    return " | ".join(parts)


def cache_segment(pc, now, use_color):
    """Time left before the prompt cache goes cold (then the next message re-processes everything)."""
    if not isinstance(pc, dict) or not pc.get("caching_observed", True):
        return None
    if pc.get("warm") is False:
        return "cache cold"
    exp = _num(pc.get("expires_at"))
    if exp is None:
        return None
    left = exp - now.timestamp()
    if left <= 0:
        return "cache cold"
    mins = int(left // 60)
    text = f"cache {mins}m" if mins < 120 else f"cache {mins // 60}h"
    if use_color and mins < 5:
        return f"\033[33m{text}\033[0m"
    return text


def lean_badge():
    """Show the Lean mode when the Lean hooks are configured (lean.json exists)."""
    cfg_path = data_dir() / "lean.json"
    if not cfg_path.exists():
        return None
    mode = _read_json(cfg_path, {}).get("mode", "suggest")
    return None if mode == "off" else f"lean:{mode}"


THRESHOLDS = (50, 80, 95)


def data_dir():
    return Path(os.environ.get("CUD_HOME") or Path.home() / ".claude" / "ai-godfather")


def extract_windows(payload):
    """[(key, pct, resets_at_epoch_or_None)] from the rate_limits block."""
    out = []
    limits = payload.get("rate_limits") or {}
    for key in ("five_hour", "seven_day"):
        w = limits.get(key)
        if isinstance(w, dict):
            pct = _num(w.get("used_percentage"))
            if pct is not None:
                out.append((key, max(0.0, min(100.0, pct)), _num(w.get("resets_at"))))
    return out


def _read_json(path, default):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return default


def _write_json(path, data):
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        tmp = path.with_name(path.name + ".tmp")
        tmp.write_text(json.dumps(data), encoding="utf-8")
        tmp.replace(path)
    except OSError:
        pass


def save_snapshot(windows, now_epoch):
    """Latest numbers for the desktop widget. Usage is shared across Claude, so these are your totals."""
    if not windows:
        return
    _write_json(data_dir() / "latest.json", {
        "updated_at": now_epoch,
        "source": "claude-code-statusline",
        "windows": [{"key": k, "pct": p, "resets_at": r} for k, p, r in windows],
    })


def due_alerts(windows, state):
    """Thresholds newly crossed per window period. Returns (alerts, new_state)."""
    state = dict(state or {})
    alerts = []
    for key, pct, reset in windows:
        wid = f"{key}@{int(reset) if reset else 'none'}"
        already = state.get(wid, 0)
        crossed = [t for t in THRESHOLDS if pct >= t > already]
        if crossed:
            alerts.append((key, crossed[-1], pct, reset))
            state[wid] = crossed[-1]
    return alerts, state


def send_ntfy(topic, text, high):
    """Fire-and-forget push in a detached process so the status line never waits on the network."""
    import subprocess
    code = (
        "import sys,urllib.request\n"
        "r=urllib.request.Request('https://ntfy.sh/'+sys.argv[1],data=sys.argv[2].encode(),method='POST',"
        "headers={'Title':'Claude usage','Priority':sys.argv[3],'Tags':'bar_chart'})\n"
        "try: urllib.request.urlopen(r,timeout=10)\nexcept Exception: pass\n"
    )
    try:
        subprocess.Popen([sys.executable, "-c", code, topic, text, "high" if high else "default"],
                         stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                         start_new_session=True)
    except OSError:
        pass


def handle_alerts(windows, now_epoch):
    config = _read_json(data_dir() / "config.json", {})
    topic = str(config.get("ntfy_topic") or "").strip()
    if not topic or not windows:
        return
    state_path = data_dir() / "alerts.json"
    alerts, state = due_alerts(windows, _read_json(state_path, {}))
    if not alerts:
        return
    state = {k: v for k, v in state.items() if not (k.split("@")[1].isdigit() and int(k.split("@")[1]) < now_epoch)}
    _write_json(state_path, state)
    for key, threshold, pct, reset in alerts:
        name = "5-hour" if key == "five_hour" else "weekly"
        when = fmt_reset(reset, datetime.now(), key == "seven_day")
        send_ntfy(topic, f"Claude {name} usage at {pct:.0f}%" + (f", resets {when}" if when else ""), threshold >= 80)


def main():
    try:
        payload = json.loads(sys.stdin.read() or "{}")
    except json.JSONDecodeError:
        payload = {}
    if not isinstance(payload, dict):
        payload = {}
    use_color = not os.environ.get("NO_COLOR")
    sys.stdout.write(render(payload, use_color=use_color) + "\n")
    sys.stdout.flush()
    windows = extract_windows(payload)
    now_epoch = int(datetime.now().timestamp())
    save_snapshot(windows, now_epoch)
    handle_alerts(windows, now_epoch)


if __name__ == "__main__":
    main()

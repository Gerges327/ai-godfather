#!/usr/bin/env python3
"""Lean: token-saving hooks for Claude Code. Standard library only.

One script handles several hook events. It never calls the model and never adds
text to Claude's context: suggestions go out as `systemMessage`, which Claude Code
shows to you and doesn't send to Claude (https://code.claude.com/docs/en/hooks).

Modes (set with `python3 scripts/lean.py mode ...`, read fresh on every hook run):
  off      do nothing
  suggest  show tips; you decide (default)
  auto     also act where a hook is allowed to: trim very long command output
           (full copy saved to disk) and ask before a costly model switch

Events handled:
  SessionStart    resumed big session: say what the first turn will cost
  Stop            context is large: suggest /compact (same task) or /clear (new task);
                  effort is xhigh/max: suggest /effort medium for routine work
  PostToolUse     Bash output is huge: suggest (suggest) or trim it (auto)
  PreModelSwitch  warm cache would be thrown away: warn (suggest) or ask (auto)
"""
import json
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

DEFAULTS = {
    "mode": "suggest",          # off | suggest | auto
    "clipboard": False,         # copy the suggested command so you only paste + Enter
    "context_warn_tokens": 150_000,
    "trim_min_lines": 400,      # Bash output longer than this counts as "huge"
    "trim_keep_head": 40,
    "trim_keep_tail": 80,
    "trim_keep_matches": 80,
    "switch_warn_tokens": 20_000,
    "cooldown_minutes": 30,     # don't repeat the same tip more often than this
}

IMPORTANT_LINE = re.compile(
    r"(error|fail|failed|failure|exception|traceback|panic|fatal|warn|warning|assert|✗|✘|FAIL|ERROR)",
    re.IGNORECASE,
)


def home():
    return Path(os.environ.get("CUD_HOME") or Path.home() / ".claude" / "ai-godfather")


def load_json(path, default):
    try:
        data = json.loads(Path(path).read_text(encoding="utf-8"))
        return data if isinstance(data, type(default)) else default
    except (OSError, ValueError):
        return default


def save_json(path, data):
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        tmp = path.with_name(path.name + ".tmp")
        tmp.write_text(json.dumps(data), encoding="utf-8")
        tmp.replace(path)
    except OSError:
        pass


def config():
    cfg = dict(DEFAULTS)
    cfg.update(load_json(home() / "lean.json", {}))
    if cfg.get("mode") not in ("off", "suggest", "auto"):
        cfg["mode"] = "suggest"
    return cfg


# ---------- cooldowns ----------

def allowed(key, cfg, now=None):
    """True if the tip `key` wasn't shown within the cooldown. Records it when True."""
    now = now or time.time()
    path = home() / "lean-state.json"
    state = load_json(path, {})
    last = state.get(key, 0)
    if now - last < cfg["cooldown_minutes"] * 60:
        return False
    state[key] = now
    # keep the file small
    state = {k: v for k, v in state.items() if now - v < 7 * 86400}
    save_json(path, state)
    return True


# ---------- clipboard ----------

def copy_to_clipboard(text):
    """Best effort, never raises. Returns True if a clipboard tool accepted the text."""
    candidates = []
    if sys.platform == "darwin":
        candidates.append(["pbcopy"])
    elif os.name == "nt":
        candidates.append(["clip"])
    else:
        candidates += [["wl-copy"], ["xclip", "-selection", "clipboard"], ["xsel", "--clipboard", "--input"]]
    for cmd in candidates:
        if shutil.which(cmd[0]):
            try:
                subprocess.run(cmd, input=text.encode("utf-8"), timeout=2, check=True,
                               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
                return True
            except (OSError, subprocess.SubprocessError):
                continue
    return False


def tip(message, command=None, cfg=None):
    """Format a tip ending with the exact command to type. If clipboard is on (or auto mode), copy it."""
    if not command:
        return message
    if cfg and (cfg.get("clipboard") or cfg.get("mode") == "auto") and copy_to_clipboard(command):
        return f"{message}  ▶ {command}  (copied: paste + Enter)"
    return f"{message}  ▶ {command}"


# ---------- transcript ----------

def last_context_tokens(transcript_path):
    """Input-side tokens of the last assistant reply in the transcript (what each turn re-sends)."""
    if not transcript_path:
        return None
    try:
        with open(os.path.expanduser(transcript_path), "rb") as f:
            f.seek(0, os.SEEK_END)
            size = f.tell()
            f.seek(max(0, size - 400_000))
            tail = f.read().decode("utf-8", errors="ignore").splitlines()
    except OSError:
        return None
    for line in reversed(tail):
        if '"usage"' not in line:
            continue
        try:
            obj = json.loads(line)
        except ValueError:
            continue
        usage = (obj.get("message") or {}).get("usage") if isinstance(obj, dict) else None
        if isinstance(usage, dict):
            return sum(int(usage.get(k) or 0) for k in
                       ("input_tokens", "cache_read_input_tokens", "cache_creation_input_tokens"))
    return None


def k(n):
    return f"{n / 1000:.0f}k"


# ---------- event handlers (pure: input dict -> output dict) ----------

def on_stop(data, cfg):
    msgs = []
    ctx = last_context_tokens(data.get("transcript_path"))
    if ctx and ctx >= cfg["context_warn_tokens"] and allowed("big-context", cfg):
        msgs.append(tip(
            f"Lean: ~{k(ctx)} tokens of history ride along with every message. "
            "Same task → /compact (keep what matters). New task → /clear.",
            "/compact", cfg))
    level = ((data.get("effort") or {}).get("level") or os.environ.get("CLAUDE_EFFORT") or "").lower()
    if level in ("xhigh", "max") and allowed("high-effort", cfg):
        msgs.append(tip(
            f"Lean: effort is {level}. Keep it for hard problems; routine work is fine on medium.",
            "/effort medium", cfg))
    return {"systemMessage": "\n".join(msgs)} if msgs else {}


def on_session_start(data, cfg):
    if data.get("source") != "resume":
        return {}
    ctx = last_context_tokens(data.get("transcript_path"))
    if ctx and ctx >= cfg["context_warn_tokens"] and allowed("resume-big", cfg):
        return {"systemMessage": tip(
            f"Lean: this resumed chat re-sends ~{k(ctx)} tokens on the next message"
            " (more if the cache expired). New task? Start fresh instead.", "/clear", cfg)}
    return {}


def trim_text(text, cfg):
    lines = text.splitlines()
    n = len(lines)
    head, tail = cfg["trim_keep_head"], cfg["trim_keep_tail"]
    if n <= max(cfg["trim_min_lines"], head + tail):
        return text, 0
    middle = lines[head:n - tail]
    keep = [l for l in middle if IMPORTANT_LINE.search(l)][: cfg["trim_keep_matches"]]
    dropped = len(middle) - len(keep)
    out = lines[:head]
    out.append(f"… [lean: {dropped} routine lines hidden; {len(keep)} error/warning lines kept below] …")
    out += keep
    out.append("… [lean: end of kept lines] …")
    out += lines[n - tail:]
    return "\n".join(out), dropped


def save_full_output(text):
    folder = home() / "full-output"
    try:
        folder.mkdir(parents=True, exist_ok=True)
        path = folder / f"bash-{time.strftime('%Y%m%d-%H%M%S')}-{os.getpid()}.log"
        path.write_text(text, encoding="utf-8")
        # keep only the newest 50
        for old in sorted(folder.glob("bash-*.log"))[:-50]:
            old.unlink(missing_ok=True)
        return path
    except OSError:
        return None


def on_post_tool_use(data, cfg):
    if data.get("tool_name") != "Bash":
        return {}
    resp = data.get("tool_response")
    if not isinstance(resp, dict) or resp.get("isImage") or resp.get("interrupted"):
        return {}
    stdout = resp.get("stdout")
    if not isinstance(stdout, str):
        return {}
    n = stdout.count("\n") + 1
    if n < cfg["trim_min_lines"]:
        return {}
    if cfg["mode"] != "auto":
        if allowed("long-output", cfg):
            return {"systemMessage": f"Lean: that command printed {n} lines into the context. "
                                     "Tip: ask for filtered output (e.g. only failures), or turn on auto mode to trim it."}
        return {}
    trimmed, dropped = trim_text(stdout, cfg)
    if not dropped:
        return {}
    saved = save_full_output(stdout)
    if saved:
        trimmed += f"\n[lean: full output saved to {saved} — read it if you need the hidden lines]"
    new = dict(resp)
    new["stdout"] = trimmed
    return {
        "systemMessage": f"Lean auto: trimmed {dropped} routine lines from a {n}-line output (errors kept, full copy saved).",
        "hookSpecificOutput": {"hookEventName": "PostToolUse", "updatedToolOutput": new},
    }


def on_pre_model_switch(data, cfg):
    ctx = int(data.get("context_tokens") or 0)
    if not data.get("prompt_cache_warm") or ctx < cfg["switch_warn_tokens"]:
        return {}
    cost = data.get("estimated_cache_write_usd")
    cost_txt = f" (≈${cost:.2f} at API rates)" if isinstance(cost, (int, float)) else ""
    msg = (f"Lean: switching model now re-processes ~{k(ctx)} tokens{cost_txt}. "
           "Cheaper: finish this task first, or /clear and switch for the next one.")
    # Only /model in an interactive session can show "ask"; elsewhere it counts as a refusal.
    if cfg["mode"] == "auto" and data.get("source") == "command":
        return {"hookSpecificOutput": {"hookEventName": "PreModelSwitch",
                                       "permissionDecision": "ask",
                                       "permissionDecisionReason": msg}}
    return {"systemMessage": msg}


HANDLERS = {
    "Stop": on_stop,
    "SessionStart": on_session_start,
    "PostToolUse": on_post_tool_use,
    "PreModelSwitch": on_pre_model_switch,
}


def handle(data, cfg=None):
    cfg = cfg or config()
    if cfg["mode"] == "off" or not isinstance(data, dict):
        return {}
    fn = HANDLERS.get(data.get("hook_event_name"))
    if not fn:
        return {}
    try:
        return fn(data, cfg) or {}
    except Exception:  # a tip must never break the user's session
        return {}


def main():
    try:
        data = json.loads(sys.stdin.read() or "{}")
    except ValueError:
        data = {}
    out = handle(data)
    if out:
        sys.stdout.write(json.dumps(out))
    sys.exit(0)


if __name__ == "__main__":
    main()

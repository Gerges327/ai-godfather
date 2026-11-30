#!/usr/bin/env python3
"""Lean control panel for Claude Code. Standard library only.

  python3 scripts/lean.py install            add the Lean hooks (backs up settings first)
  python3 scripts/lean.py install --concise  ...and switch to the built-in Concise output style
  python3 scripts/lean.py mode suggest       tips only, you decide (default)
  python3 scripts/lean.py mode auto          tips + safe automatic actions
  python3 scripts/lean.py mode off           pause everything
  python3 scripts/lean.py clipboard on|off   copy suggested commands so you only paste + Enter
  python3 scripts/lean.py style concise|default
  python3 scripts/lean.py status
  python3 scripts/lean.py uninstall
  python3 scripts/lean.py ab --prompt "..." [--check "npm test"] --yes   measure Lean vs no Lean

Mode and clipboard changes apply on the next hook run: no restart, no model call,
and nothing in Claude's prompt changes, so the prompt cache is untouched.
"""
import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
MARKER = "lean_hook.py"
EVENTS = {
    "Stop": None,
    "SessionStart": None,
    "PostToolUse": "Bash",
    "PreModelSwitch": None,
}


def claude_dir(home=None):
    return Path(home or Path.home()) / ".claude"


def cud_dir(home=None):
    if home is None and os.environ.get("CUD_HOME"):
        return Path(os.environ["CUD_HOME"])
    return claude_dir(home) / "ai-godfather"


def load(path, default):
    if not path.exists() or not path.read_text(encoding="utf-8").strip():
        return default
    data = json.loads(path.read_text(encoding="utf-8"))  # invalid JSON: fail, never overwrite
    if not isinstance(data, dict):
        raise ValueError(f"{path} is not a JSON object")
    return data


def save(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    tmp.replace(path)


def backup(path):
    if path.exists():
        dest = path.with_name(f"{path.name}.bak-{datetime.now().strftime('%Y%m%d-%H%M%S')}")
        shutil.copy2(path, dest)
        return dest
    return None


def is_ours(handler):
    return isinstance(handler, dict) and MARKER in str(handler.get("command", ""))


def strip_ours(hooks):
    """Remove our handlers from a hooks dict, dropping groups/events left empty."""
    out = {}
    for event, groups in (hooks or {}).items():
        if not isinstance(groups, list):
            out[event] = groups
            continue
        kept_groups = []
        for g in groups:
            if not isinstance(g, dict):
                kept_groups.append(g)
                continue
            handlers = [h for h in g.get("hooks", []) if not is_ours(h)]
            if handlers:
                kept_groups.append(dict(g, hooks=handlers))
        if kept_groups:
            out[event] = kept_groups
    return out


def lean_hooks(command):
    hooks = {}
    for event, matcher in EVENTS.items():
        group = {"hooks": [{"type": "command", "command": command, "timeout": 10}]}
        if matcher:
            group["matcher"] = matcher
        hooks[event] = [group]
    return hooks


def merge_hooks(existing, ours):
    merged = strip_ours(existing)
    for event, groups in ours.items():
        merged.setdefault(event, [])
        merged[event] = merged[event] + groups
    return merged


def read_cfg(home=None):
    return load(cud_dir(home) / "lean.json", {})


def write_cfg(cfg, home=None):
    save(cud_dir(home) / "lean.json", cfg)


# ---------- commands ----------

def cmd_install(args, home=None):
    settings_path = claude_dir(home) / "settings.json"
    settings = load(settings_path, {})
    dest = cud_dir(home) / "lean_hook.py"
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(HERE / "lean_hook.py", dest)
    py = sys.executable or "python3"
    settings["hooks"] = merge_hooks(settings.get("hooks"), lean_hooks(f'"{py}" "{dest}"'))
    cfg = read_cfg(home)
    cfg.setdefault("mode", args.mode or "suggest")
    if args.mode:
        cfg["mode"] = args.mode
    if getattr(args, "concise", False):
        cfg.setdefault("previous_output_style", settings.get("outputStyle"))
        settings["outputStyle"] = "Concise"
    bak = backup(settings_path)
    save(settings_path, settings)
    write_cfg(cfg, home)
    print(f"Lean installed (mode: {cfg['mode']}).")
    if bak:
        print(f"Settings backup: {bak}")
    print("Restart Claude Code once so it loads the hooks. After that, mode changes apply instantly.")
    return 0


def cmd_uninstall(args, home=None):
    settings_path = claude_dir(home) / "settings.json"
    settings = load(settings_path, {})
    cfg = read_cfg(home)
    changed = False
    if "hooks" in settings:
        new = strip_ours(settings["hooks"])
        if new != settings["hooks"]:
            changed = True
            if new:
                settings["hooks"] = new
            else:
                del settings["hooks"]
    if settings.get("outputStyle") == "Concise" and "previous_output_style" in cfg:
        prev = cfg.pop("previous_output_style")
        if prev is None:
            settings.pop("outputStyle", None)
        else:
            settings["outputStyle"] = prev
        changed = True
    if changed:
        bak = backup(settings_path)
        save(settings_path, settings)
        print(f"Removed Lean from settings. Backup: {bak}")
    (cud_dir(home) / "lean_hook.py").unlink(missing_ok=True)
    cfg["mode"] = "off"
    write_cfg(cfg, home)
    print("Lean uninstalled.")
    return 0


def cmd_mode(args, home=None):
    cfg = read_cfg(home)
    cfg["mode"] = args.value
    write_cfg(cfg, home)
    print({"off": "Lean paused.",
           "suggest": "Lean: suggestions on. You decide.",
           "auto": "Lean: auto on. It trims huge outputs (full copy saved) and asks before costly model switches. "
                   "Turn off any time: lean.py mode suggest"}[args.value])
    return 0


def cmd_clipboard(args, home=None):
    cfg = read_cfg(home)
    cfg["clipboard"] = args.value == "on"
    write_cfg(cfg, home)
    print(f"Clipboard copy {'on' if cfg['clipboard'] else 'off'}.")
    return 0


def cmd_style(args, home=None):
    settings_path = claude_dir(home) / "settings.json"
    settings = load(settings_path, {})
    cfg = read_cfg(home)
    if args.value == "concise":
        cfg.setdefault("previous_output_style", settings.get("outputStyle"))
        settings["outputStyle"] = "Concise"
    else:
        prev = cfg.pop("previous_output_style", None)
        if prev:
            settings["outputStyle"] = prev
        else:
            settings.pop("outputStyle", None)
    backup(settings_path)
    save(settings_path, settings)
    write_cfg(cfg, home)
    print(f"Output style: {settings.get('outputStyle', 'default')}. Applies from your next message.")
    return 0


def cmd_status(args, home=None):
    settings = load(claude_dir(home) / "settings.json", {})
    cfg = read_cfg(home)
    installed = any(is_ours(h) for groups in (settings.get("hooks") or {}).values() if isinstance(groups, list)
                    for g in groups if isinstance(g, dict) for h in g.get("hooks", []))
    print(f"Hooks installed : {'yes' if installed else 'no'}")
    print(f"Mode            : {cfg.get('mode', 'suggest') if installed else 'off'}")
    print(f"Clipboard copy  : {'on' if cfg.get('clipboard') else 'off'}")
    print(f"Output style    : {settings.get('outputStyle', 'default')}")
    return 0


def run_arm(prompt, workdir, settings, cud_home, extra_env=None):
    env = dict(os.environ, CUD_HOME=str(cud_home), **(extra_env or {}))
    cmd = ["claude", "-p", prompt, "--output-format", "json",
           "--permission-mode", "acceptEdits", "--settings", json.dumps(settings)]
    r = subprocess.run(cmd, cwd=workdir, capture_output=True, text=True, env=env)
    try:
        return json.loads(r.stdout)
    except ValueError:
        return {"is_error": True, "result": (r.stdout or r.stderr)[-500:]}


def cmd_ab(args, home=None):
    if not shutil.which("claude"):
        print("Claude Code (claude) isn't on PATH.")
        return 1
    if not args.yes:
        print("This runs the task twice with real Claude usage. Re-run with --yes to confirm.")
        return 2
    src = Path(args.dir).resolve()
    ignore = shutil.ignore_patterns("node_modules", ".venv", "venv", "dist", "build", "__pycache__")
    results = {}
    with tempfile.TemporaryDirectory() as tmp:
        hook = HERE / "lean_hook.py"
        py = sys.executable or "python3"
        arms = {
            "baseline": ({"outputStyle": "default"}, "off"),
            "lean": ({"outputStyle": "Concise", "hooks": lean_hooks(f'"{py}" "{hook}"')}, "auto"),
        }
        for name, (settings, mode) in arms.items():
            work = Path(tmp) / name
            shutil.copytree(src, work, ignore=ignore, symlinks=True)
            cud = Path(tmp) / f"cud-{name}"
            cud.mkdir()
            (cud / "lean.json").write_text(json.dumps({"mode": mode}))
            out = run_arm(args.prompt, work, settings, cud)
            passed = None
            if args.check:
                passed = subprocess.run(args.check, shell=True, cwd=work).returncode == 0
            usage = out.get("usage") or {}
            results[name] = {
                "cost_usd": out.get("total_cost_usd"),
                "output_tokens": usage.get("output_tokens"),
                "input_tokens": sum(int(usage.get(x) or 0) for x in
                                    ("input_tokens", "cache_read_input_tokens", "cache_creation_input_tokens")),
                "check_passed": passed,
                "error": out.get("is_error", False),
            }
    print(json.dumps(results, indent=2))
    b, l = results["baseline"], results["lean"]
    if b["cost_usd"] and l["cost_usd"]:
        print(f"\nEstimated cost change: {100 * (l['cost_usd'] - b['cost_usd']) / b['cost_usd']:+.1f}% "
              "(client-side estimate; one run is noisy, repeat a few times).")
    if args.check and b["check_passed"] and not l["check_passed"]:
        print("Quality warning: the check passed without Lean but failed with it.")
    return 0


def main(argv=None, home=None):
    p = argparse.ArgumentParser(description="Lean: spend fewer tokens in Claude Code without hurting results.")
    sub = p.add_subparsers(dest="cmd", required=True)
    pi = sub.add_parser("install")
    pi.add_argument("--mode", choices=["off", "suggest", "auto"])
    pi.add_argument("--concise", action="store_true", help="also switch to the built-in Concise output style")
    sub.add_parser("uninstall")
    pm = sub.add_parser("mode")
    pm.add_argument("value", choices=["off", "suggest", "auto"])
    pc = sub.add_parser("clipboard")
    pc.add_argument("value", choices=["on", "off"])
    ps = sub.add_parser("style")
    ps.add_argument("value", choices=["concise", "default"])
    sub.add_parser("status")
    pa = sub.add_parser("ab")
    pa.add_argument("--prompt", required=True)
    pa.add_argument("--check", help="command that exits 0 when the task is done right, e.g. 'npm test'")
    pa.add_argument("--dir", default=".")
    pa.add_argument("--yes", action="store_true")
    args = p.parse_args(argv)
    fn = {"install": cmd_install, "uninstall": cmd_uninstall, "mode": cmd_mode, "clipboard": cmd_clipboard,
          "style": cmd_style, "status": cmd_status, "ab": cmd_ab}[args.cmd]
    try:
        return fn(args, home)
    except (json.JSONDecodeError, ValueError) as e:
        print(f"Couldn't read a settings file ({e}). Nothing was changed.")
        return 1


if __name__ == "__main__":
    sys.exit(main())

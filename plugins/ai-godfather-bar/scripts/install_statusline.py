#!/usr/bin/env python3
"""Install or remove the usage status line in Claude Code.

    python3 scripts/install_statusline.py              # install
    python3 scripts/install_statusline.py --uninstall  # remove
    python3 scripts/install_statusline.py --force      # replace an existing status line

Copies usage_statusline.py to ~/.claude/ and sets "statusLine" in
~/.claude/settings.json. A timestamped backup of settings.json is written first.
"""
import argparse
import json
import shutil
import sys
from datetime import datetime
from pathlib import Path

SCRIPT_NAME = "ai-godfather-statusline.py"
MARKER = SCRIPT_NAME  # how we recognise our own entry


def claude_dir(home=None):
    return Path(home or Path.home()) / ".claude"


def load_settings(path):
    if not path.exists():
        return {}
    text = path.read_text(encoding="utf-8").strip()
    if not text:
        return {}
    data = json.loads(text)  # let invalid JSON fail loudly; never overwrite it
    if not isinstance(data, dict):
        raise ValueError(f"{path} is not a JSON object")
    return data


def backup(path):
    if path.exists():
        stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
        dest = path.with_name(f"{path.name}.bak-{stamp}")
        shutil.copy2(path, dest)
        return dest
    return None


def save(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    tmp.replace(path)


def is_ours(entry):
    return isinstance(entry, dict) and MARKER in str(entry.get("command", ""))


def install(home=None, force=False, python=None):
    cdir = claude_dir(home)
    settings_path = cdir / "settings.json"
    settings = load_settings(settings_path)

    existing = settings.get("statusLine")
    if existing and not is_ours(existing) and not force:
        print("You already have a status line:")
        print("  " + json.dumps(existing, ensure_ascii=False))
        print("Re-run with --force to replace it (a backup is made first).")
        return 2

    cdir.mkdir(parents=True, exist_ok=True)
    src = Path(__file__).resolve().parent / "usage_statusline.py"
    dest = cdir / SCRIPT_NAME
    shutil.copy2(src, dest)

    py = python or sys.executable or "python3"
    settings["statusLine"] = {"type": "command", "command": f'"{py}" "{dest}"', "padding": 0}
    bak = backup(settings_path)
    save(settings_path, settings)

    print(f"Installed. Script: {dest}")
    if bak:
        print(f"Backup of your settings: {bak}")
    print("Restart Claude Code. Usage bars appear after the first reply (Pro and Max plans).")
    return 0


def uninstall(home=None):
    cdir = claude_dir(home)
    settings_path = cdir / "settings.json"
    settings = load_settings(settings_path)
    entry = settings.get("statusLine")
    if entry and not is_ours(entry):
        print("Your status line isn't this one, so it was left alone.")
        return 2
    if entry:
        bak = backup(settings_path)
        del settings["statusLine"]
        save(settings_path, settings)
        print(f"Removed from settings. Backup: {bak}")
    script = cdir / SCRIPT_NAME
    if script.exists():
        script.unlink()
    print("Uninstalled.")
    return 0


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--uninstall", action="store_true")
    p.add_argument("--force", action="store_true", help="replace an existing status line")
    p.add_argument("--home", help=argparse.SUPPRESS)  # for tests
    args = p.parse_args(argv)
    try:
        if args.uninstall:
            return uninstall(args.home)
        return install(args.home, force=args.force)
    except (json.JSONDecodeError, ValueError) as e:
        print(f"Couldn't read ~/.claude/settings.json ({e}). Nothing was changed.")
        return 1


if __name__ == "__main__":
    sys.exit(main())

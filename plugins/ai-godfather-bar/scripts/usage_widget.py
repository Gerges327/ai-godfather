#!/usr/bin/env python3
"""Small always-on-top usage widget for your desktop (macOS, Windows, Linux).

Shows your Claude 5-hour and weekly usage. The numbers come from the Claude Code status
line in this repo (scripts/install_statusline.py), which saves them to
~/.claude/ai-godfather/latest.json after every Claude Code reply. Claude shares one limit
across chat, the desktop app and Claude Code, so these are your totals.
They're as fresh as your last Claude Code reply: the widget shows how old they are.

    python3 scripts/usage_widget.py

Windows and Linux: a borderless box; drag to move, right-click to close.
macOS: a small window with a normal title bar (borderless Tk windows are unreliable on macOS).
Needs Python with tkinter (python.org installers include it; on Linux install python3-tk).
"""
import json
import os
import sys
import time
from pathlib import Path

REFRESH_MS = 15_000
STALE_AFTER = 30 * 60  # seconds


def data_file():
    base = Path(os.environ.get("CUD_HOME") or Path.home() / ".claude" / "ai-godfather")
    return base / "latest.json"


def bar(pct, width=10):
    pct = max(0.0, min(100.0, float(pct)))
    filled = int(round(pct / 100 * width))
    return "▓" * filled + "░" * (width - filled)


def color_for(pct):
    return "#86efac" if pct < 60 else "#fde047" if pct < 85 else "#fca5a5"


def reset_text(epoch, now):
    if not epoch or epoch <= now:
        return ""
    mins = int((epoch - now) // 60)
    if mins < 60:
        return f"{mins}m"
    hours = mins // 60
    return f"{hours}h {mins % 60}m" if hours < 48 else f"{hours // 24}d {hours % 24}h"


def age_text(seconds):
    if seconds < 90:
        return "just now"
    if seconds < 3600:
        return f"{int(seconds // 60)} min ago"
    return f"{int(seconds // 3600)} h ago"


def read_lines(now=None):
    """[(text, color)] to display. Pure, so it can be tested without a display."""
    now = now or time.time()
    try:
        data = json.loads(data_file().read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return [("No data yet: run Claude Code once", "#d6d3d1")]
    lines = []
    for w in data.get("windows", []):
        try:
            pct = float(w["pct"])
        except (KeyError, TypeError, ValueError):
            continue
        label = "5h" if w.get("key") == "five_hour" else "7d"
        reset = reset_text(w.get("resets_at"), now)
        lines.append((f"{label} {bar(pct)} {pct:.0f}%" + (f" · {reset}" if reset else ""), color_for(pct)))
    if not lines:
        return [("No usage numbers (Pro/Max only)", "#d6d3d1")]
    age = now - float(data.get("updated_at") or 0)
    lines.append((f"updated {age_text(age)}" + (" — open Claude Code to refresh" if age > STALE_AFTER else ""), "#a8a29e"))
    return lines


def main():
    try:
        import tkinter as tk
    except ImportError:
        sys.exit("tkinter is missing. On Linux: sudo apt install python3-tk")

    root = tk.Tk()
    root.title("Claude usage")
    # Borderless windows are unreliable on macOS with Tk (they can stay hidden or ignore clicks),
    # so on macOS keep a normal small titled window. Elsewhere use a borderless floating box.
    borderless = sys.platform != "darwin"
    if borderless:
        root.overrideredirect(True)
    root.resizable(False, False)
    root.attributes("-topmost", True)
    try:
        root.attributes("-alpha", 0.92)
    except tk.TclError:
        pass
    root.configure(bg="#1c1917")
    frame = tk.Frame(root, bg="#1c1917", padx=10, pady=6)
    frame.pack()

    def place():
        root.update_idletasks()
        x = root.winfo_screenwidth() - root.winfo_width() - 20
        y = root.winfo_screenheight() - root.winfo_height() - 70
        root.geometry(f"+{x}+{y}")

    def refresh():
        for child in frame.winfo_children():
            child.destroy()
        for text, fg in read_lines():
            tk.Label(frame, text=text, fg=fg, bg="#1c1917", font=("Menlo", 11), anchor="w").pack(fill="x")
        root.after(REFRESH_MS, refresh)

    drag = {}

    def start(e):
        drag.update(x=e.x, y=e.y)

    def move(e):
        root.geometry(f"+{root.winfo_x() + e.x - drag['x']}+{root.winfo_y() + e.y - drag['y']}")

    if borderless:  # titled windows (macOS) move and close with the normal title bar
        for widget in (root, frame):
            widget.bind("<Button-1>", start)
            widget.bind("<B1-Motion>", move)
            widget.bind("<Button-3>", lambda e: root.destroy())

    refresh()
    place()
    root.mainloop()


if __name__ == "__main__":
    main()

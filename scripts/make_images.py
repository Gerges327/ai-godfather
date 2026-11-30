#!/usr/bin/env python3
"""Draws the README banner, the GitHub social preview and the usage-bar illustration into assets/.

Original artwork only (no third-party logos). Re-run after changing the tagline:
    python3 scripts/make_images.py
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets"
INTER = Path("/usr/share/fonts/opentype/inter")
MONO = Path("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf")

BG = (17, 16, 15)
CARD = (30, 28, 26)
INK = (245, 241, 236)
MUTED = (168, 162, 155)
GOLD = (222, 177, 92)
GREEN, YELLOW, RED = (74, 222, 128), (250, 204, 21), (248, 113, 113)


def font(name, size):
    return ImageFont.truetype(str(INTER / name), size)


def glow(img, xy, r, color):
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    x, y = xy
    d.ellipse([x - r, y - r, x + r, y + r], fill=color + (90,))
    img.alpha_composite(layer.filter(ImageFilter.GaussianBlur(r // 2)))


def top_hat(d, cx, base_y, w):
    """A simple geometric top hat: brim, crown, gold band."""
    h = int(w * 0.78)
    crown_w = int(w * 0.62)
    x0 = cx - crown_w // 2
    d.rounded_rectangle([x0, base_y - h, x0 + crown_w, base_y - int(w * 0.06)], radius=int(w * 0.07), fill=INK)
    band_h = int(w * 0.13)
    d.rectangle([x0, base_y - int(w * 0.06) - band_h, x0 + crown_w, base_y - int(w * 0.06)], fill=GOLD)
    d.rounded_rectangle([cx - w // 2, base_y - int(w * 0.08), cx + w // 2, base_y + int(w * 0.04)], radius=int(w * 0.06), fill=INK)


def meter(d, x, y, label, pct, width, f, fm):
    color = GREEN if pct < 60 else YELLOW if pct < 85 else RED
    d.text((x, y), label, font=f, fill=MUTED)
    bx = x + int(f.getlength(label)) + 14
    d.rounded_rectangle([bx, y + 6, bx + width, y + 26], radius=10, fill=(52, 49, 46))
    d.rounded_rectangle([bx, y + 6, bx + max(20, int(width * pct / 100)), y + 26], radius=10, fill=color)
    d.text((bx + width + 12, y), f"{pct}%", font=fm, fill=INK)
    return bx + width + 12 + int(fm.getlength(f"{pct}%"))


def poster(size, path, tagline_size, show_meters):
    W, H = size
    img = Image.new("RGBA", size, BG + (255,))
    glow(img, (int(W * 0.16), int(H * 0.5)), int(H * 0.45), GOLD)
    glow(img, (int(W * 0.95), int(H * 0.1)), int(H * 0.35), (120, 90, 220))
    d = ImageDraw.Draw(img)
    hat_w = int(H * 0.42)
    top_hat(d, int(W * 0.16), int(H * 0.68), hat_w)
    tx = int(W * 0.31)
    title = font("InterDisplay-Bold.otf", int(H * 0.17))
    d.text((tx, int(H * 0.2)), "AI Godfather", font=title, fill=INK)
    tag = font("Inter-Medium.otf", tagline_size)
    d.text((tx, int(H * 0.2) + int(H * 0.21)), "Tell it what you want done.", font=tag, fill=INK)
    d.text((tx, int(H * 0.2) + int(H * 0.21) + int(tagline_size * 1.35)), "It picks everything and walks you there.", font=tag, fill=MUTED)
    small = font("Inter-SemiBold.otf", int(tagline_size * 0.62))
    y = int(H * 0.2) + int(H * 0.21) + int(tagline_size * 2.9)
    if show_meters:
        fm = font("Inter-SemiBold.otf", 22)
        x = meter(d, tx, y, "5h", 32, 150, fm, fm)
        meter(d, x + 34, y, "7d", 18, 150, fm, fm)
        y += 56
    chips = ["Chat", "Cowork", "Claude Code", "Any language"]
    x = tx
    for c in chips:
        w = int(small.getlength(c)) + 34
        d.rounded_rectangle([x, y, x + w, y + int(tagline_size * 1.05)], radius=int(tagline_size * 0.52), outline=GOLD, width=2)
        d.text((x + 17, y + int(tagline_size * 0.18)), c, font=small, fill=GOLD)
        x += w + 12
    foot = font("Inter-Regular.otf", int(tagline_size * 0.55))
    d.text((tx, H - int(H * 0.11)), "Free and open source  ·  community project, not affiliated with Anthropic", font=foot, fill=MUTED)
    img.convert("RGB").save(path, optimize=True)


def band(path):
    """Layout illustration of the usage band above Claude Code's prompt (not a screenshot)."""
    W, H = 1400, 330
    img = Image.new("RGB", (W, H), (12, 12, 12))
    d = ImageDraw.Draw(img)
    mono = ImageFont.truetype(str(MONO), 26)
    small = ImageFont.truetype(str(MONO), 22)
    d.text((40, 30), "● Done. The tests pass and the summary is in REPORT.md.", font=mono, fill=(200, 200, 200))
    y = 110
    segs = [("5h ▓▓▓░░░░░ 32% ↻2h 05m", GREEN), (" · ", MUTED), ("7d ▓░░░░░░░ 18% ↻3d 4h", GREEN), (" · ", MUTED),
            ("ctx 41%", GREEN), (" · ", MUTED), ("cache 52m", MUTED)]
    x = 40
    for text, color in segs:
        d.text((x, y), text, font=mono, fill=color)
        x += int(mono.getlength(text))
    d.rounded_rectangle([x + 24, y - 6, x + 24 + int(mono.getlength("▸ Tips")) + 10, y + 34], radius=8, outline=GOLD, width=2)
    d.text((x + 34, y), "▸ Tips", font=mono, fill=GOLD)
    y2 = 160
    x = 40
    for chip, col in [("▶ /compact", YELLOW), ("Ask the coach", GOLD), ("Start fresh", INK), ("Shorter answers", INK), ("Check this answer", INK)]:
        w = int(small.getlength(chip)) + 28
        d.rounded_rectangle([x, y2, x + w, y2 + 40], radius=8, outline=col, width=2)
        d.text((x + 14, y2 + 8), chip, font=small, fill=col)
        x += w + 12
    d.rounded_rectangle([30, 220, W - 30, 280], radius=10, outline=(70, 70, 70), width=2)
    d.text((50, 236), "> ", font=mono, fill=INK)
    d.text((W - 420, 296), "layout illustration, not a screenshot", font=ImageFont.truetype(str(MONO), 16), fill=(110, 110, 110))
    img.save(path, optimize=True)


def main():
    OUT.mkdir(exist_ok=True)
    poster((1280, 400), OUT / "banner.png", 34, False)
    poster((1280, 640), OUT / "social-preview.png", 40, True)
    band(OUT / "usage-band.png")
    print("Wrote assets/banner.png, assets/social-preview.png, assets/usage-band.png")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Generate Free Parking Finder brand assets (ADE-62).

Draft artwork for Aden's approval: a white "P" parking mark with a kerb-line
stripe on the app's dark theme colour (#0b1220, from the web manifest).
Source of truth is icon.svg in this folder; this script redraws the same mark
with Pillow so every PNG size can be regenerated. Run: python3 generate.py
Requires Pillow (pip install pillow). No network, no fonts downloaded.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).parent
BG = (11, 18, 32)        # #0b1220 theme colour
FG = (255, 255, 255)
KERB = (245, 197, 66)    # yellow-line accent
FREE = (46, 204, 113)    # free-bay green accent

def font(size):
    for p in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
              "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"):
        if Path(p).exists():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()

def mark(size, *, background=True, mono=False, pad=0.0):
    """Square icon: P in a ring over a kerb stripe. pad = safe-zone fraction."""
    img = Image.new("RGBA", (size, size), BG + (255,) if background else (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    m = size * (0.14 + pad)          # margin
    ring = max(2, int(size * 0.045))
    d.ellipse([m, m, size - m, size - m * 1.35], outline=FG if not mono else (0,0,0,255), width=ring)
    f = font(int(size * 0.52))
    d.text((size/2, size*0.44), "P", font=f, fill=FG if not mono else (0,0,0,255), anchor="mm")
    y = size * 0.82
    d.line([m, y, size - m, y], fill=FG if mono else KERB, width=max(2, int(size*0.035)))
    d.line([m, y + size*0.055, size*0.62, y + size*0.055], fill=FG if mono else FREE, width=max(2, int(size*0.035)))
    return img

def save(img, name):
    img.save(OUT / name); print(name, img.size)

# iOS icon set (incl. 1024 marketing) — opaque, no alpha corners needed
for s in (1024, 180, 167, 152, 120, 87, 80, 76, 60, 58, 40, 29, 20):
    save(mark(s).convert("RGB"), f"ios/icon-{s}.png")
# Android adaptive: foreground (transparent, safe-zone padded), background, monochrome
(OUT/"android").mkdir(exist_ok=True)
save(mark(432, background=False, pad=0.10), "android/adaptive-foreground-432.png")
save(Image.new("RGB", (432, 432), BG), "android/adaptive-background-432.png")
save(mark(432, background=False, mono=True, pad=0.10), "android/monochrome-432.png")
for s in (512, 192):
    save(mark(s).convert("RGB"), f"android/icon-{s}.png")
# Splash screens (portrait phone sizes, centred mark on theme colour)
(OUT/"splash").mkdir(exist_ok=True)
for w, h in ((1290, 2796), (1179, 2556), (1080, 2400), (750, 1334)):
    img = Image.new("RGB", (w, h), BG)
    icon = mark(int(w*0.42), background=False)
    img.paste(icon, ((w-icon.width)//2, (h-icon.height)//2), icon)
    save(img, f"splash/splash-{w}x{h}.png")
# Play feature graphic 1024x500
img = Image.new("RGB", (1024, 500), BG); d = ImageDraw.Draw(img)
icon = mark(340, background=False); img.paste(icon, (70, 80), icon)
d.text((450, 190), "Free parking", font=font(72), fill=FG)
d.text((450, 275), "finder", font=font(72), fill=FG)
d.text((452, 370), "Published restrictions, read from the kerb.", font=font(30), fill=(190,200,215))
save(img, "play-feature-graphic-1024x500.png")

#!/usr/bin/env python3
"""Render /output-style entry.png: the cutest puppy, pure-PIL vector art."""
import random
from PIL import Image, ImageDraw, ImageFilter

W = H = 1024
SKY = (255, 236, 222)
BG2 = (255, 214, 214)
FUR = (238, 178, 116)
FUR_D = (214, 148, 90)
FUR_L = (250, 208, 160)
CREAM = (255, 246, 230)
INK = (86, 58, 50)
NOSE = (90, 62, 58)
EYE = (60, 44, 42)
WHITE = (255, 255, 255)
BLUSH = (255, 150, 140)
TONGUE = (255, 130, 140)
EAR = (206, 138, 86)

img = Image.new("RGB", (W, H), SKY)
d = ImageDraw.Draw(img)

# soft radial glow
glow = Image.new("L", (W, H), 0)
gd = ImageDraw.Draw(glow)
for i in range(60):
    r = 60 + i * 14
    gd.ellipse([W // 2 - r, H // 2 - r - 30, W // 2 + r, H // 2 + r - 30],
               fill=max(0, 60 - i))
img.paste(Image.new("RGB", (W, H), BG2), (0, 0), glow)

random.seed(7)
for _ in range(46):
    x, y = random.randint(30, W - 30), random.randint(30, H - 30)
    if abs(x - W // 2) < 330 and 140 < y < 980:
        continue
    r = random.choice([5, 7, 9])
    c = random.choice([(255, 205, 210), (255, 224, 178), (200, 230, 255),
                       (255, 244, 200), (224, 214, 255)])
    d.ellipse([x - r, y - r, x + r, y + r], fill=c)


def blob(dr, cx, cy, rx, ry, fill, outline=INK, width=6):
    dr.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=fill,
               outline=outline, width=width)


CX, CY = 512, 520

# ---- body: soft blob under the head ----
blob(d, CX, 860, 190, 140, FUR)
# chest patch
d.ellipse([CX - 120, 800, CX + 120, 990], fill=CREAM, outline=INK, width=5)

# ---- back haunches ----
blob(d, CX - 175, 905, 78, 92, FUR_L)
blob(d, CX + 175, 905, 78, 92, FUR_L)
# hind paws
for sx in (-1, 1):
    d.rounded_rectangle([CX + sx * 150 - 66, 930, CX + sx * 150 + 66, 1006],
                        radius=38, fill=FUR_L, outline=INK, width=5)
    for k in (-1, 0, 1):
        d.ellipse([CX + sx * 150 + k * 34 - 12, 952, CX + sx * 150 + k * 34 + 12,
                   976], fill=CREAM, outline=INK, width=4)

# ---- tail: fluffy teardrop curling up at the right haunch ----
d.polygon([(CX + 200, 920), (CX + 268, 850), (CX + 320, 760), (CX + 330, 680),
           (CX + 300, 660), (CX + 268, 730), (CX + 228, 800), (CX + 180, 860)],
          fill=FUR_L, outline=INK, width=6)
blob(d, CX + 306, 690, 46, 44, FUR_L, INK, 6)

# ---- floppy ears: big, hanging over the head sides ----
d.polygon([(370, 330), (250, 420), (218, 600), (270, 740), (390, 730),
           (430, 560), (430, 400)], fill=EAR, outline=INK, width=6)
d.polygon([(654, 330), (774, 420), (806, 600), (754, 740), (634, 730),
           (594, 560), (594, 400)], fill=EAR, outline=INK, width=6)
d.ellipse([296, 500, 364, 680], fill=None, outline=(180, 116, 70), width=5)
d.ellipse([660, 500, 728, 680], fill=None, outline=(180, 116, 70), width=5)

# ---- head ----
blob(d, CX, CY, 248, 216, FUR)

# ---- top fur tuft (soft bumps, not spikes) ----
d.pieslice([440, 258, 584, 400], 180, 360, fill=FUR_L, outline=INK, width=6)

# ---- cream muzzle ----
blob(d, CX, CY + 108, 168, 108, CREAM, INK, 6)

# ---- eyes: huge shiny ----
for ex in (CX - 106, CX + 106):
    blob(d, ex, CY - 40, 76, 80, EYE, EYE, 0)
    blob(d, ex, CY - 34, 60, 64, (86, 62, 56), EYE, 0)
    blob(d, ex - 20, CY - 60, 21, 23, WHITE, WHITE, 0)
    blob(d, ex + 16, CY - 22, 9, 10, (255, 236, 236), (255, 236, 236), 0)

# ---- brows ----
d.arc([CX - 150, CY - 138, CX - 62, CY - 90], 200, 340, fill=INK, width=7)
d.arc([CX + 62, CY - 138, CX + 150, CY - 90], 200, 340, fill=INK, width=7)

# ---- nose ----
d.ellipse([CX - 40, CY + 44, CX + 40, CY + 104], fill=NOSE, outline=INK, width=5)
blob(d, CX - 13, CY + 62, 9, 7, (150, 110, 104), (150, 110, 104), 0)

# ---- mouth ----
d.arc([CX - 52, CY + 106, CX - 4, CY + 146], 20, 160, fill=INK, width=6)
d.arc([CX + 4, CY + 106, CX + 52, CY + 146], 20, 160, fill=INK, width=6)

# ---- tongue ----
blob(d, CX, CY + 158, 32, 28, TONGUE, INK, 5)
d.line([CX, CY + 138, CX, CY + 174], fill=(224, 96, 110), width=4)

# ---- blush ----
blush = Image.new("RGBA", (W, H), (0, 0, 0, 0))
bd = ImageDraw.Draw(blush)
bd.ellipse([CX - 214, CY + 58, CX - 118, CY + 118], fill=BLUSH + (110,))
bd.ellipse([CX + 118, CY + 58, CX + 214, CY + 118], fill=BLUSH + (110,))
blush = blush.filter(ImageFilter.GaussianBlur(10))
img.paste(Image.alpha_composite(img.convert("RGBA"), blush).convert("RGB"), (0, 0))

# ---- freckles ----
for fx, fy in [(CX - 70, CY + 76), (CX - 90, CY + 94), (CX - 52, CY + 98),
               (CX + 70, CY + 76), (CX + 90, CY + 94), (CX + 52, CY + 98)]:
    d.ellipse([fx - 4, fy - 4, fx + 4, fy + 4], fill=FUR_D)

# ---- front paws on the chest ----
for sx in (-1, 1):
    d.rounded_rectangle([CX + sx * 62 - 58, 850, CX + sx * 62 + 58, 950],
                        radius=48, fill=FUR, outline=INK, width=5)
    for k in (-1, 0, 1):
        d.ellipse([CX + sx * 62 + k * 30 - 11, 878, CX + sx * 62 + k * 30 + 11,
                   902], fill=CREAM, outline=INK, width=4)

# ---- sparkles + hearts ----
def sparkle(x, y, s, c):
    d.line([x - s, y, x + s, y], fill=c, width=5)
    d.line([x, y - s, x, y + s], fill=c, width=5)
    d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=c)

sparkle(190, 240, 22, (255, 214, 120))
sparkle(840, 210, 26, (255, 214, 120))
sparkle(880, 420, 18, (255, 190, 140))
sparkle(140, 460, 16, (255, 190, 140))

for hx, hy in [(190, 640), (830, 660)]:
    d.polygon([(hx, hy), (hx - 26, hy - 30), (hx - 14, hy - 62), (hx, hy - 46),
               (hx + 14, hy - 62), (hx + 26, hy - 30)],
              fill=(255, 130, 150), outline=INK, width=4)

img.save("/root/work/puppy/entry.png")
print("bytes:", len(open("/root/work/puppy/entry.png", "rb").read()), "size:", img.size)

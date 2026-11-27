#!/usr/bin/env python3
"""Render the Doppio poster (1200x675) for the make.fun bounty.

Creative: dark plum brand background, official Doppio logo unaltered
(cream on dark per RULES.txt), hook headline, mock transcript card showing
a Bangla->English mid-sentence switch + summary/action items, three trust
chips. Only facts from the brief are used. Run: python3 render_poster.py
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1200, 675
PLUM = (59, 44, 86)        # #3B2C56
PLUM_DARK = (43, 31, 64)
CORAL = (240, 102, 74)    # #F0664A
PEACH = (244, 164, 126)   # #F4A47E
CREAM = (243, 238, 233)   # #F3EEE9
CREAM_DIM = (214, 203, 196)
INK = (43, 31, 64)

OUTFIT = "/tmp/Outfit-Bold.ttf"          # variable font, weight set to 700
BENGALI = "/usr/share/fonts/truetype/noto/NotoSansBengali-Regular.ttf"
BENGALI_B = "/usr/share/fonts/truetype/noto/NotoSansBengali-Bold.ttf"

def outfit(size, weight=700):
    f = ImageFont.truetype(OUTFIT, size)
    f.set_variation_by_axes([weight])
    return f

def logo(scale=2.0):
    """Official Doppio logo, unaltered geometry, dark-background variant:
    every #3B2C56 -> #F3EEE9. viewBox 0 0 330 100, Outfit 700."""
    lw, lh = int(330 * scale), int(100 * scale)
    img = Image.new("RGBA", (lw, lh), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    s = scale
    d.ellipse([ (42-26)*s, (46-26)*s, (42+26)*s, (46+26)*s ], fill=CREAM + (255,))
    # coral circle + peach lens where it overlaps the cream circle
    d.ellipse([ (62-22)*s, (58-22)*s, (62+22)*s, (58+22)*s ], fill=CORAL + (255,))
    mask = Image.new("L", (lw, lh), 0)
    md = ImageDraw.Draw(mask)
    md.ellipse([ (42-26)*s, (46-26)*s, (42+26)*s, (46+26)*s ], fill=255)
    lens = Image.new("RGBA", (lw, lh), (0, 0, 0, 0))
    ld = ImageDraw.Draw(lens)
    ld.ellipse([ (62-22)*s, (58-22)*s, (62+22)*s, (58+22)*s ], fill=PEACH + (255,))
    img.paste(lens, (0, 0), Image.composite(lens, Image.new("RGBA", (lw, lh), (0, 0, 0, 0)), mask))
    f = outfit(int(50 * s), 700)
    d.text((100*s, 68*s), "Dop", font=f, fill=CREAM + (255,), anchor="ls")
    w_dop = d.textlength("Dop", font=f)
    d.text((100*s + w_dop, 68*s), "p", font=f, fill=CORAL + (255,), anchor="ls")
    w_p = d.textlength("p", font=f)
    d.text((100*s + w_dop + w_p, 68*s), "io", font=f, fill=CREAM + (255,), anchor="ls")
    return img

img = Image.new("RGB", (W, H), PLUM)
d = ImageDraw.Draw(img, "RGBA")
# subtle decorative rings, bottom-right + top-right
d.ellipse([980, -140, 1380, 260], outline=CORAL + (70,), width=3)
d.ellipse([1040, -80, 1320, 200], outline=PEACH + (55,), width=2)
d.ellipse([-120, 560, 180, 860], outline=PEACH + (45,), width=2)
d.ellipse([1020, 520, 1180, 680], fill=CORAL + (26,))

# --- logo, top-left ---
lg = logo(1.15)
img.paste(lg, (58, 46), lg)

# --- headline ---
d.text((60, 190), "Your meeting notes", font=outfit(72), fill=CREAM)
d.text((60, 268), "write themselves.", font=outfit(72), fill=CREAM)
d.text((60, 352), "Doppio listens, transcribes & summarises", font=outfit(30, 500), fill=CREAM_DIM)
d.text((60, 392), "in 60+ languages — even Bangla + English", font=outfit(30, 500), fill=CREAM_DIM)
d.text((60, 432), "in the same sentence.", font=outfit(30, 500), fill=CREAM_DIM)

# --- transcript mock card, right ---
cx, cy, cw, ch = 700, 150, 440, 300
# shadow
d.rounded_rectangle([cx+6, cy+8, cx+cw+6, cy+ch+8], radius=22, fill=(0, 0, 0, 60))
d.rounded_rectangle([cx, cy, cx+cw, cy+ch], radius=22, fill=CREAM)
cd = ImageDraw.Draw(img)
cd.text((cx+28, cy+22), "LIVE TRANSCRIPT", font=outfit(20), fill=CORAL)
cd.ellipse([cx+cw-44, cy+24, cx+cw-30, cy+38], fill=(220, 60, 60))
cd.text((cx+28, cy+58), "Aisha", font=outfit(24), fill=INK)
cd.text((cx+28, cy+92), "আমি মিটিং-এ যোগ দিচ্ছি,", font=ImageFont.truetype(BENGALI, 24), fill=INK)
cd.text((cx+28, cy+126), "the slides are ready.", font=outfit(24, 500), fill=INK)
cd.line([cx+28, cy+168, cx+cw-28, cy+168], fill=(200, 190, 185), width=2)
cd.text((cx+28, cy+184), "✓  Summary ready", font=outfit(23), fill=INK)
cd.text((cx+28, cy+218), "✓  Action items listed", font=outfit(23), fill=INK)
cd.text((cx+28, cy+252), "Ask Doppio  ·  timestamped answers", font=outfit(20, 500), fill=(110, 95, 110))

# --- trust chips, bottom ---
chips = ["No bot joins", "Audio never stored", "Free: 2 hrs a month, no card"]
x = 60
for c in chips:
    f = outfit(24)
    tw = d.textlength(c, font=f)
    d.rounded_rectangle([x, 540, x+tw+44, 540+52], radius=26, outline=PEACH, width=2)
    d.text((x+22, 540+26), c, font=f, fill=CREAM, anchor="lm")
    x += tw + 44 + 18

d.text((60, 622), "Try free — heydoppio.com", font=outfit(24, 500), fill=PEACH)
d.text((700, 622), "MCP for Claude, ChatGPT & Gemini — Pro and up", font=outfit(20, 500), fill=CREAM_DIM)

img.save("poster.png")
print("saved poster.png", img.size)

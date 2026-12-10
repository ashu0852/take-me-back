"""Adds numbered callouts to the prototype screenshots and builds one storyboard image."""
from PIL import Image, ImageDraw, ImageFont
import os

D = os.path.dirname(os.path.abspath(__file__))
SH, OUT = os.path.join(D, "shots"), os.path.join(D, "shots", "annotated")
os.makedirs(OUT, exist_ok=True)
F = "/System/Library/Fonts/Supplemental/"
f_title = ImageFont.truetype(F + "Arial Bold.ttf", 40)
f_lab = ImageFont.truetype(F + "Arial Bold.ttf", 27)
f_sub = ImageFont.truetype(F + "Arial.ttf", 24)
f_num = ImageFont.truetype(F + "Arial Bold.ttf", 28)
BLUE, RED, INK, MUTED = (26, 115, 232), (217, 48, 37), (32, 33, 36), (95, 99, 104)

# (file, title, [(x, y, label, detail)])  x,y are on the screenshot
SHOTS = [
    ("1-explore.png", "1. Start: one tap before you leave", [
        (548, 222, "New 'Track me' chip", "Sits next to Ask Maps, in the chip row people already tap"),
        (60, 330, "One-time tooltip", "Explains it the first time, in one sentence"),
        (575, 1168, "Nothing else moves", "Search, layers, directions and Local vibe stay where they are"),
    ]),
    ("2-recording.png", "2. Recording: your exact road", [
        (684, 120, "Recording banner", "Same teal banner as navigation, so GPS is clearly on"),
        (424, 300, "How to add landmarks", "Shown in the 'Then' strip under the banner"),
        (345, 1150, "Your road, drawn live", "Recorded even where the map has no road"),
        (672, 1150, "Landmark button", "Sits where Report sits in navigation"),
        (672, 1398, "Arrived", "Ends the recording"),
    ]),
    ("3-arrived.png", "3. Arrived: your road, ready to reverse", [
        (676, 180, "From you to where you started", "Same card as Directions"),
        (505, 470, "Your road, with time", "Purple like any Maps route"),
        (350, 630, "Your landmarks", "Pinned on the road you took"),
        (222, 1430, "Start", "The one tap this feature is about"),
        (472, 1430, "Save road", "Reuse it next time (field workers, relatives' villages)"),
    ]),
    ("4-nav.png", "4. Take me back: same road, reversed", [
        (684, 120, "Next landmark", "Your own words, with the distance to it"),
        (582, 320, "Turns are swapped", "Reminds you that left and right are reversed now"),
        (440, 600, "Road still to go", "Purple: the road you came on"),
        (300, 1200, "Already covered", "Grey: retraced part"),
        (672, 1390, "Landmark list", "All landmarks, in return order"),
    ]),
    ("5-offroad.png", "5. Wrong turn: warns at 40 m", [
        (684, 120, "Off-road warning", "Turns red past 40 m from your road"),
        (390, 760, "Way back to your road", "Dotted line to the nearest point"),
        (356, 958, "You are here", "Off the road you came on"),
    ]),
]

PANEL = 600
def annotate(fname, title, pts):
    im = Image.open(os.path.join(SH, fname)).convert("RGB")
    w, h = im.size
    top = 90
    c = Image.new("RGB", (w + PANEL + 40, h + top + 30), "white")
    c.paste(im, (20, top))
    d = ImageDraw.Draw(c)
    d.text((20, 22), title, font=f_title, fill=INK)
    n = len(pts)
    slots = [top + 140 + i * ((h - 240) // max(1, n - 1) if n > 1 else 0) for i in range(n)]
    for i, (x, y, lab, det) in enumerate(pts):
        px, py = x + 20, y + top
        lx, ly = w + 70, slots[i]
        d.line([(px, py), (lx - 14, ly + 18)], fill=RED, width=4)
        r = 20
        d.ellipse([px - r, py - r, px + r, py + r], fill=RED, outline="white", width=4)
        d.text((px, py), str(i + 1), font=f_num, fill="white", anchor="mm")
        d.rounded_rectangle([lx - 14, ly - 6, w + PANEL + 20, ly + 96], radius=16, fill=(252, 232, 230))
        d.text((lx, ly + 2), f"{i + 1}. {lab}", font=f_lab, fill=RED)
        # wrap detail
        words, line, yy = det.split(), "", ly + 42
        for wd in words:
            t = (line + " " + wd).strip()
            if d.textlength(t, font=f_sub) > PANEL - 60:
                d.text((lx, yy), line, font=f_sub, fill=INK); yy += 28; line = wd
            else:
                line = t
        d.text((lx, yy), line, font=f_sub, fill=INK)
    path = os.path.join(OUT, fname)
    c.save(path, optimize=True)
    return path

paths = [annotate(*s) for s in SHOTS]

# storyboard: 5 phones in a row with step captions
phones = [Image.open(os.path.join(SH, s[0])).convert("RGB") for s in SHOTS]
tw = 380
phones = [p.resize((tw, int(p.height * tw / p.width))) for p in phones]
ph = max(p.height for p in phones)
gap, top = 40, 150
sb = Image.new("RGB", (len(phones) * (tw + gap) + gap, ph + top + 140), (248, 249, 250))
d = ImageDraw.Draw(sb)
d.text((gap, 40), "Take Me Back: the whole flow in five screens", font=ImageFont.truetype(F + "Arial Bold.ttf", 52), fill=INK)
caps = ["Tap Track me", "Ride; add landmarks", "Arrive; road saved", "Take me back", "Warned if you stray"]
for i, p in enumerate(phones):
    x = gap + i * (tw + gap)
    sb.paste(p, (x, top))
    d.ellipse([x, ph + top + 30, x + 56, ph + top + 86], fill=BLUE)
    d.text((x + 28, ph + top + 58), str(i + 1), font=f_num, fill="white", anchor="mm")
    d.text((x + 70, ph + top + 42), caps[i], font=ImageFont.truetype(F + "Arial Bold.ttf", 30), fill=INK)
    if i < len(phones) - 1:
        ax = x + tw + 6
        d.polygon([(ax, top + ph // 2 - 16), (ax + 28, top + ph // 2), (ax, top + ph // 2 + 16)], fill=MUTED)
sb.save(os.path.join(OUT, "0-storyboard.png"), optimize=True)
print("\n".join(paths + [os.path.join(OUT, "0-storyboard.png")]))

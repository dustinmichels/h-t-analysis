import math
from PIL import Image, ImageDraw, ImageFont

S = 4  # supersample
W, H = 320, 320
INK, MUTED, PAPER = "#1e2a23", "#5d6b62", "#f5f7f2"
GREEN, GREEN2, ACCENT = "#e2eadc", "#c9d8c0", "#3f6b52"
font = ImageFont.truetype("/tmp/plex/IBMPlexMono-Medium.ttf", 13 * S)

PX, PY = 160, 214  # pivot
HALF = 128  # half plank length
GROUND = 262
TILT = math.radians(13)
N = 60


def p(x, y):
    return (x * S, y * S)


def hatch(d, box, clip):
    """Diagonal 45° rules inside polygon `clip` (same pattern as the CSS print shadow)."""
    mask = Image.new("L", d.im.size, 0)
    ImageDraw.Draw(mask).polygon([p(*q) for q in clip], fill=255)
    layer = Image.new("RGB", d.im.size, GREEN)
    ld = ImageDraw.Draw(layer)
    x0, y0, x1, y1 = box
    for k in range(int(x0 - (y1 - y0)), int(x1) + 1, 6):
        ld.line([p(k, y1), p(k + (y1 - y0), y0)], fill=GREEN2, width=S)
    return layer, mask


def house(d, cx, by):
    w, h = 56, 34
    body = [(cx - w / 2, by - h), (cx + w / 2, by - h), (cx + w / 2, by), (cx - w / 2, by)]
    d.polygon([p(*q) for q in body], fill=GREEN2, outline=INK, width=2 * S)
    d.polygon([p(cx - w / 2 - 6, by - h), p(cx, by - h - 26), p(cx + w / 2 + 6, by - h)], fill=ACCENT, outline=INK, width=2 * S)
    d.rectangle([p(cx - 7, by - 18), p(cx + 7, by)], fill=PAPER, outline=INK, width=2 * S)
    d.rectangle([p(cx + 12, by - 25), p(cx + 22, by - 15)], fill=PAPER, outline=INK, width=2 * S)
    d.rectangle([p(cx - 22, by - 25), p(cx - 12, by - 15)], fill=PAPER, outline=INK, width=2 * S)


def car(d, cx, by):
    w = 66
    cabin = [(cx - 20, by - 22), (cx - 12, by - 36), (cx + 12, by - 36), (cx + 22, by - 22)]
    d.polygon([p(*q) for q in cabin], fill=ACCENT, outline=INK, width=2 * S)
    d.polygon([p(cx - 15, by - 23), p(cx - 10, by - 33), p(cx - 1, by - 33), p(cx - 1, by - 23)], fill=PAPER, outline=INK, width=S * 2)
    d.polygon([p(cx + 3, by - 23), p(cx + 3, by - 33), p(cx + 10, by - 33), p(cx + 17, by - 23)], fill=PAPER, outline=INK, width=S * 2)
    d.rounded_rectangle([p(cx - w / 2, by - 24), p(cx + w / 2, by - 6)], radius=6 * S, fill=ACCENT, outline=INK, width=2 * S)
    d.line([p(cx - w / 2 + 2, by - 16), p(cx + w / 2 - 2, by - 16)], fill=GREEN2, width=3 * S)
    for x in (cx - w / 2 + 14, cx + w / 2 - 14):
        d.ellipse([p(x - 7, by - 13), p(x + 7, by + 1)], fill=INK)
        d.ellipse([p(x - 2.5, by - 8.5), p(x + 2.5, by - 3.5)], fill=PAPER)


def label(d, text, cx, y):
    tw = d.textlength(text, font=font) / S
    d.rectangle([p(cx - tw / 2 - 6, y - 10), p(cx + tw / 2 + 6, y + 10)], fill=PAPER, outline=INK, width=S)
    d.text(p(cx, y + 0.5), text, font=font, fill=INK, anchor="mm")


def frame(t):
    a = TILT * math.sin(2 * math.pi * t)  # >0: left end down (housing heavy)
    img = Image.new("RGB", (W * S, H * S), PAPER)
    d = ImageDraw.Draw(img)

    # ground: ink line over hatched strip
    layer, mask = hatch(d, (0, GROUND, W, H), [(0, GROUND), (W, GROUND), (W, GROUND + 10), (0, GROUND + 10)])
    img.paste(layer, (0, 0), mask)
    d.line([p(0, GROUND), p(W, GROUND)], fill=INK, width=S)

    # fulcrum
    tri = [(PX, PY), (PX - 32, GROUND), (PX + 32, GROUND)]
    layer, mask = hatch(d, (PX - 32, PY, PX + 32, GROUND), tri)
    img.paste(layer, (0, 0), mask)
    d.polygon([p(*q) for q in tri], outline=INK, width=2 * S)

    # plank, rotated about pivot
    c, s = math.cos(a), math.sin(a)
    rot = lambda x, y: (PX + x * c - y * s, PY + x * s + y * c)
    d.polygon([p(*rot(x, y)) for x, y in [(-HALF - 8, -7), (HALF + 8, -7), (HALF + 8, 0), (-HALF - 8, 0)]], fill=INK)
    d.ellipse([p(PX - 4, PY - 4), p(PX + 4, PY + 4)], fill=PAPER, outline=INK, width=S)

    # loads stay upright on the plank ends
    lx, ly = rot(-HALF + 30, -7)
    rx, ry = rot(HALF - 34, -7)
    house(d, lx, ly)
    car(d, rx, ry)
    label(d, "HOUSING", lx, ly - 76)
    label(d, "TRANSPORT", rx, ry - 62)

    # title mark
    d.text(p(W / 2, 30), "H + T", font=font, fill=MUTED, anchor="mm")
    return img.resize((W, H), Image.LANCZOS)


frames = [frame(i / N) for i in range(N)]
pal = frames[N // 4].quantize(colors=32, method=Image.MEDIANCUT)
out = [f.quantize(palette=pal, dither=Image.Dither.NONE) for f in frames]
out[0].save("public/images/seesaw-ht.gif", save_all=True, append_images=out[1:], duration=50, loop=0, optimize=True, disposal=1)
frames[N // 4].save("/tmp/ss-peak.png")

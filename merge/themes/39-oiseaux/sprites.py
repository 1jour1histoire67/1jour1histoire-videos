"""OISEAUX MERGE (épisode 39) : plume → phénix royal + UN ÉPOUVANTAIL ! (rebondissement).
Tous les personnages sont inventés (aucune marque ni logo)."""
import math
from PIL import Image, ImageDraw, ImageFilter
from sprites_base import gradient_fill, draw_face, star

SS = 3
LEVELS = [
    ("PLUME",          "Plume",           24),
    ("ŒUF",            "Œuf",             36),
    ("POUSSIN",        "Poussin",         50),
    ("MOINEAU",        "Moineau",         64),
    ("PIGEON",         "Pigeon",          80),
    ("PERROQUET",      "Perroquet",       98),
    ("FLAMANT ROSE",   "Flamant rose",   120),
    ("PHÉNIX ROYAL",   "Phénix royal",   150),
]
BOMB_R = 50
OUT = (40, 35, 30, 255)
NONE = (0, 0, 0, 0)

PINK = ((255, 210, 225), (250, 160, 190), (205, 100, 140))
MEER = ((255, 230, 180), (225, 175, 110), (165, 115, 60))
WART = ((240, 190, 170), (185, 120, 100), (120, 70, 55))
TUSK = ((255, 255, 245), (245, 238, 215), (200, 190, 160))
WHITE = ((255, 255, 255), (245, 245, 245), (200, 200, 205))
BLACK = ((90, 90, 100), (40, 40, 48), (10, 10, 15))
CHEE = ((255, 235, 150), (250, 195, 60), (200, 140, 20))
LION = ((255, 220, 140), (240, 170, 60), (190, 115, 20))
MANE = ((235, 140, 60), (190, 85, 20), (120, 45, 5))
GIR = ((255, 240, 170), (250, 205, 80), (210, 150, 30))
SPOT = ((220, 140, 70), (180, 95, 35), (120, 55, 15))
HIPPO = ((215, 195, 235), (165, 140, 200), (105, 85, 145))
PINK = ((255, 210, 225), (250, 160, 190), (205, 100, 140))
ELE = ((220, 230, 240), (165, 180, 200), (105, 120, 145))
GOLD = ((255, 250, 200), (255, 205, 55), (210, 130, 0))
RUBY = ((255, 170, 170), (230, 40, 70), (150, 10, 35))
SAND = ((255, 240, 200), (235, 200, 130), (185, 140, 70))
NOSE = ((90, 70, 70), (40, 30, 30), (10, 5, 5))

def shape(img, cols, lw, draw):
    m = Image.new("L", img.size, 0)
    draw(ImageDraw.Draw(m))
    img.alpha_composite(gradient_fill(img.size, m, *cols))
    if lw:
        edge = m.filter(ImageFilter.FIND_EDGES).filter(ImageFilter.MaxFilter(max(3, (lw // 2) * 2 + 1)))
        img.alpha_composite(Image.composite(Image.new("RGBA", img.size, OUT), Image.new("RGBA", img.size, NONE), edge))
    return m


def inside(img, m, lw, paint):
    lay = Image.new("RGBA", img.size, NONE)
    paint(ImageDraw.Draw(lay))
    inner = m.filter(ImageFilter.MinFilter(max(3, (lw // 2) * 2 + 1)))
    img.alpha_composite(Image.composite(lay, Image.new("RGBA", img.size, NONE), inner))


def E(md, x, y, rx, ry):
    md.ellipse([x - rx, y - ry, x + rx, y + ry], fill=255)


def RR(md, x0, y0, x1, y1, r):
    md.rounded_rectangle([x0, y0, x1, y1], radius=r, fill=255)


def shine(img, c, cy, R):
    h = Image.new("RGBA", img.size, NONE)
    ImageDraw.Draw(h).ellipse([c - 0.62 * R, cy - 0.72 * R, c - 0.22 * R, cy - 0.45 * R], fill=(255, 255, 255, 150))
    img.alpha_composite(h.filter(ImageFilter.GaussianBlur(R * 0.05)))


def sparkles(img, c, R, pos):
    for (sx, sy, ss) in pos:
        star(img, c + sx * R, c + sy * R, ss * R, (255, 255, 255, 255))
        star(img, c + sx * R, c + sy * R, ss * 0.55 * R, (255, 210, 40, 255))





def ears(img, c, cy, R, lw, cols, dx, dy, r, inner=None):
    for s in (-1, 1):
        m = shape(img, cols, lw, lambda md, s=s: E(md, c + s * dx * R, cy + dy * R, r * R, r * R))
        if inner:
            inside(img, m, lw, lambda d, s=s: d.ellipse([c + s * dx * R - r * 0.55 * R, cy + dy * R - r * 0.55 * R, c + s * dx * R + r * 0.55 * R, cy + dy * R + r * 0.55 * R], fill=inner))


def nose(img, c, y, R, lw, w=0.12):
    shape(img, NOSE, lw // 2, lambda md: E(md, c, y, w * R, w * 0.7 * R))


def crown(img, c, cy, R, lw):
    shape(img, GOLD, lw // 2, lambda md: md.polygon([(c - 0.45 * R, cy + 0.22 * R), (c - 0.45 * R, cy - 0.18 * R), (c - 0.22 * R, cy + 0.04 * R), (c, cy - 0.3 * R), (c + 0.22 * R, cy + 0.04 * R), (c + 0.45 * R, cy - 0.18 * R), (c + 0.45 * R, cy + 0.22 * R)], fill=255))
    shape(img, RUBY, lw // 3, lambda md: E(md, c, cy + 0.06 * R, 0.07 * R, 0.07 * R))




FEATH = ((255, 200, 225), (240, 120, 165), (180, 60, 105))
EGG = ((255, 255, 245), (245, 232, 205), (200, 180, 140))
CHICK = ((255, 250, 180), (255, 220, 60), (215, 165, 10))
BEAK = ((255, 210, 120), (250, 150, 30), (195, 95, 0))
SPAR = ((240, 205, 160), (195, 140, 85), (130, 85, 40))
SPARB = ((255, 245, 225), (240, 225, 195), (190, 170, 135))
PIG = ((215, 220, 235), (160, 168, 190), (100, 108, 130))
NECK = ((170, 230, 200), (80, 170, 150), (40, 110, 100))
PARR = ((160, 245, 160), (45, 190, 80), (15, 120, 40))
PRED = ((255, 150, 140), (235, 50, 50), (160, 20, 25))
PBLU = ((150, 210, 255), (40, 130, 230), (15, 70, 160))
FLAM = ((255, 205, 220), (250, 135, 170), (200, 70, 115))
LEG = ((255, 170, 190), (230, 110, 140), (170, 60, 90))
FIRE1 = ((255, 240, 150), (255, 170, 40), (225, 80, 0))
FIRE2 = ((255, 190, 120), (245, 90, 30), (180, 30, 0))
STRAW = ((255, 240, 170), (240, 200, 90), (185, 140, 40))
SHIRT = ((180, 210, 255), (90, 140, 230), (40, 80, 160))
PATCH = ((255, 180, 170), (225, 90, 80), (160, 40, 35))
SACK = ((250, 235, 200), (225, 200, 150), (170, 140, 90))


def beak(img, c, y, R, lw, w=0.18, h=0.12, dx=0.0):
    shape(img, BEAK, lw // 2, lambda md: md.polygon([(c + dx * R - w * R, y), (c + dx * R + w * R, y), (c + dx * R, y + 2 * h * R)], fill=255))


def wing(img, c, cy, R, lw, cols, s, dx=0.82, dy=0.15, rx=0.3, ry=0.42):
    shape(img, cols, lw, lambda md: E(md, c + s * dx * R, cy + dy * R, rx * R, ry * R))


def feet(img, c, y, R, lw, dx=0.3, cols=BEAK):
    for s in (-1, 1):
        shape(img, cols, lw // 2, lambda md, s=s: E(md, c + s * dx * R, y, 0.16 * R, 0.08 * R))


def make_sprite(level):
    _, _, r = LEVELS[level]
    margin = 1.7 if level >= 4 else 1.6
    side = int(2 * r * margin) * SS
    img = Image.new("RGBA", (side, side), NONE)
    c = side / 2
    R = r * SS
    lw = max(3, int(0.07 * R))
    if level == 0:  # plume
        m = shape(img, FEATH, lw, lambda md: md.polygon(blob_feather(c, R), fill=255))
        d = ImageDraw.Draw(img)
        d.line([(c - 0.55 * R, c + 0.95 * R), (c + 0.35 * R, c - 0.75 * R)], fill=OUT, width=max(2, lw // 2))
        shine(img, c, c, 0.8 * R)
        draw_face(img, c, c + 0.05 * R, 0.55 * R, "happy")
    elif level == 1:  # oeuf
        shape(img, EGG, lw, lambda md: E(md, c, c + 0.05 * R, 0.78 * R, 0.95 * R))
        d = ImageDraw.Draw(img)
        for x, y, s in ((-0.4, -0.5, 0.08), (0.45, -0.2, 0.07), (0.3, 0.6, 0.06)):
            d.ellipse([c + x * R - s * R, c + y * R - s * R, c + x * R + s * R, c + y * R + s * R], fill=(215, 190, 150, 255))
        shine(img, c, c, R)
        draw_face(img, c, c + 0.1 * R, 0.6 * R, "happy")
    elif level == 2:  # poussin
        feet(img, c, c + 0.88 * R, R, lw)
        for s in (-1, 1):
            wing(img, c, c, R, lw, CHICK, s, 0.78, 0.2, 0.25, 0.35)
        shape(img, CHICK, lw, lambda md: E(md, c, c + 0.05 * R, 0.85 * R, 0.85 * R))
        shape(img, CHICK, lw // 2, lambda md: md.polygon([(c - 0.1 * R, c - 0.75 * R), (c, c - 1.1 * R), (c + 0.12 * R, c - 0.75 * R)], fill=255))
        shine(img, c, c, R)
        draw_face(img, c, c - 0.05 * R, 0.6 * R, "happy")
        beak(img, c, c + 0.28 * R, R, lw, 0.14, 0.09)
    elif level == 3:  # moineau
        feet(img, c, c + 0.9 * R, R, lw)
        shape(img, SPAR, lw, lambda md: md.polygon([(c + 0.6 * R, c + 0.3 * R), (c + 1.15 * R, c + 0.75 * R), (c + 0.75 * R, c - 0.05 * R)], fill=255))
        shape(img, SPAR, lw, lambda md: E(md, c, c + 0.05 * R, 0.88 * R, 0.82 * R))
        inside(img, shape(img, SPARB, 0, lambda md: E(md, c, c + 0.35 * R, 0.55 * R, 0.45 * R)), 0, lambda d: None)
        wing(img, c, c, R, lw, ((210, 160, 110), (150, 100, 55), (95, 60, 25)), 1, 0.62, 0.2, 0.3, 0.42)
        shine(img, c, c, R)
        draw_face(img, c - 0.05 * R, c - 0.1 * R, 0.55 * R, "happy")
        beak(img, c, c + 0.18 * R, R, lw, 0.13, 0.08, -0.05)
    elif level == 4:  # pigeon
        feet(img, c, c + 0.92 * R, R, lw, cols=LEG)
        shape(img, PIG, lw, lambda md: E(md, c, c + 0.08 * R, 0.92 * R, 0.85 * R))
        inside(img, shape(img, NECK, 0, lambda md: E(md, c, c + 0.42 * R, 0.6 * R, 0.25 * R)), 0, lambda d: None)
        for s in (-1, 1):
            wing(img, c, c, R, lw, ((190, 195, 215), (125, 132, 155), (75, 80, 100)), s, 0.8, 0.25, 0.28, 0.45)
        shine(img, c, c, R)
        draw_face(img, c, c - 0.12 * R, 0.55 * R, "happy")
        beak(img, c, c + 0.12 * R, R, lw, 0.12, 0.08)
    elif level == 5:  # perroquet
        shape(img, PBLU, lw, lambda md: md.polygon([(c - 0.25 * R, c + 0.6 * R), (c + 0.25 * R, c + 0.6 * R), (c + 0.1 * R, c + 1.4 * R), (c - 0.1 * R, c + 1.4 * R)], fill=255))
        for s in (-1, 1):
            wing(img, c, c, R, lw, PRED, s, 0.8, 0.25, 0.3, 0.5)
        shape(img, PARR, lw, lambda md: E(md, c, c, 0.88 * R, 0.9 * R))
        shape(img, PRED, lw // 2, lambda md: md.polygon([(c - 0.25 * R, c - 0.8 * R), (c - 0.1 * R, c - 1.2 * R), (c + 0.05 * R, c - 0.85 * R), (c + 0.25 * R, c - 1.15 * R), (c + 0.3 * R, c - 0.78 * R)], fill=255))
        shine(img, c, c, R)
        draw_face(img, c, c - 0.22 * R, 0.55 * R, "happy")
        shape(img, ((255, 245, 200), (245, 215, 120), (190, 150, 60)), lw // 2, lambda md: md.polygon([(c - 0.17 * R, c + 0.02 * R), (c + 0.17 * R, c + 0.02 * R), (c + 0.12 * R, c + 0.22 * R), (c, c + 0.38 * R), (c - 0.03 * R, c + 0.25 * R), (c - 0.14 * R, c + 0.18 * R)], fill=255))
    elif level == 6:  # flamant rose
        d = ImageDraw.Draw(img)
        d.line([(c + 0.05 * R, c + 0.6 * R), (c + 0.05 * R, c + 1.4 * R)], fill=OUT, width=int(0.14 * R))
        d.line([(c + 0.05 * R, c + 0.6 * R), (c + 0.05 * R, c + 1.4 * R)], fill=LEG[1] + (255,), width=int(0.07 * R))
        d.line([(c + 0.05 * R, c + 0.95 * R), (c + 0.4 * R, c + 0.85 * R)], fill=OUT, width=int(0.14 * R))
        d.line([(c + 0.05 * R, c + 0.95 * R), (c + 0.4 * R, c + 0.85 * R)], fill=LEG[1] + (255,), width=int(0.07 * R))
        shape(img, FLAM, lw, lambda md: E(md, c, c + 0.2 * R, 0.95 * R, 0.65 * R))
        wing(img, c, c, R, lw, ((240, 120, 160), (200, 60, 110), (140, 25, 70)), 1, 0.45, 0.3, 0.38, 0.26)
        shine(img, c, c + 0.2 * R, 0.8 * R)
        draw_face(img, c - 0.25 * R, c + 0.1 * R, 0.5 * R, "happy")
        shape(img, ((255, 255, 255), (240, 240, 240), (190, 190, 190)), lw // 2, lambda md: md.polygon([(c - 0.85 * R, c - 0.05 * R), (c - 1.25 * R, c + 0.05 * R), (c - 1.2 * R, c + 0.3 * R), (c - 0.85 * R, c + 0.2 * R)], fill=255))
        shape(img, ((90, 90, 100), (40, 40, 50), (10, 10, 15)), lw // 3, lambda md: md.polygon([(c - 1.1 * R, c + 0.06 * R), (c - 1.25 * R, c + 0.05 * R), (c - 1.2 * R, c + 0.3 * R), (c - 1.1 * R, c + 0.25 * R)], fill=255))
    elif level == 7:  # phenix royal
        g = Image.new("RGBA", img.size, NONE); gd = ImageDraw.Draw(g)
        cols = [(255, 230, 110, 210), (255, 160, 90, 200), (255, 120, 160, 200), (255, 255, 255, 190)]
        for k in range(16):
            a = k / 16 * 6.283
            gd.polygon([(c + 0.6 * R * math.cos(a - 0.1), c + 0.6 * R * math.sin(a - 0.1)), (c + 1.5 * R * math.cos(a), c + 1.5 * R * math.sin(a)),
                        (c + 0.6 * R * math.cos(a + 0.1), c + 0.6 * R * math.sin(a + 0.1))], fill=cols[k % 4])
        img.alpha_composite(g.filter(ImageFilter.GaussianBlur(R * 0.03)))
        for s in (-1, 1):
            shape(img, FIRE2, lw, lambda md, s=s: md.polygon([(c + s * 0.5 * R, c - 0.1 * R), (c + s * 1.3 * R, c - 0.85 * R), (c + s * 1.15 * R, c - 0.3 * R), (c + s * 1.35 * R, c - 0.2 * R), (c + s * 1.05 * R, c + 0.15 * R), (c + s * 1.2 * R, c + 0.35 * R), (c + s * 0.6 * R, c + 0.45 * R)], fill=255))
        shape(img, FIRE2, lw, lambda md: md.polygon([(c - 0.4 * R, c + 0.6 * R), (c - 0.55 * R, c + 1.3 * R), (c - 0.1 * R, c + 1.0 * R), (c, c + 1.4 * R), (c + 0.1 * R, c + 1.0 * R), (c + 0.55 * R, c + 1.3 * R), (c + 0.4 * R, c + 0.6 * R)], fill=255))
        shape(img, FIRE1, lw, lambda md: E(md, c, c + 0.15 * R, 0.75 * R, 0.8 * R))
        shine(img, c, c + 0.15 * R, 0.8 * R)
        draw_face(img, c, c + 0.1 * R, 0.5 * R, "happy")
        beak(img, c, c + 0.32 * R, R, lw, 0.12, 0.08)
        crown(img, c, c - 0.75 * R, R, lw)
        sparkles(img, c, R, ((-1.25, -1.0, 0.16), (1.25, -1.05, 0.14), (1.25, 0.9, 0.12), (-1.25, 0.85, 0.11)))
    return img.resize((side // SS, side // SS), Image.LANCZOS)


def blob_feather(c, R):
    pts = []
    for i in range(40):
        t = i / 39
        y = c + 0.95 * R - t * 1.8 * R
        w = math.sin(t * math.pi) * 0.5 * R
        x = c - 0.55 * R + t * 0.9 * R
        pts.append((x - w * 0.8, y - w * 0.5))
    for i in range(40):
        t = 1 - i / 39
        y = c + 0.95 * R - t * 1.8 * R
        w = math.sin(t * math.pi) * 0.5 * R
        x = c - 0.55 * R + t * 0.9 * R
        pts.append((x + w * 0.8, y + w * 0.5))
    return pts


def make_bomb():
    """UN ÉPOUVANTAIL ! : épouvantail rigolo en paille (personnage inventé)."""
    R = BOMB_R * SS
    side = int(2 * BOMB_R * 1.8) * SS
    img = Image.new("RGBA", (side, side), NONE)
    c = side / 2
    lw = max(3, int(0.06 * R))
    d = ImageDraw.Draw(img)
    shape(img, ((230, 190, 130), (180, 130, 70), (120, 80, 35)), lw // 2, lambda md: RR(md, c - 1.3 * R, c + 0.35 * R, c + 1.3 * R, c + 0.52 * R, 0.06 * R))
    shape(img, SHIRT, lw, lambda md: md.polygon([(c - 0.6 * R, c + 0.3 * R), (c + 0.6 * R, c + 0.3 * R), (c + 0.7 * R, c + 1.4 * R), (c - 0.7 * R, c + 1.4 * R)], fill=255))
    shape(img, PATCH, lw // 2, lambda md: RR(md, c + 0.15 * R, c + 0.8 * R, c + 0.45 * R, c + 1.1 * R, 0.04 * R))
    for s in (-1, 1):
        shape(img, STRAW, lw // 2, lambda md, s=s: md.polygon([(c + s * 1.25 * R, c + 0.33 * R), (c + s * 1.5 * R, c + 0.25 * R), (c + s * 1.45 * R, c + 0.6 * R), (c + s * 1.25 * R, c + 0.55 * R)], fill=255))
    shape(img, SACK, lw, lambda md: E(md, c, c - 0.15 * R, 0.62 * R, 0.6 * R))
    shape(img, STRAW, lw, lambda md: E(md, c, c - 0.62 * R, 1.0 * R, 0.18 * R))
    shape(img, STRAW, lw, lambda md: RR(md, c - 0.5 * R, c - 1.2 * R, c + 0.5 * R, c - 0.6 * R, 0.2 * R))
    shape(img, PATCH, lw // 3, lambda md: md.rectangle([c - 0.5 * R, c - 0.78 * R, c + 0.5 * R, c - 0.65 * R], fill=255))
    shine(img, c, c - 0.1 * R, 0.6 * R)
    draw_face(img, c, c - 0.15 * R, 0.5 * R, "open")
    return img.resize((side // SS, side // SS), Image.LANCZOS)


def silhouette(img, col=(110, 80, 170, 255), glow=(255, 255, 255)):
    a = img.getchannel("A").point(lambda v: 255 if v > 90 else 0).filter(ImageFilter.GaussianBlur(1.2))
    sil = Image.new("RGBA", img.size, col); sil.putalpha(a)
    g = Image.new("RGBA", img.size, glow + (255,))
    g.putalpha(a.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(6)))
    out = Image.new("RGBA", img.size, NONE); out.alpha_composite(g); out.alpha_composite(sil)
    return out


def build_all():
    return [make_sprite(i) for i in range(len(LEVELS))]


if __name__ == "__main__":
    import os
    sprites = build_all() + [make_bomb()]
    W = sum(s.width for s in sprites) + 40 * len(sprites)
    H = max(s.height for s in sprites) + 40
    sheet = Image.new("RGBA", (W, H), (255, 214, 226, 255))
    x = 20
    for s in sprites:
        sheet.alpha_composite(s, (x, (H - s.height) // 2)); x += s.width + 40
    sheet.convert("RGB").save(os.path.join(os.path.dirname(os.path.abspath(__file__)), "sheet.png"))

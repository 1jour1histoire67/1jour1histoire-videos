"""POTAGER MERGE (épisode 31) : petit pois → potiron royal + UN LAPIN ! (rebondissement).
Tous les personnages sont inventés (aucune marque ni logo)."""
import math
from PIL import Image, ImageDraw, ImageFilter
from sprites_base import gradient_fill, draw_face, star

SS = 3
LEVELS = [
    ("PETIT POIS",    "Petit pois",    24),
    ("RADIS",         "Radis",         36),
    ("CAROTTE",       "Carotte",       50),
    ("TOMATE",        "Tomate",        64),
    ("AUBERGINE",     "Aubergine",     80),
    ("CHOU",          "Chou",          98),
    ("POTIRON",       "Potiron",      120),
    ("POTIRON ROYAL", "Potiron royal",150),
]
BOMB_R = 50
OUT = (40, 35, 30, 255)
NONE = (0, 0, 0, 0)

PEA = ((210, 255, 170), (110, 200, 60), (50, 130, 20))
LEAF = ((200, 250, 160), (80, 180, 60), (30, 110, 20))
RADISH = ((255, 190, 210), (240, 70, 110), (170, 20, 60))
WHITE = ((255, 255, 255), (245, 245, 240), (200, 200, 190))
CARROT = ((255, 220, 160), (255, 140, 30), (210, 80, 0))
TOMATO = ((255, 180, 170), (235, 50, 50), (160, 10, 20))
EGG = ((220, 180, 255), (150, 80, 200), (80, 30, 130))
CABB = ((225, 255, 200), (130, 210, 100), (60, 140, 40))
PUMP = ((255, 215, 150), (255, 150, 40), (205, 85, 0))
GOLD = ((255, 250, 200), (255, 205, 55), (210, 130, 0))
STEM = ((200, 170, 120), (130, 95, 50), (80, 55, 25))
BUNNY = ((255, 255, 255), (240, 238, 245), (190, 185, 205))
PINK = ((255, 220, 230), (255, 160, 190), (220, 100, 140))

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



def leaves(img, c, top, R, lw, n=3, h=0.6):
    def f(md):
        for k in range(n):
            a = (k - (n - 1) / 2) * 0.5
            x = c + math.sin(a) * 0.3 * R
            md.ellipse([x - 0.14 * R + math.sin(a) * 0.2 * R, top - h * R, x + 0.14 * R + math.sin(a) * 0.2 * R, top + 0.05 * R], fill=255)
    shape(img, LEAF, lw // 2, f)


def pumpkin(img, c, R, lw, cols):
    cy = c + 0.1 * R
    shape(img, STEM, lw // 2, lambda md: RR(md, c - 0.12 * R, cy - 1.15 * R, c + 0.12 * R, cy - 0.6 * R, 0.06 * R))
    for x, w in ((-0.6, 0.6), (0.6, 0.6), (-0.3, 0.6), (0.3, 0.6), (0, 0.55)):
        shape(img, cols, lw, lambda md, x=x, w=w: E(md, c + x * R, cy, w * R, 0.8 * R))
    shine(img, c, cy, R)


def make_sprite(level):
    _, _, r = LEVELS[level]
    margin = 1.7 if level >= 4 else 1.6
    side = int(2 * r * margin) * SS
    img = Image.new("RGBA", (side, side), NONE)
    c = side / 2
    R = r * SS
    lw = max(3, int(0.07 * R))
    if level == 0:  # petit pois
        shape(img, PEA, lw, lambda md: E(md, c, c, 0.95 * R, 0.95 * R))
        shine(img, c, c, R)
        draw_face(img, c, c + 0.05 * R, 0.62 * R, "happy")
    elif level == 1:  # radis
        leaves(img, c, c - 0.6 * R, R, lw, 3, 0.7)
        shape(img, WHITE, lw // 2, lambda md: md.polygon([(c - 0.25 * R, c + 0.6 * R), (c + 0.25 * R, c + 0.6 * R), (c, c + 1.3 * R)], fill=255))
        shape(img, RADISH, lw, lambda md: E(md, c, c + 0.1 * R, 0.85 * R, 0.8 * R))
        shine(img, c, c + 0.1 * R, R)
        draw_face(img, c, c + 0.15 * R, 0.6 * R, "happy")
    elif level == 2:  # carotte
        leaves(img, c, c - 0.85 * R, R, lw, 3, 0.55)
        shape(img, CARROT, lw, lambda md: md.rounded_rectangle([c - 0.7 * R, c - 0.95 * R, c + 0.7 * R, c - 0.2 * R], radius=0.35 * R, fill=255) or md.polygon([(c - 0.7 * R, c - 0.5 * R), (c + 0.7 * R, c - 0.5 * R), (c + 0.08 * R, c + 1.35 * R), (c - 0.08 * R, c + 1.35 * R)], fill=255))
        lay = Image.new("RGBA", img.size, NONE); ld = ImageDraw.Draw(lay)
        for y, w in ((0.35, 0.35), (0.7, 0.22)):
            ld.line([(c - w * R, c + y * R), (c - (w - 0.2) * R, c + y * R)], fill=(210, 80, 0, 255), width=int(0.06 * R))
        img.alpha_composite(lay)
        shine(img, c, c - 0.3 * R, 0.8 * R)
        draw_face(img, c, c - 0.45 * R, 0.5 * R, "happy")
    elif level == 3:  # tomate
        shape(img, TOMATO, lw, lambda md: E(md, c, c + 0.05 * R, 1.0 * R, 0.88 * R))
        shape(img, LEAF, lw // 2, lambda md: md.polygon([(c + 0.55 * R * math.cos(k * 1.2566 - 1.57) * (1 if i % 2 == 0 else 0.35), c - 0.75 * R + 0.3 * R * math.sin(k * 1.2566 - 1.57) * (1 if i % 2 == 0 else 0.35)) for i, k in enumerate([j / 2 for j in range(10)])], fill=255))
        shine(img, c, c + 0.1 * R, R)
        draw_face(img, c, c + 0.15 * R, 0.62 * R, "happy")
    elif level == 4:  # aubergine
        shape(img, EGG, lw, lambda md: E(md, c, c + 0.35 * R, 0.85 * R, 0.85 * R) or E(md, c, c - 0.3 * R, 0.6 * R, 0.7 * R))
        shape(img, LEAF, lw // 2, lambda md: md.polygon([(c - 0.6 * R, c - 0.6 * R), (c - 0.3 * R, c - 1.0 * R), (c, c - 0.8 * R), (c + 0.3 * R, c - 1.0 * R), (c + 0.6 * R, c - 0.6 * R), (c, c - 0.45 * R)], fill=255))
        shape(img, STEM, lw // 2, lambda md: RR(md, c - 0.1 * R, c - 1.35 * R, c + 0.1 * R, c - 0.85 * R, 0.05 * R))
        shine(img, c, c + 0.3 * R, R)
        draw_face(img, c, c + 0.35 * R, 0.55 * R, "open")
    elif level == 5:  # chou
        for x, y in ((-0.7, 0.1), (0.7, 0.1), (0, -0.55), (-0.45, -0.4), (0.45, -0.4)):
            shape(img, LEAF, lw // 2, lambda md, x=x, y=y: E(md, c + x * R, c + y * R, 0.5 * R, 0.5 * R))
        shape(img, CABB, lw, lambda md: E(md, c, c + 0.15 * R, 0.85 * R, 0.8 * R))
        lay = Image.new("RGBA", img.size, NONE); ld = ImageDraw.Draw(lay)
        for a0 in (200, 300):
            ld.arc([c - 0.6 * R, c - 0.45 * R, c + 0.6 * R, c + 0.75 * R], a0, a0 + 50, fill=(60, 140, 40, 255), width=int(0.05 * R))
        img.alpha_composite(lay)
        draw_face(img, c, c + 0.25 * R, 0.55 * R, "happy")
    elif level == 6:  # potiron
        pumpkin(img, c, R, lw, PUMP)
        draw_face(img, c, c + 0.15 * R, 0.55 * R, "happy")
    elif level == 7:  # potiron royal doré
        g = Image.new("RGBA", img.size, NONE); gd = ImageDraw.Draw(g)
        cols = [(255, 230, 110, 210), (150, 230, 120, 200), (255, 150, 90, 200), (255, 255, 255, 190)]
        for k in range(16):
            a = k / 16 * 6.283
            gd.polygon([(c + 0.6 * R * math.cos(a - 0.1), c + 0.6 * R * math.sin(a - 0.1)), (c + 1.5 * R * math.cos(a), c + 1.5 * R * math.sin(a)),
                        (c + 0.6 * R * math.cos(a + 0.1), c + 0.6 * R * math.sin(a + 0.1))], fill=cols[k % 4])
        img.alpha_composite(g.filter(ImageFilter.GaussianBlur(R * 0.03)))
        pumpkin(img, c, R * 0.95, lw, GOLD)
        cy = c - 0.75 * R
        shape(img, ((255, 210, 230), (240, 70, 130), (170, 20, 80)), lw // 2, lambda md: md.polygon([(c - 0.45 * R, cy + 0.25 * R), (c - 0.45 * R, cy - 0.15 * R), (c - 0.22 * R, cy + 0.06 * R), (c, cy - 0.25 * R), (c + 0.22 * R, cy + 0.06 * R), (c + 0.45 * R, cy - 0.15 * R), (c + 0.45 * R, cy + 0.25 * R)], fill=255))
        draw_face(img, c, c + 0.2 * R, 0.5 * R, "happy")
        sparkles(img, c, R, ((-1.2, -0.9, 0.16), (1.25, -1.05, 0.14), (1.2, 0.9, 0.12), (-1.25, 0.8, 0.11)))
    return img.resize((side // SS, side // SS), Image.LANCZOS)


def make_bomb():
    """UN LAPIN ! : petit lapin gourmand (personnage inventé)."""
    R = BOMB_R * SS
    side = int(2 * BOMB_R * 1.8) * SS
    img = Image.new("RGBA", (side, side), NONE)
    c = side / 2
    lw = max(3, int(0.06 * R))
    for s in (-1, 1):
        m = shape(img, BUNNY, lw, lambda md, s=s: E(md, c + s * 0.38 * R, c - 1.0 * R, 0.24 * R, 0.62 * R))
        inside(img, m, lw, lambda d, s=s: d.ellipse([c + s * 0.38 * R - 0.11 * R, c - 1.45 * R, c + s * 0.38 * R + 0.11 * R, c - 0.6 * R], fill=(255, 160, 190, 255)))
    shape(img, BUNNY, lw, lambda md: E(md, c, c + 0.1 * R, 0.85 * R, 0.78 * R))
    for s in (-1, 1):
        h = Image.new("RGBA", img.size, NONE)
        ImageDraw.Draw(h).ellipse([c + s * 0.55 * R - 0.15 * R, c + 0.25 * R, c + s * 0.55 * R + 0.15 * R, c + 0.45 * R], fill=(255, 150, 180, 160))
        img.alpha_composite(h)
    draw_face(img, c, c + 0.05 * R, 0.6 * R, "open")
    shape(img, WHITE, lw // 2, lambda md: RR(md, c - 0.13 * R, c + 0.45 * R, c + 0.13 * R, c + 0.7 * R, 0.04 * R))
    return img.resize((side // SS, side // SS), Image.LANCZOS)


def silhouette(img, col=(110, 70, 40, 255), glow=(255, 255, 255)):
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
    sheet = Image.new("RGBA", (W, H), (212, 242, 170, 255))
    x = 20
    for s in sprites:
        sheet.alpha_composite(s, (x, (H - s.height) // 2)); x += s.width + 40
    sheet.convert("RGB").save(os.path.join(os.path.dirname(os.path.abspath(__file__)), "sheet.png"))

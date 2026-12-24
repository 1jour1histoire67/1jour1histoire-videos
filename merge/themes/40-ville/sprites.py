"""VILLE MERGE (épisode 40) : brique → méga-cité + LES TRAVAUX ! (marteau-piqueur, rebondissement).
Tous les personnages sont inventés (aucune marque ni logo)."""
import math
from PIL import Image, ImageDraw, ImageFilter
from sprites_base import gradient_fill, draw_face, star

SS = 3
LEVELS = [
    ("BRIQUE",       "Brique",        24),
    ("NICHE",        "Niche",         36),
    ("CABANE",       "Cabane",        50),
    ("MAISON",       "Maison",        64),
    ("IMMEUBLE",     "Immeuble",      80),
    ("TOUR",         "Tour",          98),
    ("GRATTE-CIEL",  "Gratte-ciel",  120),
    ("MÉGA-CITÉ",    "Méga-cité",    150),
]
BOMB_R = 50
OUT = (35, 35, 45, 255)
NONE = (0, 0, 0, 0)

BRICK = ((255, 175, 140), (225, 95, 60), (160, 50, 25))
ROOFR = ((255, 150, 150), (220, 55, 60), (150, 20, 30))
WOOD = ((245, 205, 150), (205, 145, 80), (140, 90, 40))
WOODD = ((200, 150, 95), (150, 100, 50), (95, 60, 25))
CREAM = ((255, 250, 225), (250, 230, 180), (205, 180, 125))
ROOFB = ((150, 205, 255), (55, 130, 230), (20, 70, 160))
MINT = ((200, 250, 225), (110, 215, 170), (50, 150, 110))
PURP = ((225, 205, 255), (165, 125, 240), (100, 65, 175))
GLASS = ((220, 245, 255), (120, 200, 245), (50, 130, 200))
STEEL = ((235, 240, 250), (175, 185, 205), (110, 120, 145))
GOLD = ((255, 250, 200), (255, 205, 55), (210, 130, 0))
RUBY = ((255, 170, 170), (230, 40, 70), (150, 10, 35))
WIN = ((255, 255, 220), (255, 225, 110), (220, 170, 40))
GREEN = ((190, 250, 170), (90, 200, 80), (40, 130, 40))
HELM = ((255, 245, 150), (255, 205, 30), (205, 140, 0))
RED = ((255, 160, 150), (235, 60, 50), (160, 25, 20))
GREY = ((210, 215, 225), (140, 148, 165), (80, 86, 100))


def shape(img, cols, lw, draw):
    m = Image.new("L", img.size, 0)
    draw(ImageDraw.Draw(m))
    img.alpha_composite(gradient_fill(img.size, m, *cols))
    if lw:
        edge = m.filter(ImageFilter.FIND_EDGES).filter(ImageFilter.MaxFilter(max(3, (lw // 2) * 2 + 1)))
        img.alpha_composite(Image.composite(Image.new("RGBA", img.size, OUT), Image.new("RGBA", img.size, NONE), edge))
    return m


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


def crown(img, c, cy, R, lw, k=1.0):
    shape(img, GOLD, lw // 2, lambda md: md.polygon([(c - 0.45 * k * R, cy + 0.22 * k * R), (c - 0.45 * k * R, cy - 0.18 * k * R), (c - 0.22 * k * R, cy + 0.04 * k * R), (c, cy - 0.3 * k * R), (c + 0.22 * k * R, cy + 0.04 * k * R), (c + 0.45 * k * R, cy - 0.18 * k * R), (c + 0.45 * k * R, cy + 0.22 * k * R)], fill=255))
    shape(img, RUBY, lw // 3, lambda md: E(md, c, cy + 0.06 * k * R, 0.07 * k * R, 0.07 * k * R))


def windows(img, x0, y0, cols, rows, w, h, gx, gy, lw, col=WIN):
    for i in range(cols):
        for j in range(rows):
            x = x0 + i * gx; y = y0 + j * gy
            shape(img, col, max(2, lw // 3), lambda md, x=x, y=y: RR(md, x, y, x + w, y + h, w * 0.2))


def door(img, c, y1, R, lw, w, h, cols=WOODD):
    shape(img, cols, lw // 2, lambda md: RR(md, c - w * R, y1 - h * R, c + w * R, y1 + 0.2 * R, w * R * 0.8))


def make_sprite(level):
    _, _, r = LEVELS[level]
    margin = 1.7 if level >= 4 else 1.6
    side = int(2 * r * margin) * SS
    img = Image.new("RGBA", (side, side), NONE)
    c = side / 2
    R = r * SS
    lw = max(3, int(0.07 * R))
    if level == 0:  # brique
        shape(img, BRICK, lw, lambda md: RR(md, c - 0.95 * R, c - 0.62 * R, c + 0.95 * R, c + 0.62 * R, 0.2 * R))
        d = ImageDraw.Draw(img)
        for x, y in ((-0.6, -0.35), (0.62, -0.38), (0.55, 0.42)):
            d.ellipse([c + x * R - 0.07 * R, c + y * R - 0.07 * R, c + x * R + 0.07 * R, c + y * R + 0.07 * R], fill=(170, 60, 35, 255))
        shine(img, c, c + 0.1 * R, 0.9 * R)
        draw_face(img, c, c + 0.05 * R, 0.5 * R, "happy")
    elif level == 1:  # niche
        shape(img, WOOD, lw, lambda md: RR(md, c - 0.78 * R, c - 0.2 * R, c + 0.78 * R, c + 0.9 * R, 0.12 * R))
        shape(img, ROOFR, lw, lambda md: md.polygon([(c - 1.0 * R, c - 0.05 * R), (c, c - 0.98 * R), (c + 1.0 * R, c - 0.05 * R)], fill=255))
        shape(img, ((110, 80, 60), (60, 40, 30), (25, 15, 10)), lw // 2, lambda md: md.chord([c - 0.32 * R, c + 0.3 * R, c + 0.32 * R, c + 1.15 * R], 180, 360, fill=255) or md.rectangle([c - 0.32 * R, c + 0.72 * R, c + 0.32 * R, c + 0.88 * R], fill=255))
        shine(img, c, c + 0.4 * R, 0.6 * R)
        draw_face(img, c, c + 0.08 * R, 0.42 * R, "happy")
    elif level == 2:  # cabane
        shape(img, WOOD, lw, lambda md: RR(md, c - 0.82 * R, c - 0.25 * R, c + 0.82 * R, c + 0.92 * R, 0.1 * R))
        d = ImageDraw.Draw(img)
        for k in range(1, 4):
            y = c - 0.25 * R + k * 0.29 * R
            d.line([(c - 0.75 * R, y), (c + 0.75 * R, y)], fill=WOODD[2] + (255,), width=max(2, lw // 3))
        shape(img, GREEN, lw, lambda md: md.polygon([(c - 1.05 * R, c - 0.15 * R), (c - 0.2 * R, c - 1.0 * R), (c + 0.2 * R, c - 1.0 * R), (c + 1.05 * R, c - 0.15 * R)], fill=255))
        door(img, c + 0.42 * R, c + 0.72 * R, R, lw, 0.2, 0.5)
        windows(img, c - 0.62 * R, c + 0.42 * R, 1, 1, 0.32 * R, 0.28 * R, 0, 0, lw)
        shine(img, c, c + 0.25 * R, 0.8 * R)
        draw_face(img, c - 0.12 * R, c + 0.05 * R, 0.42 * R, "happy")
    elif level == 3:  # maison
        shape(img, CREAM, lw, lambda md: RR(md, c - 0.82 * R, c - 0.2 * R, c + 0.82 * R, c + 0.95 * R, 0.1 * R))
        shape(img, BRICK, lw // 2, lambda md: md.rectangle([c + 0.4 * R, c - 0.95 * R, c + 0.62 * R, c - 0.4 * R], fill=255))
        shape(img, ROOFB, lw, lambda md: md.polygon([(c - 1.05 * R, c - 0.12 * R), (c, c - 1.0 * R), (c + 1.05 * R, c - 0.12 * R)], fill=255))
        windows(img, c - 0.68 * R, c + 0.5 * R, 1, 1, 0.3 * R, 0.28 * R, 0, 0, lw)
        windows(img, c + 0.38 * R, c + 0.5 * R, 1, 1, 0.3 * R, 0.28 * R, 0, 0, lw)
        door(img, c, c + 0.78 * R, R, lw, 0.15, 0.12, RED)
        shine(img, c, c + 0.2 * R, 0.8 * R)
        draw_face(img, c, c + 0.12 * R, 0.42 * R, "happy")
    elif level == 4:  # immeuble
        shape(img, MINT, lw, lambda md: RR(md, c - 0.78 * R, c - 0.95 * R, c + 0.78 * R, c + 0.98 * R, 0.14 * R))
        windows(img, c - 0.6 * R, c - 0.8 * R, 4, 2, 0.2 * R, 0.22 * R, 0.32 * R, 0.32 * R, lw)
        windows(img, c - 0.6 * R, c + 0.5 * R, 4, 1, 0.2 * R, 0.22 * R, 0.32 * R, 0.32 * R, lw)
        shine(img, c, c, 0.9 * R)
        draw_face(img, c, c + 0.05 * R, 0.5 * R, "happy")
    elif level == 5:  # tour
        shape(img, ROOFR, lw, lambda md: md.polygon([(c - 0.15 * R, c - 0.9 * R), (c, c - 1.35 * R), (c + 0.15 * R, c - 0.9 * R)], fill=255))
        shape(img, PURP, lw, lambda md: RR(md, c - 0.6 * R, c - 0.95 * R, c + 0.6 * R, c + 1.0 * R, 0.25 * R))
        for y in (-0.7, -0.45):
            windows(img, c - 0.4 * R, c + y * R, 3, 1, 0.17 * R, 0.16 * R, 0.3 * R, 0, lw)
        windows(img, c - 0.4 * R, c + 0.6 * R, 3, 1, 0.17 * R, 0.16 * R, 0.3 * R, 0, lw)
        shine(img, c, c, 0.8 * R)
        draw_face(img, c, c + 0.08 * R, 0.45 * R, "happy")
    elif level == 6:  # gratte-ciel
        d = ImageDraw.Draw(img)
        d.line([(c, c - 1.0 * R), (c, c - 1.4 * R)], fill=OUT, width=int(0.08 * R))
        shape(img, RED, lw // 2, lambda md: E(md, c, c - 1.4 * R, 0.08 * R, 0.08 * R))
        shape(img, GLASS, lw, lambda md: md.polygon([(c - 0.7 * R, c + 1.05 * R), (c - 0.6 * R, c - 0.7 * R), (c - 0.25 * R, c - 1.05 * R), (c + 0.25 * R, c - 1.05 * R), (c + 0.6 * R, c - 0.7 * R), (c + 0.7 * R, c + 1.05 * R)], fill=255))
        dd = ImageDraw.Draw(img)
        for k in range(1, 8):
            y = c - 0.75 * R + k * 0.22 * R
            dd.line([(c - 0.58 * R, y), (c + 0.58 * R, y)], fill=(255, 255, 255, 150), width=max(2, lw // 3))
        shine(img, c, c - 0.1 * R, 0.9 * R)
        draw_face(img, c, c + 0.1 * R, 0.48 * R, "happy")
    elif level == 7:  # méga-cité
        g = Image.new("RGBA", img.size, NONE); gd = ImageDraw.Draw(g)
        cols = [(255, 230, 110, 210), (130, 210, 255, 200), (255, 160, 200, 200), (255, 255, 255, 190)]
        for k in range(16):
            a = k / 16 * 6.283
            gd.polygon([(c + 0.6 * R * math.cos(a - 0.1), c + 0.6 * R * math.sin(a - 0.1)), (c + 1.5 * R * math.cos(a), c + 1.5 * R * math.sin(a)),
                        (c + 0.6 * R * math.cos(a + 0.1), c + 0.6 * R * math.sin(a + 0.1))], fill=cols[k % 4])
        img.alpha_composite(g.filter(ImageFilter.GaussianBlur(R * 0.03)))
        m = shape(img, GLASS, lw, lambda md: E(md, c, c, 0.98 * R, 0.98 * R))
        lay = Image.new("RGBA", img.size, NONE); ld = ImageDraw.Draw(lay)
        sky = [(-0.9, 0.35), (-0.75, 0.1), (-0.55, -0.35), (-0.3, -0.05), (-0.12, -0.6), (0.12, -0.6), (0.3, -0.2), (0.5, -0.45), (0.7, 0.05), (0.9, 0.2)]
        cols2 = [PURP[1], MINT[1], ROOFR[1], WIN[1], ROOFB[1], CREAM[1], BRICK[1], MINT[1], PURP[1], WIN[1]]
        for i, (x, top) in enumerate(sky):
            ld.rectangle([c + x * R - 0.13 * R, c + top * R, c + x * R + 0.13 * R, c + R], fill=cols2[i] + (255,), outline=OUT, width=max(2, lw // 3))
        ld.rectangle([c - R, c + 0.55 * R, c + R, c + R], fill=GREEN[1] + (255,))
        lay.putalpha(Image.composite(lay.getchannel("A"), Image.new("L", img.size, 0), m.filter(ImageFilter.MinFilter(max(3, (lw // 2) * 2 + 1)))))
        img.alpha_composite(lay)
        shine(img, c, c, 0.95 * R)
        draw_face(img, c, c + 0.15 * R, 0.5 * R, "happy")
        crown(img, c, c - 1.05 * R, R, lw)
        sparkles(img, c, R, ((-1.25, -1.0, 0.16), (1.25, -1.05, 0.14), (1.25, 0.9, 0.12), (-1.25, 0.85, 0.11)))
    return img.resize((side // SS, side // SS), Image.LANCZOS)


def make_bomb():
    """UN MARTEAU-PIQUEUR ! : marteau-piqueur rigolo avec un casque de chantier (personnage inventé)."""
    R = BOMB_R * SS
    side = int(2 * BOMB_R * 1.8) * SS
    img = Image.new("RGBA", (side, side), NONE)
    c = side / 2
    lw = max(3, int(0.06 * R))
    shape(img, STEEL, lw, lambda md: md.polygon([(c - 0.12 * R, c + 0.6 * R), (c + 0.12 * R, c + 0.6 * R), (c + 0.05 * R, c + 1.45 * R), (c - 0.05 * R, c + 1.45 * R)], fill=255))
    shape(img, GREY, lw, lambda md: RR(md, c - 1.2 * R, c - 0.95 * R, c + 1.2 * R, c - 0.7 * R, 0.12 * R))
    shape(img, RED, lw, lambda md: RR(md, c - 0.62 * R, c - 0.75 * R, c + 0.62 * R, c + 0.72 * R, 0.25 * R))
    d = ImageDraw.Draw(img)
    for k in range(4):
        y = c + 0.35 * R + k * 0.09 * R
        d.line([(c - 0.45 * R, y), (c + 0.45 * R, y)], fill=(150, 25, 20, 255), width=max(2, lw // 3))
    shape(img, HELM, lw, lambda md: md.chord([c - 0.62 * R, c - 1.35 * R, c + 0.62 * R, c - 0.35 * R], 180, 360, fill=255))
    shape(img, HELM, lw // 2, lambda md: RR(md, c - 0.8 * R, c - 0.9 * R, c + 0.8 * R, c - 0.78 * R, 0.05 * R))
    for s in (-1, 1):
        for k in range(3):
            d2 = ImageDraw.Draw(img)
            x = c + s * (1.3 + 0.12 * k) * R; y = c + (0.0 + 0.3 * k) * R
            d2.line([(x, y), (x + s * 0.18 * R, y - 0.08 * R)], fill=OUT, width=max(2, lw // 2))
    shine(img, c, c - 0.05 * R, 0.6 * R)
    draw_face(img, c, c - 0.12 * R, 0.5 * R, "open")
    return img.resize((side // SS, side // SS), Image.LANCZOS)


def silhouette(img, col=(60, 110, 190, 255), glow=(255, 255, 255)):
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
    sheet = Image.new("RGBA", (W, H), (196, 232, 255, 255))
    x = 20
    for s in sprites:
        sheet.alpha_composite(s, (x, (H - s.height) // 2)); x += s.width + 40
    sheet.convert("RGB").save(os.path.join(os.path.dirname(os.path.abspath(__file__)), "sheet.png"))

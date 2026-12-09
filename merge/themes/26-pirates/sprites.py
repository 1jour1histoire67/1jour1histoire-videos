"""PIRATES MERGE (épisode 26) : pièce d'or → trésor géant + LE KRAKEN ! (rebondissement).
Tous les personnages sont inventés (aucune marque ni logo)."""
import math
from PIL import Image, ImageDraw, ImageFilter
from sprites_base import gradient_fill, draw_face, star

SS = 3
LEVELS = [
    ("PIÈCE D'OR",   "Pièce d'or",          24),
    ("BOUTEILLE",    "Bouteille à la mer",  36),
    ("PERROQUET",    "Perroquet",           50),
    ("BOUSSOLE",     "Boussole",            64),
    ("COFFRE",       "Coffre au trésor",    80),
    ("ÎLE",          "Île au trésor",       98),
    ("GALION",       "Galion",             120),
    ("TRÉSOR GÉANT", "Trésor géant",       150),
]
BOMB_R = 50
OUT = (35, 40, 50, 255)
NONE = (0, 0, 0, 0)
W_ = (255, 255, 255, 255)

GOLDC = ((255, 250, 200), (255, 205, 55), (210, 130, 0))
RED = ((255, 190, 190), (230, 55, 70), (150, 20, 35))
BLUE = ((215, 240, 255), (60, 150, 235), (25, 80, 170))
GREEN = ((210, 255, 200), (70, 200, 90), (25, 125, 45))
BEAK = ((255, 250, 220), (255, 220, 120), (200, 150, 40))
BOTTLE = ((225, 255, 240), (150, 225, 190), (70, 160, 120))
CORK = ((245, 215, 170), (205, 150, 90), (140, 90, 45))
WOOD = ((235, 180, 120), (180, 110, 55), (110, 60, 25))
TRUNK = ((225, 175, 120), (175, 115, 60), (110, 65, 30))
SAND = ((255, 245, 200), (250, 220, 140), (210, 170, 80))
SEA = ((200, 245, 255), (80, 200, 235), (25, 130, 190))
SAIL = ((255, 255, 255), (250, 245, 230), (215, 205, 180))
RUBY = ((255, 180, 190), (235, 40, 70), (140, 10, 30))
EMER = ((190, 255, 210), (40, 200, 110), (10, 120, 60))
SAPH = ((190, 220, 255), (50, 110, 240), (20, 50, 150))
KRAK = ((240, 205, 255), (175, 100, 235), (105, 45, 170))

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


def shine(img, c, cy, R):
    h = Image.new("RGBA", img.size, NONE)
    ImageDraw.Draw(h).ellipse([c - 0.62 * R, cy - 0.72 * R, c - 0.22 * R, cy - 0.45 * R], fill=(255, 255, 255, 150))
    img.alpha_composite(h.filter(ImageFilter.GaussianBlur(R * 0.05)))




def make_sprite(level):
    _, _, r = LEVELS[level]
    margin = 1.7 if level >= 4 else 1.6
    side = int(2 * r * margin) * SS
    img = Image.new("RGBA", (side, side), NONE)
    c = side / 2
    R = r * SS
    lw = max(3, int(0.07 * R))
    if level == 0:  # pièce d'or
        m = shape(img, GOLDC, lw, lambda md: E(md, c, c, R, R))
        inside(img, m, lw, lambda d: d.ellipse([c - 0.75 * R, c - 0.75 * R, c + 0.75 * R, c + 0.75 * R], outline=(215, 140, 0, 255), width=int(0.08 * R)))
        shine(img, c, c, R)
        draw_face(img, c, c + 0.05 * R, 0.6 * R, "happy")
    elif level == 1:  # bouteille à la mer avec message
        shape(img, CORK, lw, lambda md: md.rounded_rectangle([c - 0.2 * R, c - 1.25 * R, c + 0.2 * R, c - 0.85 * R], 0.06 * R, fill=255))
        def bottle(md):
            md.rounded_rectangle([c - 0.28 * R, c - 1.0 * R, c + 0.28 * R, c - 0.3 * R], 0.1 * R, fill=255)
            md.rounded_rectangle([c - 0.72 * R, c - 0.5 * R, c + 0.72 * R, c + 1.15 * R], 0.35 * R, fill=255)
        m = shape(img, BOTTLE, lw, bottle)
        inside(img, m, lw, lambda d: d.rounded_rectangle([c - 0.45 * R, c - 0.15 * R, c + 0.45 * R, c + 0.85 * R], 0.12 * R, fill=(250, 235, 195, 255), outline=(190, 150, 90, 255), width=max(2, lw // 2)))
        shine(img, c, c + 0.3 * R, 0.8 * R)
        draw_face(img, c, c + 0.35 * R, 0.5 * R, "open")
    elif level == 2:  # perroquet
        shape(img, BLUE, lw, lambda md: md.polygon([(c - 0.2 * R, c + 0.6 * R), (c + 0.2 * R, c + 0.6 * R), (c + 0.1 * R, c + 1.4 * R), (c - 0.25 * R, c + 1.35 * R)], fill=255))
        m = shape(img, RED, lw, lambda md: E(md, c, c, 0.85 * R, 0.95 * R))
        inside(img, m, lw, lambda d: d.ellipse([c - 0.55 * R, c + 0.1 * R, c + 0.55 * R, c + 1.2 * R], fill=(255, 215, 60, 255)))
        shape(img, GREEN, lw, lambda md: md.polygon([(c - 0.8 * R, c - 0.1 * R), (c - 1.25 * R, c + 0.5 * R), (c - 0.7 * R, c + 0.6 * R)], fill=255))
        shape(img, GREEN, lw, lambda md: md.polygon([(c + 0.8 * R, c - 0.1 * R), (c + 1.25 * R, c + 0.5 * R), (c + 0.7 * R, c + 0.6 * R)], fill=255))
        shape(img, RED, lw, lambda md: md.polygon([(c - 0.15 * R, c - 0.85 * R), (c, c - 1.35 * R), (c + 0.15 * R, c - 0.85 * R)], fill=255))
        draw_face(img, c, c - 0.25 * R, 0.6 * R, "happy")
        shape(img, BEAK, lw // 2, lambda md: md.polygon([(c - 0.15 * R, c - 0.12 * R), (c + 0.15 * R, c - 0.12 * R), (c, c + 0.18 * R)], fill=255))
    elif level == 3:  # boussole
        m = shape(img, GOLDC, lw, lambda md: E(md, c, c, R, R))
        shape(img, ((255, 255, 250), (250, 248, 235), (220, 215, 195)), lw // 2, lambda md: E(md, c, c, 0.78 * R, 0.78 * R))
        shape(img, RED, lw // 2, lambda md: md.polygon([(c, c - 0.75 * R), (c + 0.13 * R, c - 0.4 * R), (c - 0.13 * R, c - 0.4 * R)], fill=255))
        shape(img, BLUE, lw // 2, lambda md: md.polygon([(c, c + 0.75 * R), (c + 0.13 * R, c + 0.45 * R), (c - 0.13 * R, c + 0.45 * R)], fill=255))
        shape(img, GOLDC, lw // 2, lambda md: E(md, c, c - 1.08 * R, 0.18 * R, 0.14 * R))
        shine(img, c, c, R)
        draw_face(img, c, c + 0.02 * R, 0.5 * R, "happy")
    elif level == 4:  # coffre au trésor
        def coins(md):
            for (x, y) in ((-0.5, -0.45), (-0.2, -0.6), (0.15, -0.55), (0.45, -0.42), (0, -0.75), (-0.35, -0.75), (0.3, -0.78)):
                E(md, c + x * R, c + y * R, 0.2 * R, 0.17 * R)
        shape(img, GOLDC, lw // 2, coins)
        shape(img, WOOD, lw, lambda md: md.rounded_rectangle([c - 0.95 * R, c - 0.95 * R, c + 0.95 * R, c - 0.4 * R], 0.4 * R, fill=255))
        m = shape(img, WOOD, lw, lambda md: md.rounded_rectangle([c - 0.95 * R, c - 0.45 * R, c + 0.95 * R, c + 0.9 * R], 0.12 * R, fill=255))
        def bands(d):
            for x in (-0.7, 0.7):
                d.rectangle([c + (x - 0.09) * R, c - R, c + (x + 0.09) * R, c + R], fill=(255, 200, 50, 255))
        inside(img, m, lw, bands)
        draw_face(img, c, c + 0.2 * R, 0.6 * R, "open")
        shape(img, GOLDC, lw // 2, lambda md: md.rounded_rectangle([c - 0.14 * R, c - 0.55 * R, c + 0.14 * R, c - 0.25 * R], 0.05 * R, fill=255))
    elif level == 5:  # île avec palmier
        shape(img, SEA, lw, lambda md: E(md, c, c + 0.85 * R, 1.25 * R, 0.4 * R))
        m = shape(img, SAND, lw, lambda md: md.chord([c - 1.05 * R, c - 0.2 * R, c + 1.05 * R, c + 1.6 * R], 180, 360, fill=255))
        shape(img, TRUNK, lw, lambda md: md.line([(c + 0.25 * R, c - 0.1 * R), (c + 0.35 * R, c - 1.0 * R)], fill=255, width=int(0.18 * R)))
        def leaves(md):
            for (dx, dy) in ((-0.65, -0.85), (0.65, -0.75), (-0.45, -1.25), (0.95, -1.15), (0.2, -1.35)):
                md.polygon([(c + 0.35 * R, c - 1.05 * R), (c + (0.35 + dx) * R, c + (dy - 0.25) * R), (c + (0.35 + dx * 0.9) * R, c + (dy + 0.3) * R)], fill=255)
        shape(img, GREEN, lw, leaves)
        shape(img, ((190, 140, 90), (140, 90, 50), (90, 55, 25)), lw // 2, lambda md: E(md, c + 0.25 * R, c - 0.95 * R, 0.13 * R, 0.13 * R))
        draw_face(img, c - 0.15 * R, c + 0.35 * R, 0.55 * R, "happy")
        shape(img, RED, lw // 2, lambda md: (md.line([(c - 0.75 * R, c + 0.2 * R), (c - 0.55 * R, c + 0.4 * R)], fill=255, width=int(0.08 * R)), md.line([(c - 0.75 * R, c + 0.4 * R), (c - 0.55 * R, c + 0.2 * R)], fill=255, width=int(0.08 * R))))
    elif level == 6:  # galion
        shape(img, WOOD, lw, lambda md: md.line([(c, c + 0.3 * R), (c, c - 1.3 * R)], fill=255, width=int(0.1 * R)))
        def sails(md):
            md.polygon([(c - 0.75 * R, c - 1.1 * R), (c + 0.75 * R, c - 1.1 * R), (c + 0.65 * R, c - 0.4 * R), (c - 0.65 * R, c - 0.4 * R)], fill=255)
        ms = shape(img, SAIL, lw, sails)
        inside(img, ms, lw, lambda d: d.rectangle([c - R, c - 0.85 * R, c + R, c - 0.68 * R], fill=(230, 70, 80, 255)))
        shape(img, RED, lw // 2, lambda md: md.polygon([(c, c - 1.3 * R), (c + 0.45 * R, c - 1.2 * R), (c, c - 1.1 * R)], fill=255))
        m = shape(img, WOOD, lw, lambda md: md.polygon([(c - 1.25 * R, c - 0.3 * R), (c + 1.25 * R, c - 0.3 * R), (c + 0.85 * R, c + 0.8 * R), (c - 0.85 * R, c + 0.8 * R)], fill=255))
        inside(img, m, lw, lambda d: d.rectangle([c - 1.3 * R, c - 0.3 * R, c + 1.3 * R, c - 0.12 * R], fill=(255, 200, 50, 255)))
        draw_face(img, c, c + 0.25 * R, 0.6 * R, "open")
    elif level == 7:  # trésor géant : montagne de pièces + couronne + rayons
        g = Image.new("RGBA", img.size, NONE); gd = ImageDraw.Draw(g)
        cols = [(255, 230, 110, 210), (130, 210, 255, 200), (255, 150, 200, 200), (170, 240, 150, 190)]
        for k in range(16):
            a = k / 16 * 6.283
            gd.polygon([(c + 0.6 * R * math.cos(a - 0.1), c + 0.6 * R * math.sin(a - 0.1)), (c + 1.5 * R * math.cos(a), c + 1.5 * R * math.sin(a)),
                        (c + 0.6 * R * math.cos(a + 0.1), c + 0.6 * R * math.sin(a + 0.1))], fill=cols[k % 4])
        img.alpha_composite(g.filter(ImageFilter.GaussianBlur(R * 0.03)))
        m = shape(img, GOLDC, lw, lambda md: md.chord([c - 1.0 * R, c - 0.55 * R, c + 1.0 * R, c + 1.75 * R], 180, 360, fill=255))
        def cn(d):
            for (x, y) in ((-0.6, 0.35), (-0.25, 0.0), (0.2, 0.1), (0.6, 0.4), (-0.05, -0.35), (0.45, -0.1), (-0.5, -0.05)):
                d.ellipse([c + (x - 0.14) * R, c + (y - 0.1) * R, c + (x + 0.14) * R, c + (y + 0.1) * R], outline=(205, 125, 0, 255), width=max(2, lw // 2))
        inside(img, m, lw, cn)
        for (x, y, col) in ((-0.65, 0.55, RUBY), (0.7, 0.6, EMER), (0.0, 0.62, SAPH)):
            shape(img, col, lw // 2, lambda md, x=x, y=y: md.polygon([(c + x * R, c + (y - 0.14) * R), (c + (x + 0.12) * R, c + y * R), (c + x * R, c + (y + 0.14) * R), (c + (x - 0.12) * R, c + y * R)], fill=255))
        draw_face(img, c, c + 0.25 * R, 0.55 * R, "happy")
        def crown(md):
            y = c - 0.45 * R
            md.polygon([(c - 0.5 * R, y), (c + 0.5 * R, y), (c + 0.6 * R, y - 0.5 * R), (c + 0.28 * R, y - 0.25 * R), (c, y - 0.6 * R), (c - 0.28 * R, y - 0.25 * R), (c - 0.6 * R, y - 0.5 * R)], fill=255)
        shape(img, GOLDC, lw, crown)
        shape(img, RUBY, lw // 2, lambda md: E(md, c, c - 0.68 * R, 0.09 * R, 0.09 * R))
        for (sx, sy, ss) in ((-1.2, -0.9, 0.16), (1.25, -0.8, 0.14), (1.2, 0.9, 0.12), (-1.25, 0.8, 0.11)):
            star(img, c + sx * R, c + sy * R, ss * R, (255, 255, 255, 255))
            star(img, c + sx * R, c + sy * R, ss * 0.55 * R, (255, 210, 40, 255))
    return img.resize((side // SS, side // SS), Image.LANCZOS)


def make_bomb():
    """LE KRAKEN ! : pieuvre violette rigolote qui agite ses tentacules (personnage inventé)."""
    R = BOMB_R * SS
    side = int(2 * BOMB_R * 1.8) * SS
    img = Image.new("RGBA", (side, side), NONE)
    c = side / 2
    lw = max(3, int(0.06 * R))
    def tents(md):
        for k in range(6):
            a = math.pi * (0.1 + 0.8 * k / 5)
            pts = []
            for t in range(9):
                s = t / 8
                rr = (0.4 + 1.1 * s) * R
                aa = a + 0.35 * math.sin(s * 5 + k)
                pts.append((c + rr * math.cos(aa), c + 0.2 * R + rr * math.sin(aa)))
            md.line(pts, fill=255, width=int(0.3 * R), joint="curve")
            md.ellipse([pts[-1][0] - 0.12 * R, pts[-1][1] - 0.12 * R, pts[-1][0] + 0.12 * R, pts[-1][1] + 0.12 * R], fill=255)
    shape(img, KRAK, lw, tents)
    m = shape(img, KRAK, lw, lambda md: E(md, c, c - 0.25 * R, 0.85 * R, 0.95 * R))
    def spots(d):
        for (x, y, rr) in ((-0.45, -0.75, 0.12), (0.4, -0.85, 0.09), (0.55, -0.45, 0.07)):
            d.ellipse([c + (x - rr) * R, c + (y - rr) * R, c + (x + rr) * R, c + (y + rr) * R], fill=(240, 170, 255, 255))
    inside(img, m, lw, spots)
    shine(img, c, c - 0.25 * R, 0.9 * R)
    draw_face(img, c, c - 0.1 * R, 0.6 * R, "open")
    return img.resize((side // SS, side // SS), Image.LANCZOS)


def silhouette(img, col=(190, 60, 130, 255), glow=(255, 255, 255)):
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
    sheet = Image.new("RGBA", (W, H), (200, 190, 255, 255))
    x = 20
    for s in sprites:
        sheet.alpha_composite(s, (x, (H - s.height) // 2)); x += s.width + 40
    sheet.convert("RGB").save(os.path.join(os.path.dirname(os.path.abspath(__file__)), "sheet.png"))

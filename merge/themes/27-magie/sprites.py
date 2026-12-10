"""MAGIE MERGE (épisode 27) : étincelle → licorne suprême + LE POIVRIER ! (rebondissement).
Tous les personnages sont inventés (aucune marque ni logo)."""
import math
from PIL import Image, ImageDraw, ImageFilter
from sprites_base import gradient_fill, draw_face, star

SS = 3
LEVELS = [
    ("ÉTINCELLE",        "Étincelle",          24),
    ("POTION",           "Potion",             36),
    ("CHAPEAU MAGIQUE",  "Chapeau magique",    50),
    ("GRIMOIRE",         "Grimoire",           64),
    ("CHAUDRON",         "Chaudron",           80),
    ("BOULE DE CRISTAL", "Boule de cristal",   98),
    ("CHÂTEAU MAGIQUE",  "Château magique",   120),
    ("LICORNE SUPRÊME",  "Licorne suprême",   150),
]
BOMB_R = 50
OUT = (40, 30, 60, 255)
NONE = (0, 0, 0, 0)

YEL = ((255, 255, 210), (255, 215, 60), (225, 150, 10))
PINK = ((255, 215, 240), (245, 100, 190), (170, 30, 120))
CORK = ((245, 215, 170), (205, 150, 90), (140, 90, 45))
GLASS = ((245, 250, 255), (215, 230, 245), (160, 180, 210))
HATB = ((190, 210, 255), (70, 90, 230), (30, 35, 150))
BOOK = ((230, 200, 255), (150, 70, 210), (80, 25, 130))
PAPER = ((255, 255, 245), (250, 240, 215), (215, 195, 160))
POT = ((150, 150, 175), (70, 70, 95), (30, 30, 45))
SLIME = ((220, 255, 190), (110, 230, 80), (40, 160, 40))
CRYS = ((235, 255, 255), (130, 220, 245), (60, 140, 220))
STAND = ((240, 200, 140), (190, 130, 70), (120, 75, 30))
STONE = ((255, 240, 250), (240, 200, 230), (190, 140, 190))
ROOF = ((200, 225, 255), (90, 130, 240), (40, 60, 170))
WHITE = ((255, 255, 255), (248, 245, 255), (210, 200, 235))
GOLDC = ((255, 250, 200), (255, 205, 55), (210, 130, 0))
PEP = ((210, 210, 220), (130, 130, 145), (70, 70, 85))
SILV = ((255, 255, 255), (220, 225, 235), (150, 160, 175))
MANE = [((255, 200, 220), (255, 110, 160), (190, 40, 100)), ((255, 240, 190), (255, 190, 60), (210, 120, 10)),
        ((210, 255, 220), (90, 220, 140), (30, 150, 80)), ((210, 235, 255), (90, 170, 245), (30, 90, 190)),
        ((235, 215, 255), (170, 110, 240), (100, 50, 180))]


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





def starpoly(cx, cy, r, n=4, inner=0.42, rot=-math.pi / 2):
    pts = []
    for i in range(2 * n):
        a = rot + i * math.pi / n
        rr = r if i % 2 == 0 else r * inner
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    return pts


def sparkles(img, c, R, pos):
    for (sx, sy, ss) in pos:
        star(img, c + sx * R, c + sy * R, ss * R, (255, 255, 255, 255))
        star(img, c + sx * R, c + sy * R, ss * 0.55 * R, (255, 210, 40, 255))


def make_sprite(level):
    _, _, r = LEVELS[level]
    margin = 1.7 if level >= 4 else 1.6
    side = int(2 * r * margin) * SS
    img = Image.new("RGBA", (side, side), NONE)
    c = side / 2
    R = r * SS
    lw = max(3, int(0.07 * R))
    if level == 0:  # étincelle : étoile 4 branches
        shape(img, YEL, lw, lambda md: md.polygon(starpoly(c, c, 1.3 * R, 4, 0.5), fill=255))
        shine(img, c, c, 0.8 * R)
        draw_face(img, c, c + 0.05 * R, 0.55 * R, "happy")
    elif level == 1:  # potion rose dans une fiole ronde
        shape(img, CORK, lw, lambda md: md.rounded_rectangle([c - 0.2 * R, c - 1.3 * R, c + 0.2 * R, c - 0.95 * R], 0.06 * R, fill=255))
        def flask(md):
            md.rectangle([c - 0.26 * R, c - 1.05 * R, c + 0.26 * R, c - 0.4 * R], fill=255)
            E(md, c, c + 0.25 * R, 0.9 * R, 0.85 * R)
        m = shape(img, GLASS, lw, flask)
        inside(img, m, lw, lambda d: d.chord([c - 0.9 * R, c - 0.6 * R, c + 0.9 * R, c + 1.1 * R], 0, 180, fill=(245, 90, 185, 255)))
        inside(img, m, lw, lambda d: d.rectangle([c - 0.9 * R, c + 0.2 * R, c + 0.9 * R, c + 0.27 * R], fill=(255, 160, 220, 255)))
        shine(img, c, c + 0.3 * R, 0.85 * R)
        draw_face(img, c, c + 0.45 * R, 0.5 * R, "happy")
    elif level == 2:  # chapeau de magicien pointu
        m = shape(img, HATB, lw, lambda md: md.polygon([(c - 0.75 * R, c + 0.55 * R), (c + 0.75 * R, c + 0.55 * R), (c + 0.35 * R, c - 0.9 * R), (c + 0.05 * R, c - 1.35 * R), (c - 0.2 * R, c - 0.9 * R)], fill=255))
        lay = Image.new("RGBA", img.size, NONE)
        star(lay, c - 0.3 * R, c - 0.35 * R, 0.17 * R, (255, 220, 60, 255))
        star(lay, c + 0.25 * R, c - 0.75 * R, 0.13 * R, (255, 220, 60, 255))
        img.alpha_composite(lay)
        shape(img, HATB, lw, lambda md: E(md, c, c + 0.6 * R, 1.25 * R, 0.32 * R))
        shape(img, YEL, lw // 2, lambda md: md.rectangle([c - 0.72 * R, c + 0.22 * R, c + 0.72 * R, c + 0.45 * R], fill=255))
        draw_face(img, c, c + 0.0 * R, 0.5 * R, "happy")
    elif level == 3:  # grimoire
        m = shape(img, BOOK, lw, lambda md: md.rounded_rectangle([c - 0.95 * R, c - 1.05 * R, c + 0.85 * R, c + 1.05 * R], 0.12 * R, fill=255))
        shape(img, PAPER, lw // 2, lambda md: md.rectangle([c + 0.7 * R, c - 0.95 * R, c + 0.95 * R, c + 0.95 * R], fill=255))
        inside(img, m, lw, lambda d: d.rectangle([c - 0.95 * R, c - 1.1 * R, c - 0.72 * R, c + 1.1 * R], fill=(110, 40, 170, 255)))
        lay = Image.new("RGBA", img.size, NONE)
        ImageDraw.Draw(lay).polygon(starpoly(c, c - 0.55 * R, 0.3 * R, 5, 0.45), fill=(255, 215, 60, 255))
        img.alpha_composite(lay)
        draw_face(img, c, c + 0.3 * R, 0.6 * R, "open")
    elif level == 4:  # chaudron bouillonnant
        def bub(md):
            E(md, c, c - 0.45 * R, 0.95 * R, 0.3 * R)
            for (x, y, rr) in ((-0.45, -0.7, 0.2), (0.1, -0.85, 0.25), (0.5, -0.65, 0.17), (-0.1, -1.2, 0.12), (0.45, -1.1, 0.09)):
                E(md, c + x * R, c + y * R, rr * R, rr * R)
        shape(img, SLIME, lw, bub)
        m = shape(img, POT, lw, lambda md: md.chord([c - 1.1 * R, c - 0.9 * R, c + 1.1 * R, c + 1.0 * R], 0, 180, fill=255))
        shape(img, POT, lw, lambda md: md.rounded_rectangle([c - 1.15 * R, c - 0.15 * R, c + 1.15 * R, c + 0.12 * R], 0.12 * R, fill=255))
        shape(img, POT, lw // 2, lambda md: (md.rectangle([c - 0.75 * R, c + 0.8 * R, c - 0.5 * R, c + 1.15 * R], fill=255), md.rectangle([c + 0.5 * R, c + 0.8 * R, c + 0.75 * R, c + 1.15 * R], fill=255)))
        shine(img, c, c + 0.4 * R, 0.8 * R)
        draw_face(img, c, c + 0.45 * R, 0.6 * R, "happy")
    elif level == 5:  # boule de cristal sur socle
        shape(img, STAND, lw, lambda md: md.polygon([(c - 0.85 * R, c + 1.15 * R), (c + 0.85 * R, c + 1.15 * R), (c + 0.55 * R, c + 0.6 * R), (c - 0.55 * R, c + 0.6 * R)], fill=255))
        m = shape(img, CRYS, lw, lambda md: E(md, c, c - 0.2 * R, 0.95 * R, 0.95 * R))
        def swirl(d):
            for k in range(3):
                d.arc([c - (0.75 - 0.18 * k) * R, c - (0.95 - 0.18 * k) * R, c + (0.75 - 0.18 * k) * R, c + (0.55 - 0.18 * k) * R], 200 + 40 * k, 330 + 40 * k, fill=(200, 140, 255, 255), width=int(0.06 * R))
        inside(img, m, lw, swirl)
        shine(img, c, c - 0.2 * R, 0.95 * R)
        draw_face(img, c, c - 0.05 * R, 0.6 * R, "open")
        sparkles(img, c, R, ((-0.85, -1.05, 0.14), (0.95, -0.75, 0.11)))
    elif level == 6:  # château magique
        def towers(md):
            md.rectangle([c - 1.15 * R, c - 0.55 * R, c - 0.65 * R, c + 1.0 * R], fill=255)
            md.rectangle([c + 0.65 * R, c - 0.55 * R, c + 1.15 * R, c + 1.0 * R], fill=255)
            md.rectangle([c - 0.3 * R, c - 0.95 * R, c + 0.3 * R, c - 0.2 * R], fill=255)
        shape(img, STONE, lw, towers)
        m = shape(img, STONE, lw, lambda md: md.rectangle([c - 0.8 * R, c - 0.2 * R, c + 0.8 * R, c + 1.0 * R], fill=255))
        inside(img, m, lw, lambda d: d.chord([c - 0.25 * R, c + 0.45 * R, c + 0.25 * R, c + 1.4 * R], 180, 360, fill=(150, 80, 200, 255)))
        def roofs(md):
            md.polygon([(c - 1.25 * R, c - 0.55 * R), (c - 0.55 * R, c - 0.55 * R), (c - 0.9 * R, c - 1.25 * R)], fill=255)
            md.polygon([(c + 0.55 * R, c - 0.55 * R), (c + 1.25 * R, c - 0.55 * R), (c + 0.9 * R, c - 1.25 * R)], fill=255)
            md.polygon([(c - 0.42 * R, c - 0.95 * R), (c + 0.42 * R, c - 0.95 * R), (c, c - 1.55 * R)], fill=255)
        shape(img, ROOF, lw, roofs)
        shape(img, PINK, lw // 2, lambda md: md.polygon([(c, c - 1.55 * R), (c + 0.35 * R, c - 1.45 * R), (c, c - 1.35 * R)], fill=255))
        draw_face(img, c, c + 0.15 * R, 0.6 * R, "happy")
    elif level == 7:  # licorne suprême
        g = Image.new("RGBA", img.size, NONE); gd = ImageDraw.Draw(g)
        cols = [(255, 230, 110, 210), (130, 210, 255, 200), (255, 150, 200, 200), (170, 240, 150, 190)]
        for k in range(16):
            a = k / 16 * 6.283
            gd.polygon([(c + 0.6 * R * math.cos(a - 0.1), c + 0.6 * R * math.sin(a - 0.1)), (c + 1.5 * R * math.cos(a), c + 1.5 * R * math.sin(a)),
                        (c + 0.6 * R * math.cos(a + 0.1), c + 0.6 * R * math.sin(a + 0.1))], fill=cols[k % 4])
        img.alpha_composite(g.filter(ImageFilter.GaussianBlur(R * 0.03)))
        for i, col in enumerate(MANE):
            y = -0.75 + i * 0.38
            shape(img, col, lw // 2, lambda md, y=y: E(md, c + 0.72 * R, c + y * R, 0.36 * R, 0.3 * R))
        shape(img, WHITE, lw, lambda md: (md.polygon([(c - 0.55 * R, c - 0.55 * R), (c - 0.35 * R, c - 1.05 * R), (c - 0.15 * R, c - 0.6 * R)], fill=255),
                                          md.polygon([(c + 0.15 * R, c - 0.6 * R), (c + 0.35 * R, c - 1.05 * R), (c + 0.55 * R, c - 0.55 * R)], fill=255)))
        m = shape(img, WHITE, lw, lambda md: (E(md, c, c - 0.05 * R, 0.78 * R, 0.72 * R), E(md, c - 0.05 * R, c + 0.45 * R, 0.6 * R, 0.45 * R)))
        inside(img, m, lw, lambda d: (d.ellipse([c - 0.3 * R, c + 0.55 * R, c - 0.18 * R, c + 0.67 * R], fill=(220, 160, 200, 255)), d.ellipse([c + 0.08 * R, c + 0.55 * R, c + 0.2 * R, c + 0.67 * R], fill=(220, 160, 200, 255))))
        mh = shape(img, GOLDC, lw, lambda md: md.polygon([(c - 0.2 * R, c - 0.62 * R), (c + 0.2 * R, c - 0.62 * R), (c, c - 1.45 * R)], fill=255))
        inside(img, mh, lw // 2, lambda d: [d.line([(c - 0.3 * R, c - (0.8 + 0.2 * k) * R), (c + 0.3 * R, c - (0.9 + 0.2 * k) * R)], fill=(255, 245, 200, 255), width=int(0.05 * R)) for k in range(3)])
        draw_face(img, c, c - 0.05 * R, 0.6 * R, "happy")
        sparkles(img, c, R, ((-1.2, -0.9, 0.16), (1.25, -1.05, 0.14), (1.2, 0.9, 0.12), (-1.25, 0.8, 0.11)))
    return img.resize((side // SS, side // SS), Image.LANCZOS)


def make_bomb():
    """LE POIVRIER ! : poivrier rigolo qui fait éternuer tout le monde (personnage inventé)."""
    R = BOMB_R * SS
    side = int(2 * BOMB_R * 1.8) * SS
    img = Image.new("RGBA", (side, side), NONE)
    c = side / 2
    lw = max(3, int(0.06 * R))
    m2 = shape(img, SILV, lw, lambda md: md.chord([c - 0.75 * R, c - 1.4 * R, c + 0.75 * R, c - 0.1 * R], 180, 360, fill=255))
    inside(img, m2, lw, lambda d: [d.ellipse([c + x * R - 0.06 * R, c + y * R - 0.06 * R, c + x * R + 0.06 * R, c + y * R + 0.06 * R], fill=(40, 40, 50, 255)) for (x, y) in ((-0.3, -0.85), (0, -1.0), (0.3, -0.85), (-0.15, -1.15), (0.15, -1.15))])
    m = shape(img, PEP, lw, lambda md: md.rounded_rectangle([c - 0.8 * R, c - 0.8 * R, c + 0.8 * R, c + 1.2 * R], 0.35 * R, fill=255))
    inside(img, m, lw, lambda d: d.rectangle([c - R, c - 0.8 * R, c + R, c - 0.62 * R], fill=(200, 205, 215, 255)))
    lay = Image.new("RGBA", img.size, NONE); ld = ImageDraw.Draw(lay)
    for (x, y) in ((-1.1, -1.5), (-1.3, -1.2), (1.1, -1.55), (1.3, -1.25), (-1.0, -1.7), (1.0, -1.75)):
        ld.ellipse([c + x * R - 0.07 * R, c + y * R - 0.07 * R, c + x * R + 0.07 * R, c + y * R + 0.07 * R], fill=(50, 45, 55, 255))
    img.alpha_composite(lay)
    shine(img, c, c + 0.2 * R, 0.8 * R)
    draw_face(img, c, c + 0.25 * R, 0.6 * R, "open")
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
    sheet = Image.new("RGBA", (W, H), (255, 205, 220, 255))
    x = 20
    for s in sprites:
        sheet.alpha_composite(s, (x, (H - s.height) // 2)); x += s.width + 40
    sheet.convert("RGB").save(os.path.join(os.path.dirname(os.path.abspath(__file__)), "sheet.png"))

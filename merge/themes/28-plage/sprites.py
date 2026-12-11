"""PLAGE MERGE (épisode 28) : grain de sable → château royal + LA MARÉE ! (rebondissement).
Tous les personnages sont inventés (aucune marque ni logo)."""
import math
from PIL import Image, ImageDraw, ImageFilter
from sprites_base import gradient_fill, draw_face, star

SS = 3
LEVELS = [
    ("GRAIN DE SABLE",   "Grain de sable",     24),
    ("COQUILLAGE",       "Coquillage",         36),
    ("PÂTÉ DE SABLE",    "Pâté de sable",      50),
    ("SEAU",             "Seau",               64),
    ("BOUÉE",            "Bouée",              80),
    ("PARASOL",          "Parasol",            98),
    ("CHÂTEAU DE SABLE", "Château de sable",  120),
    ("CHÂTEAU ROYAL",    "Château royal",     150),
]
BOMB_R = 50
OUT = (40, 30, 60, 255)
NONE = (0, 0, 0, 0)

SAND = ((255, 240, 195), (240, 200, 120), (195, 145, 70))
SHELL = ((255, 230, 225), (255, 160, 150), (215, 95, 95))
BUCK = ((200, 235, 255), (60, 160, 235), (25, 90, 180))
RING = ((255, 210, 210), (255, 85, 85), (190, 30, 40))
RWHITE = ((255, 255, 255), (245, 245, 250), (200, 205, 220))
UMB1 = ((255, 230, 180), (255, 130, 50), (200, 70, 10))
POLE = ((250, 250, 250), (225, 225, 230), (160, 160, 175))
WAVE = ((225, 250, 255), (90, 200, 240), (30, 120, 200))
FOAM = ((255, 255, 255), (240, 250, 255), (190, 220, 240))
FLAGC = ((255, 220, 220), (255, 80, 110), (180, 30, 60))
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


def castle(img, c, R, lw, cols, crown=False):
    def towers(md):
        md.rectangle([c - 1.15 * R, c - 0.45 * R, c - 0.6 * R, c + 1.0 * R], fill=255)
        md.rectangle([c + 0.6 * R, c - 0.45 * R, c + 1.15 * R, c + 1.0 * R], fill=255)
        md.rectangle([c - 0.32 * R, c - 0.95 * R, c + 0.32 * R, c - 0.1 * R], fill=255)
        for x0 in (-1.15, 0.6):
            for k in range(3):
                md.rectangle([c + (x0 + k * 0.2) * R, c - 0.62 * R, c + (x0 + k * 0.2 + 0.13) * R, c - 0.45 * R], fill=255)
        for k in range(3):
            md.rectangle([c + (-0.32 + k * 0.24) * R, c - 1.12 * R, c + (-0.32 + k * 0.24 + 0.16) * R, c - 0.95 * R], fill=255)
    shape(img, cols, lw, towers)
    m = shape(img, cols, lw, lambda md: md.rectangle([c - 0.8 * R, c - 0.15 * R, c + 0.8 * R, c + 1.0 * R], fill=255))
    inside(img, m, lw, lambda d: d.chord([c - 0.25 * R, c + 0.45 * R, c + 0.25 * R, c + 1.4 * R], 180, 360, fill=(150, 100, 50, 255)))
    shape(img, POLE, lw // 2, lambda md: md.rectangle([c - 0.03 * R, c - 1.55 * R, c + 0.03 * R, c - 1.1 * R], fill=255))
    shape(img, FLAGC, lw // 2, lambda md: md.polygon([(c + 0.03 * R, c - 1.55 * R), (c + 0.45 * R, c - 1.42 * R), (c + 0.03 * R, c - 1.28 * R)], fill=255))
    lay = Image.new("RGBA", img.size, NONE); ld = ImageDraw.Draw(lay)
    for (x, y) in ((-0.9, 0.3), (0.85, 0.5), (-0.5, 0.75), (0.45, 0.2)):
        ld.ellipse([c + x * R - 0.06 * R, c + y * R - 0.06 * R, c + x * R + 0.06 * R, c + y * R + 0.06 * R], fill=(255, 160, 150, 255))
    img.alpha_composite(lay)


def make_sprite(level):
    _, _, r = LEVELS[level]
    margin = 1.7 if level >= 4 else 1.6
    side = int(2 * r * margin) * SS
    img = Image.new("RGBA", (side, side), NONE)
    c = side / 2
    R = r * SS
    lw = max(3, int(0.07 * R))
    if level == 0:  # grain de sable
        shape(img, SAND, lw, lambda md: md.polygon([(c + 1.0 * R * math.cos(a) * (1 + 0.12 * math.sin(3 * a)), c + 0.95 * R * math.sin(a) * (1 + 0.1 * math.cos(2 * a))) for a in [k * 6.283 / 40 for k in range(40)]], fill=255))
        shine(img, c, c, R)
        draw_face(img, c, c + 0.05 * R, 0.7 * R, "happy")
    elif level == 1:  # coquillage Saint-Jacques
        def sh(md):
            md.pieslice([c - 1.1 * R, c - 1.0 * R, c + 1.1 * R, c + 1.2 * R], 180, 360, fill=255)
            md.rectangle([c - 1.1 * R, c + 0.05 * R, c + 1.1 * R, c + 0.35 * R], fill=255)
            md.polygon([(c - 0.4 * R, c + 0.35 * R), (c + 0.4 * R, c + 0.35 * R), (c + 0.25 * R, c + 0.75 * R), (c - 0.25 * R, c + 0.75 * R)], fill=255)
        m = shape(img, SHELL, lw, sh)
        inside(img, m, lw, lambda d: [d.line([(c, c + 0.6 * R), (c + 1.2 * R * math.cos(a), c + 0.6 * R - 1.5 * R * math.sin(a))], fill=(220, 110, 110, 255), width=int(0.06 * R)) for a in [math.pi * k / 6 for k in range(1, 6)]])
        shine(img, c, c - 0.1 * R, R)
        draw_face(img, c, c - 0.15 * R, 0.6 * R, "happy")
    elif level == 2:  # pâté de sable (forme de seau renversé)
        m = shape(img, SAND, lw, lambda md: md.polygon([(c - 1.05 * R, c + 0.85 * R), (c + 1.05 * R, c + 0.85 * R), (c + 0.75 * R, c - 0.8 * R), (c - 0.75 * R, c - 0.8 * R)], fill=255))
        inside(img, m, lw, lambda d: [d.line([(c - 1.0 * R, c + y * R), (c + 1.0 * R, c + y * R)], fill=(215, 170, 95, 255), width=int(0.05 * R)) for y in (-0.45, 0.5)])
        lay = Image.new("RGBA", img.size, NONE)
        star(lay, c, c - 1.0 * R, 0.22 * R, (255, 150, 140, 255))
        img.alpha_composite(lay)
        draw_face(img, c, c + 0.05 * R, 0.6 * R, "happy")
    elif level == 3:  # seau bleu avec anse
        lay = Image.new("RGBA", img.size, NONE)
        ImageDraw.Draw(lay).arc([c - 0.95 * R, c - 1.5 * R, c + 0.95 * R, c + 0.1 * R], 180, 360, fill=OUT, width=int(0.09 * R))
        img.alpha_composite(lay)
        m = shape(img, BUCK, lw, lambda md: md.polygon([(c - 1.0 * R, c - 0.7 * R), (c + 1.0 * R, c - 0.7 * R), (c + 0.75 * R, c + 1.05 * R), (c - 0.75 * R, c + 1.05 * R)], fill=255))
        inside(img, m, lw, lambda d: d.rectangle([c - 1.1 * R, c - 0.75 * R, c + 1.1 * R, c - 0.5 * R], fill=(120, 200, 255, 255)))
        shine(img, c, c + 0.2 * R, R)
        draw_face(img, c, c + 0.2 * R, 0.65 * R, "open")
    elif level == 4:  # bouée rayée rouge/blanc
        def ring(md):
            E(md, c, c, 1.1 * R, 1.1 * R)
        m = shape(img, RWHITE, lw, ring)
        inside(img, m, lw, lambda d: [d.pieslice([c - 1.2 * R, c - 1.2 * R, c + 1.2 * R, c + 1.2 * R], a, a + 45, fill=(255, 85, 85, 255)) for a in (0, 90, 180, 270)])
        hole = Image.new("RGBA", img.size, NONE)
        ImageDraw.Draw(hole).ellipse([c - 0.45 * R, c - 0.45 * R, c + 0.45 * R, c + 0.45 * R], fill=OUT)
        img.alpha_composite(hole)
        cut = Image.new("L", img.size, 0); ImageDraw.Draw(cut).ellipse([c - 0.38 * R, c - 0.38 * R, c + 0.38 * R, c + 0.38 * R], fill=255)
        img.putalpha(Image.composite(Image.new("L", img.size, 0), img.getchannel("A"), cut))
        shine(img, c, c, R)
        draw_face(img, c, c + 0.72 * R, 0.42 * R, "happy")
    elif level == 5:  # parasol
        shape(img, POLE, lw, lambda md: md.rectangle([c - 0.07 * R, c - 0.3 * R, c + 0.07 * R, c + 1.3 * R], fill=255))
        m = shape(img, UMB1, lw, lambda md: md.chord([c - 1.25 * R, c - 1.25 * R, c + 1.25 * R, c + 0.55 * R], 180, 360, fill=255))
        inside(img, m, lw, lambda d: [d.pieslice([c - 1.4 * R, c - 1.5 * R, c + 1.4 * R, c + 0.8 * R], a, a + 20, fill=(255, 245, 230, 255)) for a in (190, 230, 270, 310)])
        shape(img, UMB1, lw // 2, lambda md: E(md, c, c - 0.98 * R, 0.1 * R, 0.1 * R))
        draw_face(img, c, c - 0.6 * R, 0.6 * R, "happy")
    elif level == 6:  # château de sable
        castle(img, c, R, lw, SAND)
        draw_face(img, c, c + 0.15 * R, 0.6 * R, "happy")
    elif level == 7:  # château royal doré avec halo
        g = Image.new("RGBA", img.size, NONE); gd = ImageDraw.Draw(g)
        cols = [(255, 230, 110, 210), (130, 210, 255, 200), (255, 150, 200, 200), (170, 240, 150, 190)]
        for k in range(16):
            a = k / 16 * 6.283
            gd.polygon([(c + 0.6 * R * math.cos(a - 0.1), c + 0.6 * R * math.sin(a - 0.1)), (c + 1.5 * R * math.cos(a), c + 1.5 * R * math.sin(a)),
                        (c + 0.6 * R * math.cos(a + 0.1), c + 0.6 * R * math.sin(a + 0.1))], fill=cols[k % 4])
        img.alpha_composite(g.filter(ImageFilter.GaussianBlur(R * 0.03)))
        castle(img, c, R * 0.9, lw, GOLDC)
        shape(img, GOLDC, lw // 2, lambda md: md.polygon([(c - 0.45 * R, c - 0.1 * R), (c - 0.45 * R, c - 0.45 * R), (c - 0.22 * R, c - 0.25 * R), (c, c - 0.55 * R), (c + 0.22 * R, c - 0.25 * R), (c + 0.45 * R, c - 0.45 * R), (c + 0.45 * R, c - 0.1 * R)], fill=255))
        draw_face(img, c, c + 0.2 * R, 0.6 * R, "happy")
        sparkles(img, c, R, ((-1.2, -0.9, 0.16), (1.25, -1.05, 0.14), (1.2, 0.9, 0.12), (-1.25, 0.8, 0.11)))
    return img.resize((side // SS, side // SS), Image.LANCZOS)


def make_bomb():
    """LA MARÉE ! : grosse vague rigolote qui éclabousse tout le monde (personnage inventé)."""
    R = BOMB_R * SS
    side = int(2 * BOMB_R * 1.8) * SS
    img = Image.new("RGBA", (side, side), NONE)
    c = side / 2
    lw = max(3, int(0.06 * R))
    def wave(md):
        md.chord([c - 1.1 * R, c - 1.1 * R, c + 1.1 * R, c + 1.1 * R], 160, 380, fill=255)
        md.rectangle([c - 1.1 * R, c, c + 1.1 * R, c + 1.1 * R], fill=255)
        E(md, c + 0.55 * R, c - 0.95 * R, 0.5 * R, 0.35 * R)
    m = shape(img, WAVE, lw, wave)
    shape(img, FOAM, lw // 2, lambda md: [E(md, c + x * R, c + y * R, rr * R, rr * R) for (x, y, rr) in ((0.2, -1.1, 0.22), (0.55, -1.25, 0.25), (0.9, -1.05, 0.2), (1.05, -0.75, 0.16))])
    inside(img, m, lw, lambda d: [d.arc([c - 0.9 * R, c + y * R, c + 0.9 * R, c + (y + 0.4) * R], 20, 160, fill=(200, 240, 255, 255), width=int(0.05 * R)) for y in (0.55, 0.8)])
    lay = Image.new("RGBA", img.size, NONE); ld = ImageDraw.Draw(lay)
    for (x, y) in ((-1.2, -1.2), (-1.4, -0.7), (1.35, -1.4), (-0.9, -1.55)):
        ld.ellipse([c + x * R - 0.09 * R, c + y * R - 0.12 * R, c + x * R + 0.09 * R, c + y * R + 0.12 * R], fill=(90, 190, 240, 255))
    img.alpha_composite(lay)
    shine(img, c, c + 0.1 * R, 0.8 * R)
    draw_face(img, c, c + 0.2 * R, 0.6 * R, "open")
    return img.resize((side // SS, side // SS), Image.LANCZOS)


def silhouette(img, col=(30, 120, 160, 255), glow=(255, 255, 255)):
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
    sheet = Image.new("RGBA", (W, H), (160, 232, 228, 255))
    x = 20
    for s in sprites:
        sheet.alpha_composite(s, (x, (H - s.height) // 2)); x += s.width + 40
    sheet.convert("RGB").save(os.path.join(os.path.dirname(os.path.abspath(__file__)), "sheet.png"))

"""CAMPING MERGE (épisode 29) : guimauve → camping royal + LES MOUSTIQUES ! (rebondissement).
Tous les personnages sont inventés (aucune marque ni logo)."""
import math
from PIL import Image, ImageDraw, ImageFilter
from sprites_base import gradient_fill, draw_face, star

SS = 3
LEVELS = [
    ("GUIMAUVE",      "Guimauve",      24),
    ("ALLUMETTE",     "Allumette",     36),
    ("LAMPE TORCHE",  "Lampe torche",  50),
    ("SAC À DOS",     "Sac à dos",     64),
    ("TENTE",         "Tente",         80),
    ("FEU DE CAMP",   "Feu de camp",   98),
    ("CAMPING-CAR",   "Camping-car",  120),
    ("CAMPING ROYAL", "Camping royal", 150),
]
BOMB_R = 50
OUT = (40, 30, 50, 255)
NONE = (0, 0, 0, 0)

MALLOW = ((255, 245, 250), (255, 200, 225), (230, 140, 180))
WOOD = ((255, 230, 180), (215, 160, 95), (150, 95, 45))
REDH = ((255, 190, 170), (235, 60, 50), (160, 20, 20))
TORCH = ((215, 240, 255), (60, 140, 230), (25, 70, 160))
LIGHT = ((255, 255, 230), (255, 245, 160), (255, 220, 90))
BAG = ((210, 255, 200), (90, 200, 90), (35, 130, 50))
POCK = ((255, 240, 180), (250, 190, 60), (200, 130, 20))
TENT = ((255, 225, 190), (255, 130, 50), (205, 70, 15))
DOOR = ((255, 245, 225), (250, 220, 170), (210, 170, 110))
LOG = ((230, 180, 130), (160, 100, 55), (100, 60, 25))
FIRE1 = ((255, 250, 180), (255, 190, 40), (255, 110, 20))
FIRE2 = ((255, 200, 150), (255, 90, 40), (210, 40, 20))
VAN = ((255, 255, 255), (245, 248, 255), (200, 210, 230))
VANS = ((200, 240, 255), (80, 190, 235), (30, 120, 190))
WIN = ((230, 250, 255), (170, 220, 250), (110, 170, 220))
TYRE = ((120, 120, 135), (60, 60, 75), (25, 25, 35))
GOLDC = ((255, 250, 200), (255, 205, 55), (210, 130, 0))
MOSQ = ((220, 215, 255), (140, 125, 220), (80, 60, 160))
WING = ((255, 255, 255), (230, 245, 255), (180, 210, 240))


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


def flame(img, c, cy, R, lw):
    def drop(md, x, y, k, tilt):
        E(md, c + x * R, cy + y * R, 0.72 * k * R, 0.72 * k * R)
        md.polygon([(c + (x - 0.71 * k) * R, cy + (y - 0.1 * k) * R), (c + (x + 0.71 * k) * R, cy + (y - 0.1 * k) * R),
                    (c + (x + tilt * k) * R, cy + (y - 1.75 * k) * R)], fill=255)
    def outer(md):
        drop(md, -0.55, 0.35, 0.55, -0.35)
        drop(md, 0.55, 0.35, 0.55, 0.35)
        drop(md, 0, 0.2, 1.0, 0.1)
    shape(img, FIRE2, lw, outer)
    shape(img, FIRE1, 0, lambda md: drop(md, 0, 0.35, 0.6, 0.05))


def tent(img, c, R, lw, cols, cy=None):
    cy = c if cy is None else cy
    m = shape(img, cols, lw, lambda md: md.polygon([(c, cy - 1.15 * R), (c + 1.2 * R, cy + 0.9 * R), (c - 1.2 * R, cy + 0.9 * R)], fill=255))
    inside(img, m, lw, lambda d: d.polygon([(c, cy - 0.1 * R), (c + 0.42 * R, cy + 0.95 * R), (c - 0.42 * R, cy + 0.95 * R)], fill=(120, 60, 30, 255)))
    lay = Image.new("RGBA", img.size, NONE); ld = ImageDraw.Draw(lay)
    for s in (-1, 1):
        ld.line([(c + s * 1.2 * R, cy + 0.9 * R), (c + s * 1.45 * R, cy + 1.05 * R)], fill=OUT, width=max(2, lw // 2))
    img.alpha_composite(lay)
    shape(img, ((255, 255, 255), (230, 230, 240), (170, 170, 190)), lw // 2, lambda md: md.rectangle([c - 0.03 * R, cy - 1.45 * R, c + 0.03 * R, cy - 1.1 * R], fill=255))
    shape(img, ((210, 255, 220), (60, 200, 120), (20, 130, 60)), lw // 2, lambda md: md.polygon([(c + 0.03 * R, cy - 1.45 * R), (c + 0.4 * R, cy - 1.35 * R), (c + 0.03 * R, cy - 1.24 * R)], fill=255))


def make_sprite(level):
    _, _, r = LEVELS[level]
    margin = 1.7 if level >= 4 else 1.6
    side = int(2 * r * margin) * SS
    img = Image.new("RGBA", (side, side), NONE)
    c = side / 2
    R = r * SS
    lw = max(3, int(0.07 * R))
    if level == 0:  # guimauve
        shape(img, MALLOW, lw, lambda md: RR(md, c - 0.95 * R, c - 0.85 * R, c + 0.95 * R, c + 0.85 * R, 0.4 * R))
        shine(img, c, c, R)
        draw_face(img, c, c + 0.05 * R, 0.7 * R, "happy")
    elif level == 1:  # allumette : grosse tête rouge + bâtonnet
        shape(img, WOOD, lw, lambda md: RR(md, c - 0.22 * R, c, c + 0.22 * R, c + 1.35 * R, 0.1 * R))
        shape(img, REDH, lw, lambda md: E(md, c, c - 0.2 * R, 0.85 * R, 0.85 * R))
        shine(img, c, c - 0.2 * R, 0.9 * R)
        draw_face(img, c, c - 0.15 * R, 0.6 * R, "happy")
    elif level == 2:  # lampe torche couchée + faisceau
        beam = Image.new("RGBA", img.size, NONE)
        ImageDraw.Draw(beam).polygon([(c + 0.6 * R, c - 0.45 * R), (c + 1.5 * R, c - 0.95 * R), (c + 1.5 * R, c + 0.95 * R), (c + 0.6 * R, c + 0.45 * R)], fill=(255, 240, 120, 150))
        img.alpha_composite(beam.filter(ImageFilter.GaussianBlur(R * 0.05)))
        shape(img, TORCH, lw, lambda md: RR(md, c - 1.2 * R, c - 0.42 * R, c + 0.3 * R, c + 0.42 * R, 0.2 * R))
        shape(img, TORCH, lw, lambda md: md.polygon([(c + 0.2 * R, c - 0.45 * R), (c + 0.7 * R, c - 0.7 * R), (c + 0.7 * R, c + 0.7 * R), (c + 0.2 * R, c + 0.45 * R)], fill=255))
        shape(img, LIGHT, lw // 2, lambda md: E(md, c + 0.72 * R, c, 0.14 * R, 0.62 * R))
        shape(img, POCK, lw // 2, lambda md: RR(md, c - 0.55 * R, c - 0.6 * R, c - 0.25 * R, c - 0.4 * R, 0.06 * R))
        draw_face(img, c - 0.45 * R, c + 0.05 * R, 0.45 * R, "happy")
    elif level == 3:  # sac à dos
        lay = Image.new("RGBA", img.size, NONE)
        ImageDraw.Draw(lay).arc([c - 0.4 * R, c - 1.25 * R, c + 0.4 * R, c - 0.5 * R], 180, 360, fill=OUT, width=int(0.09 * R))
        img.alpha_composite(lay)
        shape(img, BAG, lw, lambda md: RR(md, c - 0.9 * R, c - 0.9 * R, c + 0.9 * R, c + 1.0 * R, 0.4 * R))
        shape(img, BAG, lw, lambda md: md.pieslice([c - 0.9 * R, c - 1.0 * R, c + 0.9 * R, c - 0.1 * R], 180, 360, fill=255))
        shape(img, POCK, lw, lambda md: RR(md, c - 0.6 * R, c + 0.35 * R, c + 0.6 * R, c + 0.9 * R, 0.15 * R))
        shape(img, ((200, 120, 255), (140, 70, 220), (80, 30, 160)), lw // 2, lambda md: RR(md, c + 0.75 * R, c - 0.9 * R, c + 1.05 * R, c - 0.1 * R, 0.1 * R))
        shine(img, c, c, R)
        draw_face(img, c, c - 0.15 * R, 0.6 * R, "open")
    elif level == 4:  # tente orange
        tent(img, c, R, lw, TENT, c + 0.05 * R)
        draw_face(img, c, c + 0.0 * R, 0.4 * R, "happy")
    elif level == 5:  # feu de camp
        shape(img, LOG, lw, lambda md: md.polygon([(c - 1.15 * R, c + 0.55 * R), (c - 1.0 * R, c + 0.3 * R), (c + 1.15 * R, c + 0.95 * R), (c + 1.0 * R, c + 1.2 * R)], fill=255))
        shape(img, LOG, lw, lambda md: md.polygon([(c + 1.15 * R, c + 0.55 * R), (c + 1.0 * R, c + 0.3 * R), (c - 1.15 * R, c + 0.95 * R), (c - 1.0 * R, c + 1.2 * R)], fill=255))
        flame(img, c, c + 0.35 * R, 1.0 * R, lw)
        draw_face(img, c, c - 0.05 * R, 0.55 * R, "happy")
        lay = Image.new("RGBA", img.size, NONE); ld = ImageDraw.Draw(lay)
        for (x, y) in ((-0.9, -0.9), (0.95, -0.7), (0.6, -1.3)):
            ld.ellipse([c + x * R - 0.06 * R, c + y * R - 0.06 * R, c + x * R + 0.06 * R, c + y * R + 0.06 * R], fill=(255, 170, 40, 255))
        img.alpha_composite(lay)
    elif level == 6:  # camping-car
        shape(img, VAN, lw, lambda md: RR(md, c - 1.3 * R, c - 0.8 * R, c + 1.3 * R, c + 0.7 * R, 0.25 * R))
        shape(img, VAN, lw, lambda md: RR(md, c - 1.3 * R, c - 1.1 * R, c + 0.3 * R, c - 0.6 * R, 0.15 * R))
        m = shape(img, VANS, 0, lambda md: md.rectangle([c - 1.25 * R, c + 0.05 * R, c + 1.25 * R, c + 0.25 * R], fill=255))
        shape(img, WIN, lw // 2, lambda md: RR(md, c + 0.55 * R, c - 0.6 * R, c + 1.15 * R, c - 0.1 * R, 0.08 * R))
        shape(img, WIN, lw // 2, lambda md: RR(md, c - 1.1 * R, c - 0.55 * R, c - 0.7 * R, c - 0.15 * R, 0.08 * R))
        for x in (-0.75, 0.75):
            shape(img, TYRE, lw // 2, lambda md, x=x: E(md, c + x * R, c + 0.75 * R, 0.3 * R, 0.3 * R))
            shape(img, VAN, 0, lambda md, x=x: E(md, c + x * R, c + 0.75 * R, 0.12 * R, 0.12 * R))
        draw_face(img, c - 0.1 * R, c - 0.3 * R, 0.55 * R, "happy")
    elif level == 7:  # camping royal : tente dorée, halo, couronne
        g = Image.new("RGBA", img.size, NONE); gd = ImageDraw.Draw(g)
        cols = [(255, 230, 110, 210), (130, 210, 255, 200), (255, 150, 200, 200), (170, 240, 150, 190)]
        for k in range(16):
            a = k / 16 * 6.283
            gd.polygon([(c + 0.6 * R * math.cos(a - 0.1), c + 0.6 * R * math.sin(a - 0.1)), (c + 1.5 * R * math.cos(a), c + 1.5 * R * math.sin(a)),
                        (c + 0.6 * R * math.cos(a + 0.1), c + 0.6 * R * math.sin(a + 0.1))], fill=cols[k % 4])
        img.alpha_composite(g.filter(ImageFilter.GaussianBlur(R * 0.03)))
        tent(img, c, R * 0.95, lw, GOLDC, c + 0.1 * R)
        cy = c - 0.95 * R
        shape(img, ((255, 210, 230), (240, 70, 130), (170, 20, 80)), lw // 2, lambda md: md.polygon([(c - 0.4 * R, cy + 0.25 * R), (c - 0.4 * R, cy - 0.1 * R), (c - 0.2 * R, cy + 0.08 * R), (c, cy - 0.2 * R), (c + 0.2 * R, cy + 0.08 * R), (c + 0.4 * R, cy - 0.1 * R), (c + 0.4 * R, cy + 0.25 * R)], fill=255))
        draw_face(img, c, c + 0.05 * R, 0.45 * R, "happy")
        sparkles(img, c, R, ((-1.2, -0.9, 0.16), (1.25, -1.05, 0.14), (1.2, 0.9, 0.12), (-1.25, 0.8, 0.11)))
    return img.resize((side // SS, side // SS), Image.LANCZOS)


def make_bomb():
    """LES MOUSTIQUES ! : moustique rigolo qui fait bzzz (personnage inventé)."""
    R = BOMB_R * SS
    side = int(2 * BOMB_R * 1.8) * SS
    img = Image.new("RGBA", (side, side), NONE)
    c = side / 2
    lw = max(3, int(0.06 * R))
    def wing(md, sgn):
        th = sgn * 0.55
        pts = []
        for i in range(48):
            t = i / 48 * 2 * math.pi
            x, y = 0.32 * R * math.cos(t), 0.85 * R * math.sin(t)
            pts.append((c + sgn * 0.55 * R + x * math.cos(th) - y * math.sin(th), c - 0.95 * R + x * math.sin(th) + y * math.cos(th)))
        md.polygon(pts, fill=255)
    for sgn in (-1, 1):
        shape(img, WING, lw // 2, lambda md, sgn=sgn: wing(md, sgn))
    lay = Image.new("RGBA", img.size, NONE); ld = ImageDraw.Draw(lay)
    for s in (-1, 1):
        for k in (0.3, 0.6):
            ld.line([(c + s * 0.4 * R, c + k * R), (c + s * (0.8 + k) * R, c + (k + 0.75) * R)], fill=OUT, width=int(0.06 * R))
    img.alpha_composite(lay)
    shape(img, MOSQ, lw, lambda md: E(md, c, c, 0.85 * R, 0.8 * R))
    shine(img, c, c, 0.85 * R)
    draw_face(img, c, c - 0.05 * R, 0.6 * R, "open")
    shape(img, ((255, 200, 200), (230, 80, 90), (160, 30, 40)), lw // 2, lambda md: md.polygon([(c - 0.12 * R, c + 0.25 * R), (c + 0.12 * R, c + 0.25 * R), (c + 0.03 * R, c + 1.5 * R), (c - 0.03 * R, c + 1.5 * R)], fill=255))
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
    sheet = Image.new("RGBA", (W, H), (255, 218, 178, 255))
    x = 20
    for s in sprites:
        sheet.alpha_composite(s, (x, (H - s.height) // 2)); x += s.width + 40
    sheet.convert("RGB").save(os.path.join(os.path.dirname(os.path.abspath(__file__)), "sheet.png"))

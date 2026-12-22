"""FROMAGES MERGE (épisode 38) : miette → fondue royale + UNE SOURIS ! (rebondissement).
Tous les personnages sont inventés (aucune marque ni logo)."""
import math
from PIL import Image, ImageDraw, ImageFilter
from sprites_base import gradient_fill, draw_face, star

SS = 3
LEVELS = [
    ("MIETTE",         "Miette",          24),
    ("DÉ DE FROMAGE",  "Dé de fromage",   36),
    ("MOZZARELLA",     "Mozzarella",      50),
    ("CHÈVRE",         "Chèvre",          64),
    ("CAMEMBERT",      "Camembert",       80),
    ("EMMENTAL",       "Emmental",        98),
    ("MEULE",          "Meule",          120),
    ("FONDUE ROYALE",  "Fondue royale",  150),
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



CHEESE = ((255, 245, 170), (255, 215, 80), (220, 160, 30))
HOLE = (215, 150, 30, 255)
MOZZ = ((255, 255, 255), (245, 245, 238), (200, 200, 190))
GOAT = ((255, 255, 250), (240, 238, 228), (190, 185, 170))
CREAM = ((255, 250, 225), (250, 235, 190), (210, 190, 140))
WOOD = ((245, 210, 150), (215, 165, 95), (160, 110, 50))
RIND = ((255, 200, 120), (230, 150, 60), (175, 95, 25))
POT = ((255, 150, 140), (225, 55, 55), (150, 20, 30))
MOUSE = ((220, 220, 230), (170, 170, 185), (110, 110, 125))


def holes(img, m, lw, c, R, pts):
    inside(img, m, lw, lambda d: [d.ellipse([c + x * R - s * R, c + y * R - s * R, c + x * R + s * R, c + y * R + s * R], fill=HOLE) for x, y, s in pts])


def make_sprite(level):
    _, _, r = LEVELS[level]
    margin = 1.7 if level >= 4 else 1.6
    side = int(2 * r * margin) * SS
    img = Image.new("RGBA", (side, side), NONE)
    c = side / 2
    R = r * SS
    lw = max(3, int(0.07 * R))
    if level == 0:  # miette
        m = shape(img, CHEESE, lw, lambda md: md.polygon([(c - 0.9 * R, c + 0.7 * R), (c + 0.9 * R, c + 0.7 * R), (c + 0.55 * R, c - 0.85 * R), (c - 0.3 * R, c - 0.8 * R)], fill=255))
        holes(img, m, lw, c, R, ((0.5, 0.35, 0.1), (-0.55, 0.45, 0.08)))
        shine(img, c, c, 0.9 * R)
        draw_face(img, c, c + 0.05 * R, 0.6 * R, "happy")
    elif level == 1:  # dé
        m = shape(img, CHEESE, lw, lambda md: RR(md, c - 0.85 * R, c - 0.85 * R, c + 0.85 * R, c + 0.85 * R, 0.25 * R))
        holes(img, m, lw, c, R, ((-0.55, -0.55, 0.12), (0.6, 0.55, 0.1), (0.55, -0.6, 0.07), (-0.6, 0.6, 0.07)))
        shine(img, c, c, R)
        draw_face(img, c, c, 0.62 * R, "happy")
    elif level == 2:  # mozzarella
        shape(img, ((180, 230, 140), (90, 180, 70), (40, 120, 30)), lw // 2, lambda md: md.polygon([(c, c - 0.82 * R), (c + 0.45 * R, c - 1.15 * R), (c + 0.15 * R, c - 0.8 * R)], fill=255))
        shape(img, MOZZ, lw, lambda md: E(md, c, c + 0.05 * R, 0.92 * R, 0.88 * R))
        shine(img, c, c, R)
        draw_face(img, c, c, 0.62 * R, "happy")
    elif level == 3:  # bûche de chèvre
        m = shape(img, GOAT, lw, lambda md: RR(md, c - 1.0 * R, c - 0.55 * R, c + 1.0 * R, c + 0.6 * R, 0.5 * R))
        inside(img, m, lw, lambda d: [d.ellipse([c + x * R - 0.05 * R, c + y * R - 0.05 * R, c + x * R + 0.05 * R, c + y * R + 0.05 * R], fill=(205, 200, 185, 255)) for x, y in ((-0.75, -0.25), (-0.6, 0.3), (0.7, -0.3), (0.8, 0.25), (0.45, 0.4), (-0.35, -0.4))])
        shape(img, CREAM, lw // 2, lambda md: E(md, c + 0.85 * R, c + 0.02 * R, 0.17 * R, 0.5 * R))
        shine(img, c, c + 0.1 * R, 0.8 * R)
        draw_face(img, c - 0.05 * R, c, 0.55 * R, "happy")
    elif level == 4:  # camembert (boîte en bois)
        shape(img, WOOD, lw, lambda md: E(md, c, c, 0.98 * R, 0.98 * R))
        m = shape(img, CREAM, lw // 2, lambda md: E(md, c, c, 0.8 * R, 0.8 * R))
        shine(img, c, c, 0.8 * R)
        draw_face(img, c, c, 0.55 * R, "happy")
    elif level == 5:  # emmental (part)
        m = shape(img, CHEESE, lw, lambda md: md.polygon([(c - 1.0 * R, c + 0.75 * R), (c + 1.0 * R, c + 0.75 * R), (c + 0.85 * R, c - 0.85 * R)], fill=255))
        holes(img, m, lw, c, R, ((0.6, -0.35, 0.12), (-0.55, 0.5, 0.1), (0.75, 0.5, 0.09), (0.1, 0.55, 0.07), (0.55, 0.15, 0.06)))
        shine(img, c + 0.4 * R, c + 0.2 * R, 0.6 * R)
        draw_face(img, c + 0.25 * R, c + 0.25 * R, 0.5 * R, "happy")
    elif level == 6:  # meule
        shape(img, RIND, lw, lambda md: (RR(md, c - 1.0 * R, c - 0.35 * R, c + 1.0 * R, c + 0.6 * R, 0.1 * R), E(md, c, c + 0.6 * R, 1.0 * R, 0.35 * R)))
        m = shape(img, CHEESE, lw, lambda md: E(md, c, c - 0.35 * R, 1.0 * R, 0.45 * R))
        holes(img, m, lw, c, R, ((-0.55, -0.4, 0.08), (0.6, -0.3, 0.07), (0.2, -0.6, 0.06)))
        shine(img, c, c - 0.3 * R, 0.6 * R)
        draw_face(img, c, c + 0.3 * R, 0.55 * R, "happy")
    elif level == 7:  # fondue royale
        g = Image.new("RGBA", img.size, NONE); gd = ImageDraw.Draw(g)
        cols = [(255, 230, 110, 210), (255, 180, 200, 200), (190, 170, 255, 200), (255, 255, 255, 190)]
        for k in range(16):
            a = k / 16 * 6.283
            gd.polygon([(c + 0.6 * R * math.cos(a - 0.1), c + 0.6 * R * math.sin(a - 0.1)), (c + 1.5 * R * math.cos(a), c + 1.5 * R * math.sin(a)),
                        (c + 0.6 * R * math.cos(a + 0.1), c + 0.6 * R * math.sin(a + 0.1))], fill=cols[k % 4])
        img.alpha_composite(g.filter(ImageFilter.GaussianBlur(R * 0.03)))
        shape(img, POT, lw, lambda md: RR(md, c - 1.05 * R, c - 0.3 * R, c - 0.6 * R, c - 0.12 * R, 0.08 * R))
        shape(img, POT, lw, lambda md: md.chord([c - 0.9 * R, c - 0.85 * R, c + 0.9 * R, c + 0.95 * R], 0, 180, fill=255))
        def melt(md):
            E(md, c, c - 0.0 * R, 0.85 * R, 0.25 * R)
            for x in (-0.55, -0.1, 0.4):
                RR(md, c + x * R - 0.08 * R, c, c + x * R + 0.08 * R, c + 0.35 * R, 0.08 * R)
        shape(img, CHEESE, lw // 2, melt)
        d = ImageDraw.Draw(img)
        d.line([(c + 0.3 * R, c - 0.05 * R), (c + 0.85 * R, c - 0.9 * R)], fill=OUT, width=max(4, int(0.08 * R)))
        d.line([(c + 0.3 * R, c - 0.05 * R), (c + 0.85 * R, c - 0.9 * R)], fill=(200, 205, 215, 255), width=max(2, int(0.04 * R)))
        shape(img, ((255, 235, 190), (225, 175, 110), (170, 115, 55)), lw // 2, lambda md: E(md, c + 0.88 * R, c - 0.95 * R, 0.12 * R, 0.12 * R))
        shine(img, c, c + 0.5 * R, 0.6 * R)
        draw_face(img, c, c + 0.5 * R, 0.5 * R, "happy")
        crown(img, c - 0.15 * R, c - 0.45 * R, R, lw)
        sparkles(img, c, R, ((-1.2, -0.9, 0.16), (1.25, -0.2, 0.14), (1.2, 0.9, 0.12), (-1.25, 0.8, 0.11)))
    return img.resize((side // SS, side // SS), Image.LANCZOS)


def make_bomb():
    """UNE SOURIS ! : petite souris gourmande (personnage inventé)."""
    R = BOMB_R * SS
    side = int(2 * BOMB_R * 1.8) * SS
    img = Image.new("RGBA", (side, side), NONE)
    c = side / 2
    lw = max(3, int(0.06 * R))
    ears(img, c, c, R, lw, MOUSE, 0.75, -0.7, 0.45, (255, 190, 210, 255))
    shape(img, MOUSE, lw, lambda md: E(md, c, c + 0.1 * R, 0.85 * R, 0.8 * R))
    d = ImageDraw.Draw(img)
    for s in (-1, 1):
        for dy in (-0.06, 0.08):
            d.line([(c + s * 0.25 * R, c + 0.45 * R), (c + s * 1.2 * R, c + (0.4 + dy * 3) * R)], fill=OUT, width=max(2, int(0.03 * R)))
    shape(img, PINK, lw // 2, lambda md: E(md, c, c + 0.45 * R, 0.14 * R, 0.11 * R))
    shape(img, ((255, 255, 255), (250, 250, 250), (210, 210, 210)), lw // 3, lambda md: RR(md, c - 0.12 * R, c + 0.6 * R, c + 0.12 * R, c + 0.82 * R, 0.03 * R))
    shine(img, c, c + 0.1 * R, 0.8 * R)
    draw_face(img, c, c - 0.05 * R, 0.6 * R, "open")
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
    sheet = Image.new("RGBA", (W, H), (228, 214, 255, 255))
    x = 20
    for s in sprites:
        sheet.alpha_composite(s, (x, (H - s.height) // 2)); x += s.width + 40
    sheet.convert("RGB").save(os.path.join(os.path.dirname(os.path.abspath(__file__)), "sheet.png"))

"""GLACES MERGE (épisode 34) : pépite → glace royale + LA CANICULE ! (soleil).
Tous les personnages sont inventés (aucune marque ni logo)."""
import math
from PIL import Image, ImageDraw, ImageFilter
from sprites_base import gradient_fill, draw_face, star


SS = 3
LEVELS = [
    ("PÉPITE",           "Pépite",           24),
    ("BOULE DE GLACE",   "Boule de glace",   36),
    ("CORNET",           "Cornet",           50),
    ("BÂTONNET GLACÉ",   "Bâtonnet glacé",   64),
    ("MILK-SHAKE",       "Milk-shake",       80),
    ("COUPE GLACÉE",     "Coupe glacée",     98),
    ("CAMION DE GLACES", "Camion de glaces",120),
    ("GLACE ROYALE",     "Glace royale",    150),
]
BOMB_R = 50
OUT = (40, 35, 50, 255)
NONE = (0, 0, 0, 0)

BLUE = ((170, 215, 255), (60, 140, 240), (20, 70, 170))
WHITE = ((255, 255, 255), (245, 245, 250), (195, 195, 215))
PINK = ((255, 190, 200), (240, 70, 90), (170, 20, 45))
YEL = ((255, 240, 170), (255, 190, 40), (215, 120, 0))
GREEN = ((190, 250, 200), (80, 200, 120), (25, 130, 65))
RED = ((255, 170, 160), (235, 50, 50), (160, 15, 20))
WOOD = ((245, 205, 160), (200, 130, 70), (135, 75, 30))
STONE = ((235, 235, 245), (170, 170, 195), (110, 110, 135))
GOLD = ((255, 250, 200), (255, 205, 55), (210, 130, 0))
DARK = ((110, 110, 130), (50, 50, 65), (15, 15, 25))
GLASS = ((235, 250, 255), (190, 230, 250), (130, 180, 210))
PURPLE = ((230, 200, 255), (160, 90, 230), (95, 40, 160))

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




CHOC = ((190, 140, 110), (120, 70, 40), (65, 35, 15))
FRAISE = ((255, 220, 235), (255, 150, 190), (215, 80, 130))
VAN = ((255, 252, 235), (255, 238, 190), (225, 195, 130))
MENTHE = ((220, 255, 245), (120, 220, 200), (50, 160, 140))
BISC = ((255, 225, 165), (235, 180, 100), (175, 115, 45))
CREAM = ((255, 255, 255), (250, 248, 245), (215, 205, 200))
CHERRY = ((255, 170, 170), (230, 30, 50), (150, 10, 25))
SKY = ((200, 235, 255), (80, 170, 240), (30, 100, 190))


def scoop(img, cols, lw, x, y, rx, ry):
    """boule de glace avec bord coulant"""
    def f(md):
        md.chord([x - rx, y - ry, x + rx, y + ry], 180, 360, fill=255)
        n = 7
        for k in range(n):
            px = x - rx + 2 * rx * (k + 0.5) / n
            md.ellipse([px - rx / n * 1.15, y - ry * 0.15, px + rx / n * 1.15, y + ry * (0.28 if k % 2 else 0.15)], fill=255)
        md.rectangle([x - rx, y - ry * 0.1, x + rx, y + ry * 0.05], fill=255)
    return shape(img, cols, lw, f)


def sprinkles(img, m, lw, c, R, pts):
    cols = [(255, 90, 90, 255), (80, 170, 240, 255), (255, 210, 40, 255), (120, 220, 120, 255), (255, 255, 255, 255)]
    def p(d):
        for i, (x, y, a) in enumerate(pts):
            dx, dy = 0.09 * R * math.cos(a), 0.09 * R * math.sin(a)
            d.line([c + x * R - dx, c + y * R - dy, c + x * R + dx, c + y * R + dy], fill=cols[i % 5], width=int(0.06 * R))
    inside(img, m, lw, p)


def make_sprite(level):
    _, _, r = LEVELS[level]
    margin = 1.7 if level >= 4 else 1.6
    side = int(2 * r * margin) * SS
    img = Image.new("RGBA", (side, side), NONE)
    c = side / 2
    R = r * SS
    lw = max(3, int(0.07 * R))
    if level == 0:  # pépite de chocolat (goutte)
        m = shape(img, CHOC, lw, lambda md: E(md, c, c + 0.2 * R, 0.92 * R, 0.75 * R) or md.polygon([(c - 0.7 * R, c), (c + 0.7 * R, c), (c + 0.05 * R, c - 1.0 * R), (c - 0.05 * R, c - 1.0 * R)], fill=255))
        shine(img, c, c + 0.15 * R, R)
        draw_face(img, c, c + 0.25 * R, 0.6 * R, "happy")
    elif level == 1:  # boule fraise
        m = shape(img, FRAISE, lw, lambda md: E(md, c, c, 0.95 * R, 0.92 * R))
        sprinkles(img, m, lw, c, R, ((-0.5, -0.5, 0.5), (0.1, -0.7, 2.0), (0.55, -0.35, 1.0), (-0.65, 0.05, 2.5)))
        shine(img, c, c, R)
        draw_face(img, c, c + 0.2 * R, 0.55 * R, "happy")
    elif level == 2:  # cornet vanille
        m = shape(img, BISC, lw, lambda md: md.polygon([(c - 0.75 * R, c - 0.1 * R), (c + 0.75 * R, c - 0.1 * R), (c + 0.06 * R, c + 1.25 * R), (c - 0.06 * R, c + 1.25 * R)], fill=255))
        inside(img, m, lw, lambda d: [d.line([c + k * 0.3 * R - 0.6 * R, c - 0.1 * R, c + k * 0.3 * R + 0.2 * R, c + 1.1 * R], fill=(175, 115, 45, 200), width=int(0.05 * R)) for k in range(5)] + [d.line([c - k * 0.3 * R + 0.6 * R, c - 0.1 * R, c - k * 0.3 * R - 0.2 * R, c + 1.1 * R], fill=(175, 115, 45, 200), width=int(0.05 * R)) for k in range(5)])
        scoop(img, VAN, lw, c, c - 0.15 * R, 0.85 * R, 0.85 * R)
        shine(img, c, c - 0.25 * R, R)
        draw_face(img, c, c - 0.42 * R, 0.5 * R, "happy")
    elif level == 3:  # bâtonnet glacé menthe trempé chocolat
        shape(img, BISC, lw // 2, lambda md: RR(md, c - 0.14 * R, c + 0.5 * R, c + 0.14 * R, c + 1.3 * R, 0.1 * R))
        m = shape(img, MENTHE, lw, lambda md: RR(md, c - 0.62 * R, c - 1.05 * R, c + 0.62 * R, c + 0.75 * R, 0.55 * R))
        inside(img, m, lw, lambda d: d.polygon([(c - 0.7 * R, c - 1.1 * R), (c + 0.7 * R, c - 1.1 * R), (c + 0.7 * R, c - 0.55 * R)] + [(c + 0.7 * R - 1.4 * R * k / 8, c - 0.5 * R + (0.12 * R if k % 2 else 0)) for k in range(9)], fill=(120, 70, 40, 255)))
        shine(img, c + 0.1 * R, c - 0.1 * R, R * 0.8)
        draw_face(img, c, c + 0.1 * R, 0.5 * R, "happy")
    elif level == 4:  # milk-shake
        shape(img, CHERRY, lw // 2, lambda md: md.polygon([(c + 0.15 * R, c - 0.6 * R), (c + 0.55 * R, c - 1.35 * R), (c + 0.68 * R, c - 1.28 * R), (c + 0.3 * R, c - 0.55 * R)], fill=255))
        shape(img, CREAM, lw, lambda md: [E(md, c + x * R, c - 0.6 * R - h * R, 0.38 * R, 0.3 * R) for x, h in ((-0.4, 0), (0.05, 0.12), (0.45, 0), (-0.15, 0.32), (0.2, 0.3))])
        shape(img, CHERRY, lw // 2, lambda md: E(md, c, c - 1.05 * R, 0.17 * R, 0.17 * R))
        m = shape(img, FRAISE, lw, lambda md: md.polygon([(c - 0.82 * R, c - 0.55 * R), (c + 0.82 * R, c - 0.55 * R), (c + 0.55 * R, c + 1.0 * R), (c - 0.55 * R, c + 1.0 * R)], fill=255))
        inside(img, m, lw, lambda d: d.rectangle([c - R, c - 0.35 * R, c + R, c - 0.2 * R], fill=(255, 255, 255, 200)))
        shine(img, c, c + 0.15 * R, R * 0.8)
        draw_face(img, c, c + 0.25 * R, 0.5 * R, "happy")
    elif level == 5:  # coupe glacée
        shape(img, SKY, lw, lambda md: RR(md, c - 0.12 * R, c + 0.4 * R, c + 0.12 * R, c + 1.0 * R, 0.04 * R) or E(md, c, c + 1.0 * R, 0.5 * R, 0.13 * R))
        m = shape(img, SKY, lw, lambda md: md.chord([c - 1.0 * R, c - 0.5 * R, c + 1.0 * R, c + 0.6 * R], 0, 180, fill=255))
        scoop(img, CHOC, lw, c - 0.45 * R, c - 0.05 * R, 0.45 * R, 0.45 * R)
        scoop(img, MENTHE, lw, c + 0.45 * R, c - 0.05 * R, 0.45 * R, 0.45 * R)
        scoop(img, FRAISE, lw, c, c - 0.35 * R, 0.55 * R, 0.6 * R)
        shape(img, CREAM, lw // 2, lambda md: [E(md, c + x * R, c - 0.85 * R - h * R, 0.2 * R, 0.16 * R) for x, h in ((-0.18, 0), (0.18, 0), (0, 0.15))])
        shape(img, CHERRY, lw // 2, lambda md: E(md, c, c - 1.17 * R, 0.14 * R, 0.14 * R))
        shape(img, BISC, lw // 3, lambda md: md.polygon([(c + 0.55 * R, c - 0.6 * R), (c + 1.05 * R, c - 1.05 * R), (c + 1.12 * R, c - 0.95 * R), (c + 0.62 * R, c - 0.5 * R)], fill=255))
        draw_face(img, c, c + 0.25 * R, 0.5 * R, "happy")
    elif level == 6:  # camion de glaces
        shape(img, CREAM, lw, lambda md: RR(md, c - 1.05 * R, c - 0.65 * R, c + 0.45 * R, c + 0.55 * R, 0.12 * R))
        shape(img, SKY, lw, lambda md: RR(md, c + 0.4 * R, c - 0.3 * R, c + 1.05 * R, c + 0.55 * R, 0.15 * R))
        shape(img, ((235, 250, 255), (190, 230, 250), (130, 180, 210)), lw // 2, lambda md: RR(md, c + 0.55 * R, c - 0.18 * R, c + 0.92 * R, c + 0.12 * R, 0.06 * R))
        m = shape(img, FRAISE, lw // 2, lambda md: RR(md, c - 0.95 * R, c - 0.4 * R, c + 0.35 * R, c - 0.05 * R, 0.05 * R))
        shape(img, SKY, lw // 2, lambda md: RR(md, c - 1.05 * R, c + 0.3 * R, c + 1.05 * R, c + 0.55 * R, 0.08 * R))
        for x in (-0.6, 0.65):
            shape(img, DARK, lw, lambda md, x=x: E(md, c + x * R, c + 0.6 * R, 0.24 * R, 0.24 * R))
            shape(img, STONE, 0, lambda md, x=x: E(md, c + x * R, c + 0.6 * R, 0.1 * R, 0.1 * R))
        shape(img, BISC, lw // 2, lambda md: md.polygon([(c - 0.55 * R, c - 0.95 * R), (c - 0.15 * R, c - 0.95 * R), (c - 0.35 * R, c - 0.55 * R)], fill=255))
        scoop(img, FRAISE, lw // 2, c - 0.35 * R, c - 1.05 * R, 0.28 * R, 0.28 * R)
        draw_face(img, c - 0.3 * R, c + 0.05 * R, 0.5 * R, "happy")
    elif level == 7:  # glace royale (triple cornet couronné)
        g = Image.new("RGBA", img.size, NONE); gd = ImageDraw.Draw(g)
        cols = [(255, 230, 110, 210), (255, 180, 210, 200), (170, 240, 220, 200), (255, 255, 255, 190)]
        for k in range(16):
            a = k / 16 * 6.283
            gd.polygon([(c + 0.6 * R * math.cos(a - 0.1), c + 0.6 * R * math.sin(a - 0.1)), (c + 1.5 * R * math.cos(a), c + 1.5 * R * math.sin(a)),
                        (c + 0.6 * R * math.cos(a + 0.1), c + 0.6 * R * math.sin(a + 0.1))], fill=cols[k % 4])
        img.alpha_composite(g.filter(ImageFilter.GaussianBlur(R * 0.03)))
        m = shape(img, GOLD, lw, lambda md: md.polygon([(c - 0.6 * R, c + 0.2 * R), (c + 0.6 * R, c + 0.2 * R), (c + 0.05 * R, c + 1.3 * R), (c - 0.05 * R, c + 1.3 * R)], fill=255))
        inside(img, m, lw, lambda d: [d.line([c + k * 0.25 * R - 0.5 * R, c + 0.2 * R, c + k * 0.25 * R + 0.15 * R, c + 1.2 * R], fill=(210, 130, 0, 220), width=int(0.04 * R)) for k in range(5)])
        scoop(img, CHOC, lw, c, c + 0.15 * R, 0.7 * R, 0.5 * R)
        scoop(img, MENTHE, lw, c, c - 0.3 * R, 0.62 * R, 0.48 * R)
        m2 = scoop(img, FRAISE, lw, c, c - 0.72 * R, 0.55 * R, 0.5 * R)
        sprinkles(img, m2, lw, c, R, ((-0.3, -0.95, 0.5), (0.25, -1.0, 2.0), (0.0, -0.85, 1.2)))
        draw_face(img, c, c - 0.25 * R, 0.5 * R, "happy")
        cy = c - 1.32 * R
        shape(img, GOLD, lw // 2, lambda md: md.polygon([(c - 0.4 * R, cy + 0.22 * R), (c - 0.4 * R, cy - 0.15 * R), (c - 0.2 * R, cy + 0.05 * R), (c, cy - 0.25 * R), (c + 0.2 * R, cy + 0.05 * R), (c + 0.4 * R, cy - 0.15 * R), (c + 0.4 * R, cy + 0.22 * R)], fill=255))
        sparkles(img, c, R, ((-1.1, -0.9, 0.16), (1.15, -1.05, 0.14), (1.1, 0.8, 0.12), (-1.15, 0.7, 0.11)))
    return img.resize((side // SS, side // SS), Image.LANCZOS)


def make_bomb():
    """LA CANICULE ! : soleil farceur à lunettes (personnage inventé)."""
    R = BOMB_R * SS
    side = int(2 * BOMB_R * 1.8) * SS
    img = Image.new("RGBA", (side, side), NONE)
    c = side / 2
    lw = max(3, int(0.06 * R))
    def rays(md):
        for k in range(12):
            a = k / 12 * 6.283
            md.polygon([(c + 0.75 * R * math.cos(a - 0.2), c + 0.75 * R * math.sin(a - 0.2)), (c + 1.4 * R * math.cos(a), c + 1.4 * R * math.sin(a)), (c + 0.75 * R * math.cos(a + 0.2), c + 0.75 * R * math.sin(a + 0.2))], fill=255)
    shape(img, ((255, 210, 120), (255, 140, 30), (220, 80, 0)), lw, rays)
    shape(img, GOLD, lw, lambda md: E(md, c, c, 0.85 * R, 0.85 * R))
    d = ImageDraw.Draw(img)
    for s in (-1, 1):
        d.rounded_rectangle([c + s * 0.32 * R - 0.28 * R, c - 0.35 * R, c + s * 0.32 * R + 0.28 * R, c - 0.02 * R], radius=int(0.1 * R), fill=OUT)
        d.ellipse([c + s * 0.32 * R - 0.15 * R, c - 0.3 * R, c + s * 0.32 * R - 0.03 * R, c - 0.2 * R], fill=(255, 255, 255, 200))
    d.line([c - 0.1 * R, c - 0.25 * R, c + 0.1 * R, c - 0.25 * R], fill=OUT, width=int(0.06 * R))
    d.arc([c - 0.35 * R, c - 0.05 * R, c + 0.35 * R, c + 0.5 * R], 20, 160, fill=OUT, width=int(0.08 * R))
    blush = Image.new("RGBA", img.size, NONE)
    ImageDraw.Draw(blush).ellipse([c - 0.7 * R, c + 0.05 * R, c - 0.4 * R, c + 0.25 * R], fill=(255, 90, 60, 150))
    ImageDraw.Draw(blush).ellipse([c + 0.4 * R, c + 0.05 * R, c + 0.7 * R, c + 0.25 * R], fill=(255, 90, 60, 150))
    img.alpha_composite(blush.filter(ImageFilter.GaussianBlur(R * 0.04)))
    return img.resize((side // SS, side // SS), Image.LANCZOS)


def silhouette(img, col=(200, 70, 130, 255), glow=(255, 255, 255)):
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
    sheet = Image.new("RGBA", (W, H), (255, 212, 226, 255))
    x = 20
    for s in sprites:
        sheet.alpha_composite(s, (x, (H - s.height) // 2)); x += s.width + 40
    sheet.convert("RGB").save(os.path.join(os.path.dirname(os.path.abspath(__file__)), "sheet.png"))

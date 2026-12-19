"""PETIT-DÉJ MERGE (épisode 35) : céréale → pancake royal + UNE MOUCHE !
Tous les personnages sont inventés (aucune marque ni logo)."""
import math
from PIL import Image, ImageDraw, ImageFilter
from sprites_base import gradient_fill, draw_face, star, blob_points


SS = 3
LEVELS = [
    ("CÉRÉALE",          "Céréale",          24),
    ("MYRTILLE",         "Myrtille",         36),
    ("TARTINE",          "Tartine",          50),
    ("ŒUF AU PLAT",      "Œuf au plat",      64),
    ("CROISSANT",        "Croissant",        80),
    ("BOL DE CÉRÉALES",  "Bol de céréales",  98),
    ("THÉIÈRE",          "Théière",         120),
    ("PANCAKE ROYAL",    "Pancake royal",   150),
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





BISC = ((255, 225, 165), (235, 180, 100), (175, 115, 45))
CREAM = ((255, 255, 255), (250, 248, 245), (215, 205, 200))
BLUEB = ((170, 170, 240), (80, 80, 190), (35, 30, 110))
BREAD = ((255, 230, 180), (230, 170, 90), (160, 95, 35))
CRUMB = ((255, 250, 230), (250, 235, 200), (220, 195, 150))
YOLK = ((255, 245, 170), (255, 190, 30), (225, 120, 0))
CROI = ((255, 215, 140), (225, 145, 55), (150, 80, 20))
BOWL = ((255, 200, 200), (240, 100, 110), (170, 40, 55))
TEAP = ((200, 245, 230), (90, 195, 170), (30, 120, 105))
PANC = ((255, 225, 160), (230, 165, 80), (165, 100, 35))
SYRUP = ((255, 190, 100), (210, 110, 20), (140, 60, 5))
BUTTER = ((255, 250, 200), (255, 230, 120), (225, 185, 50))
JAM = ((255, 140, 160), (220, 40, 70), (140, 10, 35))


def make_sprite(level):
    _, _, r = LEVELS[level]
    margin = 1.7 if level >= 4 else 1.6
    side = int(2 * r * margin) * SS
    img = Image.new("RGBA", (side, side), NONE)
    c = side / 2
    R = r * SS
    lw = max(3, int(0.07 * R))
    if level == 0:  # céréale anneau
        m = shape(img, BISC, lw, lambda md: E(md, c, c, 0.95 * R, 0.9 * R))
        inside(img, m, lw, lambda d: [d.ellipse([c + x * R - 0.07 * R, c + y * R - 0.07 * R, c + x * R + 0.07 * R, c + y * R + 0.07 * R], fill=(200, 130, 60, 255)) for x, y in ((-0.55, -0.4), (0.5, -0.5), (0.6, 0.35), (-0.6, 0.4), (0.0, -0.7))])
        shine(img, c, c, R)
        draw_face(img, c, c + 0.12 * R, 0.6 * R, "happy")
    elif level == 1:  # myrtille
        m = shape(img, BLUEB, lw, lambda md: E(md, c, c + 0.05 * R, 0.95 * R, 0.9 * R))
        shape(img, ((150, 140, 210), (70, 60, 150), (30, 25, 90)), lw // 2, lambda md: md.polygon([(c + 0.3 * R * math.cos(k * 1.2566 - 1.57) * (1 if i % 2 == 0 else 0.45), c - 0.78 * R + 0.3 * R * math.sin(k * 1.2566 - 1.57) * (1 if i % 2 == 0 else 0.45)) for i, k in enumerate([j / 2 for j in range(10)])], fill=255))
        shine(img, c, c + 0.1 * R, R)
        draw_face(img, c, c + 0.22 * R, 0.55 * R, "happy")
    elif level == 2:  # tartine confiture
        def bread(md):
            E(md, c - 0.42 * R, c - 0.55 * R, 0.5 * R, 0.45 * R); E(md, c + 0.42 * R, c - 0.55 * R, 0.5 * R, 0.45 * R)
            RR(md, c - 0.88 * R, c - 0.6 * R, c + 0.88 * R, c + 0.95 * R, 0.2 * R)
        m = shape(img, BREAD, lw, bread)
        def jam(d):
            d.rounded_rectangle([c - 0.66 * R, c - 0.5 * R, c + 0.66 * R, c + 0.72 * R], radius=int(0.2 * R), fill=(255, 250, 235, 255))
            d.ellipse([c - 0.55 * R, c - 0.45 * R, c + 0.55 * R, c + 0.1 * R], fill=(225, 50, 80, 255))
            d.ellipse([c - 0.2 * R, c - 0.05 * R, c + 0.05 * R, c + 0.25 * R], fill=(225, 50, 80, 255))
        inside(img, m, lw, jam)
        draw_face(img, c, c + 0.38 * R, 0.55 * R, "happy")
    elif level == 3:  # œuf au plat
        m = shape(img, CREAM, lw, lambda md: md.polygon(blob_points(c, c, 1.0 * R, 0.85 * R, 7, wobble=0.12), fill=255))
        shape(img, YOLK, lw, lambda md: E(md, c, c, 0.48 * R, 0.46 * R))
        shine(img, c + 0.3 * R, c + 0.15 * R, R * 0.5)
        draw_face(img, c, c + 0.05 * R, 0.42 * R, "happy")
    elif level == 4:  # croissant
        def cro(md):
            for k, (x, y, rx, ry) in enumerate(((-0.82, 0.25, 0.28, 0.25), (-0.5, -0.05, 0.36, 0.38), (0.0, -0.22, 0.48, 0.5), (0.5, -0.05, 0.36, 0.38), (0.82, 0.25, 0.28, 0.25))):
                E(md, c + x * R, c + y * R, rx * R, ry * R)
        m = shape(img, CROI, lw, cro)
        inside(img, m, lw, lambda d: [d.arc([c + x * R - 0.5 * R, c - 0.9 * R, c + x * R + 0.5 * R, c + 0.5 * R], 60, 120, fill=(150, 80, 20, 220), width=int(0.05 * R)) for x in (-0.3, 0.3)])
        shine(img, c + 0.1 * R, c - 0.1 * R, R * 0.7)
        draw_face(img, c, c - 0.1 * R, 0.5 * R, "happy")
    elif level == 5:  # bol de céréales
        shape(img, CREAM, lw, lambda md: E(md, c, c - 0.2 * R, 0.95 * R, 0.3 * R))
        for i, (x, y) in enumerate(((-0.55, -0.25), (-0.2, -0.35), (0.2, -0.3), (0.55, -0.22), (0.0, -0.18), (-0.35, -0.15), (0.38, -0.12))):
            shape(img, BISC, lw // 3, lambda md, x=x, y=y: E(md, c + x * R, c + y * R, 0.14 * R, 0.1 * R))
        shape(img, BLUEB, lw // 3, lambda md: E(md, c + 0.1 * R, c - 0.42 * R, 0.1 * R, 0.1 * R))
        m = shape(img, BOWL, lw, lambda md: md.chord([c - 1.0 * R, c - 0.85 * R, c + 1.0 * R, c + 0.95 * R], 0, 180, fill=255))
        shape(img, BOWL, lw, lambda md: RR(md, c - 0.4 * R, c + 0.82 * R, c + 0.4 * R, c + 1.0 * R, 0.06 * R))
        inside(img, m, lw, lambda d: [d.ellipse([c + x * R - 0.08 * R, c + 0.62 * R - 0.08 * R, c + x * R + 0.08 * R, c + 0.62 * R + 0.08 * R], fill=(255, 255, 255, 230)) for x in (-0.6, -0.2, 0.2, 0.6)])
        draw_face(img, c, c + 0.32 * R, 0.5 * R, "happy")
    elif level == 6:  # théière
        shape(img, TEAP, lw, lambda md: md.polygon([(c + 0.6 * R, c + 0.1 * R), (c + 1.15 * R, c - 0.45 * R), (c + 1.25 * R, c - 0.35 * R), (c + 0.75 * R, c + 0.4 * R)], fill=255))
        def handle(md):
            md.ellipse([c - 1.15 * R, c - 0.35 * R, c - 0.45 * R, c + 0.45 * R], fill=255)
            md.ellipse([c - 0.98 * R, c - 0.18 * R, c - 0.62 * R, c + 0.28 * R], fill=0)
        shape(img, TEAP, lw, handle)
        m = shape(img, TEAP, lw, lambda md: E(md, c, c + 0.1 * R, 0.82 * R, 0.72 * R))
        inside(img, m, lw, lambda d: d.rectangle([c - R, c + 0.3 * R, c + R, c + 0.42 * R], fill=(255, 255, 255, 200)))
        shape(img, TEAP, lw, lambda md: E(md, c, c - 0.6 * R, 0.5 * R, 0.16 * R))
        shape(img, YOLK, lw // 2, lambda md: E(md, c, c - 0.82 * R, 0.14 * R, 0.13 * R))
        shine(img, c, c + 0.1 * R, R * 0.8)
        draw_face(img, c, c + 0.05 * R, 0.5 * R, "happy")
    elif level == 7:  # pancake royal
        g = Image.new("RGBA", img.size, NONE); gd = ImageDraw.Draw(g)
        cols = [(255, 230, 110, 210), (255, 255, 255, 190), (255, 190, 120, 200)]
        for k in range(15):
            a = k / 15 * 6.283
            gd.polygon([(c + 0.6 * R * math.cos(a - 0.1), c + 0.6 * R * math.sin(a - 0.1)), (c + 1.5 * R * math.cos(a), c + 1.5 * R * math.sin(a)),
                        (c + 0.6 * R * math.cos(a + 0.1), c + 0.6 * R * math.sin(a + 0.1))], fill=cols[k % 3])
        img.alpha_composite(g.filter(ImageFilter.GaussianBlur(R * 0.03)))
        shape(img, STONE, lw, lambda md: E(md, c, c + 0.95 * R, 1.1 * R, 0.22 * R))
        for i, y in enumerate((0.75, 0.45, 0.15, -0.15)):
            shape(img, PANC, lw, lambda md, y=y: E(md, c, c + y * R, 0.95 * R, 0.24 * R))
        def syr(md):
            E(md, c, c - 0.28 * R, 0.85 * R, 0.18 * R)
            for x, l in ((-0.7, 0.35), (-0.45, 0.2), (0.5, 0.25), (0.75, 0.45)):
                RR(md, c + x * R - 0.08 * R, c - 0.3 * R, c + x * R + 0.08 * R, c - 0.15 * R + l * R, 0.08 * R)
        shape(img, SYRUP, lw // 2, syr)
        shape(img, BUTTER, lw // 2, lambda md: RR(md, c - 0.22 * R, c - 0.52 * R, c + 0.22 * R, c - 0.3 * R, 0.05 * R))
        draw_face(img, c, c + 0.33 * R, 0.55 * R, "happy")
        cy = c - 0.8 * R
        shape(img, GOLD, lw // 2, lambda md: md.polygon([(c - 0.4 * R, cy + 0.22 * R), (c - 0.4 * R, cy - 0.15 * R), (c - 0.2 * R, cy + 0.05 * R), (c, cy - 0.25 * R), (c + 0.2 * R, cy + 0.05 * R), (c + 0.4 * R, cy - 0.15 * R), (c + 0.4 * R, cy + 0.22 * R)], fill=255))
        sparkles(img, c, R, ((-1.1, -0.9, 0.16), (1.15, -1.05, 0.14), (1.1, 0.8, 0.12), (-1.15, 0.7, 0.11)))
    return img.resize((side // SS, side // SS), Image.LANCZOS)


def make_bomb():
    """UNE MOUCHE ! : mouche farceuse (personnage inventé)."""
    R = BOMB_R * SS
    side = int(2 * BOMB_R * 1.8) * SS
    img = Image.new("RGBA", (side, side), NONE)
    c = side / 2
    lw = max(3, int(0.06 * R))
    WING = ((245, 252, 255), (205, 230, 250), (150, 185, 215))
    shape(img, WING, lw, lambda md: E(md, c - 0.7 * R, c - 0.65 * R, 0.55 * R, 0.4 * R))
    shape(img, WING, lw, lambda md: E(md, c + 0.7 * R, c - 0.65 * R, 0.55 * R, 0.4 * R))
    d = ImageDraw.Draw(img)
    for s in (-1, 1):
        for k in range(3):
            y = c + (0.1 + 0.3 * k) * R
            d.line([c + s * 0.6 * R, y, c + s * 1.15 * R, y + 0.25 * R], fill=OUT, width=int(0.07 * R))
    m = shape(img, ((120, 200, 140), (40, 130, 80), (10, 70, 40)), lw, lambda md: E(md, c, c + 0.15 * R, 0.75 * R, 0.85 * R))
    for s in (-1, 1):
        shape(img, ((255, 150, 150), (220, 40, 40), (140, 10, 10)), lw, lambda md, s=s: E(md, c + s * 0.38 * R, c - 0.25 * R, 0.34 * R, 0.38 * R))
        d.ellipse([c + s * 0.38 * R - 0.16 * R, c - 0.42 * R, c + s * 0.38 * R - 0.02 * R, c - 0.28 * R], fill=(255, 255, 255, 220))
    d.arc([c - 0.3 * R, c + 0.15 * R, c + 0.3 * R, c + 0.6 * R], 20, 160, fill=OUT, width=int(0.08 * R))
    d.ellipse([c - 0.08 * R, c + 0.5 * R, c + 0.08 * R, c + 0.68 * R], fill=(255, 120, 150, 255))
    return img.resize((side // SS, side // SS), Image.LANCZOS)


def silhouette(img, col=(40, 110, 190, 255), glow=(255, 255, 255)):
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
    sheet = Image.new("RGBA", (W, H), (200, 232, 255, 255))
    x = 20
    for s in sprites:
        sheet.alpha_composite(s, (x, (H - s.height) // 2)); x += s.width + 40
    sheet.convert("RGB").save(os.path.join(os.path.dirname(os.path.abspath(__file__)), "sheet.png"))

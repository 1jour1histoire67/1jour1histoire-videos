"""BRICOLAGE MERGE (épisode 47) : clou → atelier royal + UN AIMANT ! (rebondissement).
Tous les personnages sont inventés (aucune marque ni logo)."""
import math
from PIL import Image, ImageDraw, ImageFilter
from sprites_base import gradient_fill, draw_face, star

SS = 3
LEVELS = [
    ("CLOU",            "Clou",             24),
    ("ÉCROU",           "Écrou",            36),
    ("MÈTRE",           "Mètre ruban",      50),
    ("MARTEAU",         "Marteau",          64),
    ("POT DE PEINTURE", "Pot de peinture",  80),
    ("PERCEUSE",        "Perceuse",         98),
    ("CAISSE À OUTILS", "Caisse à outils", 120),
    ("ATELIER ROYAL",   "Atelier royal",   150),
]
BOMB_R = 54
OUT = (35, 35, 45, 255)
NONE = (0, 0, 0, 0)

SUGAR = ((255, 255, 255), (240, 240, 250), (190, 195, 215))
STEEL = ((240, 245, 252), (180, 190, 210), (110, 120, 145))
PINK = ((255, 205, 225), (245, 120, 170), (180, 50, 105))
COFFEE = ((190, 130, 90), (120, 70, 40), (70, 35, 15))
TEAL = ((190, 245, 240), (60, 195, 190), (20, 125, 125))
SOUP = ((255, 225, 150), (250, 175, 60), (200, 110, 20))
GLASS = ((235, 250, 255), (185, 225, 245), (120, 175, 210))
SMOO = ((255, 190, 210), (240, 100, 140), (170, 40, 80))
VIOL = ((220, 205, 255), (150, 110, 235), (90, 55, 170))
BLACK = ((120, 120, 135), (65, 65, 80), (30, 30, 40))
EGGW = ((255, 255, 255), (250, 248, 240), (215, 210, 195))
YOLK = ((255, 240, 150), (255, 195, 40), (220, 130, 0))
ORANGE = ((255, 215, 160), (250, 145, 55), (190, 85, 15))
WIN = ((255, 240, 190), (255, 170, 70), (200, 90, 20))
RED = ((255, 160, 150), (235, 60, 50), (160, 25, 20))
GOLD = ((255, 250, 200), (255, 205, 55), (210, 130, 0))
RUBY = ((255, 170, 170), (230, 40, 70), (150, 10, 35))
TOAST = ((255, 230, 170), (225, 165, 85), (160, 100, 40))
CHROME = ((255, 255, 255), (200, 210, 225), (120, 130, 150))
WOOD = ((245, 205, 150), (205, 145, 80), (140, 90, 40))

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




def steam(img, c, y, R, n=3, lw=4):
    d = ImageDraw.Draw(img)
    for i in range(n):
        x0 = c + (i - (n - 1) / 2) * 0.32 * R
        pts = [(x0 + 0.07 * R * math.sin(t * 1.3), y - t * 0.09 * R) for t in range(0, 7)]
        d.line(pts, fill=(255, 255, 255, 230), width=lw, joint="curve")




PEA = ((255, 235, 190), (225, 180, 115), (165, 120, 60))
SEAL = ((200, 215, 235), (120, 140, 175), (70, 85, 120))
SKIN = ((255, 255, 255), (250, 245, 240), (215, 205, 200))
ELE = ((215, 215, 230), (160, 160, 185), (100, 100, 130))
BLUE = ((180, 215, 255), (60, 140, 235), (25, 80, 170))
GREEN = ((180, 245, 190), (60, 185, 100), (25, 120, 60))
PURP = ((230, 200, 255), (160, 90, 225), (100, 45, 165))
CREAM = ((255, 255, 255), (255, 250, 240), (230, 220, 205))
TIN = ((255, 225, 170), (225, 165, 90), (160, 105, 40))


def dot(img, x, y, r, cols, lw):
    shape(img, cols, lw, lambda md: E(md, x, y, r, r))


def hat(img, cx, by, w, h, cols, lw):
    shape(img, cols, lw, lambda md: md.polygon([(cx - w, by), (cx + w, by), (cx, by - h)], fill=255))
    dot(img, cx, by - h, 0.28 * w, GOLD, max(2, lw // 2))


def stripes_in(img, m, cols_rgba, width, angle=0.0):
    """Rayures verticales (couleur) découpées dans le masque m."""
    lay = Image.new("RGBA", img.size, NONE)
    d = ImageDraw.Draw(lay)
    W = img.size[0]
    k = 0
    x = -W
    while x < 2 * W:
        if k % 2 == 0:
            d.polygon([(x, 0), (x + width, 0), (x + width + angle * W, W), (x + angle * W, W)], fill=cols_rgba)
        x += width; k += 1
    lay.putalpha(Image.composite(lay.getchannel("A"), Image.new("L", img.size, 0), m.filter(ImageFilter.MinFilter(7))))
    img.alpha_composite(lay)



YEL = ((255, 245, 160), (255, 205, 40), (205, 140, 0))
SKY = ((190, 230, 255), (70, 160, 240), (25, 95, 180))
TEALP = ((180, 250, 235), (40, 200, 170), (10, 130, 110))


def make_sprite(level):
    _, _, r = LEVELS[level]
    margin = 1.7 if level >= 4 else 1.6
    side = int(2 * r * margin) * SS
    img = Image.new("RGBA", (side, side), NONE)
    c = side / 2
    R = r * SS
    lw = max(3, int(0.07 * R))
    if level == 0:  # clou (tête large, corps rond)
        shape(img, STEEL, lw, lambda md: md.polygon([(c - 0.32 * R, c + 0.2 * R), (c + 0.32 * R, c + 0.2 * R), (c, c + 1.0 * R)], fill=255))
        shape(img, STEEL, lw, lambda md: (E(md, c, c - 0.15 * R, 0.62 * R, 0.6 * R)))
        shape(img, CHROME, lw, lambda md: RR(md, c - 0.85 * R, c - 0.95 * R, c + 0.85 * R, c - 0.62 * R, 0.15 * R))
        shine(img, c, c - 0.1 * R, 0.6 * R)
        draw_face(img, c, c - 0.1 * R, 0.5 * R, "happy")
    elif level == 1:  # écrou hexagonal
        pts = [(c + 0.97 * R * math.cos(math.radians(30 + 60 * k)), c + 0.97 * R * math.sin(math.radians(30 + 60 * k))) for k in range(6)]
        shape(img, CHROME, lw, lambda md: md.polygon(pts, fill=255))
        d = ImageDraw.Draw(img)
        d.ellipse([c - 0.22 * R, c - 0.72 * R, c + 0.22 * R, c - 0.42 * R], fill=(120, 130, 150, 255), outline=OUT, width=max(2, lw // 2))
        shine(img, c, c, 0.9 * R)
        draw_face(img, c, c + 0.15 * R, 0.55 * R, "happy")
    elif level == 2:  # mètre ruban (boîtier jaune + languette)
        shape(img, STEEL, lw // 2, lambda md: md.rectangle([c + 0.6 * R, c + 0.55 * R, c + 1.2 * R, c + 0.8 * R], fill=255))
        shape(img, YEL, lw, lambda md: RR(md, c - 0.95 * R, c - 0.95 * R, c + 0.85 * R, c + 0.9 * R, 0.4 * R))
        dot(img, c - 0.05 * R, c - 0.05 * R, 0.55 * R, BLACK, lw // 2)
        dot(img, c - 0.05 * R, c - 0.05 * R, 0.45 * R, YEL, 0)
        shine(img, c, c, 0.9 * R)
        draw_face(img, c - 0.05 * R, c, 0.42 * R, "happy")
    elif level == 3:  # marteau
        shape(img, WOOD, lw, lambda md: RR(md, c - 0.17 * R, c - 0.3 * R, c + 0.17 * R, c + 1.0 * R, 0.15 * R))
        shape(img, STEEL, lw, lambda md: (RR(md, c - 0.95 * R, c - 0.9 * R, c + 0.75 * R, c - 0.15 * R, 0.12 * R), md.polygon([(c + 0.7 * R, c - 0.85 * R), (c + 1.0 * R, c - 1.0 * R), (c + 0.7 * R, c - 0.4 * R)], fill=255)))
        shine(img, c - 0.1 * R, c - 0.3 * R, 0.6 * R)
        draw_face(img, c - 0.1 * R, c - 0.52 * R, 0.42 * R, "happy")
    elif level == 4:  # pot de peinture bleu qui déborde
        shape(img, STEEL, lw, lambda md: RR(md, c - 0.75 * R, c - 0.55 * R, c + 0.75 * R, c + 0.9 * R, 0.12 * R))
        shape(img, SKY, lw, lambda md: (RR(md, c - 0.8 * R, c - 0.75 * R, c + 0.8 * R, c - 0.4 * R, 0.17 * R), E(md, c - 0.45 * R, c - 0.3 * R, 0.14 * R, 0.25 * R), E(md, c + 0.35 * R, c - 0.25 * R, 0.12 * R, 0.3 * R)))
        d = ImageDraw.Draw(img)
        d.arc([c - 0.7 * R, c - 1.3 * R, c + 0.7 * R, c - 0.1 * R], 200, 340, fill=OUT, width=max(3, lw // 2))
        dot(img, c, c + 0.35 * R, 0.45 * R, SKIN, lw // 2)
        draw_face(img, c, c + 0.33 * R, 0.4 * R, "happy")
    elif level == 5:  # perceuse
        shape(img, STEEL, lw // 2, lambda md: md.polygon([(c + 0.7 * R, c - 0.55 * R), (c + 1.25 * R, c - 0.45 * R), (c + 0.7 * R, c - 0.3 * R)], fill=255))
        shape(img, BLACK, lw, lambda md: RR(md, c - 0.2 * R, c - 0.1 * R, c + 0.25 * R, c + 0.85 * R, 0.12 * R))
        shape(img, BLACK, lw, lambda md: RR(md, c - 0.4 * R, c + 0.7 * R, c + 0.45 * R, c + 1.0 * R, 0.1 * R))
        shape(img, TEALP, lw, lambda md: RR(md, c - 0.95 * R, c - 0.85 * R, c + 0.75 * R, c + 0.05 * R, 0.4 * R))
        shine(img, c - 0.1 * R, c - 0.4 * R, 0.6 * R)
        draw_face(img, c - 0.15 * R, c - 0.42 * R, 0.45 * R, "happy")
    elif level == 6:  # caisse à outils rouge
        d0 = ImageDraw.Draw(img)
        d0.arc([c - 0.45 * R, c - 1.0 * R, c + 0.45 * R, c - 0.2 * R], 180, 360, fill=OUT, width=max(5, lw + 2))
        shape(img, RED, lw, lambda md: RR(md, c - 0.95 * R, c - 0.5 * R, c + 0.95 * R, c + 0.8 * R, 0.15 * R))
        d = ImageDraw.Draw(img)
        d.line([(c - 0.95 * R, c - 0.15 * R), (c + 0.95 * R, c - 0.15 * R)], fill=OUT, width=lw)
        dot(img, c, c - 0.15 * R, 0.1 * R, GOLD, lw // 2)
        shine(img, c, c + 0.1 * R, 0.85 * R)
        draw_face(img, c, c + 0.3 * R, 0.5 * R, "happy")
    elif level == 7:  # atelier royal (cabane en bois + porte)
        shape(img, RED, lw, lambda md: md.polygon([(c - 1.0 * R, c - 0.1 * R), (c, c - 0.85 * R), (c + 1.0 * R, c - 0.1 * R)], fill=255))
        shape(img, WOOD, lw, lambda md: RR(md, c - 0.82 * R, c - 0.15 * R, c + 0.82 * R, c + 0.92 * R, 0.08 * R))
        d = ImageDraw.Draw(img)
        for k in range(1, 5):
            y = c - 0.15 * R + k * 0.21 * R
            d.line([(c - 0.8 * R, y), (c + 0.8 * R, y)], fill=(150, 95, 45, 255), width=max(2, lw // 3))
        shape(img, STEEL, lw // 2, lambda md: (md.polygon([(c + 0.45 * R, c + 0.15 * R), (c + 0.62 * R, c + 0.15 * R), (c + 0.62 * R, c + 0.7 * R), (c + 0.45 * R, c + 0.7 * R)], fill=255)))
        dot(img, c - 0.12 * R, c + 0.35 * R, 0.48 * R, SKIN, lw // 2)
        shine(img, c, c + 0.3 * R, 0.8 * R)
        draw_face(img, c - 0.12 * R, c + 0.33 * R, 0.42 * R, "happy")
        crown(img, c, c - 0.95 * R, R * 0.75, lw)
        sparkles(img, c, R, ((-1.3, -1.15, 0.16), (1.3, -1.2, 0.14), (1.25, 0.9, 0.12), (-1.25, 0.85, 0.11)))
    return img.resize((side // SS, side // SS), Image.LANCZOS)


def make_bomb():
    """UN AIMANT ! : aimant en fer à cheval qui attire tout (personnage inventé)."""
    R = BOMB_R * SS
    side = int(2 * BOMB_R * 1.8) * SS
    img = Image.new("RGBA", (side, side), NONE)
    c = side / 2
    lw = max(3, int(0.06 * R))
    def U(md):
        md.pieslice([c - 0.95 * R, c - 0.95 * R, c + 0.95 * R, c + 0.95 * R], 180, 360, fill=255)
        md.rectangle([c - 0.95 * R, c - 0.02 * R, c - 0.4 * R, c + 0.55 * R], fill=255)
        md.rectangle([c + 0.4 * R, c - 0.02 * R, c + 0.95 * R, c + 0.55 * R], fill=255)
    m = shape(img, RED, lw, U)
    d = ImageDraw.Draw(img)
    d.pieslice([c - 0.4 * R, c - 0.4 * R, c + 0.4 * R, c + 0.4 * R], 180, 360, fill=NONE)
    hole = Image.new("L", img.size, 0); ImageDraw.Draw(hole).pieslice([c - 0.4 * R, c - 0.4 * R, c + 0.4 * R, c + 0.4 * R], 180, 360, fill=255)
    ImageDraw.Draw(hole).rectangle([c - 0.4 * R, c, c + 0.4 * R, c + 0.6 * R], fill=255)
    img.putalpha(Image.composite(Image.new("L", img.size, 0), img.getchannel("A"), hole.filter(ImageFilter.MaxFilter(1))))
    d = ImageDraw.Draw(img)
    d.arc([c - 0.4 * R, c - 0.4 * R, c + 0.4 * R, c + 0.4 * R], 180, 360, fill=OUT, width=lw)
    d.line([(c - 0.4 * R, c), (c - 0.4 * R, c + 0.55 * R)], fill=OUT, width=lw)
    d.line([(c + 0.4 * R, c), (c + 0.4 * R, c + 0.55 * R)], fill=OUT, width=lw)
    shape(img, CHROME, lw, lambda md: (md.rectangle([c - 0.95 * R, c + 0.5 * R, c - 0.4 * R, c + 0.9 * R], fill=255), md.rectangle([c + 0.4 * R, c + 0.5 * R, c + 0.95 * R, c + 0.9 * R], fill=255)))
    for sx in (-1, 1):
        for k in range(3):
            a = math.radians(-60 - k * 30) if sx > 0 else math.radians(-120 + k * 30)
            x0 = c + sx * 0.0 + 1.1 * R * math.cos(a); y0 = c + 1.1 * R * math.sin(a)
    for (x, y) in ((-1.15, 1.0), (1.15, 1.0)):
        d.arc([c + (x - 0.25) * R, c + (y - 0.25) * R, c + (x + 0.25) * R, c + (y + 0.25) * R], 200, 340, fill=(255, 255, 255, 255), width=max(3, lw // 2))
    draw_face(img, c, c - 0.66 * R, 0.4 * R, "open")
    return img.resize((side // SS, side // SS), Image.LANCZOS)


def silhouette(img, col=(200, 110, 30, 255), glow=(255, 255, 255)):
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
    sheet = Image.new("RGBA", (W, H), (255, 240, 170, 255))
    x = 20
    for s in sprites:
        sheet.alpha_composite(s, (x, (H - s.height) // 2)); x += s.width + 40
    sheet.convert("RGB").save(os.path.join(os.path.dirname(os.path.abspath(__file__)), "sheet.png"))

"""BOULANGERIE MERGE (épisode 49) : grain de blé → galette royale + UN PIGEON ! (rebondissement).
Tous les personnages sont inventés (aucune marque ni logo)."""
import math
from PIL import Image, ImageDraw, ImageFilter
from sprites_base import gradient_fill, draw_face, star

SS = 3
LEVELS = [
    ("GRAIN DE BLÉ",    "Grain de blé",     24),
    ("SAC DE FARINE",   "Sac de farine",    36),
    ("PAIN AU LAIT",    "Pain au lait",     50),
    ("BAGUETTE",        "Baguette",         64),
    ("BRIOCHE",         "Brioche",          80),
    ("PAIN DE CAMPAGNE","Pain de campagne", 98),
    ("FOUR À PAIN",     "Four à pain",     120),
    ("GALETTE ROYALE",  "Galette royale",  150),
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



MINT = ((200, 255, 225), (70, 215, 150), (20, 140, 90))



CRUST = ((255, 225, 160), (225, 150, 60), (150, 80, 20))
DARKCRUST = ((240, 185, 110), (190, 110, 40), (120, 60, 15))
WHEAT = ((255, 240, 170), (240, 195, 80), (185, 130, 30))
FLOUR = ((255, 255, 255), (245, 240, 230), (205, 195, 180))
BRICK = ((255, 175, 140), (215, 95, 60), (140, 50, 30))
FIRE = ((255, 250, 180), (255, 170, 40), (230, 80, 20))
GREY = ((235, 235, 245), (170, 175, 195), (105, 110, 135))
PIGN = ((180, 240, 210), (70, 180, 150), (30, 110, 90))


def scores(img, pts, lw, col=(150, 80, 20, 255)):
    d = ImageDraw.Draw(img)
    for (a, b) in pts:
        d.line([a, b], fill=col, width=lw)


def make_sprite(level):
    _, _, r = LEVELS[level]
    margin = 1.7 if level >= 4 else 1.6
    side = int(2 * r * margin) * SS
    img = Image.new("RGBA", (side, side), NONE)
    c = side / 2
    R = r * SS
    lw = max(3, int(0.07 * R))
    if level == 0:  # grain de blé : ovale doré avec sillon
        shape(img, WHEAT, lw, lambda md: E(md, c, c, 0.75 * R, 0.95 * R))
        d = ImageDraw.Draw(img)
        d.line([(c, c - 0.8 * R), (c, c - 0.45 * R)], fill=(185, 130, 30, 255), width=max(2, lw // 2))
        shine(img, c, c, 0.85 * R)
        draw_face(img, c, c + 0.1 * R, 0.6 * R, "happy")
    elif level == 1:  # sac de farine avec ficelle
        shape(img, FLOUR, lw, lambda md: (RR(md, c - 0.8 * R, c - 0.45 * R, c + 0.8 * R, c + 0.95 * R, 0.3 * R), md.polygon([(c - 0.55 * R, c - 0.4 * R), (c - 0.35 * R, c - 0.95 * R), (c, c - 0.7 * R), (c + 0.35 * R, c - 0.95 * R), (c + 0.55 * R, c - 0.4 * R)], fill=255)))
        shape(img, RED, lw // 2, lambda md: RR(md, c - 0.6 * R, c - 0.52 * R, c + 0.6 * R, c - 0.36 * R, 0.06 * R))
        d = ImageDraw.Draw(img)
        for (x, y) in ((-0.45, 0.7), (0.5, 0.55), (0.3, 0.85)):
            d.ellipse([c + x * R - 0.05 * R, c + y * R - 0.05 * R, c + x * R + 0.05 * R, c + y * R + 0.05 * R], fill=(220, 210, 195, 255))
        draw_face(img, c, c + 0.25 * R, 0.55 * R, "happy")
    elif level == 2:  # pain au lait : ovale doré brillant avec petites fentes
        shape(img, CRUST, lw, lambda md: E(md, c, c, 1.0 * R, 0.72 * R))
        scores(img, [((c - 0.6 * R + i * 0.3 * R, c - 0.55 * R), (c - 0.5 * R + i * 0.3 * R, c - 0.35 * R)) for i in range(5)], max(2, lw // 2))
        shine(img, c, c + 0.05 * R, 0.9 * R)
        draw_face(img, c, c + 0.1 * R, 0.5 * R, "happy")
    elif level == 3:  # baguette en diagonale
        ang = math.radians(-35)
        L, Wd = 1.15 * R, 0.33 * R
        ux, uy = math.cos(ang), math.sin(ang)
        px, py = -uy, ux
        def bag(md):
            pts = []
            for k in range(60):
                t = -1 + 2 * k / 59
                w = Wd * math.sqrt(max(0.0, 1 - t ** 8))
                pts.append((c + ux * L * t + px * w, c + uy * L * t + py * w))
            for k in range(60):
                t = 1 - 2 * k / 59
                w = Wd * math.sqrt(max(0.0, 1 - t ** 8))
                pts.append((c + ux * L * t - px * w, c + uy * L * t - py * w))
            md.polygon(pts, fill=255)
        shape(img, CRUST, lw, bag)
        sc = []
        for t in (-0.65, -0.35, 0.35, 0.65):
            x, y = c + ux * L * t, c + uy * L * t
            sc.append(((x - ux * 0.14 * R - px * 0.18 * R, y - uy * 0.14 * R - py * 0.18 * R), (x + ux * 0.14 * R + px * 0.18 * R, y + uy * 0.14 * R + py * 0.18 * R)))
        scores(img, sc, max(3, lw // 2))
        draw_face(img, c, c + 0.02 * R, 0.42 * R, "happy")
    elif level == 4:  # brioche : 3 boules + tête
        shape(img, CRUST, lw, lambda md: (E(md, c - 0.5 * R, c + 0.35 * R, 0.5 * R, 0.5 * R), E(md, c + 0.5 * R, c + 0.35 * R, 0.5 * R, 0.5 * R), E(md, c, c + 0.2 * R, 0.6 * R, 0.6 * R)))
        shape(img, DARKCRUST, lw, lambda md: E(md, c, c - 0.6 * R, 0.32 * R, 0.3 * R))
        shine(img, c, c + 0.2 * R, 0.6 * R)
        d = ImageDraw.Draw(img)
        for (x, y) in ((-0.55, 0.05), (0.45, 0.0), (0.2, 0.7), (-0.3, 0.75), (0.7, 0.55)):
            d.ellipse([c + x * R - 0.045 * R, c + y * R - 0.03 * R, c + x * R + 0.045 * R, c + y * R + 0.03 * R], fill=(255, 255, 255, 255))
        draw_face(img, c, c + 0.28 * R, 0.45 * R, "happy")
    elif level == 5:  # pain de campagne : boule farinée, croix
        shape(img, DARKCRUST, lw, lambda md: E(md, c, c + 0.05 * R, 1.0 * R, 0.85 * R))
        fl = Image.new("RGBA", img.size, NONE)
        ImageDraw.Draw(fl).ellipse([c - 0.7 * R, c - 0.7 * R, c + 0.5 * R, c - 0.2 * R], fill=(255, 255, 255, 110))
        img.alpha_composite(fl.filter(ImageFilter.GaussianBlur(0.08 * R)))
        scores(img, [((c - 0.55 * R, c - 0.6 * R), (c + 0.55 * R, c - 0.2 * R)), ((c + 0.55 * R, c - 0.6 * R), (c - 0.55 * R, c - 0.2 * R))], max(4, lw // 2 + 2), (110, 55, 15, 255))
        draw_face(img, c, c + 0.3 * R, 0.5 * R, "happy")
    elif level == 6:  # four à pain en briques, feu dans la bouche
        m6 = shape(img, BRICK, lw, lambda md: (md.pieslice([c - 1.0 * R, c - 0.95 * R, c + 1.0 * R, c + 1.05 * R], 180, 360, fill=255), md.rectangle([c - 1.0 * R, c + 0.05 * R, c + 1.0 * R, c + 0.95 * R], fill=255)))
        shape(img, GREY, lw // 2, lambda md: RR(md, c + 0.35 * R, c - 1.15 * R, c + 0.6 * R, c - 0.6 * R, 0.04 * R))
        lay = Image.new("RGBA", img.size, NONE)
        d = ImageDraw.Draw(lay)
        for y in (-0.5, -0.15, 0.2, 0.55):
            d.line([(c - 0.95 * R, c + y * R), (c + 0.95 * R, c + y * R)], fill=(140, 50, 30, 160), width=max(2, lw // 3))
        lay.putalpha(Image.composite(lay.getchannel("A"), Image.new("L", img.size, 0), m6.filter(ImageFilter.MinFilter(9))))
        img.alpha_composite(lay)
        shape(img, BLACK, lw // 2, lambda md: md.pieslice([c - 0.5 * R, c + 0.2 * R, c + 0.5 * R, c + 1.2 * R], 180, 360, fill=255) or md.rectangle([c - 0.5 * R, c + 0.69 * R, c + 0.5 * R, c + 0.95 * R], fill=255))
        shape(img, FIRE, 0, lambda md: md.polygon([(c - 0.35 * R, c + 0.93 * R), (c - 0.2 * R, c + 0.55 * R), (c - 0.08 * R, c + 0.75 * R), (c, c + 0.42 * R), (c + 0.1 * R, c + 0.72 * R), (c + 0.22 * R, c + 0.55 * R), (c + 0.35 * R, c + 0.93 * R)], fill=255))
        draw_face(img, c, c - 0.35 * R, 0.5 * R, "happy")
        steam(img, c + 0.47 * R, c - 1.2 * R, R * 0.6, n=2, lw=max(3, lw // 2))
    elif level == 7:  # galette royale dorée avec couronne
        m = shape(img, GOLD, lw, lambda md: E(md, c, c + 0.15 * R, 1.05 * R, 0.72 * R))
        lay = Image.new("RGBA", img.size, NONE)
        d = ImageDraw.Draw(lay)
        for k in range(-6, 7):
            o = k * 0.3 * R
            d.line([(c + o - 1.2 * R, c - 1.0 * R), (c + o + 1.2 * R, c + 1.3 * R)], fill=(200, 120, 20, 150), width=max(2, lw // 3))
            d.line([(c + o + 1.2 * R, c - 1.0 * R), (c + o - 1.2 * R, c + 1.3 * R)], fill=(200, 120, 20, 150), width=max(2, lw // 3))
        lay.putalpha(Image.composite(lay.getchannel("A"), Image.new("L", img.size, 0), m.filter(ImageFilter.MinFilter(9))))
        img.alpha_composite(lay)
        shine(img, c, c + 0.15 * R, 0.9 * R)
        draw_face(img, c, c + 0.25 * R, 0.5 * R, "happy")
        crown(img, c, c - 0.78 * R, R * 0.9, lw)
        sparkles(img, c, R, ((-1.3, -1.0, 0.16), (1.3, -1.05, 0.14), (1.25, 1.05, 0.12), (-1.25, 1.0, 0.11)))
    return img.resize((side // SS, side // SS), Image.LANCZOS)


def make_bomb():
    """UN PIGEON ! : pigeon gourmand qui picore (personnage inventé)."""
    R = BOMB_R * SS
    side = int(2 * BOMB_R * 1.8) * SS
    img = Image.new("RGBA", (side, side), NONE)
    c = side / 2
    lw = max(3, int(0.06 * R))
    d0 = ImageDraw.Draw(img)
    for sx in (-0.3, 0.3):
        d0.line([(c + sx * R, c + 0.75 * R), (c + sx * R, c + 1.15 * R)], fill=(240, 120, 80, 255), width=max(5, lw + 2))
    shape(img, GREY, lw, lambda md: (E(md, c, c + 0.2 * R, 0.85 * R, 0.7 * R), E(md, c + 0.1 * R, c - 0.55 * R, 0.5 * R, 0.48 * R), md.polygon([(c - 0.7 * R, c + 0.2 * R), (c - 1.3 * R, c - 0.05 * R), (c - 1.2 * R, c + 0.5 * R)], fill=255)))
    shape(img, PIGN, lw // 2, lambda md: E(md, c + 0.12 * R, c - 0.15 * R, 0.42 * R, 0.13 * R))
    shape(img, ((200, 205, 220), (130, 135, 160), (80, 85, 110)), lw // 2, lambda md: md.polygon([(c - 0.55 * R, c + 0.05 * R), (c + 0.35 * R, c + 0.15 * R), (c - 0.1 * R, c + 0.6 * R), (c - 0.75 * R, c + 0.45 * R)], fill=255))
    shape(img, ORANGE, lw // 2, lambda md: md.polygon([(c + 0.55 * R, c - 0.62 * R), (c + 0.95 * R, c - 0.5 * R), (c + 0.55 * R, c - 0.4 * R)], fill=255))
    draw_face(img, c + 0.12 * R, c - 0.55 * R, 0.5 * R, "open")
    shape(img, CRUST, lw // 2, lambda md: E(md, c + 1.05 * R, c - 0.3 * R, 0.12 * R, 0.08 * R))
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
    sheet = Image.new("RGBA", (W, H), (215, 205, 255, 255))
    x = 20
    for s in sprites:
        sheet.alpha_composite(s, (x, (H - s.height) // 2)); x += s.width + 40
    sheet.convert("RGB").save(os.path.join(os.path.dirname(os.path.abspath(__file__)), "sheet.png"))

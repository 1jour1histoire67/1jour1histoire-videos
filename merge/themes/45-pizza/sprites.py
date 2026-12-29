"""PIZZA MERGE (épisode 45) : olive → pizza royale + UN ANANAS ! (rebondissement).
Tous les personnages sont inventés (aucune marque ni logo)."""
import math
from PIL import Image, ImageDraw, ImageFilter
from sprites_base import gradient_fill, draw_face, star

SS = 3
LEVELS = [
    ("OLIVE",        "Olive",          24),
    ("CHAMPIGNON",   "Champignon",     36),
    ("TOMATE",       "Tomate",         50),
    ("PART",         "Part de pizza",  64),
    ("CALZONE",      "Calzone",        80),
    ("PIZZA",        "Pizza",          98),
    ("PIZZA GÉANTE", "Pizza géante",  120),
    ("PIZZA ROYALE", "Pizza royale",  150),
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




OLV = ((200, 235, 140), (110, 170, 50), (55, 105, 20))
PIM = ((255, 150, 130), (230, 60, 40), (150, 20, 10))
CAP = ((255, 230, 205), (215, 160, 115), (150, 95, 55))
STEM = ((255, 255, 250), (245, 238, 225), (205, 192, 172))
TOM = ((255, 160, 140), (235, 55, 40), (160, 20, 15))
TOMIN = ((255, 200, 180), (245, 110, 90), (200, 60, 45))
CRUST = ((255, 225, 160), (230, 165, 75), (170, 105, 35))
SAUCE = ((255, 140, 110), (225, 60, 35), (160, 30, 15))
CHEESE = ((255, 250, 200), (255, 220, 110), (235, 170, 40))
PEPP = ((255, 140, 130), (205, 45, 40), (135, 20, 15))
BASIL = ((170, 240, 150), (60, 170, 70), (25, 105, 35))
PINE = ((255, 245, 160), (250, 200, 50), (205, 140, 10))
LEAF = ((180, 245, 160), (70, 180, 70), (30, 115, 40))
GOLDC = ((255, 245, 180), (250, 200, 70), (200, 135, 20))


def dot(img, x, y, r, cols, lw):
    shape(img, cols, lw, lambda md: E(md, x, y, r, r))


def pie(img, c, R, lw, crust=CRUST, n_pep=6, extra=False):
    shape(img, crust, lw, lambda md: E(md, c, c, 0.98 * R, 0.98 * R))
    shape(img, SAUCE, 0, lambda md: E(md, c, c, 0.82 * R, 0.82 * R))
    m = Image.new("L", img.size, 0)
    md = ImageDraw.Draw(m)
    import random
    rnd = random.Random(7)
    md.polygon([(c + 0.78 * R * (0.9 + 0.1 * rnd.random()) * math.cos(a / 24 * 2 * math.pi),
                 c + 0.78 * R * (0.9 + 0.1 * rnd.random()) * math.sin(a / 24 * 2 * math.pi)) for a in range(24)], fill=255)
    img.alpha_composite(gradient_fill(img.size, m, *CHEESE))
    pos = [(0.0, -0.5), (0.48, -0.18), (0.32, 0.42), (-0.32, 0.42), (-0.48, -0.18), (0.0, 0.05)][:n_pep]
    for (px, py) in pos:
        if (px, py) == (0.0, 0.05):
            continue
        dot(img, c + px * R, c + py * R, 0.14 * R, PEPP, max(2, lw // 2))
    if extra:
        d = ImageDraw.Draw(img)
        for k in range(4):
            a = k * math.pi / 4
            d.line([(c - 0.82 * R * math.cos(a), c - 0.82 * R * math.sin(a)), (c + 0.82 * R * math.cos(a), c + 0.82 * R * math.sin(a))], fill=(200, 130, 50, 200), width=max(2, lw // 2))
        for (bx, by) in ((-0.2, -0.65), (0.62, 0.15), (-0.62, 0.2), (0.15, 0.68)):
            shape(img, BASIL, max(2, lw // 2), lambda md, bx=bx, by=by: E(md, c + bx * R, c + by * R, 0.11 * R, 0.07 * R))
        for (ox, oy) in ((0.6, -0.45), (-0.6, -0.5), (0.55, 0.6), (-0.5, 0.65)):
            d.ellipse([c + ox * R - 0.07 * R, c + oy * R - 0.07 * R, c + ox * R + 0.07 * R, c + oy * R + 0.07 * R], outline=(40, 40, 45, 255), width=max(3, int(0.035 * R)))


def make_sprite(level):
    _, _, r = LEVELS[level]
    margin = 1.7 if level >= 4 else 1.6
    side = int(2 * r * margin) * SS
    img = Image.new("RGBA", (side, side), NONE)
    c = side / 2
    R = r * SS
    lw = max(3, int(0.07 * R))
    if level == 0:  # olive verte farcie
        shape(img, OLV, lw, lambda md: E(md, c, c + 0.05 * R, 0.82 * R, 0.95 * R))
        shape(img, PIM, lw // 2, lambda md: E(md, c, c - 0.62 * R, 0.22 * R, 0.16 * R))
        shine(img, c, c + 0.1 * R, 0.85 * R)
        draw_face(img, c, c + 0.2 * R, 0.6 * R, "happy")
    elif level == 1:  # champignon
        shape(img, STEM, lw, lambda md: RR(md, c - 0.4 * R, c - 0.1 * R, c + 0.4 * R, c + 0.95 * R, 0.3 * R))
        shape(img, CAP, lw, lambda md: md.chord([c - 0.98 * R, c - 0.95 * R, c + 0.98 * R, c + 0.55 * R], 180, 360, fill=255) or RR(md, c - 0.98 * R, c - 0.25 * R, c + 0.98 * R, c + 0.05 * R, 0.14 * R))
        d = ImageDraw.Draw(img)
        for (sx, sy, sr) in ((-0.45, -0.5, 0.1), (0.1, -0.7, 0.08), (0.5, -0.4, 0.09)):
            d.ellipse([c + (sx - sr) * R, c + (sy - sr) * R, c + (sx + sr) * R, c + (sy + sr) * R], fill=(255, 245, 230, 255))
        shine(img, c, c - 0.25 * R, 0.8 * R)
        draw_face(img, c, c + 0.45 * R, 0.42 * R, "happy")
    elif level == 2:  # rondelle de tomate
        shape(img, TOM, lw, lambda md: E(md, c, c, 0.97 * R, 0.97 * R))
        shape(img, TOMIN, 0, lambda md: E(md, c, c, 0.8 * R, 0.8 * R))
        d = ImageDraw.Draw(img)
        for k in range(6):
            a = k * math.pi / 3 + 0.5
            x, y = c + 0.55 * R * math.cos(a), c + 0.55 * R * math.sin(a)
            d.ellipse([x - 0.17 * R, y - 0.11 * R, x + 0.17 * R, y + 0.11 * R], fill=(255, 225, 150, 255))
            d.line([(c, c), (c + 0.8 * R * math.cos(a + 0.52), c + 0.8 * R * math.sin(a + 0.52))], fill=(235, 55, 40, 255), width=max(2, lw // 2))
        shape(img, TOM, 0, lambda md: E(md, c, c, 0.32 * R, 0.32 * R))
        shine(img, c, c, 0.9 * R)
        draw_face(img, c, c + 0.05 * R, 0.55 * R, "happy")
    elif level == 3:  # part de pizza (pointe en bas)
        top, bot = c - 0.82 * R, c + 1.0 * R
        shape(img, CHEESE, lw, lambda md: md.polygon([(c - 0.9 * R, top + 0.1 * R), (c + 0.9 * R, top + 0.1 * R), (c, bot)], fill=255))
        shape(img, CRUST, lw, lambda md: RR(md, c - 1.0 * R, top - 0.15 * R, c + 1.0 * R, top + 0.22 * R, 0.18 * R))
        for (px, py) in ((-0.42, -0.35), (0.42, -0.35), (0.05, 0.42)):
            dot(img, c + px * R, c + py * R, 0.15 * R, PEPP, max(2, lw // 2))
        shine(img, c, c, 0.8 * R)
        draw_face(img, c, c + 0.0 * R, 0.5 * R, "happy")
    elif level == 4:  # calzone (demi-lune dorée)
        shape(img, CRUST, lw, lambda md: md.chord([c - 1.0 * R, c - 0.85 * R, c + 1.0 * R, c + 1.05 * R], 180, 360, fill=255) or RR(md, c - 1.0 * R, c - 0.02 * R, c + 1.0 * R, c + 0.42 * R, 0.2 * R))
        d = ImageDraw.Draw(img)
        for k in range(9):
            x = c - 0.85 * R + k * 0.21 * R
            d.line([(x, c + 0.12 * R), (x + 0.06 * R, c + 0.36 * R)], fill=(170, 105, 35, 255), width=max(3, lw // 2))
        for (sx, sy) in ((-0.3, -0.55), (0.2, -0.65), (0.55, -0.35)):
            d.line([(c + sx * R, c + sy * R), (c + (sx + 0.1) * R, c + (sy + 0.04) * R)], fill=(170, 105, 35, 255), width=max(3, lw // 2))
        steam(img, c, c - 0.95 * R, R, 3, max(3, lw // 2))
        shine(img, c, c - 0.1 * R, 0.8 * R)
        draw_face(img, c, c - 0.2 * R, 0.5 * R, "happy")
    elif level == 5:  # pizza ronde
        pie(img, c, R, lw)
        shine(img, c, c, 0.9 * R)
        draw_face(img, c, c + 0.05 * R, 0.45 * R, "happy")
    elif level == 6:  # pizza géante garnie, coupée en 8
        pie(img, c, R, lw, extra=True)
        shine(img, c, c, 0.9 * R)
        draw_face(img, c, c + 0.0 * R, 0.42 * R, "happy")
    elif level == 7:  # pizza royale
        pie(img, c, R, lw, crust=GOLDC, extra=True)
        shine(img, c, c + 0.1 * R, 0.9 * R)
        draw_face(img, c, c + 0.1 * R, 0.42 * R, "happy")
        crown(img, c, c - 0.98 * R, R, lw)
        sparkles(img, c, R, ((-1.3, -1.15, 0.16), (1.3, -1.2, 0.14), (1.25, 0.9, 0.12), (-1.25, 0.85, 0.11)))
    return img.resize((side // SS, side // SS), Image.LANCZOS)


def make_bomb():
    """UN ANANAS ! : ananas rieur qui veut monter sur la pizza (personnage inventé)."""
    R = BOMB_R * SS
    side = int(2 * BOMB_R * 1.8) * SS
    img = Image.new("RGBA", (side, side), NONE)
    c = side / 2
    lw = max(3, int(0.06 * R))
    for (a, l) in ((-0.7, 0.75), (0.7, 0.75), (-0.3, 0.95), (0.3, 0.95), (0.0, 1.05)):
        tipx, tipy = c + math.sin(a) * l * R, c - 0.6 * R - math.cos(a) * l * R
        shape(img, LEAF, lw, lambda md, tipx=tipx, tipy=tipy, a=a: md.polygon([(c - 0.22 * R + a * 0.35 * R, c - 0.5 * R), (tipx, tipy), (c + 0.22 * R + a * 0.35 * R, c - 0.5 * R)], fill=255))
    m = shape(img, PINE, lw, lambda md: E(md, c, c + 0.15 * R, 0.72 * R, 0.9 * R))
    lat = Image.new("RGBA", img.size, NONE)
    d = ImageDraw.Draw(lat)
    for k in range(-6, 7):
        x = c + k * 0.26 * R
        d.line([(x - R, c - R), (x + R, c + 1.2 * R)], fill=(205, 140, 10, 255), width=max(3, lw // 2))
        d.line([(x + R, c - R), (x - R, c + 1.2 * R)], fill=(205, 140, 10, 255), width=max(3, lw // 2))
    lat.putalpha(Image.composite(lat.getchannel("A"), Image.new("L", img.size, 0), m.filter(ImageFilter.MinFilter(9))))
    img.alpha_composite(lat)
    shine(img, c, c + 0.15 * R, 0.7 * R)
    draw_face(img, c, c + 0.15 * R, 0.5 * R, "open")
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
    sheet = Image.new("RGBA", (W, H), (190, 225, 255, 255))
    x = 20
    for s in sprites:
        sheet.alpha_composite(s, (x, (H - s.height) // 2)); x += s.width + 40
    sheet.convert("RGB").save(os.path.join(os.path.dirname(os.path.abspath(__file__)), "sheet.png"))

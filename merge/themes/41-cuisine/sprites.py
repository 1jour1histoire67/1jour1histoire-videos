"""CUISINE MERGE (épisode 41) : morceau de sucre → marmite royale + UN GRILLE-PAIN ! (rebondissement).
Tous les personnages sont inventés (aucune marque ni logo)."""
import math
from PIL import Image, ImageDraw, ImageFilter
from sprites_base import gradient_fill, draw_face, star

SS = 3
LEVELS = [
    ("SUCRE",          "Sucre",          24),
    ("CUILLÈRE",       "Cuillère",       36),
    ("TASSE",          "Tasse",          50),
    ("BOL",            "Bol",            64),
    ("MIXEUR",         "Mixeur",         80),
    ("POÊLE",          "Poêle",          98),
    ("FOUR",           "Four",          120),
    ("MARMITE ROYALE", "Marmite royale", 150),
]
BOMB_R = 50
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


def make_sprite(level):
    _, _, r = LEVELS[level]
    margin = 1.7 if level >= 4 else 1.6
    side = int(2 * r * margin) * SS
    img = Image.new("RGBA", (side, side), NONE)
    c = side / 2
    R = r * SS
    lw = max(3, int(0.07 * R))
    if level == 0:  # morceau de sucre
        shape(img, SUGAR, lw, lambda md: RR(md, c - 0.85 * R, c - 0.85 * R, c + 0.85 * R, c + 0.85 * R, 0.22 * R))
        d = ImageDraw.Draw(img)
        for x, y in ((-0.55, -0.55), (0.5, -0.6), (0.6, 0.55), (-0.6, 0.5), (0.0, -0.7)):
            d.rectangle([c + x * R - 0.05 * R, c + y * R - 0.05 * R, c + x * R + 0.05 * R, c + y * R + 0.05 * R], fill=(200, 205, 225, 255))
        draw_face(img, c, c + 0.05 * R, 0.55 * R, "happy")
    elif level == 1:  # cuillère
        shape(img, STEEL, lw, lambda md: RR(md, c - 0.13 * R, c + 0.3 * R, c + 0.13 * R, c + 1.5 * R, 0.12 * R))
        shape(img, STEEL, lw, lambda md: E(md, c, c - 0.1 * R, 0.78 * R, 0.92 * R))
        shine(img, c, c - 0.1 * R, 0.8 * R)
        draw_face(img, c, c - 0.08 * R, 0.5 * R, "happy")
    elif level == 2:  # tasse
        shape(img, PINK, lw, lambda md: md.ellipse([c + 0.5 * R, c - 0.4 * R, c + 1.15 * R, c + 0.45 * R], fill=255) or md.ellipse([c + 0.68 * R, c - 0.2 * R, c + 0.98 * R, c + 0.25 * R], fill=0))
        shape(img, PINK, lw, lambda md: md.polygon([(c - 0.85 * R, c - 0.55 * R), (c + 0.85 * R, c - 0.55 * R), (c + 0.62 * R, c + 0.85 * R), (c - 0.62 * R, c + 0.85 * R)], fill=255))
        shape(img, COFFEE, lw // 2, lambda md: E(md, c, c - 0.55 * R, 0.82 * R, 0.17 * R))
        steam(img, c, c - 0.8 * R, R, 3, max(2, lw // 2))
        shine(img, c, c + 0.25 * R, 0.7 * R)
        draw_face(img, c, c + 0.2 * R, 0.45 * R, "happy")
    elif level == 3:  # bol de soupe
        shape(img, TEAL, lw, lambda md: md.chord([c - 1.0 * R, c - 0.85 * R, c + 1.0 * R, c + 0.95 * R], 0, 180, fill=255) or RR(md, c - 0.35 * R, c + 0.8 * R, c + 0.35 * R, c + 0.98 * R, 0.05 * R))
        shape(img, SOUP, lw // 2, lambda md: E(md, c, c + 0.05 * R, 0.97 * R, 0.2 * R))
        d = ImageDraw.Draw(img)
        for x in (-0.5, 0.1, 0.55):
            d.ellipse([c + x * R - 0.07 * R, c - 0.02 * R, c + x * R + 0.07 * R, c + 0.1 * R], fill=(120, 200, 80, 255))
        steam(img, c, c - 0.2 * R, R, 3, max(2, lw // 2))
        shine(img, c, c + 0.75 * R, 0.6 * R)
        draw_face(img, c, c + 0.5 * R, 0.45 * R, "happy")
    elif level == 4:  # mixeur
        shape(img, VIOL, lw, lambda md: RR(md, c - 0.7 * R, c + 0.55 * R, c + 0.7 * R, c + 1.05 * R, 0.15 * R))
        shape(img, GLASS, lw, lambda md: md.polygon([(c - 0.75 * R, c - 0.95 * R), (c + 0.75 * R, c - 0.95 * R), (c + 0.55 * R, c + 0.58 * R), (c - 0.55 * R, c + 0.58 * R)], fill=255))
        shape(img, SMOO, 0, lambda md: md.polygon([(c - 0.68 * R, c - 0.4 * R), (c + 0.68 * R, c - 0.4 * R), (c + 0.55 * R, c + 0.52 * R), (c - 0.55 * R, c + 0.52 * R)], fill=255))
        shape(img, VIOL, lw, lambda md: RR(md, c - 0.82 * R, c - 1.15 * R, c + 0.82 * R, c - 0.9 * R, 0.08 * R))
        d = ImageDraw.Draw(img)
        d.ellipse([c - 0.12 * R, c + 0.7 * R, c + 0.12 * R, c + 0.94 * R], fill=(255, 230, 90, 255), outline=OUT, width=max(2, lw // 3))
        shine(img, c, c - 0.3 * R, 0.8 * R)
        draw_face(img, c, c + 0.05 * R, 0.5 * R, "happy")
    elif level == 5:  # poêle avec œuf
        shape(img, WOOD, lw, lambda md: md.polygon([(c + 0.85 * R, c - 0.15 * R), (c + 1.55 * R, c - 0.42 * R), (c + 1.6 * R, c - 0.22 * R), (c + 0.88 * R, c + 0.12 * R)], fill=255))
        shape(img, BLACK, lw, lambda md: E(md, c, c, 0.98 * R, 0.98 * R))
        shape(img, EGGW, lw // 2, lambda md: md.polygon([(c + 0.75 * R * math.cos(a) * (1 + 0.1 * math.sin(5 * a)), c + 0.7 * R * math.sin(a) * (1 + 0.1 * math.sin(5 * a))) for a in [k / 40 * 6.283 for k in range(40)]], fill=255))
        shape(img, YOLK, lw // 2, lambda md: E(md, c, c - 0.25 * R, 0.3 * R, 0.27 * R))
        shine(img, c, c, 0.95 * R)
        draw_face(img, c, c + 0.2 * R, 0.5 * R, "happy")
    elif level == 6:  # four
        shape(img, ORANGE, lw, lambda md: RR(md, c - 0.95 * R, c - 0.9 * R, c + 0.95 * R, c + 0.95 * R, 0.18 * R))
        d = ImageDraw.Draw(img)
        for x in (-0.55, -0.2, 0.15):
            d.ellipse([c + x * R - 0.1 * R, c - 0.78 * R, c + x * R + 0.1 * R, c - 0.58 * R], fill=(255, 255, 255, 255), outline=OUT, width=max(2, lw // 3))
        shape(img, RED, lw // 2, lambda md: E(md, c + 0.62 * R, c - 0.68 * R, 0.12 * R, 0.12 * R))
        shape(img, WIN, lw, lambda md: RR(md, c - 0.72 * R, c - 0.4 * R, c + 0.72 * R, c + 0.78 * R, 0.12 * R))
        shape(img, STEEL, lw // 2, lambda md: RR(md, c - 0.5 * R, c - 0.52 * R, c + 0.5 * R, c - 0.42 * R, 0.04 * R))
        shine(img, c, c, 0.9 * R)
        draw_face(img, c, c + 0.15 * R, 0.5 * R, "happy")
    elif level == 7:  # marmite royale
        g = Image.new("RGBA", img.size, NONE); gd = ImageDraw.Draw(g)
        cols = [(255, 230, 110, 210), (150, 240, 190, 200), (255, 170, 120, 200), (255, 255, 255, 190)]
        for k in range(16):
            a = k / 16 * 6.283
            gd.polygon([(c + 0.6 * R * math.cos(a - 0.1), c + 0.6 * R * math.sin(a - 0.1)), (c + 1.5 * R * math.cos(a), c + 1.5 * R * math.sin(a)),
                        (c + 0.6 * R * math.cos(a + 0.1), c + 0.6 * R * math.sin(a + 0.1))], fill=cols[k % 4])
        img.alpha_composite(g.filter(ImageFilter.GaussianBlur(R * 0.03)))
        for s in (-1, 1):
            shape(img, GOLD, lw, lambda md, s=s: md.ellipse([c + s * 1.02 * R - 0.2 * R, c - 0.35 * R, c + s * 1.02 * R + 0.2 * R, c + 0.1 * R], fill=255) or md.ellipse([c + s * 1.02 * R - 0.09 * R, c - 0.24 * R, c + s * 1.02 * R + 0.09 * R, c - 0.01 * R], fill=0))
        shape(img, RED, lw, lambda md: md.chord([c - 0.98 * R, c - 1.0 * R, c + 0.98 * R, c + 0.98 * R], 0, 180, fill=255) or md.rectangle([c - 0.98 * R, c - 0.45 * R, c + 0.98 * R, c + 0.02 * R], fill=255))
        shape(img, ((190, 255, 180), (110, 215, 110), (50, 150, 50)), lw // 2, lambda md: E(md, c, c - 0.45 * R, 0.98 * R, 0.22 * R))
        d = ImageDraw.Draw(img)
        for x, y, col in ((-0.55, -0.48, (255, 140, 60)), (0.0, -0.4, (255, 230, 90)), (0.5, -0.5, (255, 140, 60)), (-0.2, -0.55, (240, 70, 80))):
            d.ellipse([c + x * R - 0.09 * R, c + y * R - 0.06 * R, c + x * R + 0.09 * R, c + y * R + 0.06 * R], fill=col + (255,), outline=OUT, width=max(2, lw // 4))
        shape(img, GOLD, lw // 2, lambda md: md.rectangle([c - 0.98 * R, c - 0.1 * R, c + 0.98 * R, c + 0.02 * R], fill=255))
        shine(img, c, c + 0.4 * R, 0.8 * R)
        draw_face(img, c, c + 0.4 * R, 0.5 * R, "happy")
        steam(img, c, c - 0.68 * R, R, 3, max(3, lw // 2))
        crown(img, c, c - 1.2 * R, R, lw)
        sparkles(img, c, R, ((-1.25, -1.0, 0.16), (1.25, -1.05, 0.14), (1.25, 0.9, 0.12), (-1.25, 0.85, 0.11)))
    return img.resize((side // SS, side // SS), Image.LANCZOS)


def make_bomb():
    """UN GRILLE-PAIN ! : grille-pain grognon qui éjecte des tartines (personnage inventé)."""
    R = BOMB_R * SS
    side = int(2 * BOMB_R * 1.8) * SS
    img = Image.new("RGBA", (side, side), NONE)
    c = side / 2
    lw = max(3, int(0.06 * R))
    for x, rot in ((-0.35, -12), (0.35, 12)):
        t = Image.new("RGBA", img.size, NONE)
        shape(t, TOAST, lw, lambda md, x=x: RR(md, c + x * R - 0.28 * R, c - 1.45 * R, c + x * R + 0.28 * R, c - 0.4 * R, 0.18 * R))
        img.alpha_composite(t.rotate(rot, center=(c + x * R, c - 0.6 * R)))
    shape(img, CHROME, lw, lambda md: RR(md, c - 1.0 * R, c - 0.75 * R, c + 1.0 * R, c + 0.9 * R, 0.3 * R))
    d = ImageDraw.Draw(img)
    for x in (-0.35, 0.35):
        d.rounded_rectangle([c + x * R - 0.28 * R, c - 0.78 * R, c + x * R + 0.28 * R, c - 0.66 * R], radius=0.05 * R, fill=OUT)
    shape(img, RED, lw // 2, lambda md: RR(md, c + 1.0 * R, c - 0.2 * R, c + 1.22 * R, c + 0.05 * R, 0.05 * R))
    for s in (-1, 1):
        for k in range(3):
            x = c + s * (1.3 + 0.12 * k) * R; y = c + (-0.9 + 0.35 * k) * R
            d.line([(x, y), (x + s * 0.18 * R, y - 0.08 * R)], fill=OUT, width=max(2, lw // 2))
    shine(img, c, c, 0.8 * R)
    draw_face(img, c, c + 0.05 * R, 0.55 * R, "open")
    return img.resize((side // SS, side // SS), Image.LANCZOS)


def silhouette(img, col=(40, 130, 90, 255), glow=(255, 255, 255)):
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
    sheet = Image.new("RGBA", (W, H), (200, 244, 214, 255))
    x = 20
    for s in sprites:
        sheet.alpha_composite(s, (x, (H - s.height) // 2)); x += s.width + 40
    sheet.convert("RGB").save(os.path.join(os.path.dirname(os.path.abspath(__file__)), "sheet.png"))

"""GAMING MERGE (épisode 48) : pixel → console royale + PANNE DE COURANT ! (rebondissement).
Tous les personnages sont inventés (aucune marque ni logo)."""
import math
from PIL import Image, ImageDraw, ImageFilter
from sprites_base import gradient_fill, draw_face, star

SS = 3
LEVELS = [
    ("PIXEL",         "Pixel",          24),
    ("SOURIS",        "Souris",         36),
    ("MANETTE",       "Manette",        50),
    ("CASQUE",        "Casque",         64),
    ("CLAVIER",       "Clavier",        80),
    ("ÉCRAN",         "Écran",          98),
    ("BORNE D'ARCADE","Borne d'arcade",120),
    ("CONSOLE ROYALE","Console royale",150),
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


def make_sprite(level):
    _, _, r = LEVELS[level]
    margin = 1.7 if level >= 4 else 1.6
    side = int(2 * r * margin) * SS
    img = Image.new("RGBA", (side, side), NONE)
    c = side / 2
    R = r * SS
    lw = max(3, int(0.07 * R))
    if level == 0:  # pixel : carré violet arrondi
        shape(img, VIOL, lw, lambda md: RR(md, c - 0.9 * R, c - 0.9 * R, c + 0.9 * R, c + 0.9 * R, 0.18 * R))
        shine(img, c, c, 0.9 * R)
        draw_face(img, c, c + 0.05 * R, 0.6 * R, "happy")
    elif level == 1:  # souris d'ordinateur (câble + molette)
        d0 = ImageDraw.Draw(img)
        d0.line([(c, c - 0.85 * R), (c + 0.15 * R, c - 1.1 * R), (c + 0.45 * R, c - 1.2 * R)], fill=OUT, width=max(3, lw))
        shape(img, SKY, lw, lambda md: E(md, c, c + 0.05 * R, 0.72 * R, 0.95 * R))
        d = ImageDraw.Draw(img)
        d.line([(c - 0.7 * R, c - 0.25 * R), (c + 0.7 * R, c - 0.25 * R)], fill=OUT, width=max(2, lw // 2))
        d.line([(c, c - 0.9 * R), (c, c - 0.25 * R)], fill=OUT, width=max(2, lw // 2))
        shape(img, RED, lw // 2, lambda md: RR(md, c - 0.09 * R, c - 0.72 * R, c + 0.09 * R, c - 0.4 * R, 0.08 * R))
        shine(img, c, c + 0.1 * R, 0.8 * R)
        draw_face(img, c, c + 0.3 * R, 0.5 * R, "happy")
    elif level == 2:  # manette (corps en os + croix + boutons)
        shape(img, PINK, lw, lambda md: (RR(md, c - 0.95 * R, c - 0.5 * R, c + 0.95 * R, c + 0.35 * R, 0.4 * R), E(md, c - 0.62 * R, c + 0.35 * R, 0.33 * R, 0.45 * R), E(md, c + 0.62 * R, c + 0.35 * R, 0.33 * R, 0.45 * R)))
        d = ImageDraw.Draw(img)
        k = 0.1 * R
        x, y = c - 0.62 * R, c - 0.1 * R
        d.rectangle([x - 0.24 * R, y - k * 0.7, x + 0.24 * R, y + k * 0.7], fill=OUT)
        d.rectangle([x - k * 0.7, y - 0.24 * R, x + k * 0.7, y + 0.24 * R], fill=OUT)
        for (bx, by, col) in ((0.55, -0.22, RED), (0.78, -0.02, YEL), (0.55, 0.15, SKY), (0.34, -0.02, MINT)):
            dot(img, c + bx * R, c + by * R, 0.09 * R, col, max(2, lw // 2))
        shine(img, c, c - 0.05 * R, 0.8 * R)
        draw_face(img, c - 0.02 * R, c + 0.02 * R, 0.33 * R, "happy")
    elif level == 3:  # casque audio
        d0 = ImageDraw.Draw(img)
        d0.arc([c - 0.85 * R, c - 0.95 * R, c + 0.85 * R, c + 0.75 * R], 185, 355, fill=OUT, width=max(6, int(0.2 * R)))
        d0.arc([c - 0.85 * R, c - 0.95 * R, c + 0.85 * R, c + 0.75 * R], 188, 352, fill=(40, 200, 170, 255), width=max(3, int(0.12 * R)))
        shape(img, TEALP, lw, lambda md: (RR(md, c - 1.0 * R, c - 0.2 * R, c - 0.55 * R, c + 0.65 * R, 0.2 * R), RR(md, c + 0.55 * R, c - 0.2 * R, c + 1.0 * R, c + 0.65 * R, 0.2 * R)))
        dot(img, c, c + 0.2 * R, 0.5 * R, SKIN, lw // 2)
        draw_face(img, c, c + 0.2 * R, 0.45 * R, "happy")
    elif level == 4:  # clavier (touches colorées)
        shape(img, STEEL, lw, lambda md: RR(md, c - 1.0 * R, c - 0.55 * R, c + 1.0 * R, c + 0.6 * R, 0.15 * R))
        cols = [RED, YEL, MINT, SKY, VIOL, PINK]
        d = ImageDraw.Draw(img)
        kw = 0.24 * R
        for row in range(2):
            for i in range(6):
                x0 = c - 0.88 * R + i * 0.295 * R
                y0 = c - 0.45 * R + row * 0.3 * R
                shape(img, cols[(i + row * 2) % 6], max(2, lw // 2), lambda md, x0=x0, y0=y0: RR(md, x0, y0, x0 + kw, y0 + kw, 0.05 * R))
        shape(img, CHROME, max(2, lw // 2), lambda md: RR(md, c - 0.6 * R, c + 0.18 * R, c + 0.6 * R, c + 0.45 * R, 0.06 * R))
        draw_face(img, c, c + 0.28 * R, 0.32 * R, "happy")
    elif level == 5:  # écran (pied + écran bleu)
        shape(img, BLACK, lw, lambda md: (RR(md, c - 0.12 * R, c + 0.5 * R, c + 0.12 * R, c + 0.9 * R, 0.05 * R), RR(md, c - 0.5 * R, c + 0.82 * R, c + 0.5 * R, c + 1.0 * R, 0.08 * R)))
        shape(img, BLACK, lw, lambda md: RR(md, c - 1.0 * R, c - 0.8 * R, c + 1.0 * R, c + 0.6 * R, 0.12 * R))
        shape(img, SKY, lw // 2, lambda md: RR(md, c - 0.86 * R, c - 0.67 * R, c + 0.86 * R, c + 0.47 * R, 0.06 * R))
        shine(img, c, c - 0.1 * R, 0.8 * R)
        draw_face(img, c, c - 0.1 * R, 0.55 * R, "happy")
    elif level == 6:  # borne d'arcade
        shape(img, VIOL, lw, lambda md: md.polygon([(c - 0.7 * R, c - 1.0 * R), (c + 0.7 * R, c - 1.0 * R), (c + 0.7 * R, c + 0.15 * R), (c + 0.85 * R, c + 0.35 * R), (c + 0.7 * R, c + 1.0 * R), (c - 0.7 * R, c + 1.0 * R), (c - 0.85 * R, c + 0.35 * R), (c - 0.7 * R, c + 0.15 * R)], fill=255))
        shape(img, YEL, lw // 2, lambda md: RR(md, c - 0.6 * R, c - 0.95 * R, c + 0.6 * R, c - 0.72 * R, 0.05 * R))
        shape(img, BLACK, lw // 2, lambda md: RR(md, c - 0.55 * R, c - 0.62 * R, c + 0.55 * R, c + 0.1 * R, 0.06 * R))
        shape(img, MINT, max(2, lw // 3), lambda md: RR(md, c - 0.47 * R, c - 0.55 * R, c + 0.47 * R, c + 0.03 * R, 0.04 * R))
        draw_face(img, c, c - 0.26 * R, 0.38 * R, "happy")
        d = ImageDraw.Draw(img)
        d.line([(c - 0.4 * R, c + 0.4 * R), (c - 0.4 * R, c + 0.22 * R)], fill=OUT, width=max(3, lw // 2))
        dot(img, c - 0.4 * R, c + 0.2 * R, 0.09 * R, RED, max(2, lw // 2))
        for bx in (0.15, 0.4):
            dot(img, c + bx * R, c + 0.35 * R, 0.08 * R, YEL if bx < 0.3 else SKY, max(2, lw // 2))
        shine(img, c, c + 0.5 * R, 0.6 * R)
    elif level == 7:  # console royale dorée
        shape(img, GOLD, lw, lambda md: RR(md, c - 1.0 * R, c - 0.45 * R, c + 1.0 * R, c + 0.75 * R, 0.3 * R))
        shape(img, BLACK, lw // 2, lambda md: RR(md, c - 0.45 * R, c - 0.3 * R, c + 0.45 * R, c + 0.55 * R, 0.12 * R))
        shape(img, VIOL, max(2, lw // 3), lambda md: RR(md, c - 0.37 * R, c - 0.22 * R, c + 0.37 * R, c + 0.47 * R, 0.08 * R))
        draw_face(img, c, c + 0.1 * R, 0.4 * R, "happy")
        d = ImageDraw.Draw(img)
        k = 0.07 * R
        x, y = c - 0.72 * R, c + 0.12 * R
        d.rectangle([x - 0.17 * R, y - k, x + 0.17 * R, y + k], fill=OUT)
        d.rectangle([x - k, y - 0.17 * R, x + k, y + 0.17 * R], fill=OUT)
        dot(img, c + 0.65 * R, c + 0.02 * R, 0.08 * R, RED, max(2, lw // 2))
        dot(img, c + 0.8 * R, c + 0.22 * R, 0.08 * R, SKY, max(2, lw // 2))
        shine(img, c, c + 0.1 * R, 0.9 * R)
        crown(img, c, c - 0.72 * R, R * 0.8, lw)
        sparkles(img, c, R, ((-1.3, -1.0, 0.16), (1.3, -1.05, 0.14), (1.25, 1.05, 0.12), (-1.25, 1.0, 0.11)))
    return img.resize((side // SS, side // SS), Image.LANCZOS)


def make_bomb():
    """PANNE DE COURANT ! : prise électrique grognonne qui se débranche (personnage inventé)."""
    R = BOMB_R * SS
    side = int(2 * BOMB_R * 1.8) * SS
    img = Image.new("RGBA", (side, side), NONE)
    c = side / 2
    lw = max(3, int(0.06 * R))
    d0 = ImageDraw.Draw(img)
    d0.line([(c, c + 0.8 * R), (c + 0.2 * R, c + 1.15 * R), (c + 0.7 * R, c + 1.3 * R)], fill=OUT, width=max(5, lw + 2))
    shape(img, CHROME, lw, lambda md: (md.rectangle([c - 0.42 * R, c - 1.15 * R, c - 0.22 * R, c - 0.6 * R], fill=255), md.rectangle([c + 0.22 * R, c - 1.15 * R, c + 0.42 * R, c - 0.6 * R], fill=255)))
    shape(img, ORANGE, lw, lambda md: RR(md, c - 0.85 * R, c - 0.7 * R, c + 0.85 * R, c + 0.85 * R, 0.35 * R))
    shine(img, c, c, 0.85 * R)
    draw_face(img, c, c + 0.1 * R, 0.55 * R, "sweat")
    d = ImageDraw.Draw(img)
    for sx in (-1, 1):
        x = c + sx * 1.15 * R
        d.line([(x, c - 0.6 * R), (x + sx * 0.18 * R, c - 0.3 * R), (x - sx * 0.05 * R, c - 0.2 * R), (x + sx * 0.15 * R, c + 0.15 * R)], fill=(255, 215, 0, 255), width=max(4, lw))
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
    sheet = Image.new("RGBA", (W, H), (255, 205, 222, 255))
    x = 20
    for s in sprites:
        sheet.alpha_composite(s, (x, (H - s.height) // 2)); x += s.width + 40
    sheet.convert("RGB").save(os.path.join(os.path.dirname(os.path.abspath(__file__)), "sheet.png"))

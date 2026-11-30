"""MUSIQUE MERGE (épisode 22) : note → boule disco royale + UN BOUCHON GÉANT ! (rebondissement).
Tous les personnages sont inventés."""
import math
from PIL import Image, ImageDraw, ImageFilter
from sprites_base import gradient_fill, draw_face, star

SS = 3
LEVELS = [
    ("NOTE",               "Note",               24),
    ("GRELOT",             "Grelot",             36),
    ("MARACAS",            "Maracas",            50),
    ("TAMBOUR",            "Tambour",            64),
    ("TROMPETTE",          "Trompette",          80),
    ("GUITARE",            "Guitare",            98),
    ("PIANO",              "Piano",             120),
    ("BOULE DISCO ROYALE", "Boule disco royale", 150),
]
BOMB_R = 48
OUT = (35, 40, 50, 255)

ICE = ((235, 250, 255), (150, 215, 250), (70, 140, 215))
CYAN = ((225, 255, 255), (120, 225, 240), (40, 150, 190))
SNOW = ((255, 255, 255), (235, 242, 252), (175, 195, 225))
CARROT = ((255, 215, 160), (255, 140, 40), (200, 80, 10))
BLACK = ((120, 130, 160), (50, 55, 80), (20, 22, 35))
YEL = ((255, 250, 200), (255, 205, 55), (215, 140, 0))
RED = ((255, 205, 195), (240, 75, 70), (160, 30, 35))
GREEN = ((215, 255, 200), (110, 205, 90), (40, 130, 45))
FUR = ((255, 255, 255), (238, 240, 250), (190, 200, 225))
YETI = ((235, 245, 255), (175, 205, 245), (95, 130, 205))
PURP = ((240, 215, 255), (190, 120, 245), (110, 50, 190))
GOLDC = ((255, 250, 200), (255, 205, 55), (210, 130, 0))
GREY = ((240, 245, 255), (170, 180, 200), (100, 110, 135))
HOT = ((255, 225, 200), (250, 120, 70), (190, 50, 30))


def shape(img, cols, lw, draw):
    m = Image.new("L", img.size, 0)
    draw(ImageDraw.Draw(m))
    img.alpha_composite(gradient_fill(img.size, m, *cols))
    if lw == 0:
        return m
    edge = m.filter(ImageFilter.FIND_EDGES).filter(ImageFilter.MaxFilter(max(3, (lw // 2) * 2 + 1)))
    img.alpha_composite(Image.composite(Image.new("RGBA", img.size, OUT), Image.new("RGBA", img.size, (0, 0, 0, 0)), edge))
    return m


def E(md, x, y, rx, ry):
    md.ellipse([x - rx, y - ry, x + rx, y + ry], fill=255)


def RR(md, x0, y0, x1, y1, r):
    md.rounded_rectangle([x0, y0, x1, y1], r, fill=255)


def snowflake_arms(img, c, cy, R, lw, col=(255, 255, 255, 255)):
    d = ImageDraw.Draw(img)
    for k in range(6):
        a = k / 6 * 6.283 - 1.5708
        x1, y1 = c + R * math.cos(a), cy + R * math.sin(a)
        d.line([(c, cy), (x1, y1)], fill=OUT, width=int(lw * 3.6))
    for k in range(6):
        a = k / 6 * 6.283 - 1.5708
        x1, y1 = c + R * math.cos(a), cy + R * math.sin(a)
        d.line([(c, cy), (x1, y1)], fill=col, width=int(lw * 2.0))
        for t, s in ((0.62, 0.28),):
            xm, ym = c + t * R * math.cos(a), cy + t * R * math.sin(a)
            for da in (-0.8, 0.8):
                d.line([(xm, ym), (xm + s * R * math.cos(a + da), ym + s * R * math.sin(a + da))], fill=col, width=int(lw * 1.6))


BROWN = ((240, 180, 140), (175, 95, 55), (100, 50, 25))
WING = ((255, 255, 255), (220, 240, 255), (160, 200, 235))
SHELL = ((255, 230, 180), (230, 160, 80), (160, 90, 30))
SLUG = ((255, 245, 210), (240, 215, 150), (190, 160, 90))
BEET = ((170, 255, 220), (40, 180, 150), (10, 100, 90))
PINK = ((255, 220, 250), (240, 120, 220), (170, 50, 160))
ORANGE = ((255, 230, 170), (255, 160, 50), (210, 90, 10))
GLOW = ((255, 255, 220), (255, 240, 110), (230, 190, 20))
NAVY = ((170, 180, 240), (80, 90, 180), (40, 40, 110))
BLUE = ((215, 240, 255), (90, 170, 245), (30, 100, 190))


def legs(img, c, cy, R, lw, xs, span=0.9, down=0.45):
    d = ImageDraw.Draw(img)
    for x in xs:
        for sx in (-1, 1):
            p = [(c + x * R, cy), (c + x * R + sx * 0.0, cy), (c + x * R + sx * 0.12 * R, cy + down * R)]
            d.line([(c + x * R, cy + 0.1 * R), (c + x * R + sx * 0.05 * R, cy + down * R)], fill=OUT, width=max(2, int(lw * 1.2)))


def antennae(img, x, y, R, lw, spread=0.3, h=0.45, col=OUT):
    d = ImageDraw.Draw(img)
    for sx in (-1, 1):
        tip = (x + sx * spread * R, y - h * R)
        d.line([(x + sx * 0.08 * R, y), tip], fill=OUT, width=max(2, int(lw * 1.1)))
        d.ellipse([tip[0] - 0.07 * R, tip[1] - 0.07 * R, tip[0] + 0.07 * R, tip[1] + 0.07 * R], fill=col)



MAR = ((255, 220, 180), (250, 120, 60), (190, 50, 20))
WOOD = ((255, 220, 170), (215, 140, 70), (140, 80, 30))
WHITE = ((255, 255, 255), (245, 245, 250), (190, 195, 215))
DISCO = ((250, 250, 255), (200, 210, 235), (120, 130, 175))
EAR = ((255, 235, 170), (255, 175, 60), (220, 110, 20))


def make_sprite(level):
    _, _, r = LEVELS[level]
    margin = 1.7 if level >= 4 else 1.6
    side = int(2 * r * margin) * SS
    img = Image.new("RGBA", (side, side), (0, 0, 0, 0))
    c = side / 2
    R = r * SS
    lw = max(3, int(0.07 * R))
    if level == 0:  # note : croche bleue
        d = ImageDraw.Draw(img)
        d.line([(c + 0.5 * R, c + 0.3 * R), (c + 0.5 * R, c - 0.95 * R), (c + 0.95 * R, c - 0.55 * R)], fill=OUT, width=int(0.28 * R))
        d.line([(c + 0.5 * R, c + 0.3 * R), (c + 0.5 * R, c - 0.95 * R), (c + 0.95 * R, c - 0.55 * R)], fill=(90, 90, 230, 255), width=int(0.14 * R))
        shape(img, BLUE, lw, lambda md: E(md, c - 0.05 * R, c + 0.3 * R, 0.62 * R, 0.52 * R))
        draw_face(img, c - 0.05 * R, c + 0.32 * R, 0.48 * R, "happy")
    elif level == 1:  # grelot : boule dorée avec fente
        shape(img, GOLDC, lw, lambda md: E(md, c, c - 0.9 * R, 0.18 * R, 0.16 * R))
        shape(img, YEL, lw, lambda md: E(md, c, c + 0.05 * R, 0.88 * R, 0.85 * R))
        d = ImageDraw.Draw(img)
        d.line([(c - 0.55 * R, c + 0.5 * R), (c + 0.55 * R, c + 0.5 * R)], fill=OUT, width=max(2, lw))
        d.ellipse([c - 0.12 * R, c + 0.4 * R, c + 0.12 * R, c + 0.64 * R], fill=OUT)
        draw_face(img, c, c - 0.08 * R, 0.5 * R, "happy")
        star(img, c + 0.95 * R, c - 0.7 * R, 0.2 * R, (255, 255, 255, 255))
    elif level == 2:  # maracas : deux maracas croisées
        d = ImageDraw.Draw(img)
        for sx in (-1, 1):
            d.line([(c + sx * 0.25 * R, c + 0.1 * R), (c - sx * 0.35 * R, c + 0.95 * R)], fill=OUT, width=int(0.26 * R))
            d.line([(c + sx * 0.25 * R, c + 0.1 * R), (c - sx * 0.35 * R, c + 0.95 * R)], fill=(215, 140, 70, 255), width=int(0.14 * R))
        shape(img, GREEN, lw, lambda md: E(md, c - 0.5 * R, c - 0.35 * R, 0.45 * R, 0.5 * R))
        shape(img, MAR, lw, lambda md: E(md, c + 0.35 * R, c - 0.25 * R, 0.55 * R, 0.6 * R))
        d = ImageDraw.Draw(img)
        for y in (-0.55, 0.05):
            d.line([(c - 0.1 * R, c + y * R), (c + 0.8 * R, c + y * R)], fill=(255, 230, 90, 255), width=max(2, lw))
        draw_face(img, c + 0.35 * R, c - 0.2 * R, 0.4 * R, "open")
    elif level == 3:  # tambour : cylindre rouge, peau blanche, baguettes
        d = ImageDraw.Draw(img)
        for sx in (-1, 1):
            d.line([(c + sx * 0.25 * R, c - 0.55 * R), (c + sx * 0.95 * R, c - 1.05 * R)], fill=OUT, width=int(0.16 * R))
            d.line([(c + sx * 0.25 * R, c - 0.55 * R), (c + sx * 0.95 * R, c - 1.05 * R)], fill=(240, 200, 140, 255), width=int(0.08 * R))
            d.ellipse([c + sx * 0.95 * R - 0.12 * R, c - 1.17 * R, c + sx * 0.95 * R + 0.12 * R, c - 0.93 * R], fill=OUT)
        shape(img, RED, lw, lambda md: RR(md, c - 0.9 * R, c - 0.5 * R, c + 0.9 * R, c + 0.85 * R, 0.25 * R))
        d = ImageDraw.Draw(img)
        for k in range(5):
            x = -0.7 + k * 0.35
            d.line([(c + x * R, c - 0.3 * R), (c + (x + 0.17) * R, c + 0.7 * R)], fill=(255, 225, 90, 255), width=max(2, lw // 2 + 1))
        shape(img, WHITE, lw, lambda md: E(md, c, c - 0.5 * R, 0.9 * R, 0.28 * R))
        draw_face(img, c, c + 0.25 * R, 0.5 * R, "happy")
    elif level == 4:  # trompette : tube doré et pavillon
        d = ImageDraw.Draw(img)
        shape(img, GOLDC, lw, lambda md: RR(md, c - 1.0 * R, c - 0.15 * R, c + 0.4 * R, c + 0.15 * R, 0.1 * R))
        shape(img, GOLDC, lw, lambda md: md.polygon([(c + 0.3 * R, c - 0.2 * R), (c + 1.0 * R, c - 0.65 * R), (c + 1.0 * R, c + 0.65 * R), (c + 0.3 * R, c + 0.2 * R)], fill=255))
        shape(img, YEL, lw, lambda md: E(md, c + 1.0 * R, c, 0.14 * R, 0.65 * R))
        for x in (-0.45, -0.2, 0.05):
            shape(img, GOLDC, lw, lambda md: RR(md, c + (x - 0.07) * R, c - 0.55 * R, c + (x + 0.07) * R, c - 0.15 * R, 0.04 * R))
        shape(img, YEL, lw, lambda md: E(md, c - 0.25 * R, c + 0.45 * R, 0.55 * R, 0.4 * R))
        draw_face(img, c - 0.25 * R, c + 0.47 * R, 0.38 * R, "open")
    elif level == 5:  # guitare : corps bois, manche
        d = ImageDraw.Draw(img)
        shape(img, BROWN, lw, lambda md: RR(md, c - 0.12 * R, c - 1.25 * R, c + 0.12 * R, c - 0.1 * R, 0.05 * R))
        shape(img, BROWN, lw, lambda md: RR(md, c - 0.2 * R, c - 1.45 * R, c + 0.2 * R, c - 1.1 * R, 0.08 * R))
        shape(img, WOOD, lw, lambda md: (E(md, c, c - 0.05 * R, 0.55 * R, 0.45 * R), E(md, c, c + 0.6 * R, 0.78 * R, 0.6 * R)))
        d = ImageDraw.Draw(img)
        d.ellipse([c - 0.2 * R, c + 0.05 * R, c + 0.2 * R, c + 0.45 * R], fill=OUT)
        for x in (-0.06, 0.0, 0.06):
            d.line([(c + x * R, c - 1.2 * R), (c + x * R, c + 0.95 * R)], fill=(250, 250, 250, 255), width=2)
        shape(img, BLACK, lw, lambda md: RR(md, c - 0.3 * R, c + 0.85 * R, c + 0.3 * R, c + 0.98 * R, 0.04 * R))
        draw_face(img, c, c + 0.62 * R, 0.4 * R, "happy")
    elif level == 6:  # piano droit noir et touches
        shape(img, BLACK, lw, lambda md: RR(md, c - 0.95 * R, c - 0.85 * R, c + 0.95 * R, c + 0.85 * R, 0.15 * R))
        shape(img, WHITE, lw, lambda md: RR(md, c - 0.85 * R, c + 0.15 * R, c + 0.85 * R, c + 0.55 * R, 0.04 * R))
        d = ImageDraw.Draw(img)
        for k in range(1, 8):
            x = -0.85 + k * 1.7 / 8
            d.line([(c + x * R, c + 0.15 * R), (c + x * R, c + 0.55 * R)], fill=OUT, width=2)
        for k in (1, 2, 4, 5, 6):
            x = -0.85 + k * 1.7 / 8
            d.rectangle([c + (x - 0.05) * R, c + 0.15 * R, c + (x + 0.05) * R, c + 0.38 * R], fill=OUT)
        draw_face(img, c, c - 0.35 * R, 0.55 * R, "open")
        d = ImageDraw.Draw(img)
        for sx in (-0.6, 0.6):
            d.rectangle([c + (sx - 0.08) * R, c + 0.85 * R, c + (sx + 0.08) * R, c + 1.05 * R], fill=OUT)
    elif level == 7:  # boule disco royale : facettes, rayons, couronne
        g = Image.new("RGBA", img.size, (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
        cols = [(255, 120, 200, 200), (120, 200, 255, 200), (255, 240, 120, 200), (150, 255, 170, 190)]
        for k in range(16):
            a = k / 16 * 6.283
            gd.polygon([(c + 0.6 * R * math.cos(a - 0.1), c + 0.6 * R * math.sin(a - 0.1)), (c + 1.5 * R * math.cos(a), c + 1.5 * R * math.sin(a)),
                        (c + 0.6 * R * math.cos(a + 0.1), c + 0.6 * R * math.sin(a + 0.1))], fill=cols[k % 4])
        img.alpha_composite(g.filter(ImageFilter.GaussianBlur(R * 0.03)))
        m = shape(img, DISCO, lw, lambda md: E(md, c, c + 0.05 * R, 0.85 * R, 0.85 * R))
        tiles = Image.new("RGBA", img.size, (0, 0, 0, 0)); td = ImageDraw.Draw(tiles)
        n = 9
        for i in range(n):
            for j in range(n):
                x0 = c - 0.85 * R + i * 1.7 * R / n; y0 = c - 0.8 * R + j * 1.7 * R / n
                col = [(230, 235, 255, 255), (180, 190, 230, 255), (255, 200, 240, 255), (200, 240, 255, 255)][(i * 3 + j * 5) % 4]
                td.rectangle([x0 + 2, y0 + 2, x0 + 1.7 * R / n - 2, y0 + 1.7 * R / n - 2], fill=col)
        inner = m.filter(ImageFilter.MinFilter(max(3, (lw // 2) * 2 + 1)))
        img.alpha_composite(Image.composite(tiles, Image.new("RGBA", img.size, (0, 0, 0, 0)), inner))
        draw_face(img, c, c + 0.1 * R, 0.55 * R, "open")
        shape(img, GOLDC, lw, lambda md: md.polygon(
            [(c - 0.38 * R, c - 0.72 * R), (c - 0.45 * R, c - 1.12 * R), (c - 0.2 * R, c - 0.92 * R), (c, c - 1.2 * R),
             (c + 0.2 * R, c - 0.92 * R), (c + 0.45 * R, c - 1.12 * R), (c + 0.38 * R, c - 0.72 * R)], fill=255))
        for (sx, sy, ss) in ((-1.2, -0.9, 0.16), (1.2, -0.85, 0.14), (1.25, 0.6, 0.12), (-1.25, 0.55, 0.11)):
            star(img, c + sx * R, c + sy * R, ss * R, (255, 255, 255, 255))
            star(img, c + sx * R, c + sy * R, ss * 0.55 * R, (255, 210, 40, 255))
    return img.resize((side // SS, side // SS), Image.LANCZOS)


def make_bomb():
    """UN BOUCHON GÉANT ! : gros bouchon en mousse orange, avec des yeux (personnage inventé)."""
    R = BOMB_R * SS
    side = int(2 * BOMB_R * 1.8) * SS
    img = Image.new("RGBA", (side, side), (0, 0, 0, 0))
    c = side / 2
    lw = max(3, int(0.06 * R))
    shape(img, EAR, lw, lambda md: RR(md, c - 0.6 * R, c - 1.1 * R, c + 0.6 * R, c + 1.1 * R, 0.55 * R))
    d = ImageDraw.Draw(img)
    for y in (-0.7, 0.75):
        d.arc([c - 0.45 * R, c + (y - 0.12) * R, c + 0.45 * R, c + (y + 0.12) * R], 10, 170, fill=(220, 110, 20, 255), width=max(2, lw // 2))
    draw_face(img, c, c, 0.5 * R, "open")
    return img.resize((side // SS, side // SS), Image.LANCZOS)


def silhouette(img, col=(40, 80, 150, 255), glow=(255, 255, 255)):
    a = img.getchannel("A").point(lambda v: 255 if v > 90 else 0).filter(ImageFilter.GaussianBlur(1.2))
    sil = Image.new("RGBA", img.size, col); sil.putalpha(a)
    g = Image.new("RGBA", img.size, glow + (255,))
    g.putalpha(a.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(6)))
    out = Image.new("RGBA", img.size, (0, 0, 0, 0)); out.alpha_composite(g); out.alpha_composite(sil)
    return out


def build_all():
    return [make_sprite(i) for i in range(len(LEVELS))]


if __name__ == "__main__":
    import os
    sprites = build_all() + [make_bomb()]
    W = sum(s.width for s in sprites) + 40 * len(sprites)
    H = max(s.height for s in sprites) + 40
    sheet = Image.new("RGBA", (W, H), (255, 165, 200, 255))
    x = 20
    for s in sprites:
        sheet.alpha_composite(s, (x, (H - s.height) // 2)); x += s.width + 40
    sheet.convert("RGB").save(os.path.join(os.path.dirname(os.path.abspath(__file__)), "sheet.png"))

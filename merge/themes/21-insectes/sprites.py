"""PETITES BÊTES MERGE (épisode 21) : fourmi → super luciole + UN ASPIRATEUR ! (rebondissement).
Tous les personnages sont inventés."""
import math
from PIL import Image, ImageDraw, ImageFilter
from sprites_base import gradient_fill, draw_face, star

SS = 3
LEVELS = [
    ("FOURMI",        "Fourmi",        24),
    ("COCCINELLE",    "Coccinelle",    36),
    ("CHENILLE",      "Chenille",      50),
    ("ABEILLE",       "Abeille",       64),
    ("ESCARGOT",      "Escargot",      80),
    ("SCARABÉE",      "Scarabée",      98),
    ("PAPILLON",      "Papillon",     120),
    ("SUPER LUCIOLE", "Super luciole", 150),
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


def make_sprite(level):
    _, _, r = LEVELS[level]
    margin = 1.7 if level >= 4 else 1.6
    side = int(2 * r * margin) * SS
    img = Image.new("RGBA", (side, side), (0, 0, 0, 0))
    c = side / 2
    R = r * SS
    lw = max(3, int(0.07 * R))
    d = ImageDraw.Draw(img)
    if level == 0:  # fourmi : 3 segments rouge-brun, antennes
        for x, ry in ((-0.62, 0.32), (0.62, 0.42)):
            d.line([(c + x * R, c + 0.2 * R), (c + x * R * 1.2, c + 0.75 * R)], fill=OUT, width=max(2, int(lw * 1.3)))
        shape(img, BROWN, lw, lambda md: E(md, c + 0.55 * R, c + 0.12 * R, 0.42 * R, 0.36 * R))
        shape(img, BROWN, lw, lambda md: E(md, c - 0.55 * R, c + 0.22 * R, 0.3 * R, 0.26 * R))
        antennae(img, c, c - 0.45 * R, R, lw, 0.35, 0.5)
        shape(img, ((255, 200, 170), (225, 95, 70), (150, 40, 30)), lw, lambda md: E(md, c, c - 0.05 * R, 0.55 * R, 0.52 * R))
        draw_face(img, c, c - 0.02 * R, 0.48 * R, "happy")
    elif level == 1:  # coccinelle : dôme rouge à pois noirs, tête noire
        shape(img, BLACK, lw, lambda md: E(md, c, c - 0.62 * R, 0.45 * R, 0.32 * R))
        antennae(img, c, c - 0.85 * R, R, lw, 0.35, 0.3)
        shape(img, RED, lw, lambda md: E(md, c, c + 0.1 * R, 0.9 * R, 0.82 * R))
        d = ImageDraw.Draw(img)
        d.line([(c, c - 0.68 * R), (c, c + 0.9 * R)], fill=OUT, width=max(2, lw))
        for (x, y, s) in ((-0.5, -0.25, 0.15), (0.5, -0.25, 0.15), (-0.55, 0.45, 0.13), (0.55, 0.45, 0.13), (-0.25, 0.7, 0.09), (0.25, 0.7, 0.09)):
            d.ellipse([c + (x - s) * R, c + (y - s) * R, c + (x + s) * R, c + (y + s) * R], fill=OUT)
        draw_face(img, c, c + 0.1 * R, 0.5 * R, "happy")
    elif level == 2:  # chenille : chaîne de boules vertes
        for k, x in enumerate((0.75, 0.38, 0.0, -0.38)):
            y = 0.3 * R + (0.08 * R if k % 2 else -0.04 * R)
            shape(img, GREEN, lw, lambda md: E(md, c + x * R, c + y, 0.27 * R, 0.27 * R))
        d = ImageDraw.Draw(img)
        for x in (0.75, 0.38, 0.0, -0.38):
            d.ellipse([c + (x - 0.06) * R, c + 0.5 * R, c + (x + 0.06) * R, c + 0.62 * R], fill=OUT)
        antennae(img, c - 0.68 * R, c - 0.45 * R, R, lw, 0.25, 0.35, (250, 200, 30, 255))
        shape(img, ((235, 255, 200), (150, 220, 80), (70, 150, 30)), lw, lambda md: E(md, c - 0.68 * R, c - 0.05 * R, 0.42 * R, 0.42 * R))
        draw_face(img, c - 0.68 * R, c - 0.02 * R, 0.4 * R, "open")
    elif level == 3:  # abeille : corps jaune rayé, ailes, dard
        for sx in (-1, 1):
            shape(img, WING, lw, lambda md: E(md, c + sx * 0.45 * R, c - 0.78 * R, 0.36 * R, 0.28 * R))
        shape(img, BLACK, lw, lambda md: md.polygon([(c - 0.1 * R, c + 0.8 * R), (c + 0.1 * R, c + 0.8 * R), (c, c + 1.08 * R)], fill=255))
        m = shape(img, YEL, lw, lambda md: E(md, c, c + 0.05 * R, 0.85 * R, 0.8 * R))
        stripes = Image.new("RGBA", img.size, (0, 0, 0, 0)); sd = ImageDraw.Draw(stripes)
        for y in (0.4, 0.68):
            sd.rectangle([c - R, c + (y - 0.08) * R, c + R, c + (y + 0.08) * R], fill=OUT)
        inner = m.filter(ImageFilter.MinFilter(3))
        img.alpha_composite(Image.composite(stripes, Image.new("RGBA", img.size, (0, 0, 0, 0)), inner))
        antennae(img, c, c - 0.72 * R, R, lw, 0.3, 0.32)
        draw_face(img, c, c - 0.12 * R, 0.55 * R, "happy")
    elif level == 4:  # escargot : coquille en spirale + corps crème
        shape(img, SLUG, lw, lambda md: RR(md, c - 1.0 * R, c + 0.35 * R, c + 0.95 * R, c + 0.8 * R, 0.22 * R))
        shape(img, SLUG, lw, lambda md: RR(md, c - 1.0 * R, c - 0.45 * R, c - 0.45 * R, c + 0.75 * R, 0.25 * R))
        antennae(img, c - 0.72 * R, c - 0.42 * R, R, lw, 0.25, 0.45)
        shape(img, SHELL, lw, lambda md: E(md, c + 0.25 * R, c - 0.05 * R, 0.68 * R, 0.66 * R))
        d = ImageDraw.Draw(img)
        pts = []
        for k in range(120):
            t = k / 119 * 2.6 * 6.283
            rr = 0.55 * R * (1 - k / 125)
            pts.append((c + 0.25 * R + rr * math.cos(t), c - 0.05 * R + rr * math.sin(t)))
        d.line(pts, fill=(140, 70, 20, 255), width=max(2, int(lw * 0.9)))
        draw_face(img, c - 0.72 * R, c + 0.02 * R, 0.4 * R, "happy")
    elif level == 5:  # scarabée : carapace verte métallisée, corne
        legs(img, c, c + 0.2 * R, R, lw, (-0.4, 0.0, 0.4), down=0.8)
        shape(img, NAVY, lw, lambda md: md.polygon([(c - 0.12 * R, c - 0.55 * R), (c + 0.12 * R, c - 0.55 * R), (c + 0.05 * R, c - 1.15 * R), (c - 0.2 * R, c - 1.0 * R)], fill=255))
        shape(img, NAVY, lw, lambda md: E(md, c, c - 0.45 * R, 0.5 * R, 0.3 * R))
        shape(img, BEET, lw, lambda md: E(md, c, c + 0.22 * R, 0.85 * R, 0.75 * R))
        d = ImageDraw.Draw(img)
        d.line([(c, c - 0.25 * R), (c, c + 0.95 * R)], fill=OUT, width=max(2, lw))
        d.ellipse([c - 0.6 * R, c - 0.15 * R, c - 0.3 * R, c + 0.05 * R], fill=(220, 255, 245, 200))
        draw_face(img, c, c + 0.25 * R, 0.55 * R, "happy")
    elif level == 6:  # papillon : grandes ailes roses/orange à motifs
        for sx in (-1, 1):
            shape(img, PINK, lw, lambda md: E(md, c + sx * 0.55 * R, c - 0.35 * R, 0.48 * R, 0.5 * R))
            shape(img, ORANGE, lw, lambda md: E(md, c + sx * 0.5 * R, c + 0.45 * R, 0.38 * R, 0.36 * R))
            d = ImageDraw.Draw(img)
            x0, y0 = c + sx * 0.62 * R, c - 0.4 * R
            d.ellipse([x0 - 0.16 * R, y0 - 0.16 * R, x0 + 0.16 * R, y0 + 0.16 * R], fill=(255, 255, 255, 255), outline=OUT, width=max(2, lw // 2))
            x1, y1 = c + sx * 0.55 * R, c + 0.5 * R
            d.ellipse([x1 - 0.1 * R, y1 - 0.1 * R, x1 + 0.1 * R, y1 + 0.1 * R], fill=(255, 240, 120, 255))
        antennae(img, c, c - 0.6 * R, R, lw, 0.3, 0.42)
        shape(img, NAVY, lw, lambda md: E(md, c, c + 0.15 * R, 0.17 * R, 0.7 * R))
        shape(img, NAVY, lw, lambda md: E(md, c, c - 0.38 * R, 0.3 * R, 0.27 * R))
        draw_face(img, c, c - 0.36 * R, 0.3 * R, "happy")
    elif level == 7:  # super luciole : ventre lumineux, ailes, couronne, halo
        g = Image.new("RGBA", img.size, (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
        for k in range(18):
            a = k / 18 * 6.283
            gd.polygon([(c + 0.5 * R * math.cos(a - 0.11), c + 0.5 * R * math.sin(a - 0.11)), (c + 1.5 * R * math.cos(a), c + 1.5 * R * math.sin(a)),
                        (c + 0.5 * R * math.cos(a + 0.11), c + 0.5 * R * math.sin(a + 0.11))], fill=(255, 245, 120, 200) if k % 2 else (150, 255, 200, 190))
        img.alpha_composite(g.filter(ImageFilter.GaussianBlur(R * 0.03)))
        for sx in (-1, 1):
            shape(img, WING, lw, lambda md: E(md, c + sx * 0.7 * R, c - 0.3 * R, 0.42 * R, 0.55 * R))
        shape(img, GLOW, lw, lambda md: E(md, c, c + 0.5 * R, 0.62 * R, 0.5 * R))
        shape(img, BLUE, lw, lambda md: E(md, c, c - 0.15 * R, 0.62 * R, 0.55 * R))
        antennae(img, c, c - 0.68 * R, R, lw, 0.35, 0.32, (255, 240, 110, 255))
        draw_face(img, c, c - 0.12 * R, 0.55 * R, "open")
        shape(img, GOLDC, lw, lambda md: md.polygon(
            [(c - 0.32 * R, c - 0.68 * R), (c - 0.37 * R, c - 1.05 * R), (c - 0.16 * R, c - 0.86 * R), (c, c - 1.12 * R),
             (c + 0.16 * R, c - 0.86 * R), (c + 0.37 * R, c - 1.05 * R), (c + 0.32 * R, c - 0.68 * R)], fill=255))
        for (sx, sy, ss) in ((-1.2, -0.9, 0.16), (1.2, -0.85, 0.14), (1.25, 0.6, 0.12), (-1.25, 0.55, 0.11)):
            star(img, c + sx * R, c + sy * R, ss * R, (255, 255, 255, 255))
            star(img, c + sx * R, c + sy * R, ss * 0.55 * R, (255, 210, 40, 255))
    return img.resize((side // SS, side // SS), Image.LANCZOS)


def make_bomb():
    """UN ASPIRATEUR ! : aspirateur traîneau violet avec des yeux, tuyau et brosse."""
    R = BOMB_R * SS
    side = int(2 * BOMB_R * 1.8) * SS
    img = Image.new("RGBA", (side, side), (0, 0, 0, 0))
    c = side / 2
    lw = max(3, int(0.06 * R))
    d = ImageDraw.Draw(img)
    d.line([(c + 0.55 * R, c - 0.3 * R), (c + 0.9 * R, c - 0.9 * R), (c + 1.2 * R, c - 1.0 * R)], fill=OUT, width=int(0.24 * R))
    d.line([(c + 0.55 * R, c - 0.3 * R), (c + 0.9 * R, c - 0.9 * R), (c + 1.2 * R, c - 1.0 * R)], fill=(150, 160, 185, 255), width=int(0.14 * R))
    shape(img, GREY, lw, lambda md: RR(md, c + 1.05 * R, c - 1.25 * R, c + 1.35 * R, c - 0.7 * R, 0.06 * R))
    for sx in (-0.6, 0.6):
        shape(img, BLACK, lw, lambda md: E(md, c + sx * R, c + 0.78 * R, 0.24 * R, 0.24 * R))
    shape(img, ((240, 210, 255), (165, 90, 230), (90, 30, 160)), lw, lambda md: RR(md, c - 1.0 * R, c - 0.55 * R, c + 0.85 * R, c + 0.8 * R, 0.45 * R))
    shape(img, GREY, lw, lambda md: RR(md, c - 0.75 * R, c - 0.85 * R, c - 0.15 * R, c - 0.5 * R, 0.1 * R))
    draw_face(img, c - 0.05 * R, c + 0.1 * R, 0.62 * R, "open")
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
    sheet = Image.new("RGBA", (W, H), (130, 230, 215, 255))
    x = 20
    for s in sprites:
        sheet.alpha_composite(s, (x, (H - s.height) // 2)); x += s.width + 40
    sheet.convert("RGB").save(os.path.join(os.path.dirname(os.path.abspath(__file__)), "sheet.png"))

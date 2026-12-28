"""DRESSING MERGE (épisode 44) : bouton → pyjama royal + UNE MITE ! (rebondissement).
Tous les personnages sont inventés (aucune marque ni logo)."""
import math
from PIL import Image, ImageDraw, ImageFilter
from sprites_base import gradient_fill, draw_face, star

SS = 3
LEVELS = [
    ("BOUTON",     "Bouton",       24),
    ("CHAUSSETTE", "Chaussette",   36),
    ("GANT",       "Gant",         50),
    ("BONNET",     "Bonnet",       64),
    ("TEE-SHIRT",  "Tee-shirt",    80),
    ("PULL",       "Pull",         98),
    ("MANTEAU",    "Manteau",     120),
    ("PYJAMA",     "Pyjama royal", 150),
]
BOMB_R = 52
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



BTN = ((255, 200, 190), (240, 95, 80), (170, 40, 30))
SOCK = ((200, 230, 255), (70, 150, 235), (30, 85, 170))
MIT = ((255, 240, 170), (250, 185, 40), (200, 120, 0))
HAT = ((255, 205, 230), (235, 85, 150), (165, 35, 95))
TEE = ((210, 250, 225), (70, 195, 125), (25, 130, 75))
PULL = ((230, 210, 255), (150, 95, 225), (90, 50, 165))
COAT = ((200, 245, 250), (45, 175, 195), (15, 110, 130))
PJ = ((255, 225, 190), (250, 140, 50), (190, 80, 15))
CREAM = ((255, 255, 255), (250, 245, 235), (215, 205, 190))
MOTH = ((235, 225, 210), (185, 170, 150), (120, 105, 90))


def stripes(img, mask, y0, y1, n, col):
    s = Image.new("RGBA", img.size, NONE)
    d = ImageDraw.Draw(s)
    h = (y1 - y0) / n
    for k in range(0, n, 2):
        d.rectangle([0, y0 + k * h, img.size[0], y0 + (k + 1) * h], fill=col)
    a = Image.new("L", img.size, 0); a.paste(mask, (0, 0))
    s.putalpha(Image.composite(s.getchannel("A"), Image.new("L", img.size, 0), a))
    img.alpha_composite(s)


def tshape(md, c, R, top, bot, bw, sw, sl, sdrop):
    """Corps de vêtement en T : buste + manches."""
    md.rounded_rectangle([c - bw * R, top, c + bw * R, bot], radius=0.12 * R, fill=255)
    for s in (-1, 1):
        md.polygon([(c + s * bw * R, top), (c + s * (bw + sl) * R, top + sdrop * R),
                    (c + s * (bw + sl - 0.1) * R, top + (sdrop + sw) * R), (c + s * bw * R, top + sw * R * 1.2)], fill=255)


def make_sprite(level):
    _, _, r = LEVELS[level]
    margin = 1.7 if level >= 4 else 1.6
    side = int(2 * r * margin) * SS
    img = Image.new("RGBA", (side, side), NONE)
    c = side / 2
    R = r * SS
    lw = max(3, int(0.07 * R))
    if level == 0:  # bouton
        shape(img, BTN, lw, lambda md: E(md, c, c, 0.95 * R, 0.95 * R))
        d = ImageDraw.Draw(img)
        d.ellipse([c - 0.75 * R, c - 0.75 * R, c + 0.75 * R, c + 0.75 * R], outline=(170, 40, 30, 255), width=max(2, lw // 2))
        for (hx, hy) in ((-0.22, -0.5), (0.22, -0.5)):
            d.ellipse([c + hx * R - 0.1 * R, c + hy * R - 0.1 * R, c + hx * R + 0.1 * R, c + hy * R + 0.1 * R], fill=(120, 25, 20, 255))
        shine(img, c, c, 0.9 * R)
        draw_face(img, c, c + 0.15 * R, 0.6 * R, "happy")
    elif level == 1:  # chaussette (L)
        def sock(md):
            RR(md, c - 0.55 * R, c - 1.0 * R, c + 0.2 * R, c + 0.55 * R, 0.2 * R)
            RR(md, c - 0.55 * R, c + 0.05 * R, c + 0.95 * R, c + 0.85 * R, 0.4 * R)
        m = shape(img, SOCK, lw, sock)
        stripes(img, m, c - 0.95 * R, c - 0.25 * R, 5, (255, 255, 255, 230))
        shape(img, CREAM, lw // 2, lambda md: RR(md, c - 0.62 * R, c - 1.08 * R, c + 0.27 * R, c - 0.85 * R, 0.08 * R))
        draw_face(img, c + 0.05 * R, c + 0.35 * R, 0.5 * R, "happy")
    elif level == 2:  # moufle
        shape(img, MIT, lw, lambda md: E(md, c - 0.7 * R, c + 0.05 * R, 0.28 * R, 0.4 * R))
        shape(img, MIT, lw, lambda md: RR(md, c - 0.6 * R, c - 0.95 * R, c + 0.6 * R, c + 0.6 * R, 0.55 * R))
        shape(img, CREAM, lw, lambda md: RR(md, c - 0.65 * R, c + 0.5 * R, c + 0.65 * R, c + 0.95 * R, 0.12 * R))
        d = ImageDraw.Draw(img)
        for k in range(6):
            x = c - 0.5 * R + k * 0.2 * R
            d.line([(x, c + 0.58 * R), (x, c + 0.87 * R)], fill=(215, 205, 190, 255), width=max(2, lw // 2))
        shine(img, c, c - 0.2 * R, 0.7 * R)
        draw_face(img, c, c - 0.15 * R, 0.55 * R, "happy")
    elif level == 3:  # bonnet à pompon
        shape(img, CREAM, lw, lambda md: E(md, c, c - 0.88 * R, 0.3 * R, 0.3 * R))
        m = shape(img, HAT, lw, lambda md: md.chord([c - 0.9 * R, c - 0.7 * R, c + 0.9 * R, c + 1.0 * R], 180, 360, fill=255) or md.rectangle([c - 0.9 * R, c + 0.13 * R, c + 0.9 * R, c + 0.5 * R], fill=255))
        shape(img, ((255, 235, 245), (250, 170, 205), (200, 100, 150)), lw, lambda md: RR(md, c - 0.98 * R, c + 0.35 * R, c + 0.98 * R, c + 0.82 * R, 0.18 * R))
        d = ImageDraw.Draw(img)
        for k in range(9):
            x = c - 0.8 * R + k * 0.2 * R
            d.line([(x, c + 0.42 * R), (x, c + 0.75 * R)], fill=(200, 100, 150, 255), width=max(2, lw // 2))
        shine(img, c, c - 0.1 * R, 0.8 * R)
        draw_face(img, c, c - 0.05 * R, 0.55 * R, "happy")
    elif level == 4:  # tee-shirt
        shape(img, TEE, lw, lambda md: tshape(md, c, R, c - 0.75 * R, c + 0.95 * R, 0.6, 0.45, 0.5, 0.35))
        d = ImageDraw.Draw(img)
        d.arc([c - 0.25 * R, c - 0.95 * R, c + 0.25 * R, c - 0.55 * R], 0, 180, fill=OUT, width=max(3, lw))
        star(img, c + 0.32 * R, c + 0.6 * R, 0.16 * R, (255, 240, 120, 255))
        shine(img, c, c, 0.8 * R)
        draw_face(img, c, c + 0.05 * R, 0.55 * R, "happy")
    elif level == 5:  # pull torsadé (manches longues vers le bas)
        m = shape(img, PULL, lw, lambda md: tshape(md, c, R, c - 0.8 * R, c + 0.85 * R, 0.62, 0.32, 0.4, 1.35))
        d = ImageDraw.Draw(img)
        for xx in (-0.35, 0.35):
            pts = [(c + xx * R + 0.07 * R * math.sin(k * 1.2), c - 0.55 * R + k * 0.1 * R) for k in range(14)]
            d.line(pts, fill=(205, 180, 255, 255), width=max(3, lw), joint="curve")
        shape(img, ((240, 225, 255), (190, 155, 245), (120, 80, 200)), lw // 2, lambda md: RR(md, c - 0.62 * R, c + 0.72 * R, c + 0.62 * R, c + 0.95 * R, 0.08 * R))
        d.arc([c - 0.28 * R, c - 1.0 * R, c + 0.28 * R, c - 0.55 * R], 0, 180, fill=OUT, width=max(3, lw))
        shine(img, c, c, 0.8 * R)
        draw_face(img, c, c - 0.05 * R, 0.5 * R, "happy")
    elif level == 6:  # manteau long à col
        shape(img, COAT, lw, lambda md: tshape(md, c, R, c - 0.85 * R, c + 1.15 * R, 0.62, 0.3, 0.35, 1.3))
        for s in (-1, 1):
            shape(img, ((230, 250, 255), (120, 210, 225), (40, 140, 160)), lw // 2, lambda md, s=s: md.polygon([(c, c - 0.3 * R), (c + s * 0.05 * R, c - 0.9 * R), (c + s * 0.45 * R, c - 0.88 * R)], fill=255))
        d = ImageDraw.Draw(img)
        d.line([(c, c - 0.3 * R), (c, c + 1.12 * R)], fill=OUT, width=max(3, lw // 2))
        for y in (0.45, 0.75):
            for s in (-1, 1):
                d.ellipse([c + s * 0.18 * R - 0.06 * R, c + y * R - 0.06 * R, c + s * 0.18 * R + 0.06 * R, c + y * R + 0.06 * R], fill=(250, 190, 40, 255), outline=OUT)
        shine(img, c, c, 0.8 * R)
        draw_face(img, c, c + 0.05 * R, 0.5 * R, "happy")
    elif level == 7:  # pyjama royal (grenouillère étoilée)
        def pj(md):
            tshape(md, c, R, c - 0.75 * R, c + 0.55 * R, 0.6, 0.32, 0.38, 1.0)
            for s in (-1, 1):
                RR(md, c + s * 0.32 * R - 0.28 * R, c + 0.3 * R, c + s * 0.32 * R + 0.28 * R, c + 1.15 * R, 0.18 * R)
        m = shape(img, PJ, lw, pj)
        for (sx, sy) in ((-0.4, -0.35), (0.42, -0.3), (-0.3, 0.75), (0.35, 0.8), (0.0, 0.5)):
            star(img, c + sx * R, c + sy * R, 0.1 * R, (255, 245, 170, 255))
        shine(img, c, c, 0.8 * R)
        draw_face(img, c, c + 0.0 * R, 0.5 * R, "happy")
        crown(img, c, c - 0.95 * R, R, lw)
        sparkles(img, c, R, ((-1.3, -1.15, 0.16), (1.3, -1.2, 0.14), (1.25, 0.9, 0.12), (-1.25, 0.85, 0.11)))
    return img.resize((side // SS, side // SS), Image.LANCZOS)


def make_bomb():
    """UNE MITE ! : petite mite gourmande aux grandes ailes (personnage inventé)."""
    R = BOMB_R * SS
    side = int(2 * BOMB_R * 1.8) * SS
    img = Image.new("RGBA", (side, side), NONE)
    c = side / 2
    lw = max(3, int(0.06 * R))
    d = ImageDraw.Draw(img)
    for s in (-1, 1):
        d.line([(c + s * 0.2 * R, c - 0.6 * R), (c + s * 0.55 * R, c - 1.35 * R)], fill=OUT, width=max(3, lw))
        d.ellipse([c + s * 0.55 * R - 0.1 * R, c - 1.45 * R, c + s * 0.55 * R + 0.1 * R, c - 1.25 * R], fill=OUT)
    for s in (-1, 1):
        shape(img, MOTH, lw, lambda md, s=s: E(md, c + s * 0.95 * R, c - 0.25 * R, 0.6 * R, 0.5 * R))
        shape(img, MOTH, lw, lambda md, s=s: E(md, c + s * 0.8 * R, c + 0.45 * R, 0.4 * R, 0.35 * R))
        d2 = ImageDraw.Draw(img)
        d2.ellipse([c + s * 0.95 * R - 0.18 * R, c - 0.43 * R, c + s * 0.95 * R + 0.18 * R, c - 0.07 * R], fill=(150, 120, 200, 255), outline=OUT)
    shape(img, ((220, 205, 185), (160, 140, 115), (100, 85, 65)), lw, lambda md: E(md, c, c, 0.55 * R, 0.8 * R))
    shine(img, c, c, 0.55 * R)
    draw_face(img, c, c - 0.1 * R, 0.5 * R, "open")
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
    sheet = Image.new("RGBA", (W, H), (255, 216, 196, 255))
    x = 20
    for s in sprites:
        sheet.alpha_composite(s, (x, (H - s.height) // 2)); x += s.width + 40
    sheet.convert("RGB").save(os.path.join(os.path.dirname(os.path.abspath(__file__)), "sheet.png"))

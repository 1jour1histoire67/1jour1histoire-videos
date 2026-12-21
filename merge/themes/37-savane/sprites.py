"""SAVANE MERGE (épisode 37) : suricate → éléphant royal + UNE TEMPÊTE DE SABLE ! (rebondissement).
Tous les personnages sont inventés (aucune marque ni logo)."""
import math
from PIL import Image, ImageDraw, ImageFilter
from sprites_base import gradient_fill, draw_face, star

SS = 3
LEVELS = [
    ("SURICATE",       "Suricate",       24),
    ("PHACOCHÈRE",     "Phacochère",     36),
    ("ZÈBRE",          "Zèbre",          50),
    ("GUÉPARD",        "Guépard",        64),
    ("LION",           "Lion",           80),
    ("GIRAFE",         "Girafe",         98),
    ("HIPPOPOTAME",    "Hippopotame",   120),
    ("ÉLÉPHANT ROYAL", "Éléphant royal", 150),
]
BOMB_R = 50
OUT = (40, 35, 30, 255)
NONE = (0, 0, 0, 0)

MEER = ((255, 230, 180), (225, 175, 110), (165, 115, 60))
WART = ((240, 190, 170), (185, 120, 100), (120, 70, 55))
TUSK = ((255, 255, 245), (245, 238, 215), (200, 190, 160))
WHITE = ((255, 255, 255), (245, 245, 245), (200, 200, 205))
BLACK = ((90, 90, 100), (40, 40, 48), (10, 10, 15))
CHEE = ((255, 235, 150), (250, 195, 60), (200, 140, 20))
LION = ((255, 220, 140), (240, 170, 60), (190, 115, 20))
MANE = ((235, 140, 60), (190, 85, 20), (120, 45, 5))
GIR = ((255, 240, 170), (250, 205, 80), (210, 150, 30))
SPOT = ((220, 140, 70), (180, 95, 35), (120, 55, 15))
HIPPO = ((215, 195, 235), (165, 140, 200), (105, 85, 145))
PINK = ((255, 210, 225), (250, 160, 190), (205, 100, 140))
ELE = ((220, 230, 240), (165, 180, 200), (105, 120, 145))
GOLD = ((255, 250, 200), (255, 205, 55), (210, 130, 0))
RUBY = ((255, 170, 170), (230, 40, 70), (150, 10, 35))
SAND = ((255, 240, 200), (235, 200, 130), (185, 140, 70))
NOSE = ((90, 70, 70), (40, 30, 30), (10, 5, 5))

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





def ears(img, c, cy, R, lw, cols, dx, dy, r, inner=None):
    for s in (-1, 1):
        m = shape(img, cols, lw, lambda md, s=s: E(md, c + s * dx * R, cy + dy * R, r * R, r * R))
        if inner:
            inside(img, m, lw, lambda d, s=s: d.ellipse([c + s * dx * R - r * 0.55 * R, cy + dy * R - r * 0.55 * R, c + s * dx * R + r * 0.55 * R, cy + dy * R + r * 0.55 * R], fill=inner))


def nose(img, c, y, R, lw, w=0.12):
    shape(img, NOSE, lw // 2, lambda md: E(md, c, y, w * R, w * 0.7 * R))


def crown(img, c, cy, R, lw):
    shape(img, GOLD, lw // 2, lambda md: md.polygon([(c - 0.45 * R, cy + 0.22 * R), (c - 0.45 * R, cy - 0.18 * R), (c - 0.22 * R, cy + 0.04 * R), (c, cy - 0.3 * R), (c + 0.22 * R, cy + 0.04 * R), (c + 0.45 * R, cy - 0.18 * R), (c + 0.45 * R, cy + 0.22 * R)], fill=255))
    shape(img, RUBY, lw // 3, lambda md: E(md, c, cy + 0.06 * R, 0.07 * R, 0.07 * R))


def make_sprite(level):
    _, _, r = LEVELS[level]
    margin = 1.7 if level >= 4 else 1.6
    side = int(2 * r * margin) * SS
    img = Image.new("RGBA", (side, side), NONE)
    c = side / 2
    R = r * SS
    lw = max(3, int(0.07 * R))
    if level == 0:  # suricate
        ears(img, c, c, R, lw, MEER, 0.62, -0.45, 0.2)
        shape(img, MEER, lw, lambda md: E(md, c, c + 0.05 * R, 0.78 * R, 0.92 * R))
        for s in (-1, 1):
            shape(img, BLACK, 0, lambda md, s=s: E(md, c + s * 0.3 * R, c - 0.08 * R, 0.24 * R, 0.2 * R))
        shape(img, ((255, 245, 220), (250, 228, 185), (215, 190, 140)), 0, lambda md: E(md, c, c + 0.45 * R, 0.4 * R, 0.32 * R))
        nose(img, c, c + 0.22 * R, R, lw, 0.1)
        shine(img, c, c, 0.9 * R)
        draw_face(img, c, c - 0.02 * R, 0.62 * R, "happy")
    elif level == 1:  # phacochère
        ears(img, c, c, R, lw, WART, 0.7, -0.6, 0.22)
        shape(img, WART, lw, lambda md: E(md, c, c + 0.05 * R, 0.92 * R, 0.82 * R))
        shape(img, MANE, lw // 2, lambda md: md.polygon([(c - 0.25 * R, c - 0.72 * R), (c - 0.1 * R, c - 1.1 * R), (c + 0.05 * R, c - 0.75 * R), (c + 0.2 * R, c - 1.05 * R), (c + 0.3 * R, c - 0.7 * R)], fill=255))
        for s in (-1, 1):
            shape(img, TUSK, lw // 2, lambda md, s=s: md.polygon([(c + s * 0.3 * R, c + 0.45 * R), (c + s * 0.45 * R, c + 0.45 * R), (c + s * 0.6 * R, c - 0.05 * R)], fill=255))
        shape(img, PINK, lw // 2, lambda md: E(md, c, c + 0.42 * R, 0.32 * R, 0.24 * R))
        d = ImageDraw.Draw(img)
        for s in (-1, 1):
            d.ellipse([c + s * 0.1 * R - 0.05 * R, c + 0.37 * R, c + s * 0.1 * R + 0.05 * R, c + 0.47 * R], fill=(120, 40, 60, 255))
        shine(img, c, c, R)
        draw_face(img, c, c - 0.1 * R, 0.62 * R, "happy")
    elif level == 2:  # zèbre
        ears(img, c, c, R, lw, WHITE, 0.55, -0.85, 0.22, (40, 40, 48, 255))
        shape(img, BLACK, lw // 2, lambda md: md.polygon([(c - 0.15 * R, c - 0.75 * R), (c, c - 1.1 * R), (c + 0.15 * R, c - 0.75 * R)], fill=255))
        m = shape(img, WHITE, lw, lambda md: E(md, c, c, 0.82 * R, 0.95 * R))
        def stripes(d):
            for k, y in enumerate((-0.7, -0.4, -0.1)):
                for s in (-1, 1):
                    d.polygon([(c + s * 0.85 * R, c + (y - 0.08) * R), (c + s * 0.45 * R, c + (y + 0.02) * R), (c + s * 0.85 * R, c + (y + 0.12) * R)], fill=(35, 35, 42, 255))
            d.polygon([(c - 0.12 * R, c - 0.95 * R), (c + 0.12 * R, c - 0.95 * R), (c, c - 0.6 * R)], fill=(35, 35, 42, 255))
        inside(img, m, lw, stripes)
        shape(img, ((150, 150, 160), (90, 90, 100), (50, 50, 60)), lw // 2, lambda md: E(md, c, c + 0.55 * R, 0.5 * R, 0.33 * R))
        d = ImageDraw.Draw(img)
        for s in (-1, 1):
            d.ellipse([c + s * 0.2 * R - 0.06 * R, c + 0.5 * R, c + s * 0.2 * R + 0.06 * R, c + 0.62 * R], fill=(20, 20, 25, 255))
        shine(img, c, c, R)
        draw_face(img, c, c - 0.15 * R, 0.62 * R, "happy")
    elif level == 3:  # guépard
        ears(img, c, c, R, lw, CHEE, 0.6, -0.7, 0.22, (255, 240, 200, 255))
        m = shape(img, CHEE, lw, lambda md: E(md, c, c + 0.05 * R, 0.92 * R, 0.85 * R))
        inside(img, m, lw, lambda d: [d.ellipse([c + x * R - 0.06 * R, c + y * R - 0.06 * R, c + x * R + 0.06 * R, c + y * R + 0.06 * R], fill=(60, 40, 20, 255)) for x, y in ((-0.6, -0.3), (-0.35, -0.6), (0, -0.65), (0.35, -0.6), (0.6, -0.3), (-0.75, 0.15), (0.75, 0.15), (-0.2, -0.4), (0.2, -0.4))])
        shape(img, ((255, 255, 240), (252, 240, 210), (220, 200, 160)), 0, lambda md: E(md, c, c + 0.45 * R, 0.42 * R, 0.3 * R))
        d = ImageDraw.Draw(img)
        for s in (-1, 1):
            d.line([(c + s * 0.37 * R, c + 0.02 * R), (c + s * 0.25 * R, c + 0.42 * R)], fill=(40, 25, 15, 255), width=max(2, int(0.05 * R)))
        nose(img, c, c + 0.3 * R, R, lw)
        shine(img, c, c, R)
        draw_face(img, c, c - 0.1 * R, 0.62 * R, "happy")
    elif level == 4:  # lion
        def mane(md):
            pts = []
            for k in range(28):
                a = k / 28 * 2 * math.pi
                rr = 1.08 * R if k % 2 == 0 else 0.88 * R
                pts.append((c + rr * math.cos(a), c + rr * math.sin(a)))
            md.polygon(pts, fill=255)
        shape(img, MANE, lw, mane)
        ears(img, c, c, R, lw, LION, 0.5, -0.55, 0.16, (255, 220, 190, 255))
        shape(img, LION, lw, lambda md: E(md, c, c + 0.05 * R, 0.68 * R, 0.66 * R))
        shape(img, ((255, 250, 230), (252, 235, 200), (215, 190, 150)), 0, lambda md: E(md, c, c + 0.38 * R, 0.33 * R, 0.24 * R))
        nose(img, c, c + 0.25 * R, R, lw)
        shine(img, c, c, 0.8 * R)
        draw_face(img, c, c - 0.05 * R, 0.5 * R, "happy")
    elif level == 5:  # girafe
        for s in (-1, 1):
            shape(img, SPOT, lw // 2, lambda md, s=s: RR(md, c + s * 0.3 * R - 0.06 * R, c - 1.2 * R, c + s * 0.3 * R + 0.06 * R, c - 0.6 * R, 0.05 * R))
            shape(img, SPOT, lw // 2, lambda md, s=s: E(md, c + s * 0.3 * R, c - 1.2 * R, 0.12 * R, 0.12 * R))
        ears(img, c, c, R, lw, GIR, 0.75, -0.5, 0.18, (255, 200, 170, 255))
        m = shape(img, GIR, lw, lambda md: E(md, c, c, 0.75 * R, 0.95 * R))
        inside(img, m, lw, lambda d: [d.rounded_rectangle([c + x * R - s * R, c + y * R - s * R, c + x * R + s * R, c + y * R + s * 0.8 * R], radius=s * 0.4 * R, fill=(200, 120, 50, 255)) for x, y, s in ((-0.55, -0.45, 0.14), (0.55, -0.45, 0.14), (-0.1, -0.75, 0.12), (0.62, 0.15, 0.11), (-0.62, 0.15, 0.11))])
        shape(img, ((255, 230, 200), (245, 200, 155), (200, 150, 100)), lw // 2, lambda md: E(md, c, c + 0.55 * R, 0.5 * R, 0.35 * R))
        d = ImageDraw.Draw(img)
        for s in (-1, 1):
            d.ellipse([c + s * 0.2 * R - 0.05 * R, c + 0.5 * R, c + s * 0.2 * R + 0.05 * R, c + 0.6 * R], fill=(100, 50, 20, 255))
        shine(img, c, c, R)
        draw_face(img, c, c - 0.15 * R, 0.6 * R, "happy")
    elif level == 6:  # hippopotame
        ears(img, c, c, R, lw, HIPPO, 0.55, -0.82, 0.17, (240, 170, 200, 255))
        shape(img, HIPPO, lw, lambda md: E(md, c, c - 0.2 * R, 0.78 * R, 0.68 * R))
        for s in (-1, 1):
            shape(img, HIPPO, lw, lambda md, s=s: E(md, c + s * 0.35 * R, c - 0.72 * R, 0.2 * R, 0.18 * R))
        shape(img, HIPPO, lw, lambda md: E(md, c, c + 0.45 * R, 0.98 * R, 0.55 * R))
        d = ImageDraw.Draw(img)
        for s in (-1, 1):
            d.ellipse([c + s * 0.35 * R - 0.08 * R, c + 0.25 * R, c + s * 0.35 * R + 0.08 * R, c + 0.4 * R], fill=(70, 50, 90, 255))
            shape(img, TUSK, lw // 3, lambda md, s=s: RR(md, c + s * 0.45 * R - 0.08 * R, c + 0.68 * R, c + s * 0.45 * R + 0.08 * R, c + 0.92 * R, 0.03 * R))
        d.arc([c - 0.4 * R, c + 0.3 * R, c + 0.4 * R, c + 0.8 * R], 20, 160, fill=(70, 50, 90, 255), width=max(2, int(0.04 * R)))
        shine(img, c, c - 0.2 * R, 0.8 * R)
        draw_face(img, c, c - 0.62 * R, 0.5 * R, "happy")
    elif level == 7:  # éléphant royal
        g = Image.new("RGBA", img.size, NONE); gd = ImageDraw.Draw(g)
        cols = [(255, 230, 110, 210), (255, 180, 120, 200), (150, 220, 255, 200), (255, 255, 255, 190)]
        for k in range(16):
            a = k / 16 * 6.283
            gd.polygon([(c + 0.6 * R * math.cos(a - 0.1), c + 0.6 * R * math.sin(a - 0.1)), (c + 1.5 * R * math.cos(a), c + 1.5 * R * math.sin(a)),
                        (c + 0.6 * R * math.cos(a + 0.1), c + 0.6 * R * math.sin(a + 0.1))], fill=cols[k % 4])
        img.alpha_composite(g.filter(ImageFilter.GaussianBlur(R * 0.03)))
        ears(img, c, c, R, lw, ELE, 0.72, -0.05, 0.5, (250, 190, 210, 255))
        shape(img, ELE, lw, lambda md: E(md, c, c - 0.05 * R, 0.62 * R, 0.68 * R))
        shape(img, ELE, lw, lambda md: md.polygon([(c - 0.2 * R, c + 0.2 * R), (c + 0.2 * R, c + 0.2 * R), (c + 0.15 * R, c + 0.75 * R), (c + 0.4 * R, c + 0.85 * R), (c + 0.35 * R, c + 1.0 * R), (c - 0.05 * R, c + 0.95 * R), (c - 0.15 * R, c + 0.8 * R)], fill=255))
        for s in (-1, 1):
            shape(img, TUSK, lw // 2, lambda md, s=s: md.polygon([(c + s * 0.22 * R, c + 0.35 * R), (c + s * 0.38 * R, c + 0.35 * R), (c + s * 0.5 * R, c + 0.75 * R)], fill=255))
        shine(img, c, c - 0.1 * R, 0.7 * R)
        draw_face(img, c, c - 0.12 * R, 0.5 * R, "happy")
        crown(img, c, c - 0.9 * R, R, lw)
        sparkles(img, c, R, ((-1.2, -0.9, 0.16), (1.25, -1.05, 0.14), (1.2, 0.9, 0.12), (-1.25, 0.8, 0.11)))
    return img.resize((side // SS, side // SS), Image.LANCZOS)


def make_bomb():
    """UNE TEMPÊTE DE SABLE ! : petit tourbillon de sable grognon (personnage inventé)."""
    R = BOMB_R * SS
    side = int(2 * BOMB_R * 1.8) * SS
    img = Image.new("RGBA", (side, side), NONE)
    c = side / 2
    lw = max(3, int(0.06 * R))
    def funnel(md):
        md.polygon([(c - 1.1 * R, c - 0.9 * R), (c + 1.1 * R, c - 0.9 * R), (c + 0.25 * R, c + 1.0 * R), (c - 0.15 * R, c + 1.0 * R)], fill=255)
        E(md, c, c - 0.9 * R, 1.1 * R, 0.3 * R)
    m = shape(img, SAND, lw, funnel)
    def swirls(d):
        for y, w in ((-0.55, 0.85), (-0.15, 0.62), (0.25, 0.42), (0.6, 0.25)):
            d.arc([c - w * R, c + (y - 0.12) * R, c + w * R, c + (y + 0.12) * R], 10, 170, fill=(190, 140, 70, 255), width=max(2, int(0.05 * R)))
    inside(img, m, lw, swirls)
    for x, y, s in ((-1.3, 0.2, 0.1), (1.3, -0.1, 0.12), (-1.1, 0.7, 0.07), (1.05, 0.6, 0.08)):
        shape(img, SAND, lw // 3, lambda md, x=x, y=y, s=s: E(md, c + x * R, c + y * R, s * R, s * R))
    draw_face(img, c, c - 0.35 * R, 0.6 * R, "sweat")
    return img.resize((side // SS, side // SS), Image.LANCZOS)


def silhouette(img, col=(140, 90, 40, 255), glow=(255, 255, 255)):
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
    sheet = Image.new("RGBA", (W, H), (255, 228, 170, 255))
    x = 20
    for s in sprites:
        sheet.alpha_composite(s, (x, (H - s.height) // 2)); x += s.width + 40
    sheet.convert("RGB").save(os.path.join(os.path.dirname(os.path.abspath(__file__)), "sheet.png"))

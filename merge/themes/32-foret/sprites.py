"""FORÊT MERGE (épisode 32) : gland → chêne royal + UN PUTOIS ! (rebondissement).
Tous les personnages sont inventés (aucune marque ni logo)."""
import math
from PIL import Image, ImageDraw, ImageFilter
from sprites_base import gradient_fill, draw_face, star

SS = 3
LEVELS = [
    ("GLAND",        "Gland",        24),
    ("CHAMPIGNON",   "Champignon",   36),
    ("HÉRISSON",     "Hérisson",     50),
    ("ÉCUREUIL",     "Écureuil",     64),
    ("RENARD",       "Renard",       80),
    ("HIBOU",        "Hibou",        98),
    ("OURS",         "Ours",        120),
    ("CHÊNE ROYAL",  "Chêne royal", 150),
]
BOMB_R = 50
OUT = (40, 35, 30, 255)
NONE = (0, 0, 0, 0)

ACORN = ((255, 215, 150), (215, 140, 60), (150, 85, 25))
CAP = ((200, 160, 110), (130, 90, 45), (80, 50, 20))
RED = ((255, 170, 160), (235, 55, 55), (160, 20, 25))
CREAM = ((255, 255, 245), (250, 238, 210), (215, 195, 160))
SPIKE = ((190, 150, 120), (120, 85, 60), (70, 45, 30))
SQ = ((255, 200, 140), (240, 125, 45), (190, 75, 15))
FOX = ((255, 190, 120), (255, 115, 30), (200, 60, 0))
OWL = ((225, 195, 165), (165, 120, 85), (105, 70, 40))
BEAR = ((210, 160, 120), (150, 95, 55), (95, 55, 25))
TRUNK = ((210, 165, 115), (150, 100, 55), (95, 60, 25))
LEAF = ((200, 250, 160), (80, 185, 70), (30, 115, 30))
GOLD = ((255, 250, 200), (255, 205, 55), (210, 130, 0))
SKUNK = ((110, 110, 130), (45, 45, 60), (15, 15, 25))
WHITE = ((255, 255, 255), (245, 245, 240), (200, 200, 190))
SMELL = ((230, 255, 180), (170, 220, 90), (110, 160, 40))
ORANGE = ((255, 220, 140), (255, 160, 30), (210, 100, 0))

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



def leaves(img, c, top, R, lw, n=3, h=0.6):
    def f(md):
        for k in range(n):
            a = (k - (n - 1) / 2) * 0.5
            x = c + math.sin(a) * 0.3 * R
            md.ellipse([x - 0.14 * R + math.sin(a) * 0.2 * R, top - h * R, x + 0.14 * R + math.sin(a) * 0.2 * R, top + 0.05 * R], fill=255)
    shape(img, LEAF, lw // 2, f)


def pumpkin(img, c, R, lw, cols):
    cy = c + 0.1 * R
    shape(img, STEM, lw // 2, lambda md: RR(md, c - 0.12 * R, cy - 1.15 * R, c + 0.12 * R, cy - 0.6 * R, 0.06 * R))
    for x, w in ((-0.6, 0.6), (0.6, 0.6), (-0.3, 0.6), (0.3, 0.6), (0, 0.55)):
        shape(img, cols, lw, lambda md, x=x, w=w: E(md, c + x * R, cy, w * R, 0.8 * R))
    shine(img, c, cy, R)



def make_sprite(level):
    _, _, r = LEVELS[level]
    margin = 1.7 if level >= 4 else 1.6
    side = int(2 * r * margin) * SS
    img = Image.new("RGBA", (side, side), NONE)
    c = side / 2
    R = r * SS
    lw = max(3, int(0.07 * R))
    if level == 0:  # gland
        shape(img, ACORN, lw, lambda md: E(md, c, c + 0.2 * R, 0.78 * R, 0.85 * R))
        shine(img, c, c + 0.3 * R, 0.9 * R)
        shape(img, CAP, lw, lambda md: md.chord([c - 0.95 * R, c - 0.95 * R, c + 0.95 * R, c + 0.35 * R], 180, 360, fill=255))
        shape(img, CAP, lw // 2, lambda md: RR(md, c - 0.1 * R, c - 1.25 * R, c + 0.1 * R, c - 0.8 * R, 0.05 * R))
        draw_face(img, c, c + 0.35 * R, 0.55 * R, "happy")
    elif level == 1:  # champignon
        shape(img, CREAM, lw, lambda md: RR(md, c - 0.45 * R, c - 0.2 * R, c + 0.45 * R, c + 1.0 * R, 0.25 * R))
        m = shape(img, RED, lw, lambda md: md.chord([c - 1.05 * R, c - 1.05 * R, c + 1.05 * R, c + 0.35 * R], 180, 360, fill=255))
        inside(img, m, lw, lambda d: [d.ellipse([c + x * R - s * R, c + y * R - s * R, c + x * R + s * R, c + y * R + s * R], fill=(255, 255, 255, 255)) for x, y, s in ((-0.5, -0.45, 0.15), (0.1, -0.75, 0.13), (0.55, -0.35, 0.14), (-0.05, -0.3, 0.1))])
        draw_face(img, c, c + 0.4 * R, 0.5 * R, "happy")
    elif level == 2:  # hérisson
        def spikes(md):
            pts = []
            for k in range(15):
                a = math.pi * (1.0 + k / 14)
                rr = 1.05 * R if k % 2 == 0 else 0.75 * R
                pts.append((c + 0.1 * R + rr * math.cos(a), c + 0.15 * R + rr * 0.95 * math.sin(a)))
            pts += [(c + 1.1 * R, c + 0.55 * R), (c - 0.9 * R, c + 0.55 * R)]
            md.polygon(pts, fill=255)
        shape(img, SPIKE, lw, spikes)
        shape(img, CREAM, lw, lambda md: E(md, c - 0.05 * R, c + 0.25 * R, 0.7 * R, 0.58 * R))
        shape(img, ((90, 70, 70), (40, 30, 30), (10, 5, 5)), lw // 2, lambda md: E(md, c - 0.05 * R, c + 0.42 * R, 0.1 * R, 0.08 * R))
        draw_face(img, c - 0.05 * R, c + 0.2 * R, 0.55 * R, "happy")
    elif level == 3:  # écureuil
        shape(img, SQ, lw, lambda md: E(md, c + 0.55 * R, c - 0.2 * R, 0.55 * R, 0.95 * R))
        for s in (-1, 1):
            shape(img, SQ, lw // 2, lambda md, s=s: md.polygon([(c - 0.15 * R + s * 0.4 * R, c - 0.95 * R), (c - 0.15 * R + s * 0.15 * R, c - 0.45 * R), (c - 0.15 * R + s * 0.65 * R, c - 0.45 * R)], fill=255))
        shape(img, SQ, lw, lambda md: E(md, c - 0.15 * R, c + 0.15 * R, 0.78 * R, 0.78 * R))
        shape(img, CREAM, 0, lambda md: E(md, c - 0.15 * R, c + 0.5 * R, 0.45 * R, 0.32 * R))
        shine(img, c - 0.15 * R, c + 0.15 * R, 0.8 * R)
        draw_face(img, c - 0.15 * R, c + 0.1 * R, 0.55 * R, "happy")
    elif level == 4:  # renard
        for s in (-1, 1):
            m = shape(img, FOX, lw, lambda md, s=s: md.polygon([(c + s * 0.85 * R, c - 1.05 * R), (c + s * 0.2 * R, c - 0.5 * R), (c + s * 0.95 * R, c - 0.2 * R)], fill=255))
        shape(img, FOX, lw, lambda md: md.polygon([(c - 1.0 * R, c - 0.45 * R), (c + 1.0 * R, c - 0.45 * R), (c + 0.85 * R, c + 0.3 * R), (c, c + 0.95 * R), (c - 0.85 * R, c + 0.3 * R)], fill=255) or E(md, c, c - 0.2 * R, 0.95 * R, 0.6 * R))
        shape(img, WHITE, 0, lambda md: md.polygon([(c - 0.85 * R, c + 0.2 * R), (c - 0.2 * R, c + 0.1 * R), (c, c + 0.88 * R)], fill=255) or md.polygon([(c + 0.85 * R, c + 0.2 * R), (c + 0.2 * R, c + 0.1 * R), (c, c + 0.88 * R)], fill=255))
        shape(img, ((90, 70, 70), (40, 30, 30), (10, 5, 5)), lw // 2, lambda md: E(md, c, c + 0.78 * R, 0.12 * R, 0.09 * R))
        shine(img, c, c - 0.1 * R, R)
        draw_face(img, c, c + 0.05 * R, 0.6 * R, "happy")
    elif level == 5:  # hibou
        for s in (-1, 1):
            shape(img, OWL, lw, lambda md, s=s: md.polygon([(c + s * 0.75 * R, c - 1.15 * R), (c + s * 0.3 * R, c - 0.7 * R), (c + s * 0.85 * R, c - 0.55 * R)], fill=255))
        m = shape(img, OWL, lw, lambda md: E(md, c, c + 0.1 * R, 0.88 * R, 1.0 * R))
        inside(img, m, lw, lambda d: d.ellipse([c - 0.5 * R, c + 0.2 * R, c + 0.5 * R, c + 1.05 * R], fill=(250, 230, 200, 255)))
        for s in (-1, 1):
            shape(img, CREAM, lw // 2, lambda md, s=s: E(md, c + s * 0.33 * R, c - 0.3 * R, 0.3 * R, 0.3 * R))
        draw_face(img, c, c - 0.25 * R, 0.85 * R, "happy")
        shape(img, ORANGE, lw // 2, lambda md: md.polygon([(c - 0.1 * R, c - 0.12 * R), (c + 0.1 * R, c - 0.12 * R), (c, c + 0.1 * R)], fill=255))
    elif level == 6:  # ours
        for s in (-1, 1):
            m = shape(img, BEAR, lw, lambda md, s=s: E(md, c + s * 0.68 * R, c - 0.7 * R, 0.3 * R, 0.3 * R))
            inside(img, m, lw, lambda d, s=s: d.ellipse([c + s * 0.68 * R - 0.15 * R, c - 0.85 * R, c + s * 0.68 * R + 0.15 * R, c - 0.55 * R], fill=(240, 190, 160, 255)))
        shape(img, BEAR, lw, lambda md: E(md, c, c + 0.05 * R, 0.95 * R, 0.88 * R))
        shape(img, CREAM, lw // 2, lambda md: E(md, c, c + 0.42 * R, 0.4 * R, 0.3 * R))
        shape(img, ((90, 70, 70), (40, 30, 30), (10, 5, 5)), lw // 2, lambda md: E(md, c, c + 0.3 * R, 0.12 * R, 0.08 * R))
        shine(img, c, c, R)
        draw_face(img, c, c + 0.05 * R, 0.62 * R, "happy")
    elif level == 7:  # chêne royal
        g = Image.new("RGBA", img.size, NONE); gd = ImageDraw.Draw(g)
        cols = [(255, 230, 110, 210), (150, 230, 120, 200), (255, 150, 90, 200), (255, 255, 255, 190)]
        for k in range(16):
            a = k / 16 * 6.283
            gd.polygon([(c + 0.6 * R * math.cos(a - 0.1), c + 0.6 * R * math.sin(a - 0.1)), (c + 1.5 * R * math.cos(a), c + 1.5 * R * math.sin(a)),
                        (c + 0.6 * R * math.cos(a + 0.1), c + 0.6 * R * math.sin(a + 0.1))], fill=cols[k % 4])
        img.alpha_composite(g.filter(ImageFilter.GaussianBlur(R * 0.03)))
        shape(img, TRUNK, lw, lambda md: md.polygon([(c - 0.35 * R, c - 0.1 * R), (c + 0.35 * R, c - 0.1 * R), (c + 0.45 * R, c + 0.95 * R), (c - 0.45 * R, c + 0.95 * R)], fill=255))
        shape(img, LEAF, lw, lambda md: [E(md, c + x * R, c + y * R, s * R, s * R) for x, y, s in ((-0.55, -0.2, 0.45), (0.55, -0.2, 0.45), (0, -0.55, 0.55), (-0.35, -0.7, 0.4), (0.35, -0.7, 0.4))])
        for x, y in ((-0.6, -0.3), (0.5, -0.55), (0.1, -0.85), (-0.3, -0.55), (0.65, -0.15)):
            shape(img, ACORN, lw // 3, lambda md, x=x, y=y: E(md, c + x * R, c + y * R, 0.08 * R, 0.1 * R))
        draw_face(img, c, c + 0.4 * R, 0.5 * R, "happy")
        cy = c - 1.1 * R
        shape(img, GOLD, lw // 2, lambda md: md.polygon([(c - 0.4 * R, cy + 0.22 * R), (c - 0.4 * R, cy - 0.15 * R), (c - 0.2 * R, cy + 0.05 * R), (c, cy - 0.25 * R), (c + 0.2 * R, cy + 0.05 * R), (c + 0.4 * R, cy - 0.15 * R), (c + 0.4 * R, cy + 0.22 * R)], fill=255))
        sparkles(img, c, R, ((-1.2, -0.9, 0.16), (1.25, -1.05, 0.14), (1.2, 0.9, 0.12), (-1.25, 0.8, 0.11)))
    return img.resize((side // SS, side // SS), Image.LANCZOS)


def make_bomb():
    """UN PUTOIS ! : petit putois farceur (personnage inventé)."""
    R = BOMB_R * SS
    side = int(2 * BOMB_R * 1.8) * SS
    img = Image.new("RGBA", (side, side), NONE)
    c = side / 2
    lw = max(3, int(0.06 * R))
    for x, y, s in ((-1.15, -0.9, 0.22), (-1.35, -0.45, 0.17), (1.2, -1.05, 0.2), (1.4, -0.6, 0.15)):
        shape(img, SMELL, lw // 2, lambda md, x=x, y=y, s=s: E(md, c + x * R, c + y * R, s * R, s * R))
    m = shape(img, SKUNK, lw, lambda md: E(md, c + 0.55 * R, c - 0.45 * R, 0.5 * R, 0.9 * R))
    inside(img, m, lw, lambda d: d.ellipse([c + 0.45 * R, c - 1.25 * R, c + 0.65 * R, c + 0.2 * R], fill=(255, 255, 255, 255)))
    for s in (-1, 1):
        shape(img, SKUNK, lw, lambda md, s=s: E(md, c + s * 0.5 * R, c - 0.6 * R, 0.2 * R, 0.22 * R))
    m = shape(img, SKUNK, lw, lambda md: E(md, c, c + 0.15 * R, 0.85 * R, 0.78 * R))
    inside(img, m, lw, lambda d: d.polygon([(c - 0.12 * R, c - 0.7 * R), (c + 0.12 * R, c - 0.7 * R), (c + 0.05 * R, c - 0.15 * R), (c - 0.05 * R, c - 0.15 * R)], fill=(255, 255, 255, 255)))
    shape(img, ((255, 200, 210), (255, 140, 170), (200, 80, 110)), lw // 2, lambda md: E(md, c, c + 0.42 * R, 0.1 * R, 0.07 * R))
    draw_face(img, c, c + 0.1 * R, 0.6 * R, "sweat")
    return img.resize((side // SS, side // SS), Image.LANCZOS)


def silhouette(img, col=(110, 70, 40, 255), glow=(255, 255, 255)):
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
    sheet = Image.new("RGBA", (W, H), (255, 236, 150, 255))
    x = 20
    for s in sprites:
        sheet.alpha_composite(s, (x, (H - s.height) // 2)); x += s.width + 40
    sheet.convert("RGB").save(os.path.join(os.path.dirname(os.path.abspath(__file__)), "sheet.png"))

"""FÊTE MERGE (épisode 42) : confetti → feu d'artifice + UNE ÉPINGLE ! (rebondissement).
Tous les personnages sont inventés (aucune marque ni logo)."""
import math
from PIL import Image, ImageDraw, ImageFilter
from sprites_base import gradient_fill, draw_face, star

SS = 3
LEVELS = [
    ("CONFETTI",       "Confetti",         24),
    ("SERPENTIN",      "Serpentin",        36),
    ("BALLON",         "Ballon",           50),
    ("CHAPEAU",        "Chapeau de fête",  64),
    ("LAMPION",        "Lampion",          80),
    ("PIÑATA",         "Piñata",           98),
    ("MONTGOLFIÈRE",   "Montgolfière",    120),
    ("FEU D'ARTIFICE", "Feu d'artifice",  150),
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


TURQ = ((200, 250, 245), (40, 200, 195), (15, 130, 130))
BLUE = ((190, 220, 255), (70, 140, 240), (30, 80, 170))
GREEN = ((210, 250, 190), (110, 210, 80), (50, 140, 30))
PIN = ((255, 255, 255), (205, 215, 230), (120, 130, 150))
BASKET = ((245, 210, 160), (200, 140, 75), (130, 85, 35))



def make_sprite(level):
    _, _, r = LEVELS[level]
    margin = 1.7 if level >= 4 else 1.6
    side = int(2 * r * margin) * SS
    img = Image.new("RGBA", (side, side), NONE)
    c = side / 2
    R = r * SS
    lw = max(3, int(0.07 * R))
    d = ImageDraw.Draw(img)
    if level == 0:  # confetti rond
        shape(img, PINK, lw, lambda md: E(md, c, c, 0.95 * R, 0.95 * R))
        for x, y in ((-0.55, -0.45), (0.5, -0.5), (0.0, -0.72), (0.62, 0.35), (-0.62, 0.4)):
            ImageDraw.Draw(img).ellipse([c + x * R - 0.09 * R, c + y * R - 0.09 * R, c + x * R + 0.09 * R, c + y * R + 0.09 * R], fill=(255, 240, 120, 255))
        shine(img, c, c, 0.9 * R)
        draw_face(img, c, c + 0.08 * R, 0.55 * R, "happy")
    elif level == 1:  # serpentin (ruban en spirale)
        pts = []
        for k in range(120):
            t = k / 119 * 4 * math.pi
            rr = 0.25 * R + 0.65 * R * k / 119
            pts.append((c + rr * math.cos(t), c + rr * math.sin(t)))
        d.line(pts, fill=OUT, width=int(0.36 * R), joint="curve")
        d.line(pts, fill=TURQ[1] + (255,), width=int(0.24 * R), joint="curve")
        shape(img, TURQ, lw, lambda md: E(md, c, c, 0.5 * R, 0.5 * R))
        shine(img, c, c, 0.5 * R)
        draw_face(img, c, c + 0.03 * R, 0.42 * R, "happy")
    elif level == 2:  # ballon
        d.line([(c, c + 0.95 * R), (c - 0.15 * R, c + 1.2 * R), (c + 0.1 * R, c + 1.45 * R)], fill=OUT, width=max(2, lw // 2))
        shape(img, RED, lw, lambda md: md.polygon([(c - 0.12 * R, c + 1.02 * R), (c + 0.12 * R, c + 1.02 * R), (c, c + 0.85 * R)], fill=255))
        shape(img, RED, lw, lambda md: E(md, c, c - 0.05 * R, 0.82 * R, 0.95 * R))
        shine(img, c, c - 0.05 * R, 0.85 * R)
        draw_face(img, c, c + 0.05 * R, 0.5 * R, "happy")
    elif level == 3:  # chapeau de fête (cône)
        shape(img, VIOL, lw, lambda md: md.polygon([(c, c - 1.05 * R), (c + 0.85 * R, c + 0.8 * R), (c - 0.85 * R, c + 0.8 * R)], fill=255))
        dd = ImageDraw.Draw(img)
        for t in (0.3, 0.6):
            y = c - 1.05 * R + t * 1.85 * R; hw = 0.85 * R * t
            dd.line([(c - hw + 0.06 * R, y), (c + hw - 0.06 * R, y)], fill=(255, 225, 80, 255), width=int(0.1 * R))
        shape(img, GOLD, lw // 2, lambda md: E(md, c, c - 1.08 * R, 0.2 * R, 0.2 * R))
        shape(img, GOLD, lw // 2, lambda md: RR(md, c - 0.95 * R, c + 0.72 * R, c + 0.95 * R, c + 0.95 * R, 0.1 * R))
        shine(img, c + 0.1 * R, c + 0.2 * R, 0.6 * R)
        draw_face(img, c, c + 0.35 * R, 0.45 * R, "happy")
    elif level == 4:  # lampion
        shape(img, GOLD, lw // 2, lambda md: RR(md, c - 0.35 * R, c - 1.0 * R, c + 0.35 * R, c - 0.78 * R, 0.05 * R))
        shape(img, GOLD, lw // 2, lambda md: RR(md, c - 0.35 * R, c + 0.78 * R, c + 0.35 * R, c + 1.0 * R, 0.05 * R))
        shape(img, ORANGE, lw, lambda md: E(md, c, c, 1.0 * R, 0.85 * R))
        dd = ImageDraw.Draw(img)
        for x in (-0.55, 0.55):
            dd.arc([c - abs(x) * R, c - 0.83 * R, c + abs(x) * R, c + 0.83 * R], 90 if x < 0 else 270, 270 if x < 0 else 90, fill=(200, 90, 20, 255), width=max(2, lw // 2))
        dd.line([(c, c + 1.0 * R), (c, c + 1.3 * R)], fill=(255, 80, 60, 255), width=max(3, lw))
        shine(img, c, c, 0.9 * R)
        draw_face(img, c, c + 0.1 * R, 0.5 * R, "happy")
    elif level == 5:  # piñata étoile
        cols = [PINK, TURQ, GOLD, GREEN, VIOL]
        for k in range(5):
            a = -math.pi / 2 + k * 2 * math.pi / 5
            tip = (c + 1.05 * R * math.cos(a), c + 1.05 * R * math.sin(a))
            b1 = (c + 0.55 * R * math.cos(a - 0.45), c + 0.55 * R * math.sin(a - 0.45))
            b2 = (c + 0.55 * R * math.cos(a + 0.45), c + 0.55 * R * math.sin(a + 0.45))
            shape(img, cols[k], lw, lambda md, p=(tip, b1, b2): md.polygon(list(p), fill=255))
            dd = ImageDraw.Draw(img)
            dd.line([tip, (tip[0] + 0.1 * R * math.cos(a), tip[1] + 0.1 * R * math.sin(a))], fill=(255, 255, 255, 255), width=max(3, lw))
        shape(img, ORANGE, lw, lambda md: E(md, c, c, 0.68 * R, 0.68 * R))
        dd = ImageDraw.Draw(img)
        for y in (-0.35, 0.0, 0.35):
            dd.line([(c - 0.6 * R * math.sqrt(max(0, 1 - (y / 0.68) ** 2)), c + y * R), (c + 0.6 * R * math.sqrt(max(0, 1 - (y / 0.68) ** 2)), c + y * R)], fill=(255, 225, 90, 255), width=max(2, lw // 2))
        shine(img, c, c, 0.65 * R)
        draw_face(img, c, c + 0.05 * R, 0.45 * R, "happy")
    elif level == 6:  # montgolfière
        dd = ImageDraw.Draw(img)
        for x0, x1 in ((-0.45, -0.25), (0.45, 0.25)):
            dd.line([(c + x0 * R, c + 0.55 * R), (c + x1 * R, c + 0.95 * R)], fill=OUT, width=max(3, lw // 2))
        shape(img, BASKET, lw, lambda md: RR(md, c - 0.32 * R, c + 0.92 * R, c + 0.32 * R, c + 1.3 * R, 0.08 * R))
        shape(img, BLUE, lw, lambda md: md.ellipse([c - 0.95 * R, c - 1.15 * R, c + 0.95 * R, c + 0.65 * R], fill=255) or md.polygon([(c - 0.7 * R, c + 0.2 * R), (c + 0.7 * R, c + 0.2 * R), (c + 0.35 * R, c + 0.72 * R), (c - 0.35 * R, c + 0.72 * R)], fill=255))
        stripe = Image.new("L", img.size, 0); sd = ImageDraw.Draw(stripe)
        sd.ellipse([c - 0.45 * R, c - 1.12 * R, c + 0.45 * R, c + 0.7 * R], fill=255)
        mask_b = Image.new("L", img.size, 0); ImageDraw.Draw(mask_b).ellipse([c - 0.9 * R, c - 1.1 * R, c + 0.9 * R, c + 0.6 * R], fill=255)
        from PIL import ImageChops
        sm = ImageChops.multiply(stripe, mask_b)
        img.alpha_composite(gradient_fill(img.size, sm, *GOLD))
        dd = ImageDraw.Draw(img)
        dd.arc([c - 0.45 * R, c - 1.12 * R, c + 0.45 * R, c + 0.7 * R], 0, 360, fill=OUT, width=max(2, lw // 2))
        shine(img, c, c - 0.25 * R, 0.9 * R)
        draw_face(img, c, c - 0.15 * R, 0.5 * R, "happy")
    elif level == 7:  # feu d'artifice royal
        g = Image.new("RGBA", img.size, NONE); gd = ImageDraw.Draw(g)
        cols = [(255, 90, 140, 255), (60, 200, 200, 255), (255, 200, 40, 255), (150, 110, 235, 255), (110, 210, 80, 255), (255, 130, 50, 255)]
        for k in range(18):
            a = k / 18 * 6.283
            x1, y1 = c + 1.4 * R * math.cos(a), c + 1.4 * R * math.sin(a)
            gd.line([(c + 0.7 * R * math.cos(a), c + 0.7 * R * math.sin(a)), (x1, y1)], fill=cols[k % 6], width=int(0.09 * R))
            gd.ellipse([x1 - 0.1 * R, y1 - 0.1 * R, x1 + 0.1 * R, y1 + 0.1 * R], fill=cols[k % 6])
        img.alpha_composite(g)
        shape(img, ((255, 230, 240), (250, 110, 160), (190, 40, 100)), lw, lambda md: E(md, c, c + 0.05 * R, 0.85 * R, 0.85 * R))
        for k in range(8):
            a = k / 8 * 6.283
            star(img, c + 0.58 * R * math.cos(a), c + 0.05 * R + 0.58 * R * math.sin(a), 0.09 * R, (255, 240, 120, 255))
        shine(img, c, c + 0.05 * R, 0.8 * R)
        draw_face(img, c, c + 0.15 * R, 0.5 * R, "happy")
        crown(img, c, c - 0.92 * R, R, lw)
        sparkles(img, c, R, ((-1.25, -1.0, 0.16), (1.25, -1.05, 0.14), (1.25, 0.9, 0.12), (-1.25, 0.85, 0.11)))
    return img.resize((side // SS, side // SS), Image.LANCZOS)


def make_bomb():
    """UNE ÉPINGLE ! : épingle piquante grognonne qui fait éclater les ballons (personnage inventé)."""
    R = BOMB_R * SS
    side = int(2 * BOMB_R * 1.8) * SS
    img = Image.new("RGBA", (side, side), NONE)
    c = side / 2
    lw = max(3, int(0.06 * R))
    shape(img, PIN, lw, lambda md: md.polygon([(c - 0.16 * R, c + 0.3 * R), (c + 0.16 * R, c + 0.3 * R), (c, c + 1.6 * R)], fill=255))
    shape(img, RED, lw, lambda md: E(md, c, c - 0.35 * R, 0.85 * R, 0.85 * R))
    d = ImageDraw.Draw(img)
    for s in (-1, 1):  # sourcils froncés
        d.line([(c + s * 0.55 * R, c - 0.72 * R), (c + s * 0.12 * R, c - 0.55 * R)], fill=OUT, width=max(3, lw))
    for s in (-1, 1):
        for k in range(3):
            x = c + s * (1.05 + 0.12 * k) * R; y = c + (-1.0 + 0.35 * k) * R
            d.line([(x, y), (x + s * 0.18 * R, y - 0.08 * R)], fill=OUT, width=max(2, lw // 2))
    shine(img, c, c - 0.35 * R, 0.8 * R)
    draw_face(img, c, c - 0.25 * R, 0.55 * R, "open")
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
    sheet = Image.new("RGBA", (W, H), (255, 238, 176, 255))
    x = 20
    for s in sprites:
        sheet.alpha_composite(s, (x, (H - s.height) // 2)); x += s.width + 40
    sheet.convert("RGB").save(os.path.join(os.path.dirname(os.path.abspath(__file__)), "sheet.png"))

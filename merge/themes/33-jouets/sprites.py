"""JOUETS MERGE (épisode 33) : bille → coffre royal + L'HEURE DU DODO ! (réveil).
Tous les personnages sont inventés (aucune marque ni logo)."""
import math
from PIL import Image, ImageDraw, ImageFilter
from sprites_base import gradient_fill, draw_face, star


SS = 3
LEVELS = [
    ("BILLE",            "Bille",            24),
    ("DÉ",               "Dé",               36),
    ("TOUPIE",           "Toupie",           50),
    ("CUBE",             "Cube",             64),
    ("PETITE VOITURE",   "Petite voiture",   80),
    ("CHEVAL À BASCULE", "Cheval à bascule", 98),
    ("CHÂTEAU FORT",     "Château fort",    120),
    ("COFFRE ROYAL",     "Coffre royal",    150),
]
BOMB_R = 50
OUT = (40, 35, 50, 255)
NONE = (0, 0, 0, 0)

BLUE = ((170, 215, 255), (60, 140, 240), (20, 70, 170))
WHITE = ((255, 255, 255), (245, 245, 250), (195, 195, 215))
PINK = ((255, 190, 200), (240, 70, 90), (170, 20, 45))
YEL = ((255, 240, 170), (255, 190, 40), (215, 120, 0))
GREEN = ((190, 250, 200), (80, 200, 120), (25, 130, 65))
RED = ((255, 170, 160), (235, 50, 50), (160, 15, 20))
WOOD = ((245, 205, 160), (200, 130, 70), (135, 75, 30))
STONE = ((235, 235, 245), (170, 170, 195), (110, 110, 135))
GOLD = ((255, 250, 200), (255, 205, 55), (210, 130, 0))
DARK = ((110, 110, 130), (50, 50, 65), (15, 15, 25))
GLASS = ((235, 250, 255), (190, 230, 250), (130, 180, 210))
PURPLE = ((230, 200, 255), (160, 90, 230), (95, 40, 160))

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




def make_sprite(level):
    _, _, r = LEVELS[level]
    margin = 1.7 if level >= 4 else 1.6
    side = int(2 * r * margin) * SS
    img = Image.new("RGBA", (side, side), NONE)
    c = side / 2
    R = r * SS
    lw = max(3, int(0.07 * R))
    if level == 0:  # bille
        m = shape(img, BLUE, lw, lambda md: E(md, c, c, 0.95 * R, 0.95 * R))
        inside(img, m, lw, lambda d: d.arc([c - 0.7 * R, c - 0.7 * R, c + 0.7 * R, c + 0.7 * R], 200, 330, fill=(255, 255, 255, 200), width=int(0.12 * R)))
        shine(img, c, c, R)
        draw_face(img, c, c + 0.15 * R, 0.6 * R, "happy")
    elif level == 1:  # dé
        m = shape(img, WHITE, lw, lambda md: RR(md, c - 0.9 * R, c - 0.9 * R, c + 0.9 * R, c + 0.9 * R, 0.28 * R))
        inside(img, m, lw, lambda d: [d.ellipse([c + x * R - 0.12 * R, c + y * R - 0.12 * R, c + x * R + 0.12 * R, c + y * R + 0.12 * R], fill=(240, 70, 90, 255)) for x, y in ((-0.5, -0.5), (0.5, -0.5), (0, -0.55))])
        draw_face(img, c, c + 0.2 * R, 0.55 * R, "happy")
    elif level == 2:  # toupie
        shape(img, RED, lw // 2, lambda md: RR(md, c - 0.1 * R, c - 1.2 * R, c + 0.1 * R, c - 0.5 * R, 0.05 * R))
        m = shape(img, YEL, lw, lambda md: md.polygon([(c - 1.0 * R, c - 0.4 * R), (c + 1.0 * R, c - 0.4 * R), (c + 0.55 * R, c + 0.6 * R), (c + 0.05 * R, c + 1.1 * R), (c - 0.05 * R, c + 1.1 * R), (c - 0.55 * R, c + 0.6 * R)], fill=255) or E(md, c, c - 0.4 * R, 1.0 * R, 0.35 * R))
        inside(img, m, lw, lambda d: d.rectangle([c - 1.1 * R, c + 0.25 * R, c + 1.1 * R, c + 0.45 * R], fill=(240, 70, 90, 255)))
        shine(img, c, c - 0.1 * R, R)
        draw_face(img, c, c - 0.05 * R, 0.55 * R, "happy")
    elif level == 3:  # cube ABC
        m = shape(img, GREEN, lw, lambda md: RR(md, c - 0.9 * R, c - 0.9 * R, c + 0.9 * R, c + 0.9 * R, 0.15 * R))
        inside(img, m, lw, lambda d: d.rectangle([c - 0.72 * R, c - 0.72 * R, c + 0.72 * R, c + 0.72 * R], outline=(255, 255, 255, 230), width=int(0.06 * R)))
        from PIL import ImageFont
        f = ImageFont.truetype("/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf", int(0.55 * R))
        ImageDraw.Draw(img).text((c, c - 0.35 * R), "A", font=f, fill=(255, 255, 255, 255), anchor="mm", stroke_width=int(0.04 * R), stroke_fill=OUT)
        draw_face(img, c, c + 0.35 * R, 0.5 * R, "happy")
    elif level == 4:  # petite voiture
        shape(img, RED, lw, lambda md: md.chord([c - 0.65 * R, c - 0.95 * R, c + 0.55 * R, c + 0.15 * R], 180, 360, fill=255))
        shape(img, GLASS, lw // 2, lambda md: md.chord([c - 0.48 * R, c - 0.78 * R, c + 0.38 * R, c - 0.02 * R], 180, 360, fill=255))
        shape(img, RED, lw, lambda md: RR(md, c - 1.0 * R, c - 0.45 * R, c + 1.0 * R, c + 0.45 * R, 0.3 * R))
        for s in (-1, 1):
            m = shape(img, DARK, lw, lambda md, s=s: E(md, c + s * 0.55 * R, c + 0.5 * R, 0.3 * R, 0.3 * R))
            shape(img, STONE, 0, lambda md, s=s: E(md, c + s * 0.55 * R, c + 0.5 * R, 0.12 * R, 0.12 * R))
        shape(img, YEL, lw // 2, lambda md: E(md, c + 0.88 * R, c - 0.15 * R, 0.1 * R, 0.12 * R))
        shine(img, c, c - 0.1 * R, R)
        draw_face(img, c - 0.05 * R, c - 0.05 * R, 0.5 * R, "happy")
    elif level == 5:  # cheval à bascule
        shape(img, RED, lw, lambda md: md.chord([c - 1.1 * R, c - 0.2 * R, c + 1.1 * R, c + 1.05 * R], 20, 160, fill=255) if False else md.polygon([(c - 1.1 * R + 2.2 * R * k / 20, c + 0.8 * R + 0.2 * R * (1 - ((k - 10) / 10) ** 2)) for k in range(21)] + [(c + 1.1 * R, c + 0.9 * R)] + [(c + 1.1 * R - 2.2 * R * k / 20, c + 0.98 * R + 0.2 * R * (1 - ((10 - k) / 10) ** 2)) for k in range(21)], fill=255))
        for x in (-0.45, 0.45):
            shape(img, WOOD, lw // 2, lambda md, x=x: RR(md, c + x * R - 0.1 * R, c + 0.1 * R, c + x * R + 0.1 * R, c + 0.9 * R, 0.04 * R))
        shape(img, WOOD, lw, lambda md: E(md, c + 0.05 * R, c + 0.15 * R, 0.75 * R, 0.38 * R))
        shape(img, PURPLE, lw, lambda md: md.polygon([(c - 0.75 * R, c - 0.95 * R), (c - 0.45 * R, c - 0.15 * R), (c - 0.55 * R, c + 0.2 * R), (c - 1.0 * R, c - 0.4 * R)], fill=255))
        m = shape(img, WOOD, lw, lambda md: E(md, c - 0.45 * R, c - 0.55 * R, 0.45 * R, 0.4 * R) or E(md, c - 0.6 * R, c - 0.95 * R, 0.13 * R, 0.2 * R))
        shape(img, PURPLE, lw // 2, lambda md: md.polygon([(c + 0.75 * R, c + 0.05 * R), (c + 1.15 * R, c - 0.15 * R), (c + 1.05 * R, c + 0.45 * R)], fill=255))
        draw_face(img, c - 0.4 * R, c - 0.5 * R, 0.42 * R, "happy")
    elif level == 6:  # château fort
        def castle(md):
            RR(md, c - 0.75 * R, c - 0.45 * R, c + 0.75 * R, c + 0.95 * R, 0.05 * R)
            for x in (-0.95, 0.65):
                md.rectangle([c + x * R, c - 0.85 * R, c + (x + 0.3) * R, c + 0.95 * R], fill=255)
                for k in range(2):
                    md.rectangle([c + (x + k * 0.2) * R, c - 1.0 * R, c + (x + k * 0.2 + 0.1) * R, c - 0.85 * R], fill=255)
            for k in range(5):
                x = -0.6 + k * 0.28
                md.rectangle([c + x * R, c - 0.6 * R, c + (x + 0.14) * R, c - 0.45 * R], fill=255)
        shape(img, STONE, lw, castle)
        shape(img, WOOD, lw // 2, lambda md: md.chord([c - 0.3 * R, c + 0.35 * R, c + 0.3 * R, c + 1.15 * R], 180, 360, fill=255) or md.rectangle([c - 0.3 * R, c + 0.75 * R, c + 0.3 * R, c + 0.95 * R], fill=255))
        for x in (-0.8, 0.8):
            shape(img, DARK, lw // 3, lambda md, x=x: RR(md, c + x * R - 0.03 * R, c - 1.4 * R, c + x * R + 0.03 * R, c - 1.0 * R, 0.02 * R))
            shape(img, PINK, lw // 3, lambda md, x=x: md.polygon([(c + x * R + 0.03 * R, c - 1.4 * R), (c + x * R + 0.35 * R, c - 1.3 * R), (c + x * R + 0.03 * R, c - 1.18 * R)], fill=255))
        draw_face(img, c, c - 0.05 * R, 0.55 * R, "happy")
    elif level == 7:  # coffre à jouets royal
        g = Image.new("RGBA", img.size, NONE); gd = ImageDraw.Draw(g)
        cols = [(255, 230, 110, 210), (200, 170, 255, 200), (255, 150, 170, 200), (255, 255, 255, 190)]
        for k in range(16):
            a = k / 16 * 6.283
            gd.polygon([(c + 0.6 * R * math.cos(a - 0.1), c + 0.6 * R * math.sin(a - 0.1)), (c + 1.5 * R * math.cos(a), c + 1.5 * R * math.sin(a)),
                        (c + 0.6 * R * math.cos(a + 0.1), c + 0.6 * R * math.sin(a + 0.1))], fill=cols[k % 4])
        img.alpha_composite(g.filter(ImageFilter.GaussianBlur(R * 0.03)))
        shape(img, BLUE, lw // 2, lambda md: E(md, c - 0.55 * R, c - 0.45 * R, 0.25 * R, 0.25 * R))
        shape(img, GREEN, lw // 2, lambda md: RR(md, c + 0.25 * R, c - 0.75 * R, c + 0.7 * R, c - 0.3 * R, 0.06 * R))
        shape(img, YEL, lw // 2, lambda md: md.polygon([(c - 0.25 * R, c - 0.75 * R), (c + 0.15 * R, c - 0.75 * R), (c - 0.05 * R, c - 0.3 * R)], fill=255))
        m = shape(img, WOOD, lw, lambda md: RR(md, c - 1.0 * R, c - 0.35 * R, c + 1.0 * R, c + 0.95 * R, 0.12 * R))
        inside(img, m, lw, lambda d: [d.rectangle([c + x * R - 0.08 * R, c - 0.4 * R, c + x * R + 0.08 * R, c + R], fill=(255, 205, 55, 255)) for x in (-0.75, 0.75)])
        shape(img, GOLD, lw // 2, lambda md: RR(md, c - 1.08 * R, c - 0.45 * R, c + 1.08 * R, c - 0.22 * R, 0.08 * R))
        shape(img, GOLD, lw // 2, lambda md: RR(md, c - 0.14 * R, c - 0.3 * R, c + 0.14 * R, c - 0.02 * R, 0.04 * R))
        draw_face(img, c, c + 0.42 * R, 0.55 * R, "happy")
        cy = c - 1.12 * R
        shape(img, GOLD, lw // 2, lambda md: md.polygon([(c - 0.4 * R, cy + 0.22 * R), (c - 0.4 * R, cy - 0.15 * R), (c - 0.2 * R, cy + 0.05 * R), (c, cy - 0.25 * R), (c + 0.2 * R, cy + 0.05 * R), (c + 0.4 * R, cy - 0.15 * R), (c + 0.4 * R, cy + 0.22 * R)], fill=255))
        sparkles(img, c, R, ((-1.2, -0.9, 0.16), (1.25, -1.05, 0.14), (1.2, 0.9, 0.12), (-1.25, 0.8, 0.11)))
    return img.resize((side // SS, side // SS), Image.LANCZOS)


def make_bomb():
    """L'HEURE DU DODO ! : réveil farceur (personnage inventé)."""
    R = BOMB_R * SS
    side = int(2 * BOMB_R * 1.8) * SS
    img = Image.new("RGBA", (side, side), NONE)
    c = side / 2
    lw = max(3, int(0.06 * R))
    for s in (-1, 1):
        shape(img, DARK, lw // 2, lambda md, s=s: RR(md, c + s * 0.55 * R - 0.06 * R, c + 0.6 * R, c + s * 0.55 * R + 0.06 * R, c + 1.1 * R, 0.03 * R))
        shape(img, GOLD, lw, lambda md, s=s: md.chord([c + s * 0.6 * R - 0.4 * R, c - 1.15 * R, c + s * 0.6 * R + 0.4 * R, c - 0.35 * R], 180, 360, fill=255))
    m = shape(img, PINK, lw, lambda md: E(md, c, c, 0.9 * R, 0.9 * R))
    inside(img, m, lw, lambda d: d.ellipse([c - 0.68 * R, c - 0.68 * R, c + 0.68 * R, c + 0.68 * R], fill=(255, 255, 255, 255)))
    d = ImageDraw.Draw(img)
    d.line([c, c, c, c - 0.5 * R], fill=OUT, width=int(0.07 * R))
    d.line([c, c, c + 0.35 * R, c - 0.1 * R], fill=OUT, width=int(0.07 * R))
    for k in range(3):
        a = -0.6 - k * 0.25
        d.arc([c - 1.4 * R, c - 1.4 * R, c + 1.4 * R, c + 1.4 * R], -150 + k * 4, -130 + k * 4, fill=OUT, width=int(0.05 * R))
        d.arc([c - 1.4 * R, c - 1.4 * R, c + 1.4 * R, c + 1.4 * R], -50 - k * 4, -30 - k * 4, fill=OUT, width=int(0.05 * R))
    draw_face(img, c, c + 0.3 * R, 0.5 * R, "sweat")
    return img.resize((side // SS, side // SS), Image.LANCZOS)


def silhouette(img, col=(90, 60, 150, 255), glow=(255, 255, 255)):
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
    sheet = Image.new("RGBA", (W, H), (222, 206, 255, 255))
    x = 20
    for s in sprites:
        sheet.alpha_composite(s, (x, (H - s.height) // 2)); x += s.width + 40
    sheet.convert("RGB").save(os.path.join(os.path.dirname(os.path.abspath(__file__)), "sheet.png"))

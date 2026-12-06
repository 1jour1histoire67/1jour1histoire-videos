"""BALLONS MERGE (épisode 23) : bille → ballon suprême + UN CACTUS ! (rebondissement).
Tous les personnages sont inventés (aucune marque ni logo)."""
import math
from PIL import Image, ImageDraw, ImageFilter
from sprites_base import gradient_fill, draw_face, star

SS = 3
LEVELS = [
    ("BILLE",             "Bille",              24),
    ("BALLE DE PING-PONG", "Balle de ping-pong", 36),
    ("BALLE DE TENNIS",   "Balle de tennis",    50),
    ("BALLON DE FOOT",    "Ballon de foot",     64),
    ("BALLON DE BASKET",  "Ballon de basket",   80),
    ("BALLON DE RUGBY",   "Ballon de rugby",    98),
    ("BALLON DE PLAGE",   "Ballon de plage",   120),
    ("BALLON SUPRÊME",    "Ballon suprême",    150),
]
BOMB_R = 48
OUT = (35, 40, 50, 255)
NONE = (0, 0, 0, 0)

MARBLE = ((215, 240, 255), (90, 170, 245), (30, 90, 190))
PING = ((255, 255, 255), (250, 245, 235), (215, 200, 180))
TENNIS = ((245, 255, 170), (210, 235, 50), (140, 170, 10))
WHITE = ((255, 255, 255), (245, 246, 250), (185, 190, 210))
BASKET = ((255, 210, 160), (245, 130, 40), (180, 70, 10))
RUGBY = ((240, 190, 150), (180, 100, 55), (105, 55, 25))
GOLDC = ((255, 250, 200), (255, 205, 55), (210, 130, 0))
RED = ((255, 205, 195), (235, 70, 70), (160, 30, 35))
CACT = ((200, 255, 190), (80, 190, 80), (30, 110, 40))
POT = ((255, 210, 170), (225, 120, 70), (150, 70, 35))


def shape(img, cols, lw, draw):
    m = Image.new("L", img.size, 0)
    draw(ImageDraw.Draw(m))
    img.alpha_composite(gradient_fill(img.size, m, *cols))
    if lw:
        edge = m.filter(ImageFilter.FIND_EDGES).filter(ImageFilter.MaxFilter(max(3, (lw // 2) * 2 + 1)))
        img.alpha_composite(Image.composite(Image.new("RGBA", img.size, OUT), Image.new("RGBA", img.size, NONE), edge))
    return m


def inside(img, m, lw, paint):
    """Dessine `paint(draw)` uniquement à l'intérieur du masque m (sous le contour)."""
    lay = Image.new("RGBA", img.size, NONE)
    paint(ImageDraw.Draw(lay))
    inner = m.filter(ImageFilter.MinFilter(max(3, (lw // 2) * 2 + 1)))
    img.alpha_composite(Image.composite(lay, Image.new("RGBA", img.size, NONE), inner))


def E(md, x, y, rx, ry):
    md.ellipse([x - rx, y - ry, x + rx, y + ry], fill=255)


def shine(img, c, cy, R):
    h = Image.new("RGBA", img.size, NONE)
    ImageDraw.Draw(h).ellipse([c - 0.62 * R, cy - 0.72 * R, c - 0.22 * R, cy - 0.45 * R], fill=(255, 255, 255, 150))
    img.alpha_composite(h.filter(ImageFilter.GaussianBlur(R * 0.05)))


def make_sprite(level):
    _, _, r = LEVELS[level]
    margin = 1.7 if level >= 4 else 1.6
    side = int(2 * r * margin) * SS
    img = Image.new("RGBA", (side, side), NONE)
    c = side / 2
    R = r * SS
    lw = max(3, int(0.07 * R))
    if level == 0:  # bille : verre bleu avec spirale
        m = shape(img, MARBLE, lw, lambda md: E(md, c, c, 0.95 * R, 0.95 * R))
        inside(img, m, lw, lambda d: [d.arc([c - 0.75 * R, c - 0.75 * R, c + 0.75 * R, c + 0.75 * R], a, a + 70,
                                            fill=(255, 220, 80, 255), width=int(0.24 * R)) for a in (200, 20)])
        shine(img, c, c, R)
        draw_face(img, c, c + 0.08 * R, 0.62 * R, "happy")
    elif level == 1:  # ping-pong : balle blanche + raquette rouge derrière
        d = ImageDraw.Draw(img)
        d.line([(c + 0.55 * R, c + 0.55 * R), (c + 1.0 * R, c + 1.0 * R)], fill=OUT, width=int(0.34 * R))
        d.line([(c + 0.55 * R, c + 0.55 * R), (c + 1.0 * R, c + 1.0 * R)], fill=(200, 140, 80, 255), width=int(0.2 * R))
        shape(img, RED, lw, lambda md: E(md, c + 0.5 * R, c + 0.3 * R, 0.5 * R, 0.55 * R))
        shape(img, PING, lw, lambda md: E(md, c - 0.15 * R, c - 0.1 * R, 0.8 * R, 0.8 * R))
        shine(img, c - 0.15 * R, c - 0.1 * R, 0.8 * R)
        draw_face(img, c - 0.15 * R, c - 0.05 * R, 0.55 * R, "open")
    elif level == 2:  # tennis : jaune fluo, coutures blanches
        m = shape(img, TENNIS, lw, lambda md: E(md, c, c, 0.95 * R, 0.95 * R))
        def seams(d):
            d.arc([c - 1.55 * R, c - 1.0 * R, c - 0.25 * R, c + 1.0 * R], -70, 70, fill=(255, 255, 255, 255), width=int(0.16 * R))
            d.arc([c + 0.25 * R, c - 1.0 * R, c + 1.55 * R, c + 1.0 * R], 110, 250, fill=(255, 255, 255, 255), width=int(0.16 * R))
        inside(img, m, lw, seams)
        draw_face(img, c, c + 0.08 * R, 0.55 * R, "happy")
    elif level == 3:  # foot : blanc avec pentagones noirs
        m = shape(img, WHITE, lw, lambda md: E(md, c, c, 0.95 * R, 0.95 * R))
        def pents(d):
            def pent(x, y, s, rot):
                d.polygon([(x + s * math.cos(rot + k * 1.2566), y + s * math.sin(rot + k * 1.2566)) for k in range(5)], fill=(40, 45, 60, 255))
            pent(c, c - 0.78 * R, 0.25 * R, 1.5708)
            for k, a in enumerate((-0.35, 3.49, 0.95, 2.19)):
                pent(c + 0.92 * R * math.cos(a), c + 0.92 * R * math.sin(a), 0.25 * R, a)
        inside(img, m, lw, pents)
        shine(img, c, c, R)
        draw_face(img, c, c + 0.12 * R, 0.6 * R, "open")
    elif level == 4:  # basket : orange, lignes noires
        m = shape(img, BASKET, lw, lambda md: E(md, c, c, 0.95 * R, 0.95 * R))
        def lines(d):
            w = max(3, int(0.06 * R))
            d.line([(c, c - R), (c, c + R)], fill=OUT, width=w)
            d.line([(c - R, c), (c + R, c)], fill=OUT, width=w)
            d.arc([c - 1.55 * R, c - 0.95 * R, c - 0.35 * R, c + 0.95 * R], -65, 65, fill=OUT, width=w)
            d.arc([c + 0.35 * R, c - 0.95 * R, c + 1.55 * R, c + 0.95 * R], 115, 245, fill=OUT, width=w)
        inside(img, m, lw, lines)
        shine(img, c, c, R)
        # visage sur une pastille claire pour rester lisible
        shape(img, ((255, 235, 210), (255, 215, 175), (240, 180, 130)), 0, lambda md: E(md, c, c + 0.35 * R, 0.42 * R, 0.3 * R))
        draw_face(img, c, c + 0.33 * R, 0.5 * R, "happy")
    elif level == 5:  # rugby : ovale marron incliné, coutures
        lay = Image.new("RGBA", img.size, NONE)
        m = shape(lay, RUGBY, lw, lambda md: E(md, c, c, 1.0 * R, 0.66 * R))
        d = ImageDraw.Draw(lay)
        d.line([(c - 0.45 * R, c - 0.42 * R), (c + 0.45 * R, c - 0.42 * R)], fill=(255, 255, 255, 255), width=max(3, int(0.06 * R)))
        for k in range(5):
            x = c + (-0.3 + k * 0.15) * R
            d.line([(x, c - 0.52 * R), (x, c - 0.32 * R)], fill=(255, 255, 255, 255), width=max(3, int(0.05 * R)))
        lay = lay.rotate(25, resample=Image.BICUBIC, center=(c, c))
        img.alpha_composite(lay)
        draw_face(img, c, c + 0.15 * R, 0.55 * R, "open")
    elif level == 6:  # ballon de plage : quartiers colorés
        m = shape(img, WHITE, lw, lambda md: E(md, c, c, 0.95 * R, 0.95 * R))
        cols = [(240, 70, 80, 255), (255, 255, 255, 255), (50, 140, 240, 255), (255, 255, 255, 255), (255, 200, 40, 255), (255, 255, 255, 255)]
        def wedges(d):
            for k in range(6):
                d.pieslice([c - R, c - R, c + R, c + R], k * 60 - 90, k * 60 - 30, fill=cols[k])
        inside(img, m, lw, wedges)
        d = ImageDraw.Draw(img)
        for k in range(6):
            a = math.radians(k * 60 - 90)
            d.line([(c, c), (c + 0.92 * R * math.cos(a), c + 0.92 * R * math.sin(a))], fill=OUT, width=max(2, lw // 3))
        shape(img, WHITE, lw // 2, lambda md: E(md, c, c, 0.48 * R, 0.4 * R))
        shine(img, c, c, R)
        draw_face(img, c, c + 0.02 * R, 0.55 * R, "happy")
    elif level == 7:  # ballon suprême : doré, rayons, couronne, étoiles
        g = Image.new("RGBA", img.size, NONE); gd = ImageDraw.Draw(g)
        cols = [(255, 120, 120, 200), (120, 200, 255, 200), (255, 240, 120, 200), (150, 255, 170, 190)]
        for k in range(16):
            a = k / 16 * 6.283
            gd.polygon([(c + 0.6 * R * math.cos(a - 0.1), c + 0.6 * R * math.sin(a - 0.1)), (c + 1.5 * R * math.cos(a), c + 1.5 * R * math.sin(a)),
                        (c + 0.6 * R * math.cos(a + 0.1), c + 0.6 * R * math.sin(a + 0.1))], fill=cols[k % 4])
        img.alpha_composite(g.filter(ImageFilter.GaussianBlur(R * 0.03)))
        m = shape(img, GOLDC, lw, lambda md: E(md, c, c + 0.05 * R, 0.85 * R, 0.85 * R))
        def pents(d):
            def pent(x, y, s, rot):
                d.polygon([(x + s * math.cos(rot + k * 1.2566), y + s * math.sin(rot + k * 1.2566)) for k in range(5)], fill=(255, 250, 225, 255))
            for a in (-0.35, 3.49, 0.95, 2.19):
                pent(c + 0.85 * R * math.cos(a), c + 0.05 * R + 0.85 * R * math.sin(a), 0.22 * R, a)
        inside(img, m, lw, pents)
        shine(img, c, c + 0.05 * R, 0.85 * R)
        draw_face(img, c, c + 0.12 * R, 0.6 * R, "open")
        shape(img, RED, lw, lambda md: md.polygon(
            [(c - 0.38 * R, c - 0.72 * R), (c - 0.45 * R, c - 1.12 * R), (c - 0.2 * R, c - 0.92 * R), (c, c - 1.2 * R),
             (c + 0.2 * R, c - 0.92 * R), (c + 0.45 * R, c - 1.12 * R), (c + 0.38 * R, c - 0.72 * R)], fill=255))
        for (sx, sy, ss) in ((-1.2, -0.9, 0.16), (1.2, -0.85, 0.14), (1.25, 0.6, 0.12), (-1.25, 0.55, 0.11)):
            star(img, c + sx * R, c + sy * R, ss * R, (255, 255, 255, 255))
            star(img, c + sx * R, c + sy * R, ss * 0.55 * R, (255, 210, 40, 255))
    return img.resize((side // SS, side // SS), Image.LANCZOS)


def make_bomb():
    """UN CACTUS ! : petit cactus piquant dans un pot (personnage inventé)."""
    R = BOMB_R * SS
    side = int(2 * BOMB_R * 1.8) * SS
    img = Image.new("RGBA", (side, side), NONE)
    c = side / 2
    lw = max(3, int(0.06 * R))
    shape(img, CACT, lw, lambda md: (md.rounded_rectangle([c - 0.95 * R, c - 0.55 * R, c - 0.6 * R, c + 0.1 * R], 0.17 * R, fill=255),
                                       md.rounded_rectangle([c - 0.95 * R, c - 0.05 * R, c - 0.3 * R, c + 0.25 * R], 0.14 * R, fill=255),
                                       md.rounded_rectangle([c + 0.6 * R, c - 0.75 * R, c + 0.95 * R, c - 0.1 * R], 0.17 * R, fill=255),
                                       md.rounded_rectangle([c + 0.3 * R, c - 0.3 * R, c + 0.95 * R, c], 0.14 * R, fill=255)))
    shape(img, CACT, lw, lambda md: md.rounded_rectangle([c - 0.45 * R, c - 1.15 * R, c + 0.45 * R, c + 0.6 * R], 0.45 * R, fill=255))
    d = ImageDraw.Draw(img)
    for (x, y, a) in ((-0.45, -0.7, 3.4), (0.45, -0.5, -0.2), (-0.45, 0.1, 2.9), (0.45, 0.3, 0.2), (-0.15, -1.15, 4.4), (0.2, -1.12, 5.0),
                      (-0.95, -0.4, 3.3), (0.95, -0.6, -0.1), (-0.8, -0.58, 4.3), (0.78, -0.78, 5.1)):
        x0, y0 = c + x * R, c + y * R
        d.line([(x0, y0), (x0 + 0.22 * R * math.cos(a), y0 + 0.22 * R * math.sin(a))], fill=OUT, width=max(2, lw // 2))
    draw_face(img, c, c - 0.35 * R, 0.6 * R, "open")
    shape(img, POT, lw, lambda md: md.polygon([(c - 0.7 * R, c + 0.5 * R), (c + 0.7 * R, c + 0.5 * R), (c + 0.5 * R, c + 1.15 * R), (c - 0.5 * R, c + 1.15 * R)], fill=255))
    shape(img, POT, lw, lambda md: md.rounded_rectangle([c - 0.8 * R, c + 0.4 * R, c + 0.8 * R, c + 0.62 * R], 0.06 * R, fill=255))
    return img.resize((side // SS, side // SS), Image.LANCZOS)


def silhouette(img, col=(40, 80, 150, 255), glow=(255, 255, 255)):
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
    sheet = Image.new("RGBA", (W, H), (165, 215, 255, 255))
    x = 20
    for s in sprites:
        sheet.alpha_composite(s, (x, (H - s.height) // 2)); x += s.width + 40
    sheet.convert("RGB").save(os.path.join(os.path.dirname(os.path.abspath(__file__)), "sheet.png"))

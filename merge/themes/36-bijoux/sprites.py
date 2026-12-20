"""BIJOUX MERGE (épisode 36) : caillou → diamant royal + UNE PIE !
Tous les personnages sont inventés (aucune marque ni logo)."""
import math
from PIL import Image, ImageDraw, ImageFilter
from sprites_base import gradient_fill, draw_face, star, blob_points


SS = 3
LEVELS = [
    ("CAILLOU",        "Caillou",        24),
    ("PÉPITE D'OR",    "Pépite d'or",    36),
    ("PERLE",          "Perle",          50),
    ("RUBIS",          "Rubis",          64),
    ("ÉMERAUDE",       "Émeraude",       80),
    ("SAPHIR",         "Saphir",         98),
    ("AMÉTHYSTE",      "Améthyste",     120),
    ("DIAMANT ROYAL",  "Diamant royal", 150),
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






ROCK = ((225, 225, 230), (150, 150, 165), (90, 90, 105))
NUG = ((255, 245, 170), (240, 185, 30), (180, 115, 0))
PEARL = ((255, 255, 255), (238, 232, 248), (185, 175, 210))
RUBY = ((255, 160, 175), (225, 35, 70), (140, 5, 35))
EMER = ((170, 250, 200), (30, 170, 90), (5, 100, 50))
SAPH = ((170, 200, 255), (40, 100, 230), (15, 45, 150))
AMET = ((230, 195, 255), (150, 70, 220), (85, 25, 145))
DIAM = ((255, 255, 255), (200, 240, 255), (110, 190, 230))
SHELL = ((255, 220, 225), (245, 165, 180), (195, 105, 125))


def poly(cx, cy, r, n, rot=0.0, sx=1.0, sy=1.0):
    return [(cx + sx * r * math.cos(rot + k * 2 * math.pi / n), cy + sy * r * math.sin(rot + k * 2 * math.pi / n)) for k in range(n)]


def facets(img, m, lw, pts, inner, col=(255, 255, 255, 120)):
    """Lignes de facettes : polygone extérieur relié à un polygone intérieur (la table)."""
    def p(d):
        d.polygon(inner, outline=col, width=max(2, lw // 2))
        for a, b in zip(pts, inner):
            d.line([a, b], fill=col, width=max(2, lw // 2))
        for i in range(0, len(pts), 2):
            d.polygon([inner[i], pts[i], pts[(i + 1) % len(pts)]], fill=(255, 255, 255, 45))
    inside(img, m, lw, p)


def gem(img, c, R, lw, cols, n, rot, sx=1.0, sy=1.0, tab=0.55):
    pts = poly(c, c, R, n, rot, sx, sy)
    m = shape(img, cols, lw, lambda md: md.polygon(pts, fill=255))
    facets(img, m, lw, pts, poly(c, c, R * tab, n, rot, sx, sy))
    return m


def make_sprite(level):
    _, _, r = LEVELS[level]
    margin = 1.7 if level >= 4 else 1.6
    side = int(2 * r * margin) * SS
    img = Image.new("RGBA", (side, side), NONE)
    c = side / 2
    R = r * SS
    lw = max(3, int(0.07 * R))
    if level == 0:  # caillou
        m = shape(img, ROCK, lw, lambda md: md.polygon(blob_points(c, c + 0.05 * R, 0.98 * R, 0.82 * R, 3, wobble=0.1), fill=255))
        inside(img, m, lw, lambda d: [d.ellipse([c + x * R - 0.09 * R, c + y * R - 0.07 * R, c + x * R + 0.09 * R, c + y * R + 0.07 * R], fill=(120, 120, 135, 255)) for x, y in ((-0.6, -0.3), (0.55, -0.4), (0.6, 0.4))])
        shine(img, c, c, R)
        draw_face(img, c, c + 0.12 * R, 0.6 * R, "happy")
    elif level == 1:  # pépite d'or
        m = shape(img, NUG, lw, lambda md: md.polygon(blob_points(c, c, 0.98 * R, 0.85 * R, 11, wobble=0.16), fill=255))
        shine(img, c, c, R)
        sparkles(img, c, R, ((0.7, -0.75, 0.2),))
        draw_face(img, c, c + 0.12 * R, 0.55 * R, "happy")
    elif level == 2:  # perle dans sa coquille
        def sh(md):
            md.pieslice([c - 1.0 * R, c - 0.2 * R, c + 1.0 * R, c + 1.4 * R], 180, 360, fill=255)
            md.rectangle([c - 1.0 * R, c + 0.55 * R, c + 1.0 * R, c + 0.6 * R], fill=255)
        ms = shape(img, SHELL, lw, lambda md: md.chord([c - 1.0 * R, c + 0.1 * R, c + 1.0 * R, c + 1.0 * R], 0, 180, fill=255))
        inside(img, ms, lw, lambda d: [d.line([c, c + 0.95 * R, c + x * R, c + 0.6 * R], fill=(195, 105, 125, 200), width=max(2, lw // 2)) for x in (-0.7, -0.35, 0.0, 0.35, 0.7)])
        shape(img, PEARL, lw, lambda md: E(md, c, c - 0.1 * R, 0.72 * R, 0.72 * R))
        shine(img, c, c - 0.05 * R, R * 0.75)
        draw_face(img, c, c, 0.48 * R, "happy")
    elif level == 3:  # rubis (taille ronde)
        gem(img, c, R * 0.98, lw, RUBY, 8, math.pi / 8)
        shine(img, c, c, R)
        draw_face(img, c, c + 0.08 * R, 0.5 * R, "happy")
    elif level == 4:  # émeraude (taille émeraude = octogone allongé)
        pts = [(c - 0.55 * R, c - 0.9 * R), (c + 0.55 * R, c - 0.9 * R), (c + 0.85 * R, c - 0.6 * R), (c + 0.85 * R, c + 0.6 * R),
               (c + 0.55 * R, c + 0.9 * R), (c - 0.55 * R, c + 0.9 * R), (c - 0.85 * R, c + 0.6 * R), (c - 0.85 * R, c - 0.6 * R)]
        m = shape(img, EMER, lw, lambda md: md.polygon(pts, fill=255))
        facets(img, m, lw, pts, [(c + (x - c) * 0.6, c + (y - c) * 0.6) for x, y in pts])
        shine(img, c, c, R)
        draw_face(img, c, c + 0.08 * R, 0.5 * R, "happy")
    elif level == 5:  # saphir (taille ovale)
        gem(img, c, R, lw, SAPH, 12, 0.0, sx=0.85, sy=1.0, tab=0.58)
        shine(img, c, c, R)
        draw_face(img, c, c + 0.1 * R, 0.5 * R, "happy")
    elif level == 6:  # améthyste (grappe de cristaux)
        def crystal(md, x, w, h, tilt):
            bx = c + x * R; by = c + 0.85 * R
            tx = bx + tilt * R
            md.polygon([(bx - w * R, by), (tx - w * R, by - h * R), (tx, by - (h + 0.3) * R), (tx + w * R, by - h * R), (bx + w * R, by)], fill=255)
        shape(img, AMET, lw, lambda md: crystal(md, -0.55, 0.26, 0.9, -0.35))
        shape(img, AMET, lw, lambda md: crystal(md, 0.55, 0.26, 0.9, 0.35))
        m = shape(img, AMET, lw, lambda md: crystal(md, 0.0, 0.48, 1.15, 0.0))
        inside(img, m, lw, lambda d: d.line([c, c + 0.85 * R, c, c - 0.6 * R], fill=(255, 255, 255, 110), width=max(2, lw // 2)))
        shape(img, ROCK, lw, lambda md: md.polygon(blob_points(c, c + 0.92 * R, 1.0 * R, 0.2 * R, 5, wobble=0.08), fill=255))
        shine(img, c + 0.1 * R, c + 0.15 * R, R * 0.6)
        draw_face(img, c, c + 0.3 * R, 0.42 * R, "happy")
    elif level == 7:  # diamant royal
        g = Image.new("RGBA", img.size, NONE); gd = ImageDraw.Draw(g)
        cols = [(120, 220, 255, 200), (255, 255, 255, 190), (255, 215, 90, 200)]
        for k in range(16):
            a = k / 16 * 6.283
            gd.polygon([(c + 0.6 * R * math.cos(a - 0.1), c + 0.6 * R * math.sin(a - 0.1)), (c + 1.5 * R * math.cos(a), c + 1.5 * R * math.sin(a)),
                        (c + 0.6 * R * math.cos(a + 0.1), c + 0.6 * R * math.sin(a + 0.1))], fill=cols[k % 3])
        img.alpha_composite(g.filter(ImageFilter.GaussianBlur(R * 0.03)))
        top = c - 0.35 * R
        pts = [(c - 0.55 * R, top - 0.4 * R), (c + 0.55 * R, top - 0.4 * R), (c + 1.0 * R, top), (c, c + 0.95 * R), (c - 1.0 * R, top)]
        m = shape(img, DIAM, lw, lambda md: md.polygon(pts, fill=255))
        def fac(d):
            col = (90, 160, 210, 200); w = max(2, lw // 2)
            d.line([(c - R, top), (c + R, top)], fill=col, width=w)
            for x in (-0.55, -0.18, 0.18, 0.55):
                d.line([(c + x * R, top - 0.4 * R), (c + x * 1.3 * R, top)], fill=col, width=w)
            for x in (-0.7, -0.25, 0.25, 0.7):
                d.line([(c + x * R, top), (c, c + 0.95 * R)], fill=col, width=w)
            d.polygon([(c - 0.55 * R, top - 0.4 * R), (c - 0.18 * R, top - 0.4 * R), (c - 0.4 * R, top)], fill=(255, 255, 255, 140))
        inside(img, m, lw, fac)
        draw_face(img, c, top + 0.32 * R, 0.5 * R, "happy")
        cy = top - 0.62 * R
        shape(img, NUG, lw // 2, lambda md: md.polygon([(c - 0.4 * R, cy + 0.22 * R), (c - 0.4 * R, cy - 0.15 * R), (c - 0.2 * R, cy + 0.05 * R), (c, cy - 0.25 * R), (c + 0.2 * R, cy + 0.05 * R), (c + 0.4 * R, cy - 0.15 * R), (c + 0.4 * R, cy + 0.22 * R)], fill=255))
        sparkles(img, c, R, ((-1.1, -0.9, 0.16), (1.15, -1.05, 0.14), (1.0, 0.7, 0.12), (-1.05, 0.6, 0.11)))
    return img.resize((side // SS, side // SS), Image.LANCZOS)


def make_bomb():
    """UNE PIE ! : pie voleuse farceuse (personnage inventé)."""
    R = BOMB_R * SS
    side = int(2 * BOMB_R * 1.8) * SS
    img = Image.new("RGBA", (side, side), NONE)
    c = side / 2
    lw = max(3, int(0.06 * R))
    BLK = ((110, 120, 160), (35, 40, 65), (10, 10, 20))
    WHT = ((255, 255, 255), (240, 242, 250), (190, 195, 215))
    TEAL = ((120, 150, 230), (40, 70, 170), (15, 25, 90))
    # longue queue bleutée
    shape(img, TEAL, lw, lambda md: md.polygon([(c - 0.18 * R, c + 0.6 * R), (c + 0.18 * R, c + 0.6 * R), (c + 0.12 * R, c + 1.55 * R), (c - 0.12 * R, c + 1.55 * R)], fill=255))
    # ailes déployées (noires, bout bleu, tache blanche)
    for s in (-1, 1):
        shape(img, TEAL, lw, lambda md, s=s: md.polygon([(c + s * 0.4 * R, c - 0.1 * R), (c + s * 1.55 * R, c - 0.75 * R), (c + s * 1.45 * R, c - 0.35 * R), (c + s * 1.25 * R, c + 0.05 * R), (c + s * 0.45 * R, c + 0.45 * R)], fill=255))
        shape(img, WHT, lw // 2, lambda md, s=s: E(md, c + s * 0.8 * R, c - 0.08 * R, 0.25 * R, 0.14 * R))
    m = shape(img, BLK, lw, lambda md: E(md, c, c + 0.25 * R, 0.55 * R, 0.55 * R))
    inside(img, m, lw, lambda d: d.ellipse([c - 0.38 * R, c + 0.2 * R, c + 0.38 * R, c + 0.85 * R], fill=(245, 246, 252, 255)))
    shape(img, BLK, lw, lambda md: E(md, c, c - 0.45 * R, 0.45 * R, 0.42 * R))
    # bec pointu
    shape(img, ((90, 90, 100), (40, 40, 50), (10, 10, 15)), lw // 2, lambda md: md.polygon([(c - 0.14 * R, c - 0.3 * R), (c + 0.14 * R, c - 0.3 * R), (c, c + 0.05 * R)], fill=255))
    d = ImageDraw.Draw(img)
    for s in (-1, 1):
        d.ellipse([c + s * 0.2 * R - 0.15 * R, c - 0.72 * R, c + s * 0.2 * R + 0.15 * R, c - 0.42 * R], fill=(255, 255, 255, 255))
        d.ellipse([c + s * 0.2 * R - 0.06 * R, c - 0.62 * R, c + s * 0.2 * R + 0.06 * R, c - 0.5 * R], fill=OUT)
        d.line([c + s * 0.38 * R, c - 0.8 * R, c + s * 0.08 * R, c - 0.7 * R], fill=OUT, width=int(0.06 * R))
    # bague volée au bout du bec
    d.ellipse([c - 0.17 * R, c + 0.02 * R, c + 0.17 * R, c + 0.36 * R], outline=(240, 180, 20, 255), width=int(0.07 * R))
    star(img, c, c + 0.02 * R, 0.13 * R, (255, 80, 120, 255))
    return img.resize((side // SS, side // SS), Image.LANCZOS)
def silhouette(img, col=(30, 140, 100, 255), glow=(255, 255, 255)):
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
    sheet = Image.new("RGBA", (W, H), (200, 248, 222, 255))
    x = 20
    for s in sprites:
        sheet.alpha_composite(s, (x, (H - s.height) // 2)); x += s.width + 40
    sheet.convert("RGB").save(os.path.join(os.path.dirname(os.path.abspath(__file__)), "sheet.png"))

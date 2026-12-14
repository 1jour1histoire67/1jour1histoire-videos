"""SALLE DE BAIN MERGE (épisode 30) : goutte → baignoire royale + UNE ARAIGNÉE ! (rebondissement).
Tous les personnages sont inventés (aucune marque ni logo)."""
import math
from PIL import Image, ImageDraw, ImageFilter
from sprites_base import gradient_fill, draw_face, star

SS = 3
LEVELS = [
    ("GOUTTE",           "Goutte",              24),
    ("BULLE",            "Bulle",               36),
    ("SAVON",            "Savon",               50),
    ("CANARD",           "Canard en plastique", 64),
    ("ÉPONGE",           "Éponge",              80),
    ("SHAMPOING",        "Shampoing",           98),
    ("BAIGNOIRE",        "Baignoire",          120),
    ("BAIGNOIRE ROYALE", "Baignoire royale",   150),
]
BOMB_R = 50
OUT = (40, 30, 50, 255)
NONE = (0, 0, 0, 0)

WATER = ((220, 245, 255), (90, 180, 245), (30, 110, 200))
BUBB = ((255, 255, 255), (215, 240, 255), (150, 200, 245))
SOAP = ((255, 225, 240), (255, 130, 185), (210, 60, 130))
DUCK = ((255, 250, 190), (255, 215, 40), (225, 150, 0))
BEAK = ((255, 210, 160), (255, 130, 30), (200, 70, 0))
SPONGE = ((235, 220, 255), (175, 130, 255), (110, 60, 210))
SCRUB = ((210, 255, 200), (80, 200, 90), (30, 130, 40))
BOTTLE = ((200, 255, 240), (40, 200, 170), (10, 130, 110))
CAP = ((255, 235, 200), (255, 150, 60), (210, 90, 10))
TUB = ((255, 255, 255), (240, 245, 255), (180, 195, 225))
FOOT = ((255, 250, 200), (255, 205, 55), (210, 130, 0))
GOLDC = ((255, 250, 200), (255, 205, 55), (210, 130, 0))
SPIDER = ((150, 150, 175), (75, 70, 100), (35, 30, 55))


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



def foam(img, c, cy, R, lw, pts):
    def f(md):
        for (x, y, r) in pts:
            E(md, c + x * R, cy + y * R, r * R, r * R)
    shape(img, BUBB, lw, f)


def tub(img, c, R, lw, cols, feet):
    cy = c + 0.15 * R
    for x in (-0.85, 0.85):
        shape(img, feet, lw // 2, lambda md, x=x: E(md, c + x * R, cy + 0.85 * R, 0.2 * R, 0.22 * R))
    foam(img, c, cy, R, lw // 2, ((-0.9, -0.35, 0.35), (-0.45, -0.55, 0.42), (0.05, -0.6, 0.45), (0.55, -0.55, 0.4), (0.95, -0.35, 0.33)))
    shape(img, cols, lw, lambda md: md.chord([c - 1.3 * R, cy - 1.0 * R, c + 1.3 * R, cy + 0.85 * R], 0, 180, fill=255))
    shape(img, cols, lw, lambda md: RR(md, c - 1.4 * R, cy - 0.22 * R, c + 1.4 * R, cy + 0.02 * R, 0.1 * R))


def make_sprite(level):
    _, _, r = LEVELS[level]
    margin = 1.7 if level >= 4 else 1.6
    side = int(2 * r * margin) * SS
    img = Image.new("RGBA", (side, side), NONE)
    c = side / 2
    R = r * SS
    lw = max(3, int(0.07 * R))
    if level == 0:  # goutte d'eau
        def drop(md):
            E(md, c, c + 0.25 * R, 0.85 * R, 0.85 * R)
            md.polygon([(c - 0.82 * R, c + 0.1 * R), (c + 0.82 * R, c + 0.1 * R), (c, c - 1.25 * R)], fill=255)
        shape(img, WATER, lw, drop)
        shine(img, c, c + 0.3 * R, R)
        draw_face(img, c, c + 0.3 * R, 0.65 * R, "happy")
    elif level == 1:  # bulle de savon irisée
        shape(img, ((240, 230, 255), (185, 205, 255), (120, 140, 235)), lw, lambda md: E(md, c, c, 0.95 * R, 0.95 * R))
        lay = Image.new("RGBA", img.size, NONE); ld = ImageDraw.Draw(lay)
        ld.arc([c - 0.8 * R, c - 0.8 * R, c + 0.8 * R, c + 0.8 * R], 20, 110, fill=(255, 150, 220, 200), width=int(0.1 * R))
        ld.arc([c - 0.8 * R, c - 0.8 * R, c + 0.8 * R, c + 0.8 * R], 200, 260, fill=(120, 220, 255, 200), width=int(0.1 * R))
        img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(R * 0.04)))
        shine(img, c, c, R)
        draw_face(img, c, c + 0.05 * R, 0.62 * R, "happy")
    elif level == 2:  # savonnette rose + mousse
        shape(img, SOAP, lw, lambda md: RR(md, c - 1.0 * R, c - 0.6 * R, c + 1.0 * R, c + 0.75 * R, 0.4 * R))
        foam(img, c, c, R, lw // 2, ((-0.6, -0.75, 0.3), (-0.2, -0.85, 0.24), (0.75, -0.7, 0.22)))
        shine(img, c, c + 0.2 * R, R)
        draw_face(img, c, c + 0.1 * R, 0.62 * R, "happy")
    elif level == 3:  # canard en plastique
        shape(img, DUCK, lw, lambda md: md.chord([c - 1.15 * R, c - 0.55 * R, c + 1.05 * R, c + 1.05 * R], 0, 360, fill=255) or md.polygon([(c + 0.9 * R, c + 0.1 * R), (c + 1.35 * R, c - 0.35 * R), (c + 1.0 * R, c + 0.55 * R)], fill=255))
        shape(img, DUCK, lw, lambda md: E(md, c - 0.35 * R, c - 0.6 * R, 0.62 * R, 0.6 * R))
        shape(img, BEAK, lw // 2, lambda md: E(md, c - 1.0 * R, c - 0.45 * R, 0.38 * R, 0.17 * R))
        lay = Image.new("RGBA", img.size, NONE)
        ImageDraw.Draw(lay).arc([c - 0.2 * R, c - 0.05 * R, c + 0.6 * R, c + 0.6 * R], 20, 160, fill=(225, 150, 0, 255), width=int(0.08 * R))
        img.alpha_composite(lay)
        shine(img, c - 0.35 * R, c - 0.4 * R, 0.6 * R)
        draw_face(img, c - 0.4 * R, c - 0.65 * R, 0.42 * R, "happy")
    elif level == 4:  # éponge violette + grattoir vert
        m = shape(img, SPONGE, lw, lambda md: RR(md, c - 1.1 * R, c - 0.55 * R, c + 1.1 * R, c + 0.85 * R, 0.2 * R))
        inside(img, m, lw, lambda d: [d.ellipse([c + x * R - s * R, c + y * R - s * R, c + x * R + s * R, c + y * R + s * R], fill=(120, 70, 210, 255))
                                      for (x, y, s) in ((-0.8, 0.0, 0.08), (0.75, 0.15, 0.1), (-0.6, 0.6, 0.07), (0.6, 0.62, 0.08), (0.9, -0.25, 0.06), (-0.95, 0.4, 0.05))])
        shape(img, SCRUB, lw, lambda md: RR(md, c - 1.1 * R, c - 0.95 * R, c + 1.1 * R, c - 0.45 * R, 0.15 * R))
        draw_face(img, c, c + 0.25 * R, 0.55 * R, "happy")
    elif level == 5:  # flacon de shampoing
        shape(img, CAP, lw, lambda md: RR(md, c - 0.3 * R, c - 1.3 * R, c + 0.3 * R, c - 0.85 * R, 0.1 * R))
        shape(img, CAP, lw // 2, lambda md: RR(md, c - 0.05 * R, c - 1.5 * R, c + 0.55 * R, c - 1.3 * R, 0.06 * R))
        shape(img, BOTTLE, lw, lambda md: RR(md, c - 0.8 * R, c - 0.95 * R, c + 0.8 * R, c + 1.15 * R, 0.4 * R))
        shape(img, ((255, 255, 255), (250, 250, 255), (210, 215, 235)), lw // 2, lambda md: RR(md, c - 0.55 * R, c + 0.35 * R, c + 0.55 * R, c + 0.85 * R, 0.1 * R))
        star(img, c, c + 0.6 * R, 0.18 * R, (255, 130, 185, 255))
        shine(img, c, c, R)
        draw_face(img, c, c - 0.2 * R, 0.55 * R, "open")
    elif level == 6:  # baignoire blanche pleine de mousse
        tub(img, c, R, lw, TUB, FOOT)
        draw_face(img, c, c + 0.45 * R, 0.5 * R, "happy")
    elif level == 7:  # baignoire royale dorée
        g = Image.new("RGBA", img.size, NONE); gd = ImageDraw.Draw(g)
        cols = [(255, 230, 110, 210), (130, 210, 255, 200), (255, 150, 200, 200), (170, 240, 150, 190)]
        for k in range(16):
            a = k / 16 * 6.283
            gd.polygon([(c + 0.6 * R * math.cos(a - 0.1), c + 0.6 * R * math.sin(a - 0.1)), (c + 1.5 * R * math.cos(a), c + 1.5 * R * math.sin(a)),
                        (c + 0.6 * R * math.cos(a + 0.1), c + 0.6 * R * math.sin(a + 0.1))], fill=cols[k % 4])
        img.alpha_composite(g.filter(ImageFilter.GaussianBlur(R * 0.03)))
        tub(img, c, R * 0.95, lw, GOLDC, ((255, 210, 230), (240, 70, 130), (170, 20, 80)))
        cy = c - 0.75 * R
        shape(img, ((255, 210, 230), (240, 70, 130), (170, 20, 80)), lw // 2, lambda md: md.polygon([(c - 0.45 * R, cy + 0.25 * R), (c - 0.45 * R, cy - 0.15 * R), (c - 0.22 * R, cy + 0.06 * R), (c, cy - 0.25 * R), (c + 0.22 * R, cy + 0.06 * R), (c + 0.45 * R, cy - 0.15 * R), (c + 0.45 * R, cy + 0.25 * R)], fill=255))
        draw_face(img, c, c + 0.45 * R, 0.48 * R, "happy")
        sparkles(img, c, R, ((-1.2, -0.9, 0.16), (1.25, -1.05, 0.14), (1.2, 0.9, 0.12), (-1.25, 0.8, 0.11)))
    return img.resize((side // SS, side // SS), Image.LANCZOS)


def make_bomb():
    """UNE ARAIGNÉE ! : petite araignée rigolote dans la baignoire (personnage inventé)."""
    R = BOMB_R * SS
    side = int(2 * BOMB_R * 1.8) * SS
    img = Image.new("RGBA", (side, side), NONE)
    c = side / 2
    lw = max(3, int(0.06 * R))
    lay = Image.new("RGBA", img.size, NONE); ld = ImageDraw.Draw(lay)
    for s in (-1, 1):
        for k, a in enumerate((-0.5, -0.15, 0.2, 0.55)):
            kx, ky = c + s * 1.1 * R, c + (a - 0.45) * R
            ld.line([(c + s * 0.5 * R, c + a * 0.6 * R), (kx, ky), (c + s * 1.55 * R, c + (a + 0.55) * R)], fill=OUT, width=int(0.16 * R), joint="curve")
    img.alpha_composite(lay)
    shape(img, SPIDER, lw, lambda md: E(md, c, c, 0.85 * R, 0.8 * R))
    shine(img, c, c, 0.85 * R)
    draw_face(img, c, c - 0.05 * R, 0.62 * R, "open")
    lay = Image.new("RGBA", img.size, NONE); ld = ImageDraw.Draw(lay)
    ld.line([(c, c - 0.8 * R), (c, c - 1.7 * R)], fill=(255, 255, 255, 230), width=max(2, int(0.03 * R)))
    img.alpha_composite(lay)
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
    sheet = Image.new("RGBA", (W, H), (180, 222, 255, 255))
    x = 20
    for s in sprites:
        sheet.alpha_composite(s, (x, (H - s.height) // 2)); x += s.width + 40
    sheet.convert("RGB").save(os.path.join(os.path.dirname(os.path.abspath(__file__)), "sheet.png"))

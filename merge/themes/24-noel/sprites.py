"""NOËL MERGE (épisode 24) : boule de Noël → Père Noël géant + LE CHAT ! (rebondissement).
Tous les personnages sont inventés (aucune marque ni logo)."""
import math
from PIL import Image, ImageDraw, ImageFilter
from sprites_base import gradient_fill, draw_face, star

SS = 3
LEVELS = [
    ("BOULE DE NOËL",   "Boule de Noël",    24),
    ("BONBON",          "Bonbon",           36),
    ("CADEAU",          "Cadeau",           50),
    ("PAIN D'ÉPICES",   "Pain d'épices",    64),
    ("LUTIN",           "Lutin",            80),
    ("RENNE",           "Renne",            98),
    ("SAPIN",           "Sapin",           120),
    ("PÈRE NOËL GÉANT", "Père Noël géant", 150),
]
BOMB_R = 48
OUT = (35, 40, 50, 255)
NONE = (0, 0, 0, 0)
W_ = (255, 255, 255, 255)

RED = ((255, 190, 190), (225, 45, 60), (140, 15, 30))
GOLDC = ((255, 250, 200), (255, 205, 55), (210, 130, 0))
WHITE = ((255, 255, 255), (245, 246, 250), (190, 195, 215))
BLUE = ((200, 230, 255), (60, 140, 235), (25, 70, 160))
GINGER = ((240, 190, 130), (200, 125, 60), (130, 70, 25))
SKIN = ((255, 230, 210), (250, 200, 170), (215, 150, 120))
GREEN = ((190, 250, 170), (50, 170, 70), (15, 95, 40))
BROWN = ((215, 170, 130), (160, 105, 60), (95, 55, 25))
TREE = ((170, 240, 160), (40, 150, 70), (10, 80, 35))
GREY = ((235, 235, 240), (170, 175, 190), (100, 105, 125))
ORANGE = ((255, 220, 170), (245, 150, 60), (180, 85, 20))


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


def shine(img, c, cy, R):
    h = Image.new("RGBA", img.size, NONE)
    ImageDraw.Draw(h).ellipse([c - 0.62 * R, cy - 0.72 * R, c - 0.22 * R, cy - 0.45 * R], fill=(255, 255, 255, 150))
    img.alpha_composite(h.filter(ImageFilter.GaussianBlur(R * 0.05)))


def santa_hat(img, c, cy, R, lw, tilt=1):
    """Bonnet rouge à pompon, posé au-dessus de cy, largeur ~R."""
    shape(img, RED, lw, lambda md: md.polygon([(c - 0.95 * R, cy), (c + 0.95 * R, cy), (c + 0.35 * R * tilt, cy - 1.0 * R),
                                                (c + 1.05 * R * tilt, cy - 0.75 * R), (c + 0.1 * R * tilt, cy - 1.25 * R)], fill=255))
    shape(img, WHITE, lw, lambda md: md.rounded_rectangle([c - 1.05 * R, cy - 0.18 * R, c + 1.05 * R, cy + 0.2 * R], 0.18 * R, fill=255))
    shape(img, WHITE, lw, lambda md: E(md, c + 1.05 * R * tilt, cy - 0.75 * R, 0.2 * R, 0.2 * R))


def make_sprite(level):
    _, _, r = LEVELS[level]
    margin = 1.7 if level >= 4 else 1.6
    side = int(2 * r * margin) * SS
    img = Image.new("RGBA", (side, side), NONE)
    c = side / 2
    R = r * SS
    lw = max(3, int(0.07 * R))
    if level == 0:  # boule de Noël rouge, attache dorée
        shape(img, GOLDC, lw, lambda md: md.rounded_rectangle([c - 0.28 * R, c - 1.12 * R, c + 0.28 * R, c - 0.75 * R], 0.06 * R, fill=255))
        m = shape(img, RED, lw, lambda md: E(md, c, c + 0.05 * R, 0.92 * R, 0.92 * R))
        inside(img, m, lw, lambda d: d.rectangle([c - R, c + 0.42 * R, c + R, c + 0.58 * R], fill=(255, 215, 70, 255)))
        shine(img, c, c + 0.05 * R, 0.92 * R)
        draw_face(img, c, c + 0.02 * R, 0.62 * R, "happy")
    elif level == 1:  # bonbon menthe : spirale rouge/blanche + papillotes
        for sx in (-1, 1):
            shape(img, WHITE, lw, lambda md, sx=sx: md.polygon([(c + sx * 0.7 * R, c), (c + sx * 1.25 * R, c - 0.45 * R), (c + sx * 1.25 * R, c + 0.45 * R)], fill=255))
        m = shape(img, WHITE, lw, lambda md: E(md, c, c, 0.82 * R, 0.82 * R))
        def swirl(d):
            for k in range(8):
                if k % 2 == 0:
                    d.pieslice([c - R, c - R, c + R, c + R], k * 45 + 10, k * 45 + 50, fill=(225, 45, 60, 255))
        inside(img, m, lw, swirl)
        shape(img, WHITE, 0, lambda md: E(md, c, c + 0.05 * R, 0.5 * R, 0.4 * R))
        shine(img, c, c, 0.82 * R)
        draw_face(img, c, c + 0.02 * R, 0.5 * R, "open")
    elif level == 2:  # cadeau bleu, ruban doré, nœud
        m = shape(img, BLUE, lw, lambda md: md.rounded_rectangle([c - 0.88 * R, c - 0.6 * R, c + 0.88 * R, c + 0.95 * R], 0.1 * R, fill=255))
        inside(img, m, lw, lambda d: d.rectangle([c - 0.14 * R, c - R, c + 0.14 * R, c + R], fill=(255, 210, 50, 255)))
        for sx in (-1, 1):
            shape(img, GOLDC, lw, lambda md, sx=sx: E(md, c + sx * 0.32 * R, c - 0.8 * R, 0.32 * R, 0.2 * R))
        shape(img, GOLDC, lw, lambda md: E(md, c, c - 0.78 * R, 0.14 * R, 0.14 * R))
        shape(img, ((235, 245, 255), (215, 232, 250), (180, 205, 235)), 0, lambda md: E(md, c, c + 0.25 * R, 0.5 * R, 0.38 * R))
        draw_face(img, c, c + 0.22 * R, 0.55 * R, "happy")
    elif level == 3:  # bonhomme pain d'épices
        def body(md):
            E(md, c, c - 0.5 * R, 0.5 * R, 0.48 * R)
            md.rounded_rectangle([c - 0.42 * R, c - 0.2 * R, c + 0.42 * R, c + 0.6 * R], 0.25 * R, fill=255)
            for sx in (-1, 1):
                md.line([(c + sx * 0.3 * R, c - 0.05 * R), (c + sx * 0.95 * R, c - 0.25 * R)], fill=255, width=int(0.34 * R))
                E(md, c + sx * 0.95 * R, c - 0.25 * R, 0.17 * R, 0.17 * R)
                md.line([(c + sx * 0.2 * R, c + 0.4 * R), (c + sx * 0.55 * R, c + 0.95 * R)], fill=255, width=int(0.36 * R))
                E(md, c + sx * 0.55 * R, c + 0.95 * R, 0.18 * R, 0.18 * R)
        m = shape(img, GINGER, lw, body)
        def icing(d):
            w = max(3, int(0.06 * R))
            for sx in (-1, 1):
                d.arc([c + sx * 0.85 * R - 0.15 * R, c - 0.4 * R, c + sx * 0.85 * R + 0.15 * R, c - 0.1 * R], 0, 180, fill=W_, width=w)
                d.arc([c + sx * 0.5 * R - 0.15 * R, c + 0.75 * R, c + sx * 0.5 * R + 0.15 * R, c + 1.05 * R], 180, 360, fill=W_, width=w)
            for y in (0.1, 0.32):
                d.ellipse([c - 0.08 * R, c + y * R - 0.08 * R, c + 0.08 * R, c + y * R + 0.08 * R], fill=(230, 50, 70, 255))
        inside(img, m, lw, icing)
        draw_face(img, c, c - 0.5 * R, 0.5 * R, "happy")
    elif level == 4:  # lutin : visage, oreilles pointues, bonnet vert
        for sx in (-1, 1):
            shape(img, SKIN, lw, lambda md, sx=sx: md.polygon([(c + sx * 0.6 * R, c - 0.05 * R), (c + sx * 1.15 * R, c - 0.4 * R), (c + sx * 0.7 * R, c + 0.35 * R)], fill=255))
        shape(img, SKIN, lw, lambda md: E(md, c, c + 0.15 * R, 0.72 * R, 0.7 * R))
        shape(img, GREEN, lw, lambda md: md.polygon([(c - 0.78 * R, c - 0.3 * R), (c + 0.78 * R, c - 0.3 * R), (c + 0.25 * R, c - 1.05 * R), (c + 0.9 * R, c - 1.2 * R)], fill=255))
        shape(img, RED, lw, lambda md: md.rounded_rectangle([c - 0.85 * R, c - 0.45 * R, c + 0.85 * R, c - 0.2 * R], 0.12 * R, fill=255))
        shape(img, GOLDC, lw, lambda md: E(md, c + 0.9 * R, c - 1.2 * R, 0.16 * R, 0.16 * R))
        draw_face(img, c, c + 0.2 * R, 0.6 * R, "open")
    elif level == 5:  # renne : bois, nez rouge
        d = ImageDraw.Draw(img)
        for sx in (-1, 1):
            pts = [(c + sx * 0.35 * R, c - 0.55 * R), (c + sx * 0.6 * R, c - 1.05 * R), (c + sx * 0.95 * R, c - 1.25 * R)]
            def ant(md, pts=pts, sx=sx):
                md.line(pts, fill=255, width=int(0.16 * R), joint="curve")
                md.line([(c + sx * 0.55 * R, c - 0.95 * R), (c + sx * 0.35 * R, c - 1.3 * R)], fill=255, width=int(0.14 * R))
                md.line([(c + sx * 0.75 * R, c - 1.15 * R), (c + sx * 0.7 * R, c - 1.45 * R)], fill=255, width=int(0.12 * R))
            shape(img, ((240, 215, 170), (200, 160, 100), (130, 95, 50)), lw // 2, ant)
            shape(img, BROWN, lw, lambda md, sx=sx: E(md, c + sx * 0.8 * R, c - 0.35 * R, 0.3 * R, 0.16 * R))
        shape(img, BROWN, lw, lambda md: E(md, c, c, 0.75 * R, 0.72 * R))
        shape(img, ((250, 225, 190), (235, 200, 160), (200, 160, 120)), lw // 2, lambda md: E(md, c, c + 0.42 * R, 0.45 * R, 0.32 * R))
        draw_face(img, c, c - 0.12 * R, 0.6 * R, "happy")
        g = Image.new("RGBA", img.size, NONE)
        ImageDraw.Draw(g).ellipse([c - 0.38 * R, c + 0.05 * R, c + 0.38 * R, c + 0.75 * R], fill=(255, 80, 80, 140))
        img.alpha_composite(g.filter(ImageFilter.GaussianBlur(R * 0.08)))
        shape(img, RED, lw // 2, lambda md: E(md, c, c + 0.4 * R, 0.2 * R, 0.17 * R))
    elif level == 6:  # sapin : étages, boules, étoile
        shape(img, BROWN, lw, lambda md: md.rectangle([c - 0.18 * R, c + 0.7 * R, c + 0.18 * R, c + 1.05 * R], fill=255))
        def tree(md):
            for (y0, w, h) in ((0.85, 1.0, 0.75), (0.35, 0.8, 0.7), (-0.15, 0.58, 0.65)):
                md.polygon([(c - w * R, c + y0 * R), (c + w * R, c + y0 * R), (c, c + (y0 - h - 0.25) * R)], fill=255)
        m = shape(img, TREE, lw, tree)
        def deco(d):
            w = max(3, int(0.06 * R))
            d.line([(c - 0.5 * R, c + 0.05 * R), (c + 0.6 * R, c - 0.2 * R)], fill=(255, 215, 60, 255), width=w)
            d.line([(c - 0.75 * R, c + 0.6 * R), (c + 0.8 * R, c + 0.3 * R)], fill=(255, 215, 60, 255), width=w)
            for (x, y, col) in ((-0.55, 0.7, (230, 50, 70)), (0.6, 0.62, (60, 140, 235)), (-0.3, 0.2, (240, 120, 200)),
                                (0.4, 0.12, (230, 50, 70)), (0.0, -0.45, (60, 140, 235)), (0.75, 0.45, (255, 200, 40))):
                d.ellipse([c + (x - 0.09) * R, c + (y - 0.09) * R, c + (x + 0.09) * R, c + (y + 0.09) * R], fill=col + (255,), outline=OUT, width=max(2, w // 2))
        inside(img, m, lw, deco)
        shape(img, ((255, 245, 220), (250, 240, 210), (230, 210, 170)), 0, lambda md: E(md, c, c + 0.42 * R, 0.4 * R, 0.25 * R))
        draw_face(img, c, c + 0.38 * R, 0.48 * R, "happy")
        star(img, c, c - 1.08 * R, 0.3 * R, OUT)
        star(img, c, c - 1.08 * R, 0.24 * R, (255, 215, 40, 255))
    elif level == 7:  # Père Noël géant : rayons, visage, barbe, bonnet
        g = Image.new("RGBA", img.size, NONE); gd = ImageDraw.Draw(g)
        cols = [(255, 120, 120, 200), (120, 220, 140, 200), (255, 240, 120, 200), (150, 200, 255, 190)]
        for k in range(16):
            a = k / 16 * 6.283
            gd.polygon([(c + 0.6 * R * math.cos(a - 0.1), c + 0.6 * R * math.sin(a - 0.1)), (c + 1.5 * R * math.cos(a), c + 1.5 * R * math.sin(a)),
                        (c + 0.6 * R * math.cos(a + 0.1), c + 0.6 * R * math.sin(a + 0.1))], fill=cols[k % 4])
        img.alpha_composite(g.filter(ImageFilter.GaussianBlur(R * 0.03)))
        def beard(md):
            E(md, c, c + 0.35 * R, 0.85 * R, 0.7 * R)
            md.polygon([(c - 0.7 * R, c + 0.5 * R), (c + 0.7 * R, c + 0.5 * R), (c, c + 1.25 * R)], fill=255)
        shape(img, WHITE, lw, beard)
        shape(img, SKIN, lw, lambda md: E(md, c, c - 0.05 * R, 0.62 * R, 0.55 * R))
        draw_face(img, c, c - 0.05 * R, 0.55 * R, "happy")
        for sx in (-1, 1):  # moustache
            shape(img, WHITE, lw // 2, lambda md, sx=sx: E(md, c + sx * 0.24 * R, c + 0.3 * R, 0.27 * R, 0.13 * R))
        shape(img, ((255, 190, 170), (245, 140, 120), (200, 90, 80)), lw // 2, lambda md: E(md, c, c + 0.15 * R, 0.11 * R, 0.09 * R))
        santa_hat(img, c, c - 0.5 * R, 0.78 * R, lw)
        for (sx, sy, ss) in ((-1.2, -0.9, 0.16), (1.25, 0.1, 0.14), (1.2, 0.8, 0.12), (-1.25, 0.55, 0.11)):
            star(img, c + sx * R, c + sy * R, ss * R, (255, 255, 255, 255))
            star(img, c + sx * R, c + sy * R, ss * 0.55 * R, (255, 210, 40, 255))
    return img.resize((side // SS, side // SS), Image.LANCZOS)


def make_bomb():
    """LE CHAT ! : chat tigré roux espiègle avec une guirlande (personnage inventé)."""
    R = BOMB_R * SS
    side = int(2 * BOMB_R * 1.8) * SS
    img = Image.new("RGBA", (side, side), NONE)
    c = side / 2
    lw = max(3, int(0.06 * R))
    d = ImageDraw.Draw(img)
    d.arc([c + 0.3 * R, c - 0.2 * R, c + 1.4 * R, c + 1.1 * R], 180, 330, fill=OUT, width=int(0.26 * R))
    d.arc([c + 0.3 * R, c - 0.2 * R, c + 1.4 * R, c + 1.1 * R], 180, 330, fill=(245, 150, 60, 255), width=int(0.16 * R))
    for sx in (-1, 1):
        shape(img, ORANGE, lw, lambda md, sx=sx: md.polygon([(c + sx * 0.25 * R, c - 0.55 * R), (c + sx * 0.8 * R, c - 1.15 * R), (c + sx * 0.85 * R, c - 0.3 * R)], fill=255))
        shape(img, ((255, 200, 210), (250, 170, 185), (220, 130, 150)), 0, lambda md, sx=sx: md.polygon([(c + sx * 0.4 * R, c - 0.55 * R), (c + sx * 0.75 * R, c - 0.95 * R), (c + sx * 0.75 * R, c - 0.45 * R)], fill=255))
    m = shape(img, ORANGE, lw, lambda md: E(md, c, c - 0.05 * R, 0.9 * R, 0.75 * R))
    inside(img, m, lw, lambda dd: [dd.line([(c + x * R, c - 0.85 * R), (c + x * R, c - 0.5 * R)], fill=(190, 90, 20, 255), width=int(0.08 * R)) for x in (-0.22, 0, 0.22)])
    shape(img, ((255, 245, 230), (250, 235, 215), (220, 200, 175)), 0, lambda md: E(md, c, c + 0.28 * R, 0.45 * R, 0.3 * R))
    draw_face(img, c, c + 0.0 * R, 0.62 * R, "open")
    for sx in (-1, 1):
        for dy in (-0.05, 0.1):
            d.line([(c + sx * 0.45 * R, c + 0.2 * R + dy * R), (c + sx * 1.1 * R, c + 0.1 * R + dy * 1.8 * R)], fill=OUT, width=max(2, lw // 2))
    # guirlande dans la bouche / autour du cou
    pts = [(c - 0.95 * R + k * 0.19 * R, c + 0.78 * R + 0.12 * R * math.sin(k * 1.3)) for k in range(11)]
    d.line(pts, fill=OUT, width=int(0.1 * R))
    d.line(pts, fill=(40, 170, 80, 255), width=int(0.05 * R))
    for k, (x, y) in enumerate(pts[1::2]):
        col = [(230, 50, 70), (255, 210, 40), (60, 140, 235)][k % 3]
        d.ellipse([x - 0.1 * R, y - 0.1 * R, x + 0.1 * R, y + 0.1 * R], fill=col + (255,), outline=OUT, width=max(2, lw // 2))
    return img.resize((side // SS, side // SS), Image.LANCZOS)


def silhouette(img, col=(30, 110, 60, 255), glow=(255, 255, 255)):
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
    sheet = Image.new("RGBA", (W, H), (190, 240, 175, 255))
    x = 20
    for s in sprites:
        sheet.alpha_composite(s, (x, (H - s.height) // 2)); x += s.width + 40
    sheet.convert("RGB").save(os.path.join(os.path.dirname(os.path.abspath(__file__)), "sheet.png"))

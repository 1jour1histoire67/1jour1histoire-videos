"""BONBONS MERGE (épisode 25) : dragée → bonbon royal + BROSSE À DENTS ! (rebondissement).
Tous les personnages sont inventés (aucune marque ni logo)."""
import math
from PIL import Image, ImageDraw, ImageFilter
from sprites_base import gradient_fill, draw_face, star

SS = 3
LEVELS = [
    ("DRAGÉE",           "Dragée",            24),
    ("BONBON",           "Bonbon",            36),
    ("SUCETTE",          "Sucette",           50),
    ("GUIMAUVE",         "Guimauve",          64),
    ("BARBE À PAPA",     "Barbe à papa",      80),
    ("BOCAL",            "Bocal de bonbons",  98),
    ("DISTRIBUTEUR",     "Distributeur",     120),
    ("BONBON ROYAL",     "Bonbon royal",     150),
]
BOMB_R = 50
OUT = (35, 40, 50, 255)
NONE = (0, 0, 0, 0)
W_ = (255, 255, 255, 255)


PINK = ((255, 215, 235), (245, 120, 180), (190, 50, 120))
MINT = ((210, 255, 235), (90, 215, 170), (25, 140, 105))
LEMON = ((255, 250, 200), (255, 215, 60), (215, 150, 0))
SKY = ((215, 240, 255), (90, 180, 240), (30, 100, 180))
PURPLE = ((235, 215, 255), (165, 110, 235), (95, 45, 165))
MARSH = ((255, 255, 255), (255, 235, 245), (230, 185, 210))
GLASS = ((245, 252, 255), (205, 235, 250), (150, 195, 225))
RED = ((255, 190, 190), (230, 55, 70), (150, 20, 35))
GOLDC = ((255, 250, 200), (255, 205, 55), (210, 130, 0))
WHITE = ((255, 255, 255), (245, 246, 250), (190, 195, 215))
GREY = ((235, 235, 240), (170, 175, 190), (100, 105, 125))
STICK = ((255, 255, 255), (240, 235, 225), (200, 190, 175))
CANDY = [(235, 60, 150), (40, 170, 220), (130, 200, 40), (250, 140, 30), (150, 80, 220), (230, 50, 70), (240, 190, 20)]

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



def make_sprite(level):
    _, _, r = LEVELS[level]
    margin = 1.7 if level >= 4 else 1.6
    side = int(2 * r * margin) * SS
    img = Image.new("RGBA", (side, side), NONE)
    c = side / 2
    R = r * SS
    lw = max(3, int(0.07 * R))
    if level == 0:  # dragée ovale rose
        m = shape(img, PINK, lw, lambda md: E(md, c, c, 1.0 * R, 0.78 * R))
        shine(img, c, c, 0.9 * R)
        draw_face(img, c, c + 0.02 * R, 0.6 * R, "happy")
    elif level == 1:  # bonbon emballé : papillotes torsadées bleues
        for sx in (-1, 1):
            shape(img, SKY, lw, lambda md, sx=sx: md.polygon([(c + sx * 0.6 * R, c), (c + sx * 1.3 * R, c - 0.55 * R), (c + sx * 1.15 * R, c), (c + sx * 1.3 * R, c + 0.55 * R)], fill=255))
        m = shape(img, LEMON, lw, lambda md: E(md, c, c, 0.82 * R, 0.72 * R))
        def stripes(d):
            for k in range(-3, 4):
                x = c + k * 0.34 * R
                d.line([(x - 0.4 * R, c + R), (x + 0.4 * R, c - R)], fill=(250, 140, 30, 255), width=int(0.1 * R))
        inside(img, m, lw, stripes)
        shape(img, ((255, 252, 225), (255, 245, 200), (240, 220, 150)), 0, lambda md: E(md, c, c + 0.05 * R, 0.5 * R, 0.4 * R))
        shine(img, c, c, 0.8 * R)
        draw_face(img, c, c + 0.03 * R, 0.5 * R, "open")
    elif level == 2:  # sucette spirale arc-en-ciel sur bâton
        shape(img, STICK, lw, lambda md: md.rounded_rectangle([c - 0.1 * R, c + 0.3 * R, c + 0.1 * R, c + 1.3 * R], 0.08 * R, fill=255))
        m = shape(img, WHITE, lw, lambda md: E(md, c, c - 0.2 * R, 0.85 * R, 0.85 * R))
        def swirl(d):
            for k in range(7):
                d.pieslice([c - R, c - 1.2 * R, c + R, c + 0.8 * R], k * 51.4, k * 51.4 + 30, fill=CANDY[k] + (255,))
        inside(img, m, lw, swirl)
        shape(img, WHITE, 0, lambda md: E(md, c, c - 0.15 * R, 0.5 * R, 0.4 * R))
        shine(img, c, c - 0.2 * R, 0.85 * R)
        draw_face(img, c, c - 0.15 * R, 0.5 * R, "happy")
    elif level == 3:  # guimauve : cylindre moelleux rose/blanc
        m = shape(img, MARSH, lw, lambda md: md.rounded_rectangle([c - 0.85 * R, c - 0.7 * R, c + 0.85 * R, c + 0.85 * R], 0.45 * R, fill=255))
        inside(img, m, lw, lambda d: d.rectangle([c - R, c - 0.7 * R, c + R, c - 0.3 * R], fill=(250, 170, 205, 255)))
        shine(img, c, c, 0.85 * R)
        draw_face(img, c, c + 0.2 * R, 0.6 * R, "happy")
        g = Image.new("RGBA", img.size, NONE)
        gd = ImageDraw.Draw(g)
        for sx in (-1, 1):
            gd.ellipse([c + sx * 0.45 * R - 0.15 * R, c + 0.32 * R, c + sx * 0.45 * R + 0.15 * R, c + 0.48 * R], fill=(255, 120, 160, 150))
        img.alpha_composite(g.filter(ImageFilter.GaussianBlur(R * 0.04)))
    elif level == 4:  # barbe à papa sur bâton
        shape(img, STICK, lw, lambda md: md.polygon([(c - 0.12 * R, c + 0.3 * R), (c + 0.12 * R, c + 0.3 * R), (c + 0.05 * R, c + 1.35 * R), (c - 0.05 * R, c + 1.35 * R)], fill=255))
        def cloud(md):
            for (x, y, rr) in ((0, -0.3, 0.65), (-0.55, -0.1, 0.48), (0.55, -0.1, 0.48), (-0.35, -0.75, 0.42), (0.35, -0.75, 0.42), (0, 0.2, 0.5), (-0.7, -0.55, 0.32), (0.7, -0.55, 0.32)):
                E(md, c + x * R, c + y * R, rr * R, rr * R)
        m = shape(img, PINK, lw, cloud)
        def puffs(d):
            for (x, y) in ((-0.4, -0.55), (0.3, -0.85), (0.55, -0.25), (-0.6, 0.0)):
                d.ellipse([c + (x - 0.18) * R, c + (y - 0.12) * R, c + (x + 0.18) * R, c + (y + 0.12) * R], fill=(255, 205, 230, 255))
        inside(img, m, lw, puffs)
        draw_face(img, c, c - 0.2 * R, 0.55 * R, "open")
    elif level == 5:  # bocal en verre rempli de bonbons, couvercle
        m = shape(img, GLASS, lw, lambda md: md.rounded_rectangle([c - 0.85 * R, c - 0.65 * R, c + 0.85 * R, c + 1.0 * R], 0.3 * R, fill=255))
        def fill_jar(d):
            k = 0
            for row in range(5):
                y = c + 0.85 * R - row * 0.25 * R
                for col in range(-3, 4):
                    x = c + col * 0.26 * R + (0.13 * R if row % 2 else 0)
                    d.ellipse([x - 0.13 * R, y - 0.12 * R, x + 0.13 * R, y + 0.12 * R], fill=CANDY[k % 7] + (255,), outline=OUT, width=max(2, lw // 3))
                    k += 3
        inside(img, m, lw, fill_jar)
        shape(img, ((255, 255, 255), (250, 252, 255), (215, 230, 245)), 0, lambda md: md.rounded_rectangle([c - 0.55 * R, c - 0.45 * R, c + 0.55 * R, c + 0.2 * R], 0.2 * R, fill=255))
        draw_face(img, c, c - 0.12 * R, 0.5 * R, "happy")
        shape(img, RED, lw, lambda md: md.rounded_rectangle([c - 0.75 * R, c - 0.95 * R, c + 0.75 * R, c - 0.6 * R], 0.1 * R, fill=255))
        shape(img, RED, lw, lambda md: E(md, c, c - 1.02 * R, 0.16 * R, 0.12 * R))
    elif level == 6:  # distributeur à boule (globe + socle)
        shape(img, RED, lw, lambda md: md.polygon([(c - 0.55 * R, c + 0.35 * R), (c + 0.55 * R, c + 0.35 * R), (c + 0.75 * R, c + 1.1 * R), (c - 0.75 * R, c + 1.1 * R)], fill=255))
        shape(img, GREY, lw // 2, lambda md: md.rounded_rectangle([c - 0.2 * R, c + 0.6 * R, c + 0.2 * R, c + 0.85 * R], 0.05 * R, fill=255))
        m = shape(img, GLASS, lw, lambda md: E(md, c, c - 0.3 * R, 0.85 * R, 0.8 * R))
        def balls(d):
            k = 0
            for (x, y) in [(xx * 0.27, yy * 0.25) for yy in range(-4, 3) for xx in range(-3, 4)]:
                x2 = x + (0.13 if int(round(y / 0.25)) % 2 else 0)
                d.ellipse([c + (x2 - 0.13) * R, c + (y - 0.25 - 0.12) * R, c + (x2 + 0.13) * R, c + (y - 0.25 + 0.12) * R], fill=CANDY[k % 7] + (255,), outline=OUT, width=max(2, lw // 3))
                k += 2
        inside(img, m, lw, balls)
        shape(img, ((255, 255, 255), (250, 252, 255), (215, 230, 245)), 0, lambda md: md.rounded_rectangle([c - 0.5 * R, c - 0.6 * R, c + 0.5 * R, c + 0.05 * R], 0.25 * R, fill=255))
        draw_face(img, c, c - 0.28 * R, 0.48 * R, "open")
        shape(img, RED, lw, lambda md: md.rounded_rectangle([c - 0.25 * R, c - 1.2 * R, c + 0.25 * R, c - 1.02 * R], 0.06 * R, fill=255))
    elif level == 7:  # bonbon royal : gros bonbon violet + couronne + rayons
        g = Image.new("RGBA", img.size, NONE); gd = ImageDraw.Draw(g)
        cols = [(255, 130, 190, 200), (130, 210, 255, 200), (255, 230, 110, 200), (170, 240, 150, 190)]
        for k in range(16):
            a = k / 16 * 6.283
            gd.polygon([(c + 0.6 * R * math.cos(a - 0.1), c + 0.6 * R * math.sin(a - 0.1)), (c + 1.5 * R * math.cos(a), c + 1.5 * R * math.sin(a)),
                        (c + 0.6 * R * math.cos(a + 0.1), c + 0.6 * R * math.sin(a + 0.1))], fill=cols[k % 4])
        img.alpha_composite(g.filter(ImageFilter.GaussianBlur(R * 0.03)))
        for sx in (-1, 1):
            shape(img, GOLDC, lw, lambda md, sx=sx: md.polygon([(c + sx * 0.7 * R, c + 0.1 * R), (c + sx * 1.35 * R, c - 0.45 * R), (c + sx * 1.15 * R, c + 0.1 * R), (c + sx * 1.35 * R, c + 0.65 * R)], fill=255))
        m = shape(img, PURPLE, lw, lambda md: E(md, c, c + 0.1 * R, 0.85 * R, 0.75 * R))
        def sw(d):
            for k in range(-3, 4):
                x = c + k * 0.32 * R
                d.line([(x - 0.4 * R, c + R), (x + 0.4 * R, c - R)], fill=(235, 100, 200, 255), width=int(0.09 * R))
        inside(img, m, lw, sw)
        shape(img, ((245, 235, 255), (235, 220, 255), (200, 180, 235)), 0, lambda md: E(md, c, c + 0.18 * R, 0.52 * R, 0.42 * R))
        shine(img, c, c + 0.1 * R, 0.85 * R)
        draw_face(img, c, c + 0.15 * R, 0.52 * R, "happy")
        def crown(md):
            y = c - 0.55 * R
            md.polygon([(c - 0.5 * R, y), (c + 0.5 * R, y), (c + 0.6 * R, y - 0.5 * R), (c + 0.28 * R, y - 0.25 * R), (c, y - 0.6 * R), (c - 0.28 * R, y - 0.25 * R), (c - 0.6 * R, y - 0.5 * R)], fill=255)
        shape(img, GOLDC, lw, crown)
        for (sx, sy, ss) in ((-1.2, -0.9, 0.16), (1.25, -0.8, 0.14), (1.2, 0.9, 0.12), (-1.25, 0.8, 0.11)):
            star(img, c + sx * R, c + sy * R, ss * R, (255, 255, 255, 255))
            star(img, c + sx * R, c + sy * R, ss * 0.55 * R, (255, 210, 40, 255))
    return img.resize((side // SS, side // SS), Image.LANCZOS)


def make_bomb():
    """BROSSE À DENTS ! : brosse à dents bleue avec mousse (personnage inventé, aucune marque)."""
    R = BOMB_R * SS
    side = int(2 * BOMB_R * 1.8) * SS
    img = Image.new("RGBA", (side, side), NONE)
    c = side / 2
    lw = max(3, int(0.06 * R))
    # manche diagonal
    shape(img, SKY, lw, lambda md: md.line([(c - 0.2 * R, c - 0.1 * R), (c + 1.3 * R, c + 1.3 * R)], fill=255, width=int(0.36 * R)))
    # tête de la brosse + poils
    m = shape(img, SKY, lw, lambda md: md.rounded_rectangle([c - 1.1 * R, c - 0.35 * R, c + 0.35 * R, c + 0.35 * R], 0.3 * R, fill=255))
    def bristles(md):
        for k in range(7):
            x = c - 0.95 * R + k * 0.2 * R
            md.rounded_rectangle([x - 0.07 * R, c - 1.05 * R, x + 0.07 * R, c - 0.3 * R], 0.05 * R, fill=255)
    shape(img, WHITE, lw // 2, bristles)
    def foam(md):
        for (x, y, rr) in ((-0.9, -1.1, 0.22), (-0.55, -1.2, 0.26), (-0.15, -1.15, 0.24), (0.2, -1.05, 0.2), (-0.35, -1.4, 0.18)):
            E(md, c + x * R, c + y * R, rr * R, rr * R)
    shape(img, ((255, 255, 255), (235, 250, 255), (190, 225, 245)), lw // 2, foam)
    draw_face(img, c - 0.38 * R, c + 0.02 * R, 0.42 * R, "open")
    return img.resize((side // SS, side // SS), Image.LANCZOS)


def silhouette(img, col=(190, 60, 130, 255), glow=(255, 255, 255)):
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

"""MARAIS MERGE (épisode 43) : têtard → dragon royal + UN HÉRON ! (rebondissement).
Tous les personnages sont inventés (aucune marque ni logo)."""
import math
from PIL import Image, ImageDraw, ImageFilter
from sprites_base import gradient_fill, draw_face, star

SS = 3
LEVELS = [
    ("TÊTARD",     "Têtard",      24),
    ("GRENOUILLE", "Grenouille",  36),
    ("TORTUE",     "Tortue",      50),
    ("LÉZARD",     "Lézard",      64),
    ("SERPENT",    "Serpent",     80),
    ("IGUANE",     "Iguane",      98),
    ("CROCODILE",  "Crocodile",  120),
    ("DRAGON",     "Dragon royal", 150),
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




FROG = ((215, 255, 190), (95, 200, 80), (40, 125, 35))
TADP = ((150, 160, 200), (75, 85, 130), (35, 40, 70))
SHELL = ((220, 240, 170), (130, 175, 70), (70, 110, 30))
SKIN = ((220, 250, 200), (140, 210, 120), (70, 140, 60))
LIZ = ((255, 220, 160), (250, 150, 50), (190, 85, 15))
SNAKE = ((235, 210, 255), (160, 90, 220), (95, 40, 160))
IGU = ((200, 250, 240), (40, 190, 180), (15, 120, 115))
CROC = ((200, 235, 160), (85, 160, 65), (40, 100, 30))
DRAG = ((255, 215, 240), (235, 90, 160), (165, 35, 100))
WING = ((235, 215, 255), (165, 120, 235), (95, 60, 170))
HERON = ((255, 255, 255), (215, 225, 240), (140, 150, 175))
BEAK = ((255, 240, 150), (250, 190, 40), (200, 120, 0))


def make_sprite(level):
    _, _, r = LEVELS[level]
    margin = 1.7 if level >= 4 else 1.6
    side = int(2 * r * margin) * SS
    img = Image.new("RGBA", (side, side), NONE)
    c = side / 2
    R = r * SS
    lw = max(3, int(0.07 * R))
    d = ImageDraw.Draw(img)
    if level == 0:  # têtard
        pts = [(c + 0.5 * R + t * 0.09 * R, c + 0.25 * R * math.sin(t * 0.9)) for t in range(0, 9)]
        d.line(pts, fill=OUT, width=int(0.34 * R), joint="curve")
        d.line(pts, fill=TADP[1] + (255,), width=int(0.2 * R), joint="curve")
        shape(img, TADP, lw, lambda md: E(md, c - 0.1 * R, c, 0.82 * R, 0.78 * R))
        shine(img, c - 0.1 * R, c, 0.8 * R)
        draw_face(img, c - 0.15 * R, c + 0.05 * R, 0.55 * R, "happy")
    elif level == 1:  # grenouille
        for s in (-1, 1):
            shape(img, FROG, lw, lambda md, s=s: E(md, c + s * 0.48 * R, c - 0.62 * R, 0.34 * R, 0.34 * R))
        shape(img, FROG, lw, lambda md: E(md, c, c + 0.08 * R, 0.98 * R, 0.78 * R))
        for s in (-1, 1):
            x = c + s * 0.48 * R
            d2 = ImageDraw.Draw(img)
            d2.ellipse([x - 0.2 * R, c - 0.82 * R, x + 0.2 * R, c - 0.42 * R], fill=(255, 255, 255, 255))
            d2.ellipse([x - 0.1 * R, c - 0.72 * R, x + 0.1 * R, c - 0.5 * R], fill=(28, 18, 20, 255))
        shape(img, ((255, 250, 210), (240, 245, 170), (200, 210, 120)), 0, lambda md: E(md, c, c + 0.38 * R, 0.55 * R, 0.35 * R))
        ImageDraw.Draw(img).arc([c - 0.5 * R, c - 0.15 * R, c + 0.5 * R, c + 0.3 * R], 20, 160, fill=OUT, width=max(3, lw))
        for s in (-1, 1):
            ImageDraw.Draw(img).ellipse([c + s * 0.62 * R - 0.12 * R, c + 0.05 * R, c + s * 0.62 * R + 0.12 * R, c + 0.18 * R], fill=(255, 120, 140, 200))
    elif level == 2:  # tortue
        for x in (-0.6, 0.6):
            shape(img, SKIN, lw, lambda md, x=x: E(md, c + x * R, c + 0.55 * R, 0.2 * R, 0.2 * R))
        shape(img, SKIN, lw, lambda md: E(md, c, c - 0.55 * R, 0.5 * R, 0.45 * R))
        shape(img, SHELL, lw, lambda md: md.chord([c - 0.95 * R, c - 0.35 * R, c + 0.95 * R, c + 1.15 * R], 180, 360, fill=255))
        shape(img, ((210, 190, 140), (170, 140, 90), (120, 95, 55)), lw // 2, lambda md: RR(md, c - 0.98 * R, c + 0.32 * R, c + 0.98 * R, c + 0.48 * R, 0.08 * R))
        dd = ImageDraw.Draw(img)
        for (hx, hy) in ((0, 0.0), (-0.48, 0.12), (0.48, 0.12)):
            pts = [(c + hx * R + 0.2 * R * math.cos(k * math.pi / 3), c + hy * R + 0.17 * R * math.sin(k * math.pi / 3)) for k in range(6)]
            dd.polygon(pts, outline=(60, 95, 25, 255), width=max(2, lw // 2))
        draw_face(img, c, c - 0.52 * R, 0.4 * R, "happy")
    elif level == 3:  # lézard (queue enroulée)
        pts = []
        for k in range(60):
            t = k / 59 * 1.6 * math.pi
            rr = 0.85 * R - 0.5 * R * k / 59
            pts.append((c + 0.25 * R + rr * math.cos(t + 0.3), c + 0.15 * R + rr * math.sin(t + 0.3) * 0.8))
        d.line(pts, fill=OUT, width=int(0.3 * R), joint="curve")
        d.line(pts, fill=LIZ[1] + (255,), width=int(0.18 * R), joint="curve")
        shape(img, LIZ, lw, lambda md: E(md, c - 0.15 * R, c - 0.05 * R, 0.72 * R, 0.68 * R))
        dd = ImageDraw.Draw(img)
        for (sx, sy) in ((-0.45, -0.4), (0.1, -0.5), (-0.1, 0.35), (0.3, 0.1)):
            dd.ellipse([c + sx * R - 0.07 * R, c + sy * R - 0.07 * R, c + sx * R + 0.07 * R, c + sy * R + 0.07 * R], fill=(255, 230, 120, 255))
        shine(img, c - 0.15 * R, c - 0.05 * R, 0.7 * R)
        draw_face(img, c - 0.15 * R, c + 0.0 * R, 0.5 * R, "happy")
    elif level == 4:  # serpent enroulé
        pts = []
        for k in range(140):
            t = k / 139 * 3.2 * math.pi
            rr = 0.95 * R - 0.55 * R * k / 139
            pts.append((c + rr * math.cos(t), c + 0.2 * R + rr * 0.75 * math.sin(t)))
        d.line(pts, fill=OUT, width=int(0.42 * R), joint="curve")
        d.line(pts, fill=SNAKE[1] + (255,), width=int(0.3 * R), joint="curve")
        d.line(pts[::7], fill=(255, 220, 90, 255), width=max(2, int(0.05 * R)), joint="curve")
        shape(img, SNAKE, lw, lambda md: E(md, c, c - 0.5 * R, 0.55 * R, 0.48 * R))
        dd = ImageDraw.Draw(img)
        dd.line([(c, c - 0.08 * R), (c, c + 0.12 * R), (c - 0.08 * R, c + 0.2 * R)], fill=(235, 50, 70, 255), width=max(2, lw // 2))
        dd.line([(c, c + 0.12 * R), (c + 0.08 * R, c + 0.2 * R)], fill=(235, 50, 70, 255), width=max(2, lw // 2))
        shine(img, c, c - 0.5 * R, 0.5 * R)
        draw_face(img, c, c - 0.5 * R, 0.42 * R, "happy")
    elif level == 5:  # iguane à crête
        for k in range(7):
            a = math.pi + (k + 0.5) / 7 * math.pi
            x0, y0 = c + 0.85 * R * math.cos(a), c + 0.1 * R + 0.8 * R * math.sin(a)
            tip = (c + 1.15 * R * math.cos(a), c + 0.1 * R + 1.1 * R * math.sin(a))
            shape(img, LIZ, lw // 2, lambda md, a=a, tip=tip: md.polygon([tip, (c + 0.8 * R * math.cos(a - 0.18), c + 0.1 * R + 0.75 * R * math.sin(a - 0.18)), (c + 0.8 * R * math.cos(a + 0.18), c + 0.1 * R + 0.75 * R * math.sin(a + 0.18))], fill=255))
        shape(img, IGU, lw, lambda md: E(md, c, c + 0.1 * R, 0.92 * R, 0.85 * R))
        shape(img, ((255, 210, 220), (250, 150, 170), (200, 90, 110)), lw // 2, lambda md: E(md, c, c + 0.75 * R, 0.3 * R, 0.22 * R))
        shine(img, c, c + 0.1 * R, 0.85 * R)
        draw_face(img, c, c + 0.15 * R, 0.55 * R, "happy")
    elif level == 6:  # crocodile (grande tête + museau)
        for s in (-1, 1):
            shape(img, CROC, lw, lambda md, s=s: E(md, c + s * 0.42 * R, c - 0.72 * R, 0.28 * R, 0.25 * R))
        shape(img, CROC, lw, lambda md: RR(md, c - 0.7 * R, c + 0.05 * R, c + 0.7 * R, c + 1.15 * R, 0.35 * R))
        shape(img, CROC, lw, lambda md: E(md, c, c - 0.25 * R, 0.95 * R, 0.7 * R))
        dd = ImageDraw.Draw(img)
        for k in range(6):
            x = c - 0.55 * R + k * 0.22 * R
            dd.polygon([(x - 0.08 * R, c + 0.5 * R), (x + 0.08 * R, c + 0.5 * R), (x, c + 0.68 * R)], fill=(255, 255, 255, 255), outline=OUT)
        dd.line([(c - 0.68 * R, c + 0.5 * R), (c + 0.68 * R, c + 0.5 * R)], fill=OUT, width=max(3, lw // 2))
        for s in (-1, 1):
            dd.ellipse([c + s * 0.25 * R - 0.07 * R, c + 0.22 * R - 0.05 * R, c + s * 0.25 * R + 0.07 * R, c + 0.22 * R + 0.05 * R], fill=(30, 60, 20, 255))
            x = c + s * 0.42 * R
            dd.ellipse([x - 0.15 * R, c - 0.87 * R, x + 0.15 * R, c - 0.57 * R], fill=(255, 255, 255, 255))
            dd.ellipse([x - 0.07 * R, c - 0.78 * R, x + 0.07 * R, c - 0.62 * R], fill=(28, 18, 20, 255))
        shine(img, c, c - 0.25 * R, 0.85 * R)
        ImageDraw.Draw(img).arc([c - 0.4 * R, c - 0.45 * R, c + 0.4 * R, c - 0.05 * R], 20, 160, fill=OUT, width=max(3, lw // 2))
    elif level == 7:  # dragon royal
        for s in (-1, 1):
            shape(img, WING, lw, lambda md, s=s: md.polygon([(c + s * 0.6 * R, c - 0.3 * R), (c + s * 1.45 * R, c - 0.95 * R), (c + s * 1.3 * R, c - 0.35 * R), (c + s * 1.5 * R, c + 0.05 * R), (c + s * 1.2 * R, c + 0.2 * R), (c + s * 0.7 * R, c + 0.35 * R)], fill=255))
            shape(img, BEAK, lw // 2, lambda md, s=s: md.polygon([(c + s * 0.35 * R, c - 0.72 * R), (c + s * 0.62 * R, c - 1.12 * R), (c + s * 0.6 * R, c - 0.6 * R)], fill=255))
        shape(img, DRAG, lw, lambda md: E(md, c, c + 0.05 * R, 0.88 * R, 0.85 * R))
        shape(img, ((255, 245, 220), (255, 225, 175), (230, 180, 120)), lw // 2, lambda md: E(md, c, c + 0.45 * R, 0.5 * R, 0.35 * R))
        shine(img, c, c + 0.05 * R, 0.8 * R)
        draw_face(img, c, c + 0.0 * R, 0.55 * R, "happy")
        crown(img, c, c - 0.98 * R, R, lw)
        sparkles(img, c, R, ((-1.3, -1.15, 0.16), (1.3, -1.2, 0.14), (1.25, 0.9, 0.12), (-1.25, 0.85, 0.11)))
    return img.resize((side // SS, side // SS), Image.LANCZOS)


def make_bomb():
    """UN HÉRON ! : héron grognon qui claque du bec (personnage inventé)."""
    R = BOMB_R * SS
    side = int(2 * BOMB_R * 1.8) * SS
    img = Image.new("RGBA", (side, side), NONE)
    c = side / 2
    lw = max(3, int(0.06 * R))
    d = ImageDraw.Draw(img)
    for s in (-1, 1):
        d.line([(c + s * 0.25 * R, c + 0.6 * R), (c + s * 0.3 * R, c + 1.5 * R)], fill=(240, 150, 40, 255), width=max(4, lw))
    shape(img, BEAK, lw, lambda md: md.polygon([(c + 0.5 * R, c - 0.6 * R), (c + 1.6 * R, c - 0.42 * R), (c + 0.5 * R, c - 0.22 * R)], fill=255))
    shape(img, HERON, lw, lambda md: E(md, c, c - 0.1 * R, 0.85 * R, 0.85 * R))
    shape(img, ((150, 160, 190), (95, 105, 140), (55, 60, 90)), lw // 2, lambda md: md.polygon([(c - 0.2 * R, c - 0.9 * R), (c - 0.9 * R, c - 1.3 * R), (c - 0.75 * R, c - 1.1 * R)], fill=255))
    for s in (-1, 1):
        d.line([(c + s * 0.55 * R, c - 0.5 * R), (c + s * 0.12 * R, c - 0.32 * R)], fill=OUT, width=max(3, lw))
    d.line([(c + 0.6 * R, c - 0.42 * R), (c + 1.5 * R, c - 0.42 * R)], fill=OUT, width=max(2, lw // 2))
    shine(img, c, c - 0.1 * R, 0.8 * R)
    draw_face(img, c - 0.05 * R, c - 0.05 * R, 0.55 * R, "open")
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
    sheet = Image.new("RGBA", (W, H), (224, 212, 255, 255))
    x = 20
    for s in sprites:
        sheet.alpha_composite(s, (x, (H - s.height) // 2)); x += s.width + 40
    sheet.convert("RGB").save(os.path.join(os.path.dirname(os.path.abspath(__file__)), "sheet.png"))

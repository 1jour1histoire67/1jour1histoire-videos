# ---- ep8 helpers ---------------------------------------------------------------------
OM = dict(kit=WHITE, shorts=WHITE, skin=(236, 190, 150), hair=(120, 80, 40))
OM2 = dict(kit=WHITE, shorts=WHITE, skin=(110, 72, 50), hair=DARK)
DELMAS = dict(kit=(30, 34, 50), shorts=(30, 34, 50), skin=(222, 176, 140), hair=(150, 150, 160), leg=(30, 34, 50))

def lens_board(d, y, a, b, minute):
    d.rectangle([70, y, 200, y + 26], fill=DARK)
    d.rectangle([70, y, 200, y + 2], fill=YEL)
    txt(d, 92, y + 9, 'RCL', F8, YEL, sh=DARK)
    txt(d, 135, y + 7, f'{a}-{b}', F16, WHITE, sh=DARK)
    txt(d, 178, y + 9, 'OM', F8, (120, 190, 255), sh=DARK)
    txt(d, 135, y + 32, minute, F8, CORAL, sh=DARK)

def spot(d, x, y):
    d.rectangle([x - 3, y - 1, x + 3, y + 1], fill=WHITE)

def held_ball(d, x, y):
    ball(d, x, y)

def hand_out(d, x, y, flip=False):
    dx = -1 if flip else 1
    d.rectangle([min(x, x + 16 * dx), y, max(x, x + 16 * dx), y + 4], fill=RED)
    d.rectangle([min(x + 16 * dx, x + 22 * dx), y - 1, max(x + 16 * dx, x + 22 * dx), y + 5], fill=NOVAK['skin'])

def notebook(d, x, y):
    d.rectangle([x, y, x + 14, y + 18], fill=WHITE)
    for k in range(4): d.line([x + 2, y + 4 + k * 4, x + 12, y + 4 + k * 4], fill=GREY)

# ---- s1: hook ----------------------------------------------------------------------
def hook_image(gt):
    im, d = stadium(gt, hype=1)
    red_crowd(d)
    header(d)
    d.rectangle([0, 66, W, 140], fill=DARK)
    txt(d, 135, 74, 'PENALTY', F24, YEL, sh=DARK)
    if gt >= SP('l1', 2): txt(d, 135, 110, 'LA STAR VEUT LE BALLON.', F8, CORAL, sh=DARK)
    elif gt >= SP('l1', 1): txt(d, 135, 110, "88E MINUTE", F8, WHITE, sh=DARK)
    spot(d, 135, 336)
    player(d, 150, 334, 'idle', 0, s=2, flip=True, **TIM_L)
    held_ball(d, 140, 304)
    if gt >= SP('l1', 2):
        player(d, 92, 334, 'idle', 0, s=2, **NOVAK)
        hand_out(d, 100, 304)
    return im

def s1(gt):
    return hook_image(gt)

# ---- s2: vote, the bag, training -----------------------------------------------------
def s2(gt):
    t2, t3, t4 = G('l2'), G('l3'), G('l4')
    if gt < t3 - .1:
        im = checker(gt); d = ImageDraw.Draw(im); header(d)
        words(d, [[('VOUS', WHITE), ('AVEZ', WHITE), ('VOTÉ', WHITE)]], 74, gt, SP('l2', 1), .12, 0)
        hit = SP('l2', 3)
        if gt >= hit:
            ev('hit', hit); txt(d, 135, 112, 'SE TAIRE.', F24, MINT)
        panel(d, 22, 186, 'RÉPONDRE', CORAL, False, talk_icon)
        panel(d, 138, 186, 'SE TAIRE', MINT, gt >= hit, bag_icon)
        if gt >= hit:
            d.line([28, 222, 128, 222], fill=CORAL, width=3)
            txt(d, 135, 286, 'MERCI POUR VOS VOTES', F8, MINT)
        return im
    if gt < t4 - .1:
        im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im); locker_room(d); header(d)
        day = 1 + min(13, int(max(0, gt - SP('l3', 2)) * 7)) if gt >= SP('l3', 2) else 1
        k = ((gt - t3) * .35) % 1
        x = int(-30 + 330 * k)
        player(d, x, 330, 'run', int(gt * 6), s=2, **TIM_L)
        ball_bag(d, x - 18, 312)
        d.rectangle([0, 66, W, 100], fill=DARK)
        if gt < SP('l3', 1): txt(d, 135, 76, 'IL PREND LE SAC.', F16, MINT, sh=DARK)
        elif gt < SP('l3', 2): txt(d, 135, 76, 'SANS UN MOT.', F16, WHITE, sh=DARK)
        else:
            txt(d, 135, 76, f'JOUR {day}', F16, YEL, sh=DARK)
            ev('tap', SP('l3', 2))
        return im
    im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im)
    early = gt < SP('l4', 2)
    if early:
        d.rectangle([0, 0, W, H], fill=(70, 90, 140))
        for yy in range(0, 20):
            d.rectangle([0, 200 + yy * 14, W, 213 + yy * 14], fill=GRASS1 if yy % 2 else GRASS2)
        d.ellipse([200, 110, 228, 138], fill=(255, 210, 120))
        clock(d, 135, 120, '07:00', YEL)
        txt(d, 135, 80, 'LE PREMIER', F16, YEL)
    else:
        night_pitch(d, gt)
        d.ellipse([200, 100, 220, 120], fill=(230, 230, 250))
        clock(d, 135, 120, '21:30', (150, 170, 240))
        txt(d, 135, 80, 'LE DERNIER', F16, (150, 170, 240))
    header(d)
    k = (gt * 1.4) % 1
    player(d, 135, 330, 'run', int(gt * 8), s=2, **TIM_L)
    ball(d, 150 + int(6 * math.sin(gt * 9)), 328)
    for i in range(4):
        x = 30 + i * 70; d.rectangle([x, 334, x + 6, 340], fill=(255, 140, 40))   # cones
    return im

# ---- s3: dribble Novak, coach --------------------------------------------------------
def s3(gt):
    t5, t6 = G('l5'), G('l6')
    if gt < t6 - .1:
        im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im)
        d.rectangle([0, 0, W, H], fill=(90, 120, 170))
        for yy in range(0, 20):
            d.rectangle([0, 200 + yy * 14, W, 213 + yy * 14], fill=GRASS1 if yy % 2 else GRASS2)
        header(d)
        n = 0
        if gt >= SP('l5', 1): n = 1
        if gt >= SP('l5', 2): n = 2
        k = ease(min(1, (gt - t5) / 1.0))
        tx = int(60 + 140 * k) if n == 0 else (200 - int(120 * ease(min(1, (gt - SP('l5', 1)) / .7))) if n == 1 else 80 + int(120 * ease(min(1, (gt - SP('l5', 2)) / .6))))
        nx = 150 if n == 0 else (140 if n == 1 else 120)
        player(d, nx, 330, 'idle' if n == 0 else 'jump', 0, s=2, flip=(n == 1), **NOVAK)
        player(d, tx, 330, 'run', int(gt * 10), s=2, flip=(n == 1), **TIM_L)
        ball(d, tx + (-10 if n == 1 else 10), 328)
        d.rectangle([0, 66, W, 100], fill=DARK)
        if n == 0: txt(d, 135, 76, 'UN MATIN...', F16, WHITE, sh=DARK)
        else:
            ev('hit', SP('l5', n))
            txt(d, 135, 76, f'IL DRIBBLE NOVAK  X{n}', F8, YEL, sh=DARK)
            txt(d, 150, 230, '?!', F16, CORAL)
        return im
    im = Image.new('RGB', (W, H), (36, 40, 54)); d = ImageDraw.Draw(im); header(d)
    d.rectangle([0, 66, W, 100], fill=DARK)
    txt(d, 135, 76, 'LE COACH DELMAS', F16, WHITE, sh=DARK)
    player(d, 110, 340, 'idle', 0, s=4, **DELMAS)
    notebook(d, 142, 240)
    if gt >= SP('l6', 2):
        ev('key', SP('l6', 2))
        n = int((gt - SP('l6', 2)) / .15)
        txt(d, 200, 230, 'VASSEUR'[:max(0, min(7, n))], F8, CORAL, left=False)
    return im

# ---- s4: Lens - Marseille, bench, 85' -------------------------------------------------
def s4(gt):
    t7, t8, t9 = G('l7'), G('l8'), G('l9')
    im, d = stadium(gt, hype=.3 if gt < t9 else 1); red_crowd(d); header(d)
    if gt < t8 - .1:
        d.rectangle([0, 66, W, 130], fill=DARK)
        txt(d, 135, 74, 'LENS', F24, YEL, sh=DARK)
        txt(d, 135, 106, '— MARSEILLE —', F8, (120, 190, 255), sh=DARK)
        if gt >= SP('l7', 2):
            bench(d, 60, 340, 150)
            player(d, 120, 336, 'idle', 0, s=2, **TIM_L)
            player(d, 160, 336, 'idle', 0, s=2, **MATES[1])
            txt(d, 135, 290, 'SUR LE BANC', F8, WHITE, sh=DARK)
        return im
    lens_board(d, 74, 1, 1, "85'" if gt >= SP('l8', 1) else "79'")
    bench(d, 60, 340, 150)
    if gt < t9 - .1:
        player(d, 120, 336, 'idle', 0, s=2, **TIM_L)
        player(d, 160, 336, 'idle', 0, s=2, **MATES[1])
        return im
    player(d, 40, 336, 'cheer', 0, s=2, **DELMAS)
    wrap_bubble(d, 54, 180, ['VASSEUR !', 'TU RENTRES !'], F16, fill=YEL)
    player(d, 140, 336, 'jump' if int(gt * 6) % 2 else 'idle', 0, s=2, **TIM_L)
    return im

# ---- s5: the run, the foul, the ball ---------------------------------------------------
def s5(gt):
    t10, t11, t12 = G('l10'), G('l11'), G('l12')
    im, d = stadium(gt, hype=1 if gt >= t11 else .5); red_crowd(d); header(d)
    goal(d)
    if gt < t11 - .1:
        stage = 0 if gt < SP('l10', 1) else (1 if gt < SP('l10', 2) else 2)
        txt(d, 135, 80, ['PREMIER BALLON', 'UN DÉFENSEUR...', 'LA SURFACE !'][stage], F16, [WHITE, YEL, CORAL][stage], sh=DARK)
        k = (gt - t10) / max(.5, t11 - t10)
        tx = int(20 + 150 * k)
        player(d, tx, 336, 'run', int(gt * 10), s=2, **TIM_L)
        ball(d, tx + 12, 334)
        player(d, 110 if stage < 1 else 90, 336, 'idle' if stage < 1 else 'jump', 0, s=2, flip=True, **OM)
        player(d, 190, 336, 'run' if stage == 2 else 'idle', int(gt * 8), s=2, flip=True, **OM2)
        return im
    if gt < t12 - .1:
        ev('hit', t11)
        d.rectangle([0, 66, W, 140], fill=DARK)
        txt(d, 135, 74, 'FAUTE !', F24, CORAL, sh=DARK)
        if gt >= SP('l11', 1): txt(d, 135, 110, 'PENALTY POUR LENS !', F8, YEL, sh=DARK)
        player(d, 150, 340, 'jump', 0, s=2, **TIM_L)
        player(d, 190, 336, 'idle', 0, s=2, flip=True, **OM2)
        d.rectangle([128, 330, 146, 336], fill=YEL) if int(gt * 6) % 2 else None
        return im
    spot(d, 135, 336)
    player(d, 140, 334, 'idle', 0, s=2, flip=True, **TIM_L)
    held_ball(d, 130, 304)
    d.rectangle([0, 66, W, 100], fill=DARK)
    txt(d, 135, 76, "IL L'A OBTENU." if gt >= SP('l12', 1) else 'IL PREND LE BALLON.', F8, MINT, sh=DARK)
    return im

# ---- s6: Novak's hand, the choice, vote, loop -------------------------------------------
def talk_icon(d, cx, cy):
    d.rectangle([cx - 16, cy - 12, cx + 16, cy + 6], fill=WHITE)
    d.polygon([(cx - 8, cy + 6), (cx - 2, cy + 6), (cx - 10, cy + 14)], fill=WHITE)
    txt(d, cx, cy - 7, '!', F8, CORAL, sh=WHITE)

def bag_icon(d, cx, cy):
    d.ellipse([cx - 16, cy - 10, cx + 16, cy + 14], fill=(30, 30, 40), outline=WHITE)
    ball(d, cx - 5, cy - 2); ball(d, cx + 6, cy)

def give_icon(d, cx, cy):
    hand_out(d, cx - 18, cy + 4)
    ball(d, cx + 10, cy - 2)

def keep_icon(d, cx, cy):
    d.ellipse([cx - 12, cy - 12, cx + 12, cy + 12], outline=YEL)
    ball(d, cx, cy)

def s6(gt):
    t13, t14, t15, t16, t17, t18, t19, t20 = (G(k) for k in ('l13', 'l14', 'l15', 'l16', 'l17', 'l18', 'l19', 'l20'))
    loop_at = END('l20') + .2
    if gt >= loop_at:
        im = hook_image(SP('l1', 2) + .1)
        k = (gt - loop_at) / max(.1, TOTAL - loop_at)
        if k < .35: blocks(im, 1 - k / .35)
        return im
    if gt < t15 - .1:
        im, d = stadium(gt, hype=.2); red_crowd(d); header(d)
        spot(d, 135, 336)
        player(d, 160, 334, 'idle', 0, s=2, flip=True, **TIM_L)
        held_ball(d, 150, 304)
        k = ease(min(1, (gt - t13) / .9))
        nx = int(-20 + 120 * k)
        player(d, nx, 334, 'run' if k < 1 else 'idle', int(gt * 8), s=2, **NOVAK)
        if gt >= SP('l13', 1): hand_out(d, nx + 8, 304)
        if gt < t14 - .1:
            d.rectangle([0, 66, W, 100], fill=DARK)
            txt(d, 135, 76, 'NOVAK ARRIVE.', F16, YEL, sh=DARK)
        else:
            wrap_bubble(d, 20, 86, ['DONNE.', "C'EST MOI", 'QUI TIRE.'], F16, fill=YEL)
        return im
    im = checker(gt); d = ImageDraw.Draw(im); header(d)
    if gt < t18 - .1:
        keep = gt < t16 - .1
        panel(d, 22, 150, 'GARDER', YEL, keep or gt >= t17, keep_icon)
        panel(d, 138, 150, 'DONNER', MINT, (not keep) or gt >= t17, give_icon)
        if gt < t17 - .1:
            if keep:
                txt(d, 135, 80, 'GAGNER LE MATCH ?', F8, YEL)
                if gt >= SP('l15', 2): txt(d, 135, 100, 'ET SE FAIRE UN ENNEMI', F8, CORAL)
            else:
                txt(d, 135, 80, 'GARDER LA PAIX ?', F8, MINT)
                if gt >= SP('l16', 2): txt(d, 135, 100, 'ET RESTER LE PETIT NOUVEAU', F8, WHITE)
        else:
            ev('hit', t17)
            d.rectangle([0, 70, W, 120], fill=DARK)
            txt(d, 135, 78, '40 000 PERSONNES', F16, WHITE, sh=DARK)
            txt(d, 135, 100, 'RETIENNENT LEUR SOUFFLE', F8, CORAL, sh=DARK)
        return im
    words(d, [[('DONNER', MINT)], [('OU', GREY), ('GARDER', YEL), ('?', WHITE)]], 74, gt, t18, .18, 0, f=F16)
    pick = int((gt - t18) * 1.4) % 2 == 0
    panel(d, 22, 150, 'DONNER', MINT, pick or gt > t19, give_icon)
    panel(d, 138, 150, 'GARDER', YEL, (not pick) or gt > t19, keep_icon)
    if gt >= t19:
        d.rectangle([20, 244, 250, 278], fill=WHITE)
        d.rectangle([28, 250, 50, 272], fill=GOLD)
        word = 'DONNER' if int((gt - t19) / 1.4) % 2 == 0 else 'GARDER'
        n = max(0, min(len(word), int(((gt - t19) % 1.4) / .11)))
        for i in range(len(word)): ev('key', round(t19 + i * .11, 3))
        txt(d, 58, 255, word[:n], F16, DARK, sh=WHITE, left=True)
    if gt >= t20:
        ev('msg', t20)
        txt(d, 135, 296, f"LE VOTE DÉCIDE DE L'ÉP. {EP_N + 1}", F8, GOLD)
    return im


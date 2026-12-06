# ---- s1: hook ----------------------------------------------------------------------
def chant(d, gt, y=170):
    for row in range(3):
        off = int((gt * 60 + row * 50) % 120)
        for k in range(-1, 3):
            txt(d, -20 + k * 120 + off - row * 30, y + row * 30, 'VASSEUR !', F8, YEL if (k + row) % 2 else WHITE, sh=DARK)

def hook_image(gt):
    im, d = stadium(gt, hype=1)
    red_crowd(d)
    chant(d, gt)
    header(d)
    d.rectangle([0, 66, W, 140], fill=DARK)
    txt(d, 135, 74, '40 000', F24, YEL, sh=DARK)
    if gt >= SP('l1', 1): txt(d, 135, 110, 'MAIS PERSONNE NE LUI PARLE.', F8, CORAL, sh=DARK)
    else: txt(d, 135, 110, 'CHANTENT SON NOM', F8, WHITE, sh=DARK)
    player(d, 135, 334, 'cheer', int(gt * 4), s=2, **TIM_L)
    return im

def s1(gt):
    return hook_image(gt)

# ---- s2: vote, keep the ball, Novak backs off ----------------------------------------
def give_icon(d, cx, cy):
    hand_out(d, cx - 18, cy + 4)
    ball(d, cx + 10, cy - 2)

def keep_icon(d, cx, cy):
    d.ellipse([cx - 12, cy - 12, cx + 12, cy + 12], outline=YEL)
    ball(d, cx, cy)

def s2(gt):
    t2, t3, t4 = G('l2'), G('l3'), G('l4')
    if gt < t3 - .1:
        im = checker(gt); d = ImageDraw.Draw(im); header(d)
        words(d, [[('VOUS', WHITE), ('AVEZ', WHITE), ('VOTÉ', WHITE)]], 74, gt, SP('l2', 1), .12, 0)
        hit = SP('l2', 3)
        if gt >= hit:
            ev('hit', hit); txt(d, 135, 112, 'GARDER.', F24, YEL)
        panel(d, 22, 186, 'DONNER', MINT, False, give_icon)
        panel(d, 138, 186, 'GARDER', YEL, gt >= hit, keep_icon)
        if gt >= hit:
            d.line([28, 222, 128, 222], fill=CORAL, width=3)
            txt(d, 135, 286, 'MERCI POUR VOS VOTES', F8, MINT)
        return im
    im, d = stadium(gt, hype=.2); red_crowd(d); header(d)
    if gt < t4 - .1:
        player(d, 135, 340, 'idle', 0, s=4, **TIM_L)
        held_ball(d, 135, 290)
        d.rectangle([0, 66, W, 100], fill=DARK)
        txt(d, 135, 76, 'IL SERRE LE BALLON.' if gt < SP('l3', 1) else 'IL NE LE DONNE PAS.', F8, YEL, sh=DARK)
        return im
    player(d, 170, 334, 'idle', 0, s=2, flip=True, **TIM_L)
    held_ball(d, 160, 304)
    back = gt >= SP('l4', 1)
    k = ease(min(1, max(0, gt - SP('l4', 1)) / 1.2)) if back else 0
    nx = int(110 - 80 * k)
    player(d, nx, 334, 'run' if back and k < 1 else 'idle', int(gt * 6), s=2, flip=back, **NOVAK)
    d.rectangle([0, 66, W, 100], fill=DARK)
    txt(d, 135, 76, 'NOVAK LE FIXE...' if not back else 'IL RECULE. SANS UN MOT.', F8, CORAL if not back else WHITE, sh=DARK)
    return im

# ---- s3: the spot, Papy Jo, the run-up, GOAL ------------------------------------------
def s3(gt):
    t5, t6, t7, t8 = G('l5'), G('l6'), G('l7'), G('l8')
    if t6 - .1 <= gt < t7 - .1:
        base = Image.new('RGB', (W, H), (46, 38, 32)); d = ImageDraw.Draw(base)
        player(d, 80, 330, 'idle', 0, s=3, **PAPY)
        wrap_bubble(d, 110, 150, ['CHOISIS TON', 'COIN.'], F16)
        if gt >= SP('l6', 2): wrap_bubble(d, 40, 230, ['ET NE CHANGE', "JAMAIS D'AVIS."], F8, fill=GOLD)
        im = gray(base, .55); d = ImageDraw.Draw(im); header(d)
        txt(d, 135, 80, 'PAPY JO', F16, GOLD)
        return im
    im, d = stadium(gt, hype=1 if gt >= t8 else .2); red_crowd(d); header(d)
    goal(d, shake=2 if t8 <= gt < t8 + .4 and int(gt * 30) % 2 else 0)
    player(d, 214, 352, 'idle' if gt < t8 else 'jump', 0, s=2, flip=True, kit=(40, 200, 120), shorts=DARK)  # keeper
    if gt < t6 - .1:
        spot(d, 150, 352)
        held_ball(d, 150, 346)
        player(d, 110, 352, 'idle', 0, s=2, **TIM_L)
        d.rectangle([0, 66, W, 100], fill=DARK)
        txt(d, 135, 76, 'LE POINT BLANC', F16, WHITE, sh=DARK)
        return im
    if gt < t8 - .1:
        k = min(1, (gt - t7) / .7)
        spot(d, 150, 352); ball(d, 150, 349)
        player(d, int(60 + 80 * k), 352, 'run' if k < 1 else 'kick', int(gt * 10), s=2, **TIM_L)
        d.rectangle([0, 66, W, 100], fill=DARK)
        txt(d, 135, 76, 'SON ÉLAN...', F16, YEL, sh=DARK)
        return im
    ev('goal', t8)
    ball(d, 226, 316)
    player(d, 140, 352, 'cheer', int(gt * 6), s=2, **TIM_L)
    d.rectangle([0, 66, W, 140], fill=DARK)
    txt(d, 135, 72, 'BUT !', F32, YEL, sh=DARK)
    if gt >= SP('l8', 1): lens_board(d, 106, 2, 1, '')
    return im

# ---- s4: Bollaert chants, full time ---------------------------------------------------
def s4(gt):
    t9, t10 = G('l9'), G('l10')
    im, d = stadium(gt, hype=1); red_crowd(d); header(d)
    if gt < t10 - .1:
        chant(d, gt)
        d.rectangle([0, 66, W, 100], fill=DARK)
        txt(d, 135, 76, 'BOLLAERT EXPLOSE' if gt < SP('l9', 1) else 'LE STADE CHANTE SON NOM', F8, YEL, sh=DARK)
        player(d, 135, 340, 'cheer', int(gt * 5), s=3, **TIM_L)
        return im
    lens_board(d, 74, 2, 1, 'FIN DU MATCH')
    for i, m in enumerate(MATES[:3] + [TIM_L]):
        player(d, 50 + i * 56, 336, 'jump' if int(gt * 4 + i) % 2 else 'cheer', 0, s=2, **m)
    if gt >= SP('l10', 1):
        txt(d, 135, 290, 'LENS A GAGNÉ', F16, YEL, sh=DARK)
    return im

# ---- s5: icy locker room, the bag -----------------------------------------------------
def s5(gt):
    t11, t12, t13, t14 = G('l11'), G('l12'), G('l13'), G('l14')
    im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im); locker_room(d)
    if gt < t13 - .1:
        im = gray(im, .5); d = ImageDraw.Draw(im)
    header(d)
    for i, m in enumerate(MATES):
        player(d, 30 + i * 40 + (20 if i > 1 else 0), 300, 'idle', 0, s=2, **m)
    if gt < t13 - .1:
        player(d, 220, 330, 'idle', 0, s=2, flip=True, **TIM_L)
        d.rectangle([0, 66, W, 100], fill=DARK)
        if gt < t12 - .1:
            txt(d, 135, 76, 'SILENCE GLACIAL', F16, (150, 200, 255), sh=DARK)
            for i in range(3):
                if int(gt * 3) % 3 >= i: txt(d, 120 + i * 14, 140, '.', F16, WHITE)
        else:
            txt(d, 135, 76, 'PERSONNE NE LE FÉLICITE.', F8, CORAL, sh=DARK)
        return im
    player(d, 220, 330, 'idle', 0, s=2, flip=True, **TIM_L)
    k = ease(min(1, (gt - t13) / 1.0))
    player(d, int(60 + 110 * k), 330, 'run' if k < 1 else 'idle', int(gt * 6), s=2, **NOVAK)
    if gt >= SP('l13', 1):
        ev('tap', SP('l13', 1))
        ball_bag(d, 200, 334)
    if gt >= t14:
        wrap_bubble(d, 20, 120, ['DEMAIN, TU', 'LE PORTES', 'ENCORE.'], F16, fill=YEL)
    else:
        d.rectangle([0, 66, W, 100], fill=DARK)
        txt(d, 135, 76, 'NOVAK PASSE DEVANT LUI.', F8, YEL, sh=DARK)
    return im

# ---- s6: the journalist, the choice, vote, loop ------------------------------------------
JOURNO = dict(kit=(80, 90, 120), shorts=(40, 44, 60), skin=(214, 166, 130), hair=(70, 46, 30), leg=(40, 44, 60))

def press_wall(d):
    d.rectangle([0, 0, W, H], fill=(18, 20, 34))
    for y in range(110, 300, 30):
        for x in range(0, W, 54):
            o = 27 if (y // 30) % 2 else 0
            d.rectangle([x + o, y, x + o + 44, y + 20], fill=(34, 38, 62))
            d.rectangle([x + o + 6, y + 8, x + o + 38, y + 12], fill=RED if (x // 54) % 2 else YEL)
    d.rectangle([0, 300, W, H], fill=(40, 40, 52))

def mic(d, x, y):
    d.rectangle([x, y, x + 20, y + 3], fill=(40, 40, 50))
    d.ellipse([x + 18, y - 4, x + 28, y + 6], fill=(60, 60, 70))

def truth_icon(d, cx, cy):
    d.rectangle([cx - 4, cy - 14, cx + 4, cy + 4], fill=(60, 60, 70))
    d.ellipse([cx - 7, cy - 18, cx + 7, cy - 6], fill=(90, 90, 100))
    d.rectangle([cx - 1, cy + 4, cx + 1, cy + 12], fill=WHITE)
    txt(d, cx + 14, cy - 14, '!', F8, CORAL)

def team_icon(d, cx, cy):
    for i, dx in enumerate((-14, 0, 14)):
        d.ellipse([cx + dx - 5, cy - 14, cx + dx + 5, cy - 4], fill=SKIN)
        d.rectangle([cx + dx - 6, cy - 3, cx + dx + 6, cy + 10], fill=RED)

def s6(gt):
    t15, t16, t17, t18, t19, t20, t21, t22 = (G(k) for k in ('l15', 'l16', 'l17', 'l18', 'l19', 'l20', 'l21', 'l22'))
    loop_at = END('l22') + .2
    if gt >= loop_at:
        im = hook_image(.6)
        k = (gt - loop_at) / max(.1, TOTAL - loop_at)
        if k < .35: blocks(im, 1 - k / .35)
        return im
    if gt < t17 - .1:
        im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im); press_wall(d); header(d)
        player(d, 170, 340, 'idle', 0, s=3, **TIM_L)
        k = ease(min(1, (gt - t15) / .9))
        jx = int(-20 + 90 * k)
        player(d, jx, 340, 'run' if k < 1 else 'idle', int(gt * 6), s=3, **JOURNO)
        if gt >= SP('l15', 2): mic(d, jx + 14, 270)
        if int(gt * 5) % 4 == 0:
            d.rectangle([0, 0, W, H], outline=WHITE, width=2)      # camera flash
        if gt < t16 - .1:
            d.rectangle([0, 66, W, 100], fill=DARK)
            txt(d, 135, 76, 'UN JOURNALISTE', F16, WHITE, sh=DARK)
        else:
            wrap_bubble(d, 14, 82, ['NOVAK VOULAIT', 'TIRER. UN', 'MESSAGE POUR LUI ?'], F8, fill=WHITE)
        return im
    im = checker(gt); d = ImageDraw.Draw(im); header(d)
    if gt < t20 - .1:
        tr = gt < t18 - .1
        panel(d, 22, 150, 'VÉRITÉ', CORAL, tr or gt >= t19, truth_icon)
        panel(d, 138, 150, 'ÉQUIPE', MINT, (not tr) or gt >= t19, team_icon)
        if gt < t19 - .1:
            if tr:
                txt(d, 135, 80, 'TOUT DIRE', F16, CORAL); txt(d, 135, 104, 'DEVANT LES CAMÉRAS', F8, WHITE)
            else:
                txt(d, 135, 80, "PROTÉGER L'ÉQUIPE", F8, MINT); txt(d, 135, 100, 'RÉGLER ÇA AU VESTIAIRE', F8, WHITE)
        else:
            ev('hit', t19)
            d.rectangle([0, 70, W, 120], fill=DARK)
            txt(d, 135, 78, 'UNE SEULE PHRASE', F16, WHITE, sh=DARK)
            txt(d, 135, 100, 'PEUT TOUT CHANGER.', F8, CORAL, sh=DARK)
        return im
    words(d, [[('VÉRITÉ', CORAL)], [('OU', GREY), ('ÉQUIPE', MINT), ('?', WHITE)]], 74, gt, t20, .18, 0, f=F16)
    pick = int((gt - t20) * 1.4) % 2 == 0
    panel(d, 22, 150, 'VÉRITÉ', CORAL, pick or gt > t21, truth_icon)
    panel(d, 138, 150, 'ÉQUIPE', MINT, (not pick) or gt > t21, team_icon)
    if gt >= t21:
        d.rectangle([20, 244, 250, 278], fill=WHITE)
        d.rectangle([28, 250, 50, 272], fill=GOLD)
        word = 'VÉRITÉ' if int((gt - t21) / 1.4) % 2 == 0 else 'ÉQUIPE'
        n = max(0, min(len(word), int(((gt - t21) % 1.4) / .11)))
        for i in range(len(word)): ev('key', round(t21 + i * .11, 3))
        txt(d, 58, 255, word[:n], F16, DARK, sh=WHITE, left=True)
    if gt >= t22:
        ev('msg', t22)
        txt(d, 135, 296, f"LE VOTE DÉCIDE DE L'ÉP. {EP_N + 1}", F8, GOLD)
    return im


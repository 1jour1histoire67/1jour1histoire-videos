# ---- ep10 helpers ---------------------------------------------------------------------
JOURNO = dict(kit=(80, 90, 120), shorts=(40, 44, 60), skin=(214, 166, 130), hair=(70, 46, 30), leg=(40, 44, 60))
BLEU = (40, 80, 200)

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

def hospital(d):
    d.rectangle([0, 0, W, H], fill=(214, 226, 232))
    d.rectangle([0, 300, W, H], fill=(170, 186, 196))
    d.rectangle([150, 150, 250, 300], fill=(196, 210, 220))
    d.rectangle([186, 166, 214, 174], fill=CORAL); d.rectangle([196, 156, 204, 184], fill=CORAL)
    d.rectangle([30, 250, 140, 290], fill=WHITE); d.rectangle([30, 290, 140, 300], fill=(140, 150, 160))

def flag_fr(d, x, y, w=60, h=40):
    d.rectangle([x, y, x + w // 3, y + h], fill=BLEU)
    d.rectangle([x + w // 3, y, x + 2 * w // 3, y + h], fill=WHITE)
    d.rectangle([x + 2 * w // 3, y, x + w, y + h], fill=(220, 40, 50))

def france_icon(d, cx, cy):
    flag_fr(d, cx - 18, cy - 12, 36, 24)

def papy_icon(d, cx, cy):
    d.ellipse([cx - 10, cy - 14, cx + 10, cy + 6], fill=(222, 176, 140))
    d.rectangle([cx - 10, cy - 16, cx + 10, cy - 10], fill=(210, 210, 214))
    d.rectangle([cx - 12, cy + 6, cx + 12, cy + 14], fill=(110, 96, 80))

def train(d, x, y):
    d.rectangle([x, y, x + 120, y + 34], fill=(200, 210, 220))
    d.rectangle([x, y + 26, x + 120, y + 34], fill=BLEU)
    for i in range(4): d.rectangle([x + 8 + i * 28, y + 6, x + 26 + i * 28, y + 18], fill=(60, 80, 120))

# ---- s1: hook ----------------------------------------------------------------------
def hook_image(gt):
    im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W // 2, H], fill=(24, 40, 96))
    d.rectangle([W // 2, 0, W, H], fill=(196, 210, 220))
    d.line([W // 2, 100, W // 2, 380], fill=WHITE, width=2)
    header(d)
    d.rectangle([0, 66, W, 140], fill=DARK)
    txt(d, 135, 74, 'LE MÊME JOUR', F24, YEL, sh=DARK)
    flag_fr(d, 37, 170)
    d.rectangle([186, 166, 214, 174], fill=CORAL); d.rectangle([196, 156, 204, 184], fill=CORAL)
    if gt >= SP('l1', 1): txt(d, 67, 112, 'LES BLEUS', F8, (120, 170, 255), sh=DARK)
    if gt >= SP('l1', 2): txt(d, 203, 112, "L'HÔPITAL", F8, CORAL, sh=DARK)
    player(d, 70, 334, 'cheer', int(gt * 4), s=2, kit=BLEU, shorts=WHITE)
    player(d, 200, 334, 'idle', 0, s=2, **PAPY)
    return im

def s1(gt):
    return hook_image(gt)

# ---- s2: the microphone, the answer, viral ------------------------------------------
def s2(gt):
    t2, t3, t4, t5 = G('l2'), G('l3'), G('l4'), G('l5')
    if gt < t5 - .1:
        im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im); press_wall(d); header(d)
        player(d, 170, 340, 'idle', 0, s=3, **TIM_L)
        player(d, 70, 340, 'idle', 0, s=3, **JOURNO)
        mic(d, 84, 270)
        if int(gt * 5) % 4 == 0: d.rectangle([0, 0, W, H], outline=WHITE, width=2)
        if gt < t3 - .1:
            d.rectangle([0, 66, W, 100], fill=DARK); txt(d, 135, 76, 'LE MICRO', F16, WHITE, sh=DARK)
        elif gt < t4 - .1:
            d.rectangle([0, 66, W, 100], fill=DARK)
            txt(d, 135, 76, 'IL RESPIRE...' if gt < SP('l3', 1) else 'IL SOURIT.', F16, MINT, sh=DARK)
        else:
            ev('hit', t4)
            wrap_bubble(d, 16, 84, ['KAEL EST NOTRE', 'CAPITAINE.'], F8, fill=WHITE)
            if gt >= SP('l4', 1): wrap_bubble(d, 60, 144, ['CE BUT, C\'EST CELUI', 'DE TOUTE L\'ÉQUIPE.'], F8, fill=MINT)
        return im
    im = checker(gt); d = ImageDraw.Draw(im); header(d)
    d.rectangle([75, 110, 195, 330], fill=(20, 20, 28)); d.rectangle([80, 120, 190, 320], fill=(36, 40, 60))
    txt(d, 135, 132, 'VIRAL', F16, CORAL)
    k = min(1, (gt - t5) / 2.0)
    views = int(5000 + 1195000 * k * k)
    txt(d, 135, 200, f'{views:,}'.replace(',', ' '), F16, WHITE)
    txt(d, 135, 224, 'VUES', F8, GREY)
    for i in range(int(k * 8)):
        x = 90 + (i * 37) % 90; y = 300 - ((i * 23 + int(gt * 80)) % 60)
        d.rectangle([x, y, x + 6, y + 6], fill=CORAL)
    return im

# ---- s3: training, Novak carries the bag ------------------------------------------------
def s3(gt):
    t6, t7, t8, t9, t10 = G('l6'), G('l7'), G('l8'), G('l9'), G('l10')
    im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im); locker_room(d); header(d)
    if gt < t8 - .1:
        player(d, int(40 + 60 * ease(min(1, (gt - t6) / 1.2))), 330, 'run' if gt < t6 + 1.2 else 'idle', int(gt * 6), s=2, **TIM_L)
        d.rectangle([0, 66, W, 100], fill=DARK)
        if gt < t7 - .1: txt(d, 135, 76, 'LE LENDEMAIN', F16, WHITE, sh=DARK)
        else:
            txt(d, 135, 76, 'LE SAC A DISPARU.', F8, YEL, sh=DARK)
            txt(d, 190, 300, '?', F24, YEL)
        return im
    k = ease(min(1, (gt - t8) / 1.0))
    nx = int(270 - 110 * k)
    player(d, 100, 330, 'idle', 0, s=2, **TIM_L)
    player(d, nx, 330, 'run' if k < 1 else 'idle', int(gt * 6), s=2, flip=True, **NOVAK)
    ball_bag(d, nx + 6, 312)
    if gt < t9 - .1:
        d.rectangle([0, 66, W, 100], fill=DARK); txt(d, 135, 76, "C'EST NOVAK QUI LE PORTE.", F8, MINT, sh=DARK)
    elif gt < t10 - .1:
        wrap_bubble(d, 110, 120, ['BIEN JOUÉ,', 'PETIT.'], F16, fill=YEL)
        if gt >= SP('l9', 2): wrap_bubble(d, 40, 200, ["NE T'HABITUE PAS."], F8, fill=WHITE)
    else:
        for i, m in enumerate(MATES):
            player(d, 30 + i * 60, 270, 'cheer' if int(gt * 4 + i) % 2 else 'idle', 0, s=2, **m)
        d.rectangle([0, 66, W, 100], fill=DARK); txt(d, 135, 76, 'LE VESTIAIRE RIGOLE AVEC LUI', F8, YEL, sh=DARK)
        txt(d, 135, 200, 'HA HA !', F16, WHITE)
    return im

# ---- s4: the call from the Federation ---------------------------------------------------
def s4(gt):
    t11, t12, t13 = G('l11'), G('l12'), G('l13')
    im = checker(gt); d = ImageDraw.Draw(im); header(d)
    if gt < t12 - .1:
        sh = 2 if int(gt * 12) % 2 else -2
        phone(d, 87 + sh, 130, 'INCONNU', ringing=True, t=gt)
        ev('tick', SP('l11', 1))
        d.rectangle([0, 66, W, 100], fill=DARK); txt(d, 135, 76, 'SON TÉLÉPHONE VIBRE', F8, WHITE, sh=DARK)
        return im
    if gt < t13 - .1:
        phone(d, 20, 130, 'FÉDÉRATION', timer='00:0%d' % min(9, int(gt - t12)))
        flag_fr(d, 150, 150, 90, 60)
        if gt >= SP('l12', 1):
            ev('hit', SP('l12', 1))
            d.rectangle([0, 66, W, 120], fill=DARK)
            txt(d, 135, 72, 'CONVOQUÉ', F24, YEL, sh=DARK)
            txt(d, 135, 102, 'ÉQUIPE DE FRANCE ESPOIRS', F8, (120, 170, 255), sh=DARK)
        return im
    flag_fr(d, 85, 140, 100, 66)
    clock(d, 135, 250, '09:00', YEL)
    txt(d, 135, 80, 'DEMAIN MATIN', F16, WHITE)
    txt(d, 135, 300, 'CLAIREFONTAINE', F16, (120, 170, 255))
    return im

# ---- s5: Port-Azur, Yanis, Papy Jo -------------------------------------------------------
def s5(gt):
    t14, t15, t16 = G('l14'), G('l15'), G('l16')
    if gt < t16 - .1:
        im = checker(gt); d = ImageDraw.Draw(im); header(d)
        phone(d, 20, 130, 'PORT-AZUR' if gt < t15 else 'YANIS', ringing=gt < t15, t=gt, timer=None if gt < t15 else '00:04')
        player(d, 200, 330, 'cheer' if gt < t15 else 'idle', int(gt * 4), s=2, **TIM_L)
        d.rectangle([0, 66, W, 100], fill=DARK)
        if gt < t15: txt(d, 135, 76, 'IL APPELLE PORT-AZUR', F8, MINT, sh=DARK)
        else:
            txt(d, 135, 76, 'YANIS DÉCROCHE...', F8, CORAL, sh=DARK)
            if gt >= SP('l15', 1): txt(d, 200, 250, '...', F16, WHITE)
        return im
    base = Image.new('RGB', (W, H)); d = ImageDraw.Draw(base); hospital(d)
    player(d, 80, 286, 'idle', 0, s=2, **PAPY)
    im = base; d = ImageDraw.Draw(im); header(d)
    d.rectangle([0, 66, W, 100], fill=DARK)
    txt(d, 135, 76, 'PAPY JO À L\'HÔPITAL', F8, CORAL, sh=DARK)
    ev('hit', t16)
    if gt >= SP('l16', 2): wrap_bubble(d, 110, 200, ['IL TE', 'DEMANDE.'], F16, fill=YEL)
    elif gt >= SP('l16', 0): wrap_bubble(d, 100, 200, ['UN MALAISE.'], F8, fill=WHITE)
    return im

# ---- s6: the choice, vote, loop ---------------------------------------------------------
def s6(gt):
    t17, t18, t19, t20, t21, t22 = (G(k) for k in ('l17', 'l18', 'l19', 'l20', 'l21', 'l22'))
    loop_at = END('l22') + .2
    if gt >= loop_at:
        im = hook_image(SP('l1', 2) + .1)
        k = (gt - loop_at) / max(.1, TOTAL - loop_at)
        if k < .35: blocks(im, 1 - k / .35)
        return im
    im = checker(gt); d = ImageDraw.Draw(im); header(d)
    if gt < t20 - .1:
        fr = gt < t18 - .1
        panel(d, 22, 150, 'FRANCE', (120, 170, 255), fr or gt >= t19, france_icon)
        panel(d, 138, 150, 'PAPY', CORAL, (not fr) or gt >= t19, papy_icon)
        if gt < t19 - .1:
            if fr: txt(d, 135, 80, 'LE RÊVE', F16, (120, 170, 255)); txt(d, 135, 104, 'DE TOUTE SA VIE', F8, WHITE)
            else: txt(d, 135, 80, "L'HOMME", F16, CORAL); txt(d, 135, 104, 'QUI LUI A TOUT APPRIS', F8, WHITE)
        else:
            ev('hit', t19)
            d.rectangle([0, 70, W, 120], fill=DARK)
            txt(d, 135, 78, 'UN SEUL TRAIN', F16, WHITE, sh=DARK)
            txt(d, 135, 100, 'UNE SEULE DIRECTION', F8, CORAL, sh=DARK)
            train(d, int(-120 + ((gt - t19) * 90) % 400), 290)
        return im
    words(d, [[('FRANCE', (120, 170, 255))], [('OU', GREY), ('PAPY', CORAL), ('?', WHITE)]], 74, gt, t20, .18, 0, f=F16)
    pick = int((gt - t20) * 1.4) % 2 == 0
    panel(d, 22, 150, 'FRANCE', (120, 170, 255), pick or gt > t21, france_icon)
    panel(d, 138, 150, 'PAPY', CORAL, (not pick) or gt > t21, papy_icon)
    if gt >= t21:
        d.rectangle([20, 244, 250, 278], fill=WHITE)
        d.rectangle([28, 250, 50, 272], fill=GOLD)
        word = 'FRANCE' if int((gt - t21) / 1.4) % 2 == 0 else 'PAPY'
        n = max(0, min(len(word), int(((gt - t21) % 1.4) / .11)))
        for i in range(len(word)): ev('key', round(t21 + i * .11, 3))
        txt(d, 58, 255, word[:n], F16, DARK, sh=WHITE, left=True)
    if gt >= t22:
        ev('msg', t22)
        txt(d, 135, 296, f"LE VOTE DÉCIDE DE L'ÉP. {EP_N + 1}", F8, GOLD)
    return im


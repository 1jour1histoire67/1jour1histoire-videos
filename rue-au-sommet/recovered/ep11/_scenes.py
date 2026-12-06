# ---- ep11 helpers ----------------------------------------------------------------------
PAPER = (236, 226, 200)

def envelope(d, cx, cy, w=80, h=52, seal=True):
    d.rectangle([cx - w // 2, cy - h // 2, cx + w // 2, cy + h // 2], fill=PAPER, outline=(150, 130, 100))
    d.line([cx - w // 2, cy - h // 2, cx, cy + 4], fill=(170, 150, 120), width=2)
    d.line([cx + w // 2, cy - h // 2, cx, cy + 4], fill=(170, 150, 120), width=2)
    if seal: d.ellipse([cx - 7, cy - 3, cx + 7, cy + 11], fill=(170, 30, 40))

def bed(d):
    d.rectangle([30, 250, 170, 290], fill=WHITE); d.rectangle([30, 290, 170, 300], fill=(140, 150, 160))
    d.rectangle([30, 236, 60, 252], fill=(230, 236, 240))

def open_icon(d, cx, cy):
    envelope(d, cx, cy + 4, 36, 24, seal=False)
    d.rectangle([cx - 10, cy - 14, cx + 10, cy + 2], fill=WHITE)
    for k in range(3): d.line([cx - 7, cy - 10 + k * 4, cx + 7, cy - 10 + k * 4], fill=GREY)

def closed_icon(d, cx, cy):
    envelope(d, cx, cy, 36, 24, seal=True)

def newspaper(d, x, y):
    d.rectangle([x, y, x + 210, y + 150], fill=PAPER)
    d.rectangle([x, y, x + 210, y + 18], fill=DARK)
    txt(d, x + 105, y + 4, 'LE QUOTIDIEN', F8, PAPER)
    txt(d, x + 105, y + 30, 'VASSEUR SNOBE', F16, DARK, sh=PAPER)
    txt(d, x + 105, y + 52, 'LES BLEUS', F16, (200, 30, 40), sh=PAPER)
    for k in range(5): d.rectangle([x + 12, y + 84 + k * 12, x + 198 - (k % 2) * 40, y + 88 + k * 12], fill=(170, 160, 140))

# ---- s1: hook ----------------------------------------------------------------------
def hook_image(gt):
    im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im); hospital(d); bed(d)
    header(d)
    d.rectangle([0, 66, W, 140], fill=DARK)
    txt(d, 135, 76, 'IL A RATÉ LES BLEUS', F16, (120, 170, 255), sh=DARK)
    if gt >= SP('l1', 1): txt(d, 135, 110, 'ET UNE LETTRE JAMAIS OUVERTE', F8, CORAL, sh=DARK)
    player(d, 80, 286, 'idle', 0, s=2, **PAPY)
    player(d, 205, 334, 'idle', 0, s=2, flip=True, **TIM_L)
    if gt >= SP('l1', 1): envelope(d, 135, 210)
    return im

def s1(gt):
    return hook_image(gt)

# ---- s2: vote, last train, phone off ------------------------------------------------------
def s2(gt):
    t2, t3, t4, t5 = G('l2'), G('l3'), G('l4'), G('l5')
    if gt < t3 - .1:
        im = checker(gt); d = ImageDraw.Draw(im); header(d)
        words(d, [[('VOUS', WHITE), ('AVEZ', WHITE), ('VOTÉ', WHITE)]], 74, gt, SP('l2', 1), .12, 0)
        hit = SP('l2', 2)
        if gt >= hit:
            ev('hit', hit); txt(d, 135, 112, 'PAPY JO.', F24, CORAL)
        panel(d, 22, 186, 'FRANCE', (120, 170, 255), False, france_icon)
        panel(d, 138, 186, 'PAPY', CORAL, gt >= hit, papy_icon)
        if gt >= hit:
            d.line([28, 222, 128, 222], fill=CORAL, width=3)
            txt(d, 135, 286, 'MERCI POUR VOS VOTES', F8, MINT)
        return im
    im = Image.new('RGB', (W, H), (14, 16, 34)); d = ImageDraw.Draw(im)
    for i in range(30):
        x = (i * 53 + int(gt * 160)) % W; d.rectangle([x, 120 + (i * 37) % 90, x + 2, 121 + (i * 37) % 90], fill=(200, 200, 230))
    d.rectangle([0, 220, W, 330], fill=(60, 70, 100))
    d.rectangle([20, 236, 250, 300], fill=(26, 30, 50))
    header(d)
    player(d, 135, 330, 'idle', 0, s=2, **TIM_L)
    if gt < t4 - .1:
        d.rectangle([0, 66, W, 100], fill=DARK); txt(d, 135, 76, 'LE DERNIER TRAIN', F16, WHITE, sh=DARK)
        txt(d, 135, 110, 'PORT-AZUR', F8, MINT)
        return im
    if gt < t5 - .1:
        sh = 2 if int(gt * 14) % 2 else -2
        d.rectangle([110 + sh, 140, 160 + sh, 220], fill=(20, 20, 28)); d.rectangle([114 + sh, 146, 156 + sh, 214], fill=(40, 46, 70))
        names = ['CLAIREFONTAINE', "L'AGENT", 'LE CLUB']
        n = min(3, 1 + int((gt - t4) / 1.1))
        for k in range(n):
            ev('tick', round(t4 + k * 1.1, 2))
            d.rectangle([20, 70 + k * 22, 250, 88 + k * 22], fill=WHITE)
            txt(d, 30, 75 + k * 22, names[k] + ' : APPEL MANQUÉ', F8, DARK, sh=WHITE, left=True)
        return im
    d.rectangle([110, 140, 160, 220], fill=(20, 20, 28)); d.rectangle([114, 146, 156, 214], fill=(8, 8, 10))
    d.rectangle([0, 66, W, 100], fill=DARK); txt(d, 135, 76, 'IL ÉTEINT TOUT.', F16, CORAL, sh=DARK)
    return im

# ---- s3: hospital, Yanis, Papy Jo ---------------------------------------------------------
def s3(gt):
    t6, t7, t8, t9 = G('l6'), G('l7'), G('l8'), G('l9')
    im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im); hospital(d); bed(d); header(d)
    player(d, 80, 286, 'idle', 0, s=2, **PAPY)
    if gt < t7 - .1:
        player(d, 230, 334, 'idle', 0, s=2, flip=True, **YANIS)
        player(d, int(320 - 120 * ease(min(1, (gt - t6) / 1.4))), 334, 'run' if gt < t6 + 1.4 else 'idle', int(gt * 6), s=2, flip=True, **TIM_L)
        d.rectangle([0, 66, W, 100], fill=DARK); txt(d, 135, 76, "L'HÔPITAL", F16, WHITE, sh=DARK)
        return im
    player(d, 190, 334, 'idle', 0, s=2, flip=True, **TIM_L)
    if gt < t8 - .1:
        d.rectangle([0, 66, W, 100], fill=DARK); txt(d, 135, 76, 'PAPY JO SOURIT.', F16, MINT, sh=DARK)
    elif gt < t9 - .1:
        ev('hit', t8)
        wrap_bubble(d, 16, 120, ['IDIOT.'], F16, fill=YEL)
        if gt >= SP('l8', 1): wrap_bubble(d, 16, 160, ['TU AS RATÉ LES BLEUS', 'POUR UN VIEUX COMME MOI ?'], F8, fill=WHITE)
    else:
        wrap_bubble(d, 70, 120, ['LES BLEUS', 'RAPPELLERONT.'], F16, fill=WHITE)
        if gt >= SP('l9', 2): wrap_bubble(d, 110, 190, ["TOI, JE N'EN", "AI QU'UN."], F8, fill=MINT)
    return im

# ---- s4: newspaper, silent coach ----------------------------------------------------------
def s4(gt):
    t10, t11 = G('l10'), G('l11')
    im = checker(gt); d = ImageDraw.Draw(im); header(d)
    if gt < t11 - .1:
        k = ease(min(1, (gt - t10) / .6))
        newspaper(d, 30, int(330 - 230 * k))
        if gt >= SP('l10', 2): ev('hit', SP('l10', 2))
        return im
    phone(d, 87, 130, 'SÉLECTIONNEUR', ringing=False, timer=None)
    d.rectangle([0, 66, W, 100], fill=DARK); txt(d, 135, 76, 'PAS DE RÉPONSE', F16, CORAL, sh=DARK)
    return im

# ---- s5: the envelope ---------------------------------------------------------------------
def s5(gt):
    t12, t13, t14, t15, t16 = G('l12'), G('l13'), G('l14'), G('l15'), G('l16')
    im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im); hospital(d)
    d.rectangle([0, 0, W, H], fill=None)
    im = gray(im, .35); d = ImageDraw.Draw(im); bed(d); header(d)
    player(d, 80, 286, 'idle', 0, s=2, **PAPY)
    player(d, 150, 334, 'idle', 0, s=2, flip=True, **TIM_L)
    if gt < t13 - .1:
        d.rectangle([0, 66, W, 100], fill=DARK); txt(d, 135, 76, 'LE SOIR', F16, WHITE, sh=DARK)
        return im
    if gt < t14 - .1:
        k = ease(min(1, (gt - t13) / .8))
        envelope(d, int(90 + 45 * k), int(250 - 60 * k))
        d.rectangle([0, 66, W, 100], fill=DARK); txt(d, 135, 76, 'UNE VIEILLE ENVELOPPE', F8, YEL, sh=DARK)
        return im
    envelope(d, 135, 190, 120, 78)
    if gt < t15 - .1:
        ev('hit', t14)
        wrap_bubble(d, 16, 80, ["À TES VINGT ANS..."], F8, fill=WHITE)
        if gt >= SP('l14', 1): wrap_bubble(d, 60, 110, ["C'EST DE TON PÈRE."], F16, fill=YEL)
    elif gt < t16 - .1:
        d.rectangle([0, 66, W, 100], fill=DARK); txt(d, 135, 76, 'SON PÈRE ?', F16, CORAL, sh=DARK)
        txt(d, 220, 300, '?', F24, CORAL)
    else:
        d.rectangle([0, 66, W, 120], fill=DARK)
        txt(d, 135, 72, 'POUR TIMÉO,', F16, PAPER, sh=DARK)
        if gt >= SP('l16', 2): txt(d, 135, 98, 'LE JOUR OÙ IL DEVRA CHOISIR.', F8, YEL, sh=DARK)
    return im

# ---- s6: the choice, vote, loop -----------------------------------------------------------
def s6(gt):
    t17, t18, t19, t20, t21 = (G(k) for k in ('l17', 'l18', 'l19', 'l20', 'l21'))
    loop_at = END('l21') + .2
    if gt >= loop_at:
        im = hook_image(SP('l1', 1) + .1)
        k = (gt - loop_at) / max(.1, TOTAL - loop_at)
        if k < .35: blocks(im, 1 - k / .35)
        return im
    im = checker(gt); d = ImageDraw.Draw(im); header(d)
    if gt < t19 - .1:
        panel(d, 22, 150, 'OUVRIR', YEL, gt < SP('l17', 1) or gt >= t18, open_icon)
        panel(d, 138, 150, 'FERMÉE', CORAL, gt >= SP('l17', 1), closed_icon)
        if gt < t18 - .1:
            if gt < SP('l17', 1): txt(d, 135, 80, 'DES RÉPONSES ?', F16, YEL)
            else: txt(d, 135, 80, 'UNE BLESSURE ?', F16, CORAL)
        else:
            ev('hit', t18)
            d.rectangle([0, 70, W, 120], fill=DARK)
            txt(d, 135, 78, 'DEMAIN MATIN', F16, WHITE, sh=DARK)
            txt(d, 135, 100, 'RETOUR À LENS', F8, YEL, sh=DARK)
            train(d, int(-120 + ((gt - t18) * 90) % 400), 290)
        return im
    words(d, [[('OUVRIR', YEL)], [('OU', GREY), ('FERMÉE', CORAL), ('?', WHITE)]], 74, gt, t19, .18, 0, f=F16)
    pick = int((gt - t19) * 1.4) % 2 == 0
    panel(d, 22, 150, 'OUVRIR', YEL, pick or gt > t20, open_icon)
    panel(d, 138, 150, 'FERMÉE', CORAL, (not pick) or gt > t20, closed_icon)
    if gt >= t20:
        d.rectangle([20, 244, 250, 278], fill=WHITE)
        d.rectangle([28, 250, 50, 272], fill=GOLD)
        word = 'OUVRIR' if int((gt - t20) / 1.4) % 2 == 0 else 'FERMÉE'
        n = max(0, min(len(word), int(((gt - t20) % 1.4) / .11)))
        for i in range(len(word)): ev('key', round(t20 + i * .11, 3))
        txt(d, 58, 255, word[:n], F16, DARK, sh=WHITE, left=True)
    if gt >= t21:
        ev('msg', t21)
        txt(d, 135, 296, f"LE VOTE DÉCIDE DE L'ÉP. {EP_N + 1}", F8, GOLD)
    return im


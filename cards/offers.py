"""offers: coupon and credit card scenes for cards.py (DNDTricks, owner request 2 Jan 2027).

offer_hook  {kind: "coupon"|"card", big, small, chip}      opening: huge claim + a drawn ticket or bank card
coupon      {store_name, offer, on, code, note}            one tear-off ticket; code "" = no code needed
coupon_list {items: [{store_name, offer, code}, ...]}      recap to screenshot (2-5 rows)
cc          {name, bank, rate, on, fee, catch}             one credit card: what it pays, the fee, the catch
cc_vs       {a, b}   a/b = {name, bank, rate, on, fee}      two cards side by side
cc_tip      {big, small}                                    one plain warning or tip

The bank card is our own plain drawing, never a copy of a real card's design. Text comes from the site data as it is.
"""
import math
from PIL import Image, ImageDraw
import spotlight as S
from spotlight import font, ease, back, paste_c, shadow, F_HERO, F_BOLD, F_TXT, W

TYPES = ('offer_hook', 'coupon', 'coupon_list', 'cc', 'cc_vs', 'cc_tip')
GREY, LINE, RED = (105, 112, 110), (222, 226, 224), (190, 50, 40)
BANK = {'HDFC': ((24, 60, 130), (10, 30, 74)), 'SBI': ((70, 60, 160), (34, 26, 96)), 'Axis': ((140, 30, 80), (78, 12, 42)),
        'IDFC': ((150, 40, 40), (88, 16, 20)), 'ICICI': ((196, 96, 30), (122, 48, 10))}

def fit(text, path, size, maxw, low=26):
    f = font(path, size)
    while f.getlength(text) > maxw and f.size > low: f = font(path, f.size - 2)
    return f

def block(d, text, x, y, path, size, maxw, fill, lines=2, center=False, gap=1.22):
    """Wrapped text that shrinks until it fits in `lines`; returns the y below it."""
    while True:
        f = font(path, size); ls = [' '.join(l) for l in S.wrap_words(str(text).split(), f, maxw)]
        if (len(ls) <= lines and all(f.getlength(l) <= maxw for l in ls)) or size <= 26: break
        size -= 2
    for l in ls:
        d.text((x + ((maxw - f.getlength(l)) / 2 if center else 0), y), l, font=f, fill=fill); y += int(size * gap)
    return y

def bank_card(name, bank, w=620):
    h = int(w / 1.586); c1, c2 = next((v for k, v in BANK.items() if k.lower() in bank.lower()), ((20, 96, 76), (8, 48, 38)))
    g = Image.new('RGB', (w, h)); gd = ImageDraw.Draw(g)
    for y in range(h): k = y / h; gd.line([(0, y), (w, y)], fill=tuple(int(a + (b - a) * k) for a, b in zip(c1, c2)))
    m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, w - 1, h - 1], int(w * .05), fill=255)
    c = Image.new('RGBA', (w, h), (0, 0, 0, 0)); c.paste(g, (0, 0), m); d = ImageDraw.Draw(c); u = w / 620
    d.text((36 * u, 30 * u), bank, font=fit(bank, F_BOLD, int(34 * u), w - 72 * u), fill='white')
    d.rounded_rectangle([36 * u, 130 * u, 116 * u, 192 * u], int(12 * u), fill=(232, 200, 120))
    for x in (62, 90): d.line([(x * u, 130 * u), (x * u, 192 * u)], fill=(170, 138, 70), width=max(1, int(3 * u)))
    for i in range(4): d.text(((36 + i * 104) * u, 222 * u), '••••', font=font(F_TXT, int(34 * u)), fill=(255, 255, 255, 170))
    block(d, name, 36 * u, 290 * u, F_BOLD, int(36 * u), w - 72 * u, 'white', lines=2)
    return c

def ticket(sc, T, w=900, h=900):
    c = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(c); d.rounded_rectangle([0, 0, w - 1, h - 1], 46, fill='white'); cut = 560
    for x in (0, w): d.ellipse([x - 38, cut - 38, x + 38, cut + 38], fill=(0, 0, 0, 0))
    for x in range(60, w - 60, 34): d.line([(x, cut), (x + 18, cut)], fill=(190, 198, 194), width=5)
    f = fit(sc['store_name'], F_BOLD, 54, w - 200); sw = f.getlength(sc['store_name']) + 72
    d.rounded_rectangle([(w - sw) / 2, 48, (w + sw) / 2, 138], 45, fill=T['dark']); d.text(((w - sw) / 2 + 36, 93 - f.size * .66), sc['store_name'], font=f, fill='white')
    o = sc['offer'].upper(); f = fit(o, F_HERO, 190, w - 100); d.text(((w - f.getlength(o)) / 2, 265 - f.size * .62), o, font=f, fill=T['bg'])
    block(d, sc.get('on', ''), 60, 400, F_BOLD, 46, w - 120, T['ink'], lines=2, center=True)
    code = sc.get('code', '')
    if code:
        s = 'Use code'; f = font(F_TXT, 38); d.text(((w - f.getlength(s)) / 2, 600), s, font=f, fill=GREY)
        d.rounded_rectangle([90, 655, w - 90, 785], 28, fill=(255, 246, 228), outline=T['acc'], width=6)
        f = fit(code, F_HERO, 92, w - 260); d.text(((w - f.getlength(code)) / 2, 720 - f.size * .74), code, font=f, fill=T['ink'])
    else: block(d, 'No code needed', 90, 660, F_HERO, 84, w - 180, T['ink'], lines=1, center=True)
    block(d, sc.get('note', ''), 50, 806, F_TXT, 32, w - 100, GREY, lines=2, center=True, gap=1.2)
    return c

def draw(C, im, sc, t, dur):
    typ, T = sc['type'], C.T; d = ImageDraw.Draw(im); k = ease(t / .35)
    if C.s.get('ad'):  # paid links: say so where the apps do not cover it
        f = font(F_BOLD, 44); d.rounded_rectangle([W - 180, 96, W - 64, 164], 22, fill=T['acc']); d.text((W - 122 - f.getlength('AD') / 2, 99), 'AD', font=f, fill='white')
    if typ == 'offer_hook':
        if sc.get('chip'):
            f = font(F_BOLD, 46); tw = f.getlength(sc['chip']) + 70; d.rounded_rectangle([(W - tw) / 2, 262, (W + tw) / 2, 350], 44, fill=T['dark']); d.text(((W - tw) / 2 + 35, 275), sc['chip'], font=f, fill='white')
        C.big(im, sc['big'], 385, 240, 'white'); C.big(im, sc['small'], 690, 140, (255, 214, 120))
        sway = 3 * math.sin(t * 3)
        if sc['kind'] == 'card': obj = [(bank_card('', 'AAPKA CARD', 560), 8), (bank_card('', 'YA YE CARD?', 560), -6)]
        else:
            tk = Image.new('RGBA', (620, 300), (0, 0, 0, 0)); td = ImageDraw.Draw(tk); td.rounded_rectangle([0, 0, 619, 299], 34, fill='white')
            for y in (0, 300): td.ellipse([410, y - 26, 462, y + 26], fill=(0, 0, 0, 0))
            for y in range(40, 262, 30): td.line([(436, y), (436, y + 15)], fill=(190, 198, 194), width=5)
            f = font(F_HERO, 120); td.text((205 - f.getlength('CODE') / 2, 72), 'CODE', font=f, fill=T['bg']); f = font(F_HERO, 110); td.text((528 - f.getlength('%') / 2, 80), '%', font=f, fill=T['acc']); obj = [(tk, 7), (tk, -6)]
        for (o, a), y in zip(obj, (1060, 1230)):
            r = o.rotate(a + sway, Image.BICUBIC, expand=True); paste_c(im, r, W / 2 + (50 if a > 0 else -40), y)
    elif typ == 'coupon':
        c = ticket(sc, T); paste_c(im, shadow(c.size, 46, 26, 100), W / 2, 820 + 14); paste_c(im, c, W / 2, 820 + 260 * (1 - k), 1, min(1, k * 2))
    elif typ == 'coupon_list':
        its = sc['items']; C.big(im, 'SCREENSHOT LE LO', 250, 120, 'white'); rh = min(230, 1010 // len(its)); y0 = 440
        for i, it in enumerate(its):
            kk = ease((t - .1 - i * .12) / .3); c = Image.new('RGBA', (940, rh - 22), (0, 0, 0, 0)); cd = ImageDraw.Draw(c); ch = rh - 22
            cd.rounded_rectangle([0, 0, 939, ch - 1], 32, fill='white'); cd.text((36, ch / 2 - 58), it['store_name'], font=fit(it['store_name'], F_BOLD, 42, 420), fill=T['ink'])
            cd.text((36, ch / 2 - 2), it['offer'], font=fit(it['offer'], F_BOLD, 40, 420), fill=T['bg'])
            code = it.get('code') or 'No code'; cd.rounded_rectangle([490, ch / 2 - 52, 904, ch / 2 + 52], 24, fill=(255, 246, 228), outline=T['acc'], width=4)
            f = fit(code, F_HERO, 54, 380); cd.text((697 - f.getlength(code) / 2, ch / 2 - f.size * .74), code, font=f, fill=T['ink'])
            paste_c(im, c, W / 2 + 300 * (1 - kk), y0 + i * rh + ch / 2, 1, min(1, kk * 2))
    elif typ == 'cc':
        h = 1190; c = Image.new('RGBA', (920, h), (0, 0, 0, 0)); cd = ImageDraw.Draw(c); cd.rounded_rectangle([0, 190, 919, h - 1], 46, fill='white')
        bc = bank_card(sc['name'], sc['bank']); c.alpha_composite(bc, (150, 0))
        f = font(F_HERO, 170); cd.text((60, 400), sc['rate'], font=f, fill=T['bg']); x = 60 + f.getlength(sc['rate']) + 36
        block(cd, sc['on'], x, 440, F_BOLD, 44, 860 - x, T['ink'], lines=3)
        cd.line([(60, 655), (860, 655)], fill=LINE, width=4); cd.text((60, 680), 'Yearly fee', font=font(F_TXT, 36), fill=GREY); block(cd, sc['fee'], 60, 726, F_BOLD, 50, 800, T['ink'], lines=2)
        cd.line([(60, 862), (860, 862)], fill=LINE, width=4); cd.text((60, 886), 'Dhyan rakho', font=font(F_BOLD, 38), fill=RED); block(cd, sc['catch'], 60, 942, F_TXT, 42, 800, T['ink'], lines=4, gap=1.3)
        paste_c(im, c, W / 2, 850 + 260 * (1 - k), 1, min(1, k * 2))
    elif typ == 'cc_vs':
        C.big(im, 'KAUNSA CARD?', 225, 130, 'white')
        for i, a in enumerate((sc['a'], sc['b'])):
            c = Image.new('RGBA', (494, 960), (0, 0, 0, 0)); cd = ImageDraw.Draw(c); cd.rounded_rectangle([0, 0, 493, 959], 42, fill='white')
            c.alpha_composite(bank_card(a['name'], a['bank'], 440), (27, 27)); f = fit(a['rate'], F_HERO, 150, 430); cd.text((247 - f.getlength(a['rate']) / 2, 340), a['rate'], font=f, fill=T['bg'])
            block(cd, a['on'], 32, 535, F_BOLD, 40, 430, T['ink'], lines=4, center=True); cd.line([(40, 755), (454, 755)], fill=LINE, width=4)
            s = 'Yearly fee'; f = font(F_TXT, 32); cd.text((247 - f.getlength(s) / 2, 776), s, font=f, fill=GREY); block(cd, a['fee'], 32, 822, F_BOLD, 42, 430, T['ink'], lines=2, center=True)
            paste_c(im, c, (W / 4 + 10 if i == 0 else 3 * W / 4 - 10) + (-1 if i == 0 else 1) * 300 * (1 - k), 930, 1, min(1, k * 2))
        vs = Image.new('RGBA', (140, 140), (0, 0, 0, 0)); vd = ImageDraw.Draw(vs); vd.ellipse([0, 0, 139, 139], fill=T['acc']); f = font(F_HERO, 74); vd.text((70 - f.getlength('VS') / 2, 22), 'VS', font=f, fill='white')
        paste_c(im, vs, W / 2, 880, .7 + .3 * back((t - .3) / .3))
    elif typ == 'cc_tip':
        C.big(im, sc['big'], 560, 230, 'white'); block(d, sc['small'], 90, 880, F_BOLD, 60, W - 180, (255, 236, 200), lines=4, center=True, gap=1.3)

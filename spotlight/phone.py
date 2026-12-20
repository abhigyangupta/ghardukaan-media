"""Phone screens for spotlight reels, drawn from REAL shop data (logo, banner, products, prices).
Each screen function returns a 720x1500 RGB image for local time t (s) and scene duration dur."""
import math
from PIL import Image, ImageDraw, ImageFilter, ImageOps
SW, SH = 720, 1500
CREAM, INK, MUTED, ORANGE, DEEP, GREEN, LINE = (255, 248, 238), (35, 26, 20), (125, 112, 100), (255, 120, 40), (158, 61, 0), (37, 170, 90), (232, 222, 210)

def ease(x): x = min(1, max(0, x)); return 1 - (1 - x) ** 3
class Ctx:  # set by spotlight.py
    font = None; load = None; circle = None; rounded = None; F_BOLD = F_TXT = F_HERO = None; gd = None

def f(name, s): return Ctx.font(getattr(Ctx, name), s)
def trunc(txt, fo, w):
    if fo.getlength(txt) <= w: return txt
    while txt and fo.getlength(txt + '…') > w: txt = txt[:-1]
    return txt + '…'
def wrapt(txt, fo, w):
    out, line = [], ''
    for word in txt.split():
        t = (line + ' ' + word).strip()
        if fo.getlength(t) <= w or not line: line = t
        else: out.append(line); line = word
    return out + [line]
def status(d, dark=False):
    c = (255, 255, 255) if dark else INK
    d.text((40, 14), '6:41', font=f('F_BOLD', 28), fill=c)
    for i in range(4): d.rectangle([600 + i * 12, 34 - i * 6, 608 + i * 12, 38], fill=c)
    d.rounded_rectangle([656, 18, 696, 38], 6, outline=c, width=3); d.rectangle([660, 22, 686, 34], fill=c)
def urlbar(d, slug, y=62):
    d.rounded_rectangle([24, y, SW - 24, y + 64], 32, fill=(236, 228, 218))
    d.rounded_rectangle([50, y + 22, 66, y + 44], 4, outline=MUTED, width=3)
    d.text((82, y + 14), f'{slug}.ghardukaan.shop', font=f('F_TXT', 28), fill=INK)
def tap(im, x, y, k):
    if not 0 < k < 1.3: return
    d = ImageDraw.Draw(im, 'RGBA'); r = 26 + 40 * min(1, k)
    d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255, int(160 * max(0, 1 - k))), outline=(60, 60, 60, int(200 * max(0, 1.2 - k))), width=5)
def price_line(d, x, y, p, mrp, fs=34):
    fb = f('F_BOLD', fs); d.text((x, y), p, font=fb, fill=INK); x2 = x + fb.getlength(p) + 12
    if mrp:
        fm = f('F_TXT', int(fs * 0.7)); d.text((x2, y + fs * 0.28), mrp, font=fm, fill=MUTED)
        w = fm.getlength(mrp); d.line([(x2, y + fs * 0.62), (x2 + w, y + fs * 0.62)], fill=MUTED, width=2)
        pv, mv = int(p.strip('₹').replace(',', '')), int(mrp.strip('₹').replace(',', ''))
        off = f'{round(100 * (mv - pv) / mv)}% off'; d.text((x2 + w + 12, y + fs * 0.28), off, font=fm, fill=GREEN)

# ---------- store page (long, cached) ----------
_store = {}
def store_page(sel, prods, upto=None):
    key = (sel['slug'], len(prods), upto)
    if key in _store: return _store[key]
    rows = math.ceil(len(prods) / 2); Hh = 560 + rows * 560 + 60
    im = Image.new('RGB', (SW, max(SH, Hh)), CREAM); d = ImageDraw.Draw(im)
    status(d); urlbar(d, sel['slug'])
    if sel.get('banner'):
        b = Ctx.rounded(Ctx.load(sel['banner']), (SW - 40, 190), 26); im.paste(b, (20, 146), b)
    else: d.rounded_rectangle([20, 146, SW - 20, 336], 26, fill=tuple(sel.get('navy', (30, 52, 96))))
    lg = Ctx.circle(Ctx.load(sel['logo']), 130); d.ellipse([36, 270, 176, 410], fill='white'); im.paste(lg, (41, 275), lg)
    d.text((196, 346), trunc(sel['name'], f('F_BOLD', 40), 500), font=f('F_BOLD', 40), fill=INK)
    d.text((198, 396), sel.get('city', ''), font=f('F_TXT', 26), fill=MUTED)
    x = 36
    for chip, col in (('Order on WhatsApp', GREEN), ('Pay by UPI', (30, 120, 220)), ('0% commission', DEEP)):
        w = f('F_TXT', 24).getlength(chip) + 36; d.rounded_rectangle([x, 446, x + w, 492], 23, outline=col, width=3); d.text((x + 18, 455), chip, font=f('F_TXT', 24), fill=col); x += w + 12
    tw = (SW - 36 * 2 - 24) // 2
    for i, (img, nm, p, mrp) in enumerate(prods):
        if upto is not None and i >= upto: break
        cx = 36 + (i % 2) * (tw + 24); cy = 530 + (i // 2) * 560
        th = Ctx.rounded(Ctx.load(img), (tw, 400), 22); im.paste(th, (cx, cy), th)
        d.text((cx + 2, cy + 412), trunc(nm, f('F_TXT', 27), tw), font=f('F_TXT', 27), fill=INK)
        price_line(d, cx + 2, cy + 454, p, mrp, 34)
    _store[key] = im; return im

# ---------- screens ----------
def scr_profile(sel, t, dur, bio='', posts=()):
    im = Image.new('RGB', (SW, SH), 'white'); d = ImageDraw.Draw(im); status(d)
    d.text((40, 70), sel['slug'].replace('-', '_'), font=f('F_BOLD', 36), fill=INK)
    lg = Ctx.circle(Ctx.load(sel['logo']), 170); im.paste(lg, (40, 150), lg)
    for i, (n, l) in enumerate((('12', 'posts'), ('1.2k', 'followers'), ('180', 'following'))) if False else []: pass
    d.text((40, 340), sel['name'], font=f('F_BOLD', 34), fill=INK)
    y = 388
    for l in wrapt(bio, f('F_TXT', 28), SW - 80)[:3]: d.text((40, y), l, font=f('F_TXT', 28), fill=INK); y += 38
    link = f"{sel['slug']}.ghardukaan.shop"; fl = f('F_BOLD', 28)
    d.text((40, y + 6), '🔗' if False else '', font=fl, fill=DEEP); d.text((40, y + 6), link, font=fl, fill=(30, 90, 200))
    ly = y + 22; lx = 40 + fl.getlength(link) / 2
    d.rounded_rectangle([40, y + 70, SW - 40, y + 130], 14, fill=(240, 240, 240)); d.text((SW / 2 - f('F_BOLD', 28).getlength('Follow') / 2, y + 82), 'Follow', font=f('F_BOLD', 28), fill=INK)
    gy = y + 160; gw = (SW - 6) // 3
    for i, p in enumerate(posts[:9]):
        ph = ImageOps.fit(Ctx.load(p), (gw, gw)); im.paste(ph, ((i % 3) * (gw + 3), gy + (i // 3) * (gw + 3)))
    tap(im, lx, ly, (t - dur * 0.55) / 0.45)
    return im

def scr_store(sel, t, dur, prods=(), scroll_to=0.0):
    page = store_page(sel, list(prods)); maxs = page.height - SH
    s = int(maxs * scroll_to * ease((t - 0.5) / max(0.5, dur - 1.0))) if maxs > 0 else 0
    im = page.crop((0, s, SW, s + SH)).copy(); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, SW, 140], fill=CREAM); status(d); urlbar(d, sel['slug'])
    return im

def scr_product(sel, t, dur, prod=None):
    img, nm, p, mrp = prod
    im = Image.new('RGB', (SW, SH), CREAM); d = ImageDraw.Draw(im); status(d); urlbar(d, sel['slug'])
    ph = ImageOps.fit(Ctx.load(img), (SW, 800)); s = 1 + 0.04 * ease(t / dur); ph2 = ph.resize((int(SW * s), int(800 * s)))
    im.paste(ph2.crop(((ph2.width - SW) // 2, (ph2.height - 800) // 2, (ph2.width - SW) // 2 + SW, (ph2.height - 800) // 2 + 800)), (0, 142))
    y = 970
    for l in wrapt(nm, f('F_BOLD', 38), SW - 72)[:2]: d.text((36, y), l, font=f('F_BOLD', 38), fill=INK); y += 50
    price_line(d, 36, y + 14, p, mrp, 54)
    d.text((36, y + 100), 'Sold by ' + sel['name'], font=f('F_TXT', 26), fill=MUTED)
    k = (t - dur * 0.6) / 0.3; col = (25, 140, 70) if 0 < k < 1 else GREEN
    d.rounded_rectangle([36, SH - 170, SW - 36, SH - 70], 50, fill=col); fb = f('F_BOLD', 38)
    d.text(((SW - fb.getlength('Order on WhatsApp')) / 2, SH - 146), 'Order on WhatsApp', font=fb, fill='white')
    tap(im, SW / 2, SH - 120, k)
    return im

def chat_base(name, sub, logo_img=None, gd=False):
    im = Image.new('RGB', (SW, SH), (240, 232, 222)); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, SW, 170], fill=(62, 32, 20)); status(d, True)
    d.line([(26, 112), (44, 94)], fill='white', width=5); d.line([(26, 112), (44, 130)], fill='white', width=5)
    if gd:
        c = Image.new('RGBA', (90, 90), (0, 0, 0, 0)); ImageDraw.Draw(c).ellipse([0, 0, 89, 89], fill=CREAM); g = Ctx.gd.resize((64, 64)); c.paste(g, (13, 13), g); im.paste(c, (60, 68), c)
    elif logo_img: lg = Ctx.circle(logo_img, 90); im.paste(lg, (60, 68), lg)
    d.text((168, 72), name, font=f('F_BOLD', 34), fill='white'); d.text((168, 118), sub, font=f('F_TXT', 24), fill=(225, 210, 195))
    d.rectangle([0, SH - 110, SW, SH], fill=(250, 245, 238)); d.rounded_rectangle([24, SH - 92, SW - 120, SH - 28], 32, fill='white')
    d.text((56, SH - 78), 'Message', font=f('F_TXT', 28), fill=(170, 160, 150)); d.ellipse([SW - 100, SH - 96, SW - 24, SH - 20], fill=GREEN)
    d.polygon([(SW - 76, SH - 74), (SW - 76, SH - 42), (SW - 44, SH - 58)], fill='white')
    return im

def bubble(im, text_lines, x_right=True, y=0, k=1.0, fo=None, photo=None, col=(255, 226, 199)):
    fo = fo or f('F_TXT', 32); w = int(max(fo.getlength(l) for l in text_lines) + 56) if text_lines else 0
    if photo is not None: w = max(w, photo.width + 24)
    h = (photo.height + 24 if photo is not None else 0) + (len(text_lines) * 44 + 34 if text_lines else 0)
    x = SW - 24 - w if x_right else 24
    b = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(b); d.rounded_rectangle([0, 0, w - 1, h - 1], 26, fill=col + (255,))
    yy = 12
    if photo is not None: b.paste(photo, (12, 12), photo if photo.mode == 'RGBA' else None); yy = photo.height + 24
    for i, l in enumerate(text_lines): d.text((28, yy + 6 + i * 44), l, font=fo, fill=INK)
    if k < 1:
        s = 0.85 + 0.15 * ease(k); b = b.resize((max(1, int(w * s)), max(1, int(h * s)))); b.putalpha(b.getchannel('A').point(lambda p: int(p * min(1, k * 2))))
    im.paste(b, (int(x if not x_right else SW - 24 - b.width), int(y)), b)
    return h

def scr_chat_order(sel, t, dur, prod=None):
    img, nm, p, mrp = prod
    im = chat_base(sel['name'], 'online', Ctx.load(sel['logo'])); fo = f('F_TXT', 32)
    lines = ['Hi! I want to order:'] + wrapt(nm, fo, 470) + ['Price: ' + p, 'From your GharDukaan shop']
    ph = Ctx.rounded(Ctx.load(img), (300, 300), 18)
    bubble(im, lines, True, 260, ease((t - 0.3) / 0.3), fo, ph)
    if t > dur * 0.62: bubble(im, ['Order mil gaya! Thank you 🙏'.replace(' 🙏', '')], False, 260 + 300 + 24 + len(lines) * 44 + 34 + 30, ease((t - dur * 0.62) / 0.3), fo, None, (255, 255, 255))
    return im

def scr_upi(sel, t, dur, amount='₹0'):
    im = Image.new('RGB', (SW, SH), 'white'); d = ImageDraw.Draw(im); status(d)
    d.text((40, 80), 'UPI payment', font=f('F_BOLD', 34), fill=INK)
    lg = Ctx.circle(Ctx.load(sel['logo']), 170); im.paste(lg, ((SW - 170) // 2, 230), lg)
    s = 'Paying ' + sel['name']; d.text(((SW - f('F_TXT', 32).getlength(s)) / 2, 430), s, font=f('F_TXT', 32), fill=MUTED)
    fa = f('F_HERO', 150); d.text(((SW - fa.getlength(amount)) / 2, 500), amount, font=fa, fill=INK)
    k = (t - dur * 0.35) / 0.35
    if k < 0.5:
        d.rounded_rectangle([60, SH - 220, SW - 60, SH - 120], 50, fill=(30, 120, 220)); fb = f('F_BOLD', 40)
        d.text(((SW - fb.getlength('Pay ' + amount)) / 2, SH - 196), 'Pay ' + amount, font=fb, fill='white'); tap(im, SW / 2, SH - 170, k * 2)
    else:
        kk = ease((k - 0.5) / 0.4); r = int(110 * (0.6 + 0.4 * kk)); cx, cy = SW / 2, 900
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=GREEN)
        d.line([(cx - 48, cy + 4), (cx - 12, cy + 42), (cx + 52, cy - 38)], fill='white', width=16)
        s2 = 'Payment successful'; d.text(((SW - f('F_BOLD', 40).getlength(s2)) / 2, 1050), s2, font=f('F_BOLD', 40), fill=GREEN)
        s3 = 'Seedha seller ke UPI mein'; d.text(((SW - f('F_TXT', 30).getlength(s3)) / 2, 1110), s3, font=f('F_TXT', 30), fill=MUTED)
    return im

def scr_chatlist(sel, t, dur, rows=()):
    im = Image.new('RGB', (SW, SH), 'white'); d = ImageDraw.Draw(im); status(d)
    n = min(len(rows), int(1 + (t / max(0.3, dur * 0.8)) * len(rows)))
    total = sum(r[2] for r in rows[:n]); d.text((36, 70), 'Chats', font=f('F_BOLD', 46), fill=INK)
    d.rounded_rectangle([SW - 200, 78, SW - 36, 128], 25, fill=(220, 40, 40)); s = f'{total} unread'
    d.text((SW - 118 - f('F_BOLD', 26).getlength(s) / 2, 86), s, font=f('F_BOLD', 26), fill='white')
    cols = [(240, 160, 120), (150, 190, 240), (170, 210, 150), (230, 170, 210), (240, 200, 120), (160, 160, 230)]
    for i, (nm, msg, cnt) in enumerate(rows[:n][::-1]):
        y = 170 + i * 140; d.ellipse([30, y, 130, y + 100], fill=cols[(len(rows) - i) % len(cols)])
        d.text((80 - f('F_BOLD', 40).getlength(nm[0]) / 2, y + 22), nm[0], font=f('F_BOLD', 40), fill='white')
        d.text((156, y + 8), nm, font=f('F_BOLD', 32), fill=INK); d.text((156, y + 54), trunc(msg, f('F_TXT', 30), 420), font=f('F_TXT', 30), fill=MUTED)
        d.ellipse([SW - 92, y + 40, SW - 40, y + 92], fill=GREEN); c = str(cnt); d.text((SW - 66 - f('F_BOLD', 26).getlength(c) / 2, y + 50), c, font=f('F_BOLD', 26), fill='white')
        d.line([(156, y + 124), (SW - 30, y + 124)], fill=(235, 235, 235), width=2)
    return im

def scr_mess(sel, t, dur, photos=(), asks=()):
    im = chat_base('Customer', 'online'); y = 200; items = []
    seq = []
    for i, p in enumerate(photos): seq.append(('photo', p, f'{i + 1}/{len(photos)}'))
    for i, a in enumerate(asks): seq.insert(min(len(seq), 2 + i * 2), ('ask', a, ''))
    n = min(len(seq), int(1 + t / max(0.25, (dur * 0.85) / len(seq))))
    hs = []
    for kind, v, lab in seq[:n]:
        hs.append((kind, v, lab, 260 if kind == 'photo' else 78))
    total_h = sum(h + 20 for *_, h in hs); y = min(200, SH - 130 - total_h)
    for kind, v, lab, h in hs:
        if kind == 'photo':
            ph = Ctx.rounded(Ctx.load(v), (230, 230), 18); bubble(im, [], True, y, 1, None, ph); ImageDraw.Draw(im).text((SW - 300, y + 236), '', font=f('F_TXT', 20))
        else: bubble(im, [v], False, y, 1, None, None, (255, 255, 255))
        y += h + 20
    return im

def scr_sendphotos(sel, t, dur, photos=(), lines=()):
    im = chat_base('GharDukaan Team', 'WhatsApp 78926 10562', gd=True)
    gw = 200; grid = Image.new('RGBA', (gw * 2 + 10, gw * 2 + 10), (0, 0, 0, 0))
    for i, p in enumerate(photos[:4]):
        th = Ctx.rounded(Ctx.load(p), (gw, gw), 14); grid.paste(th, ((i % 2) * (gw + 10), (i // 2) * (gw + 10)), th)
    h1 = bubble(im, [], True, 230, ease((t - 0.2) / 0.3), None, grid)
    if t > dur * 0.4: bubble(im, list(lines), True, 230 + h1 + 24, ease((t - dur * 0.4) / 0.3), f('F_TXT', 30))
    return im

def scr_build(sel, t, dur, prods=()):
    k = ease(t / max(0.5, dur * 0.8)); n = int(k * len(prods) + 0.999)
    page = store_page(sel, list(prods), upto=n if n < len(prods) else None).crop((0, 0, SW, SH)).copy()
    if k < 0.15:
        ov = Image.new('RGB', (SW, SH), CREAM); page = Image.blend(page, ov, 1 - k / 0.15)
    d = ImageDraw.Draw(page, 'RGBA'); d.rounded_rectangle([SW / 2 - 200, SH - 150, SW / 2 + 200, SH - 80], 35, fill=(62, 32, 20, 230))
    s = 'Team bana rahi hai...' if k < 0.98 else 'Dukaan taiyaar!'; d.text((SW / 2 - f('F_BOLD', 30).getlength(s) / 2, SH - 136), s, font=f('F_BOLD', 30), fill='white')
    return page

def scr_claim(sel, t, dur):
    im = Image.new('RGB', (SW, SH), CREAM); d = ImageDraw.Draw(im); status(d)
    d.text((40, 90), 'Claim your shop', font=f('F_BOLD', 48), fill=INK)
    d.rounded_rectangle([36, 180, SW - 36, 360], 30, fill='white'); lg = Ctx.circle(Ctx.load(sel['logo']), 130); im.paste(lg, (60, 205), lg)
    d.text((210, 220), trunc(sel['name'], f('F_BOLD', 38), 450), font=f('F_BOLD', 38), fill=INK); d.text((210, 275), 'Built for you by GharDukaan', font=f('F_TXT', 26), fill=MUTED)
    steps = ['Sign in with Google', 'Check your UPI ID', 'Accept the terms']
    for i, s in enumerate(steps):
        y = 420 + i * 150; k = (t - 0.5 - i * (dur - 1.2) / 3) / 0.3
        d.rounded_rectangle([36, y, SW - 36, y + 120], 26, fill='white', outline=GREEN if k > 0.5 else LINE, width=4)
        d.ellipse([66, y + 30, 126, y + 90], fill=GREEN if k > 0.5 else (230, 222, 212))
        if k > 0.5: d.line([(80, y + 60), (93, y + 74), (114, y + 46)], fill='white', width=7)
        else: d.text((96 - f('F_BOLD', 30).getlength(str(i + 1)) / 2, y + 40), str(i + 1), font=f('F_BOLD', 30), fill=MUTED)
        d.text((156, y + 38), s, font=f('F_BOLD', 34), fill=INK)
    d.text((40, 900), 'No password. No OTP.', font=f('F_BOLD', 36), fill=DEEP)
    return im

def scr_live(sel, t, dur, prods=()):
    im = store_page(sel, list(prods)).crop((0, 0, SW, SH)).copy(); d = ImageDraw.Draw(im, 'RGBA')
    k = ease((t - 0.4) / 0.35)
    if k > 0:
        d.rounded_rectangle([SW / 2 - 230, 600 - 60 * k, SW / 2 + 230, 720 - 60 * k], 60, fill=(37, 170, 90, int(240 * k)))
        s = 'REVIEWED · LIVE'; d.text((SW / 2 - f('F_HERO', 64).getlength(s) / 2, 616 - 60 * k), s, font=f('F_HERO', 64), fill=(255, 255, 255, int(255 * k)))
    return im

SCREENS = dict(profile=scr_profile, store=scr_store, product=scr_product, chat_order=scr_chat_order, upi=scr_upi,
               chatlist=scr_chatlist, mess=scr_mess, sendphotos=scr_sendphotos, build=scr_build, claim=scr_claim, live=scr_live)

def phone_frame(screen):
    fw, fh = SW + 48, SH + 48; fr = Image.new('RGBA', (fw, fh), (0, 0, 0, 0)); d = ImageDraw.Draw(fr)
    d.rounded_rectangle([0, 0, fw - 1, fh - 1], 80, fill=(22, 22, 24))
    m = Image.new('L', (SW, SH), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, SW - 1, SH - 1], 58, fill=255)
    fr.paste(screen, (24, 24), m); d.rounded_rectangle([fw / 2 - 90, 34, fw / 2 + 90, 70], 18, fill=(22, 22, 24))
    return fr

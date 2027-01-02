#!/usr/bin/env python3
"""cards: new reel formats for DNDTricks and Randomly Relevant (20 Dec 2026), a different look from fastcut.

DNDTricks (brand "dnd", real DNDTricks icon + colours #1D9E75 / #EF9F27, real store badges):
  budget challenge  : budget_hook -> budget_item x N (cart meter fills) -> budget_total -> end
  savings receipt   : receipt_hook -> receipt (prints line by line) -> receipt_total -> end
  this vs that      : versus (pick one, then price reveal) -> end
Randomly Relevant (brand "rr", light editorial look, orange highlights):
  quiz   : title -> quiz (A/B/C + 3-2-1) -> reveal -> fact ... -> source -> end
  timeline / compare / fact scenes can be mixed in any story.

Usage: python3 cards.py spec.json out.mp4 [--stills] [--print-vo]
Spec: {"brand": "dnd"|"rr", "voice": "<AI Awaaz voice id>", "speed": 1.05, "audio_dir": "folder",
       "credit": "Prices as on 20 Dec 2026 · may change",
       "scenes": [{"type": ..., "vo": "spoken line", "cap": "Roman caption with *accent* words", ...}]}
Voice: audio_dir/b01.mp3 ... one per scene; a missing one is made with AI Awaaz v2 from "vo" when AIAWAAZ_KEY is set.
Scene data:
  budget_hook {budget}                 budget_item {deal, spent, budget}       budget_total {deals, budget}
  receipt_hook {deals}                 receipt {deals}                         receipt_total {deals}
  versus {a, b}       deal = {"img": url, "name": short name, "price": 224, "mrp": 570, "store": "amazon", "store_name": "Amazon"}
  title {kicker, title}   quiz {q, options:[a,b,c]}   reveal {q, options, answer: index, note}
  fact {big, small, count: true}   timeline {events: [[year, label], ...], upto: index}
  offer_hook / coupon / coupon_list / cc / cc_vs / cc_tip   DNDTricks coupons and credit cards: see offers.py
  compare {items: [[label, value, unit], ...]}   source {text}   end {}
"""
import sys, os, json, math, subprocess, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(REPO, 'spotlight')); sys.path.insert(0, os.path.join(REPO, 'fastcut'))
import spotlight as S
from spotlight import font, ease, back, paste_c, shadow, rounded, circle, wav_of, F_HERO, F_BOLD, F_TXT, W, H, FPS, SR
import offers  # coupon and credit card scenes (2 Jan 2027)
LEAD, PADT, SLIDE = 0.12, 0.28, 0.26

THEMES = {
    'dnd': dict(bg=(29, 158, 117), dark=(12, 82, 60), acc=(239, 159, 39), ink=(20, 28, 26), card=(255, 255, 255), cap=(255, 252, 244), capacc=(196, 110, 0)),
    'rr': dict(bg=(250, 246, 238), dark=(14, 18, 40), acc=(255, 140, 30), ink=(18, 18, 24), card=(255, 255, 255), cap=(255, 255, 255), capacc=(230, 110, 10)),
}
def rup(v): v = int(round(float(v))); return '₹' + f'{v:,}'

_img = {}
def get_img(p):
    if p in _img: return _img[p]
    if p.startswith('http'):
        import hashlib, urllib.request
        c = os.path.join(os.path.expanduser('~/.cache/cards'), hashlib.sha1(p.encode()).hexdigest()[:16] + '.img'); os.makedirs(os.path.dirname(c), exist_ok=True)
        if not os.path.exists(c):
            req = urllib.request.Request(p, headers={'User-Agent': 'Mozilla/5.0'}); open(c, 'wb').write(urllib.request.urlopen(req, timeout=40).read())
        p = c
    elif not os.path.isabs(p): p = os.path.join(REPO, p)
    im = ImageOps.exif_transpose(Image.open(p)).convert('RGB'); _img[p] = im; return im

def dnd_icon(size):
    s = size / 34; im = Image.new('RGBA', (size, size), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, size - 1, size - 1], int(9 * s), fill=(29, 158, 117))
    pts = [(18.842, 6.5), (11.742, 17.9), (17.0, 17.9), (15.158, 27.5), (22.258, 16.1), (17.0, 16.1)]
    d.polygon([(x * s, y * s) for x, y in pts], fill=(239, 159, 39)); return im

class Cards:
    def __init__(self, spec):
        self.s = spec; self.b = spec.get('brand', 'dnd'); self.T = THEMES[self.b]
        if self.b == 'dnd':
            p = Image.new('RGBA', (420, 110), (0, 0, 0, 0)); d = ImageDraw.Draw(p); d.rounded_rectangle([0, 0, 419, 109], 55, fill=(255, 255, 255, 240))
            ic = dnd_icon(80); p.paste(ic, (16, 15), ic); d.text((112, 24), 'DNDTricks', font=font(F_BOLD, 46), fill=(12, 82, 60))
        else:
            ft = font(F_HERO, 44); tw = int(ft.getlength('RANDOMLY RELEVANT')); p = Image.new('RGBA', (tw + 90, 96), (0, 0, 0, 0)); d = ImageDraw.Draw(p)
            d.rounded_rectangle([0, 0, tw + 89, 95], 48, fill=(14, 18, 40)); d.ellipse([24, 36, 48, 60], fill=self.T['acc']); d.text((64, 18), 'RANDOMLY RELEVANT', font=ft, fill='white')
        self.pill = p; self.badges = {}

    # ---------- pieces ----------
    def store_badge(self, deal):
        slug = deal.get('store', ''); k = slug
        if k in self.badges: return self.badges[k]
        lp = os.path.join(REPO, 'fastcut', 'assets', 'stores', slug + '.png')
        if os.path.exists(lp):
            lg = Image.open(lp).convert('RGBA'); lg.thumbnail((200, 56)); b = Image.new('RGBA', (lg.width + 36, 76), (0, 0, 0, 0))
            ImageDraw.Draw(b).rounded_rectangle([0, 0, b.width - 1, 75], 24, fill=(245, 245, 245)); b.alpha_composite(lg, (18, (76 - lg.height) // 2))
        else:
            txt = 'on ' + deal.get('store_name', slug.title()); f = font(F_BOLD, 32); b = Image.new('RGBA', (int(f.getlength(txt)) + 40, 64), (0, 0, 0, 0))
            ImageDraw.Draw(b).rounded_rectangle([0, 0, b.width - 1, 63], 22, fill=(245, 240, 228)); ImageDraw.Draw(b).text((20, 10), txt, font=f, fill=(60, 50, 40))
        self.badges[k] = b; return b
    def deal_card(self, deal, w=760, h=900, show_price=True):
        c = Image.new('RGBA', (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(c); d.rounded_rectangle([0, 0, w - 1, h - 1], 46, fill=(255, 255, 255, 255))
        im = get_img(deal['img']); ih = h - 300; ph = im.copy(); ph.thumbnail((w - 80, ih - 40), Image.LANCZOS); c.paste(ph, ((w - ph.width) // 2, 30 + (ih - 40 - ph.height) // 2))
        sb = self.store_badge(deal); c.alpha_composite(sb, (24, 24))
        f = font(F_BOLD, 44); lines = S.wrap_words(deal['name'].split(), f, w - 80)[:2]
        for i, l in enumerate(lines): d.text((40, ih + i * 56), ' '.join(l), font=f, fill=self.T['ink'])
        if show_price and w < 600:
            fp = font(F_HERO, 84); ps = rup(deal['price']); d.text((34, h - 118), ps, font=fp, fill=self.T['dark'])
            if deal.get('mrp'):
                fm = font(F_TXT, 32); ms = 'MRP ' + rup(deal['mrp']); d.text((36, h - 168), ms, font=fm, fill=(140, 140, 140))
                d.line([(36, h - 148), (36 + fm.getlength(ms), h - 148)], fill=(140, 140, 140), width=3)
                off = f"{round(100 * (deal['mrp'] - deal['price']) / deal['mrp'])}% OFF"; fo = font(F_BOLD, 30); ow = fo.getlength(off) + 30
                d.rounded_rectangle([w - 30 - ow, h - 104, w - 30, h - 54], 25, fill=self.T['acc']); d.text((w - 30 - ow + 15, h - 99), off, font=fo, fill='white')
        elif show_price:
            fp = font(F_HERO, 96); ps = rup(deal['price']); d.text((40, h - 130), ps, font=fp, fill=self.T['dark'])
            if deal.get('mrp'):
                fm = font(F_TXT, 40); ms = 'MRP ' + rup(deal['mrp']); x = 60 + fp.getlength(ps); d.text((x, h - 92), ms, font=fm, fill=(140, 140, 140))
                d.line([(x, h - 68), (x + fm.getlength(ms), h - 68)], fill=(140, 140, 140), width=3)
                off = f"{round(100 * (deal['mrp'] - deal['price']) / deal['mrp'])}% OFF"; fo = font(F_BOLD, 34); ow = fo.getlength(off) + 36
                d.rounded_rectangle([w - 40 - ow, h - 112, w - 40, h - 56], 28, fill=self.T['acc']); d.text((w - 40 - ow + 18, h - 106), off, font=fo, fill='white')
        return c
    def meter(self, im, spent, budget, y=1250):
        d = ImageDraw.Draw(im); x0, x1 = 90, W - 90; d.rounded_rectangle([x0, y, x1, y + 64], 32, fill=self.T['dark'])
        k = min(1, spent / budget);
        if k > 0: d.rounded_rectangle([x0 + 6, y + 6, x0 + 6 + (x1 - x0 - 12) * k, y + 58], 26, fill=self.T['acc'])
        f = font(F_BOLD, 40); s1 = f'Kharcha {rup(spent)}'; s2 = f'Bacha {rup(budget - spent)}'
        d.text((x0, y - 58), s1, font=f, fill='white'); d.text((x1 - f.getlength(s2), y - 58), s2, font=f, fill='white')
    def caption(self, im, text, u, dur, instant=False, y=1580):
        if not text: return
        f = font(F_BOLD, 56); words = text.split(); lines = S.wrap_words(words, f, 880); lh = 74; ch = 56 + lh * len(lines)
        k = 1 if instant else ease(u * dur / 0.25)
        card = Image.new('RGBA', (980, int(ch)), (0, 0, 0, 0)); d = ImageDraw.Draw(card)
        d.rounded_rectangle([0, 0, 979, ch - 1], 34, fill=self.T['cap'] + (248,)); d.rectangle([0, 16, 10, ch - 16], fill=self.T['acc'])
        spoken = (u * dur - LEAD) / max(0.1, dur - LEAD - PADT); nw = len(words); i = 0; inacc = False
        for li, line in enumerate(lines):
            x = (980 - f.getlength(' '.join(line).replace('*', ''))) / 2; yy = 26 + li * lh
            for w_ in line:
                st = w_.startswith('*'); en = w_.rstrip('?,.!:').endswith('*'); acc = inacc or st or en; inacc = (inacc or st) and not en
                ww = w_.replace('*', ''); said = i / nw <= spoken
                d.text((x, yy), ww, font=f, fill=self.T['capacc'] if acc else (self.T['ink'] if said else (160, 150, 140))); x += f.getlength(ww + ' '); i += 1
        paste_c(im, shadow(card.size, 34, 18, 60), W / 2, y + 6 + 30 * (1 - k)); paste_c(im, card, W / 2, y + 30 * (1 - k), 1, k)
    def bg(self):
        im = Image.new('RGB', (W, H), self.T['bg'])
        if self.b == 'dnd':
            d = ImageDraw.Draw(im)
            for i in range(-H, W, 140): d.line([(i, 0), (i + H, H)], fill=(36, 168, 126), width=40)  # soft diagonal stripes
        else:
            d = ImageDraw.Draw(im)
            for y in range(0, H, 64): d.line([(0, y), (W, y)], fill=(238, 232, 220), width=2)  # notebook lines
        return im
    def big(self, im, text, y, size=150, col=None, maxw=W - 100):
        d = ImageDraw.Draw(im); f = font(F_HERO, size)
        while f.getlength(text) > maxw: f = font(F_HERO, f.size - 6)
        d.text(((W - f.getlength(text)) / 2, y), text, font=f, fill=col or self.T['ink'])

    # ---------- scenes ----------
    def scene(self, sc, u, dur):
        t = u * dur; typ = sc['type']; T = self.T; im = self.bg(); d = ImageDraw.Draw(im)
        if typ == 'budget_hook':
            self.big(im, rup(sc['budget']), 360, 300, 'white'); self.big(im, 'CHALLENGE', 690, 160, T['acc'])
            f = font(F_BOLD, 54); s = 'Kitna saaman aa sakta hai?'; d.text(((W - f.getlength(s)) / 2, 900), s, font=f, fill='white')
            self.meter(im, 0, sc['budget'])
        elif typ == 'budget_item':
            k = ease(t / 0.35); c = self.deal_card(sc['deal'], 760, 860)
            paste_c(im, shadow(c.size, 46, 26, 110), W / 2, 700 + 10); paste_c(im, c, W / 2, 700 - 260 * (1 - k), 1, min(1, k * 2))
            kk = ease((t - 0.45) / 0.6); self.meter(im, sc['spent'] + sc['deal']['price'] * kk, sc['budget'], 1290)
        elif typ == 'budget_total':
            ds = sc['deals']; n = len(ds); tw = 300; cols = 3
            for i, dl in enumerate(ds):
                kk = ease((t - i * 0.12) / 0.3); th = Image.new('RGBA', (tw, tw), (0, 0, 0, 0)); ImageDraw.Draw(th).rounded_rectangle([0, 0, tw - 1, tw - 1], 30, fill='white')
                ph = get_img(dl['img']).copy(); ph.thumbnail((tw - 40, tw - 40)); th.paste(ph, ((tw - ph.width) // 2, (tw - ph.height) // 2))
                r, cc = divmod(i, cols); rown = min(cols, n - r * cols); x = W / 2 + (cc - (rown - 1) / 2) * (tw + 24); y = 380 + r * (tw + 24)
                paste_c(im, th, x, y, 0.6 + 0.4 * back(kk), min(1, kk * 2))
            spent = sum(int(round(x['price'])) for x in ds); mrp = sum(int(round(x['mrp'])) for x in ds if x.get('mrp'))
            y0 = 380 + math.ceil(n / cols) * (tw + 24) + 10; f = font(F_BOLD, 56)
            s1 = f'{n} cheezein = {rup(spent)}'; d.text(((W - f.getlength(s1)) / 2, y0), s1, font=f, fill='white')
            fm = font(F_TXT, 44); s2 = f'MRP total {rup(mrp)}'; d.text(((W - fm.getlength(s2)) / 2, y0 + 80), s2, font=fm, fill=(210, 240, 228))
            kk = (t - 0.9) / 0.3
            if kk > 0:
                st = Image.new('RGBA', (860, 200), (0, 0, 0, 0)); ImageDraw.Draw(st).rounded_rectangle([0, 0, 859, 199], 40, fill=T['acc'])
                fs = font(F_HERO, 120); s3 = f'BACHAT {rup(mrp - spent)}'
                while fs.getlength(s3) > 800: fs = font(F_HERO, fs.size - 6)
                ImageDraw.Draw(st).text(((860 - fs.getlength(s3)) / 2, 100 - fs.size * 0.62), s3, font=fs, fill='white')
                paste_c(im, st.rotate(-4, Image.BICUBIC, expand=True), W / 2, y0 + 270, 1.6 - 0.6 * back(kk) if kk < 1 else 1, min(1, kk * 3))
        elif typ in ('receipt_hook', 'receipt', 'receipt_total'):
            ds = sc['deals']; mrp = sum(int(round(x['mrp'])) for x in ds); paid = sum(int(round(x['price'])) for x in ds)
            if typ == 'receipt_hook':
                self.big(im, f'MRP {rup(mrp)}', 430, 170, 'white'); self.big(im, 'MAINE DIYE?', 660, 150, T['acc'])
                f = font(F_BOLD, 52); s = f'{len(ds)} cheezein · ek bill'; d.text(((W - f.getlength(s)) / 2, 880), s, font=f, fill='white')
            else:
                rw = 860; n = len(ds); rh = 330 + n * 150 + 260; r = Image.new('RGBA', (rw, rh), (0, 0, 0, 0)); rd = ImageDraw.Draw(r)
                rd.rectangle([0, 0, rw - 1, rh - 30], fill=(255, 255, 250))
                for x in range(0, rw, 40): rd.polygon([(x, rh - 30), (x + 20, rh - 4), (x + 40, rh - 30)], fill=(255, 255, 250))  # torn edge
                ic = dnd_icon(80); r.paste(ic, (40, 40), ic); rd.text((140, 48), 'DNDTricks BILL', font=font(F_HERO, 64), fill=T['ink'])
                rd.text((40, 150), self.s.get('credit', ''), font=font(F_TXT, 28), fill=(120, 120, 120))
                rd.line([(40, 210), (rw - 40, 210)], fill=(200, 200, 200), width=3)
                shown = n if typ == 'receipt_total' else min(n, int(t / max(0.4, (dur - 0.4) / n)) + 1)
                fn = font(F_TXT, 36); fp = font(F_BOLD, 44); fm = font(F_TXT, 30)
                for i, dl in enumerate(ds[:shown]):
                    y = 240 + i * 150; th = get_img(dl['img']).copy(); th.thumbnail((110, 110)); r.paste(th, (40, y))
                    rd.text((170, y + 4), S.wrap_words(dl['name'].split(), fn, 440)[0] and ' '.join(S.wrap_words(dl['name'].split(), fn, 440)[0]), font=fn, fill=T['ink'])
                    ms = rup(dl['mrp']); rd.text((170, y + 56), ms, font=fm, fill=(150, 150, 150)); rd.line([(170, y + 74), (170 + fm.getlength(ms), y + 74)], fill=(150, 150, 150), width=3)
                    ps = rup(dl['price']); rd.text((rw - 40 - fp.getlength(ps), y + 30), ps, font=fp, fill=T['dark'])
                y = 240 + n * 150 + 10; rd.line([(40, y), (rw - 40, y)], fill=(200, 200, 200), width=3)
                if typ == 'receipt_total' or shown == n:
                    fb = font(F_BOLD, 46); rd.text((40, y + 24), 'MRP total', font=fb, fill=(130, 130, 130)); s = rup(mrp); rd.text((rw - 40 - fb.getlength(s), y + 24), s, font=fb, fill=(130, 130, 130))
                    rd.text((40, y + 90), 'Paid', font=fb, fill=T['ink']); s = rup(paid); rd.text((rw - 40 - fb.getlength(s), y + 90), s, font=fb, fill=T['dark'])
                pr = ease(t / 0.5) if typ == 'receipt' else 1; vis = int(rh * pr)
                rr = r.crop((0, 0, rw, max(1, vis))); paste_c(im, shadow((rw, max(1, vis)), 10, 24, 90), W / 2, 250 + max(1, vis) / 2 + 10); im.paste(rr, ((W - rw) // 2, 250), rr)
                if typ == 'receipt_total':
                    kk = (t - 0.5) / 0.28
                    if kk > 0:
                        st = Image.new('RGBA', (760, 230), (0, 0, 0, 0)); sd = ImageDraw.Draw(st); sd.rounded_rectangle([8, 8, 752, 222], 30, outline=(220, 40, 40), width=14, fill=(255, 255, 255, 220))
                        fs = font(F_HERO, 110); s3 = f'SAVED {rup(mrp - paid)}'
                        while fs.getlength(s3) > 690: fs = font(F_HERO, fs.size - 6)
                        sd.text(((760 - fs.getlength(s3)) / 2, 115 - fs.size * 0.62), s3, font=fs, fill=(220, 40, 40))
                        paste_c(im, st.rotate(-10, Image.BICUBIC, expand=True), W / 2, 250 + rh * 0.55, 1.6 - 0.6 * back(kk) if kk < 1 else 1, min(1, kk * 3))
        elif typ == 'versus':
            a, b = sc['a'], sc['b']; reveal = t > dur * 0.55; k = ease(t / 0.35)
            for i, dl in enumerate((a, b)):
                c = self.deal_card(dl, 490, 820, show_price=reveal); x = W / 4 + 10 if i == 0 else 3 * W / 4 - 10
                paste_c(im, shadow(c.size, 46, 24, 100), x, 760 + 10); paste_c(im, c, x + (-1 if i == 0 else 1) * 300 * (1 - k), 760, 1, min(1, k * 2))
            vs = Image.new('RGBA', (180, 180), (0, 0, 0, 0)); ImageDraw.Draw(vs).ellipse([0, 0, 179, 179], fill=T['acc']); fv = font(F_HERO, 96)
            ImageDraw.Draw(vs).text((90 - fv.getlength('VS') / 2, 28), 'VS', font=fv, fill='white'); paste_c(im, vs, W / 2, 760, 0.7 + 0.3 * back((t - 0.3) / 0.3))
            self.big(im, 'KAUNSA LOGE?', 190, 130, 'white')
        elif typ == 'title':
            f = font(F_BOLD, 44); kk = sc.get('kicker', ''); d.rounded_rectangle([90, 420, 90 + f.getlength(kk) + 60, 500], 40, fill=T['dark']); d.text((120, 432), kk, font=f, fill='white')
            ft = font(F_HERO, 132); lines = S.wrap_words(sc['title'].split(), ft, W - 180); y = 560
            for i, l in enumerate(lines):
                s = ' '.join(l).replace('*', ''); d.text((90, y), s, font=ft, fill=T['ink'])
                if any('*' in w for w in l):
                    uk = ease((t - 0.3 - 0.15 * i) / 0.4); d.rectangle([90, y + ft.size + 8, 90 + ft.getlength(s) * uk, y + ft.size + 26], fill=T['acc'])
                y += ft.size + 40
        elif typ in ('quiz', 'reveal'):
            ft = font(F_BOLD, 64); lines = S.wrap_words(sc['q'].split(), ft, W - 180); y = 360
            for l in lines: d.text((90, y), ' '.join(l), font=ft, fill=T['ink']); y += 84
            y += 40; fo = font(F_BOLD, 52)
            for i, o in enumerate(sc['options']):
                yy = y + i * 190; k = ease((t - 0.2 - i * 0.12) / 0.3) if typ == 'quiz' else 1
                ok = typ == 'reveal' and i == sc['answer']; wrong = typ == 'reveal' and not ok
                fill = (37, 170, 90) if ok else ((235, 230, 222) if wrong else (255, 255, 255)); txtc = 'white' if ok else ((170, 165, 160) if wrong else T['ink'])
                bx = 90 + 400 * (1 - k)
                d.rounded_rectangle([bx, yy, bx + W - 180, yy + 150], 40, fill=fill, outline=T['dark'] if not (ok or wrong) else fill, width=4)
                d.ellipse([bx + 26, yy + 31, bx + 114, yy + 119], fill=T['acc'] if not wrong else (210, 205, 198)); L = 'ABC'[i]
                d.text((bx + 70 - font(F_HERO, 64).getlength(L) / 2, yy + 34), L, font=font(F_HERO, 64), fill='white')
                fo_ = fo
                while fo_.getlength(o) > W - 450 and fo_.size > 30: fo_ = font(F_BOLD, fo_.size - 2)
                d.text((bx + 150, yy + 75 - fo_.size * 0.62), o, font=fo_, fill=txtc)
                if ok: d.line([(bx + W - 280, yy + 78), (bx + W - 256, yy + 102), (bx + W - 214, yy + 52)], fill='white', width=12)
            if typ == 'quiz':  # 3-2-1 ring
                cx, cy, r = W / 2, y + 3 * 190 + 130, 90; p = min(1, max(0, (t - dur * 0.35) / (dur * 0.6)))
                d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(225, 218, 205), width=18); d.arc([cx - r, cy - r, cx + r, cy + r], -90, -90 + 360 * p, fill=T['acc'], width=18)
                n = str(max(1, 3 - int(p * 3))); fn = font(F_HERO, 110); d.text((cx - fn.getlength(n) / 2, cy - 70), n, font=fn, fill=T['ink'])
            elif sc.get('note'):
                fn = font(F_TXT, 44); yy = y + 3 * 190 + 30
                for l in S.wrap_words(sc['note'].split(), fn, W - 180): d.text((90, yy), ' '.join(l), font=fn, fill=T['ink']); yy += 58
        elif typ == 'fact':
            big = str(sc['big']); kk = ease(t / 0.6)
            if sc.get('count'):
                digits = ''.join(ch for ch in big if ch.isdigit())
                if digits: val = int(int(digits) * kk); big = big.replace(digits, f'{val:,}' if ',' in big else str(val), 1).replace(f'{int(digits):,}', f'{val:,}')
            self.big(im, big, 520, 300, T['acc']); fs = font(F_BOLD, 60); y = 900
            for l in S.wrap_words(sc.get('small', '').split(), fs, W - 180): s = ' '.join(l); d.text(((W - fs.getlength(s)) / 2, y), s, font=fs, fill=T['ink']); y += 78
        elif typ == 'timeline':
            ev = sc['events']; up = sc.get('upto', len(ev) - 1); x = 170; step = min(420, 860 / max(1, len(ev) - 1)) if len(ev) > 1 else 0; y0 = 820 - step * (len(ev) - 1) / 2
            d.line([(x, y0), (x, y0 + step * (len(ev) - 1))], fill=(210, 200, 185), width=10)
            for i, (yr, lab) in enumerate(ev):
                y = y0 + i * step; on = i <= up; cur = i == up; kk = ease((t - 0.2) / 0.4) if cur else 1
                if on and i > 0: d.line([(x, y0 + (i - 1) * step), (x, y0 + (i - 1) * step + step * (kk if cur else 1))], fill=T['acc'], width=10)
                r = 34 if cur else 24; d.ellipse([x - r, y - r, x + r, y + r], fill=T['acc'] if on else (220, 212, 200))
                fy = font(F_HERO, 96 if cur else 64); d.text((x + 70, y - fy.size * 0.62), str(yr), font=fy, fill=T['ink'] if on else (190, 182, 170))
                if on:
                    fl = font(F_TXT, 44 if cur else 36); ly = y + fy.size * 0.45 + 12
                    for l in S.wrap_words(lab.split(), fl, W - x - 160)[:2]: d.text((x + 74, ly), ' '.join(l), font=fl, fill=T['ink'] if cur else (110, 104, 96)); ly += fl.size + 8
        elif typ == 'compare':
            items = sc['items']; mx = max(float(v) for _, v, _ in items); y = 420; kk = ease((t - 0.2) / 0.8)
            for i, (lab, v, unit) in enumerate(items):
                fl = font(F_BOLD, 48); d.text((90, y), lab, font=fl, fill=T['ink']); bw = (W - 180) * float(v) / mx * kk
                d.rounded_rectangle([90, y + 70, 90 + max(40, bw), y + 170], 30, fill=T['acc'] if i == len(items) - 1 else T['dark'])
                val = f'{int(float(v) * kk):,} {unit}'; fv = font(F_HERO, 72)
                tx = 90 + max(40, bw) + 20
                if tx + fv.getlength(val) > W - 40: d.text((90 + max(40, bw) - fv.getlength(val) - 24, y + 78), val, font=fv, fill='white')
                else: d.text((tx, y + 78), val, font=fv, fill=T['ink'])
                y += 280
        elif typ == 'source':
            c = Image.new('RGBA', (900, 420), (0, 0, 0, 0)); cd = ImageDraw.Draw(c); cd.rounded_rectangle([0, 0, 899, 419], 40, fill=(255, 255, 255, 255), outline=(225, 218, 205), width=4)
            cd.text((50, 40), 'SOURCE', font=font(F_HERO, 64), fill=T['acc']); fs = font(F_TXT, 40); yy = 140
            for l in S.wrap_words(sc['text'].split(), fs, 800)[:5]: cd.text((50, yy), ' '.join(l), font=fs, fill=T['ink']); yy += 54
            paste_c(im, shadow(c.size, 40, 24, 60), W / 2, 760 + 10); paste_c(im, c, W / 2, 760 + 60 * (1 - ease(t / 0.3)))
        elif typ in offers.TYPES: offers.draw(self, im, sc, t, dur)
        elif typ == 'end':
            if self.b == 'dnd':
                im = Image.new('RGB', (W, H), T['bg']); d = ImageDraw.Draw(im); ic = dnd_icon(320); paste_c(im, ic, W / 2, 560, 0.7 + 0.3 * back(t / 0.4))
                d.text(((W - font(F_BOLD, 96).getlength('DNDTricks')) / 2, 760), 'DNDTricks', font=font(F_BOLD, 96), fill='white')
                fl = font(F_HERO, 120); s = 'dndtricks.com'; d.rounded_rectangle([110, 920, W - 110, 1090], 50, fill='white'); d.text(((W - fl.getlength(s)) / 2, 932), s, font=fl, fill=T['dark'])
                f4 = font(F_BOLD, 46); s4 = sc.get('tag', 'Link in bio · Roz naye deals'); d.text(((W - f4.getlength(s4)) / 2, 1140), s4, font=f4, fill='white')
            else:
                self.big(im, 'RANDOM...', 560, 190, T['ink']); self.big(im, 'YA RELEVANT?', 770, 170, T['acc'])
                f4 = font(F_BOLD, 50); s4 = 'Follow @randomleerelevant'; d.text(((W - f4.getlength(s4)) / 2, 1030), s4, font=f4, fill=T['ink'])
        else: raise SystemExit('unknown scene ' + typ)
        if typ != 'end' or self.b == 'rr': paste_c(im, self.pill, W / 2, 130)
        if self.s.get('credit') and self.b == 'dnd' and (typ.startswith(('budget', 'versus')) or typ in offers.TYPES):
            fc = font(F_TXT, 28); ImageDraw.Draw(im).text(((W - fc.getlength(self.s['credit'])) / 2, 1860), self.s['credit'], font=fc, fill=(220, 245, 236))
        self.caption(im, sc.get('cap', ''), u, dur, instant=(sc is self.s['scenes'][0]))
        return im

def main():
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; spec = json.load(open(a[0])); out = a[1]
    if '--print-vo' in sys.argv:
        for sc in spec['scenes']: print(sc.get('vo', ''))
        return
    base = os.path.dirname(os.path.abspath(a[0])); ad = spec['audio_dir'] if os.path.isabs(spec['audio_dir']) else os.path.join(base, spec['audio_dir'])
    os.makedirs(ad, exist_ok=True); C = Cards(spec); scs = spec['scenes']; vo = []; durs = []; cli = None
    for i, sc in enumerate(scs):
        ap = os.path.join(ad, f'b{i + 1:02d}.mp3')
        if not os.path.exists(ap) and not '--stills' in sys.argv:
            key = os.environ.get('AIAWAAZ_KEY', '').strip()
            if not (sc.get('vo') and key): raise SystemExit(f'missing {ap} (scene needs "vo" + AIAWAAZ_KEY, or put the mp3 there)')
            if cli is None:
                sys.path.insert(0, os.path.join(REPO, 'generator')); import voice as gv
                gv.AIAWAAZ_MODEL = 'v2'; cli = gv._AiAwaaz(key); cli.start()
            cli.speak(' '.join(sc['vo'].split()), ap + '.part', voice=spec['voice'], title=f"{spec.get('brand')} cards reel", speed=spec.get('speed', 1.05)); os.replace(ap + '.part', ap)
        v = wav_of(ap) if os.path.exists(ap) else np.zeros(int(SR * max(1.5, len(sc.get('vo', '')) / 14)), np.float32)
        vo.append(v); durs.append(LEAD + len(v) / SR + PADT + (0.8 if sc['type'] == 'end' else 0) + (0.9 if sc['type'] in ('receipt_total', 'budget_total') else 0))
    starts = np.cumsum([0] + durs[:-1]); total = sum(durs)
    def frame(t):
        i = int(np.searchsorted(starts, t, side='right') - 1); i = max(0, min(i, len(scs) - 1)); u = (t - starts[i]) / durs[i]; im = C.scene(scs[i], u, durs[i])
        if i > 0 and t - starts[i] < SLIDE:
            k = ease((t - starts[i]) / SLIDE); prev = C.scene(scs[i - 1], 1.0, durs[i - 1]); cv = Image.new('RGB', (W, H))
            cv.paste(prev, (0, int(-H * 0.25 * k))); im2 = im.copy(); cv.paste(im2, (0, int(H * (1 - k)))); im = cv   # vertical push (spotlight slides sideways)
        return im
    if '--stills' in sys.argv:
        ts = [s + d * 0.85 for s, d in zip(starts, durs)]; th = [frame(t).resize((270, 480)) for t in ts]
        sheet = Image.new('RGB', (270 * min(8, len(th)), 480 * math.ceil(len(th) / 8)))
        for i, x in enumerate(th): sheet.paste(x, ((i % 8) * 270, (i // 8) * 480))
        sheet.save(out + '.stills.png'); print('stills', out + '.stills.png'); return
    n = int(total * SR); bed = np.zeros(n, np.float32); fx = np.zeros(n, np.float32); voice = np.zeros(n, np.float32); duck = np.ones(n, np.float32)
    bpm = 108 if spec.get('brand') == 'dnd' else 92; beat = 60 / bpm; rng = np.random.default_rng(5)
    roots = [(110, 165, 220), (98, 147, 196), (131, 196, 262), (123, 185, 247)]
    for k in range(int(total / beat) + 1):
        s0 = int(k * beat * SR); L = min(int(0.3 * SR), n - s0)
        if L <= 0: break
        sg = np.arange(L) / SR
        if k % 2 == 0: bed[s0:s0 + L] += 0.28 * np.sin(2 * np.pi * (48 + 80 * np.exp(-sg * 24)) * sg) * np.exp(-sg * 9)
        else: bed[s0:s0 + L] += 0.07 * rng.standard_normal(L) * np.exp(-sg * 28)
        ch = roots[(k // 8) % 4]; L2 = min(int(beat * 0.9 * SR), n - s0); sg2 = np.arange(L2) / SR
        bed[s0:s0 + L2] += sum(0.018 * np.sign(np.sin(2 * np.pi * f * sg2)) for f in ch) * np.exp(-sg2 * 3) * (0.6 if spec.get('brand') == 'rr' else 1)
    for i, st in enumerate(starts):
        s0 = int((st + LEAD) * SR); v = vo[i][: n - s0]; voice[s0:s0 + len(v)] += v; duck[s0:s0 + len(v)] = 0.38
        if i > 0:
            s1 = int(st * SR); L = min(int(0.25 * SR), n - s1); sg = np.arange(L) / SR; wn = np.convolve(rng.standard_normal(L), np.ones(10) / 10, 'same'); fx[s1:s1 + L] += 0.16 * wn * np.sin(np.pi * sg / 0.25)
        ty = scs[i]['type']
        if ty in ('budget_item', 'reveal', 'budget_total', 'receipt_total', 'versus', 'coupon', 'cc', 'cc_vs'):
            at = {'budget_item': 0.5, 'reveal': 0.1, 'budget_total': 0.9, 'receipt_total': 0.5, 'versus': durs[i] * 0.55}.get(ty, 0.35)
            s1 = int((st + at) * SR); L = min(int(0.6 * SR), n - s1); sg = np.arange(L) / SR
            fx[s1:s1 + L] += 0.15 * (np.sin(2 * np.pi * 1318 * sg) + np.sin(2 * np.pi * 1976 * sg * (sg > 0.08))) * np.exp(-sg * 6)
        if ty == 'quiz':
            for j in range(3):
                s1 = int((st + durs[i] * (0.35 + 0.2 * j)) * SR); L = min(int(0.08 * SR), n - s1); sg = np.arange(L) / SR; fx[s1:s1 + L] += 0.25 * np.sin(2 * np.pi * 880 * sg) * np.exp(-sg * 40)
    duck = np.convolve(duck, np.ones(2400) / 2400, 'same'); mix = bed * duck + fx + voice * 1.05; mix = np.clip(mix / max(1.0, np.abs(mix).max() / 0.95), -1, 1)
    wp = out + '.wav'
    with wave.open(wp, 'wb') as f: f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR); f.writeframes((mix * 32767).astype(np.int16).tobytes())
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', wp, '-c:v', 'libx264', '-preset', 'veryfast',
                          '-crf', '20', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    for i in range(int(total * FPS)): p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close(); p.wait(); os.remove(wp); print(f'duration {total:.2f}'); print('thumbnail_ms 500')

if __name__ == '__main__': main()

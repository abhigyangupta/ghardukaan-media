#!/usr/bin/env python3
"""spotlight: GharDukaan "real seller spotlight" reel (new format, 20 Dec 2026).

Shows a REAL GharDukaan shop (with the seller's permission): their real logo, banner and product photos with real
prices from the database, a mini storefront card with their shop link, then what GharDukaan does for them
(order on WhatsApp, payment straight to their UPI, 0% commission) and the GharDukaan end card with the real logo.
Different look from fastcut: cream caption card with karaoke words, slide transitions, price stickers, logo pill.

Usage: python3 spotlight.py spec.json out.mp4 [--stills] [--print-vo]
  Voice: audio_dir/b01.mp3, b02.mp3 ... one per scene. A missing file is made with AI Awaaz v2 from the scene's "vo"
  (Devanagari line, one optional tag like [curious]) when AIAWAAZ_KEY is set; spec "voice" (default Tara) and "speed" (1.05).
  See spotlight/README.md for the formats and the rules.
Spec:
{
  "seller": {"name": "KSR Bedsheetz", "slug": "ksr-bedsheetz", "city": "Jaipur, Rajasthan",
             "logo": "seller-photos/.../logo.jpg", "banner": "seller-photos/.../banner.jpg",
             "navy": [30,52,96], "gold": [226,170,40]},          # seller colours (from their logo)
  "audio_dir": "folder with b01.mp3 ... (one per scene, in order)",
  "scenes": [
    {"type": "hook", "cap": "Jaipur ki ye *bedsheet dukaan*..."},
    {"type": "product", "img": "...jpg", "price": "₹650", "cap": "..."},
    {"type": "storefront", "products": [["img", "name", "₹650"], ...], "cap": "..."},
    {"type": "whatsapp", "order": "Block-print King bedsheet", "price": "₹650", "cap": "..."},
    {"type": "upi", "price": "₹650", "cap": "..."},
    {"type": "zero", "cap": "..."},
    {"type": "end", "cap": ""}
  ]
}
"""
import sys, os, json, subprocess, math, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps, ImageEnhance

HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(HERE)
sys.path.insert(0, HERE); import phone as PH
FD = os.path.join(REPO, 'fastcut', 'fonts')
F_HERO = os.path.join(FD, 'Anton-Regular.ttf'); F_BOLD = os.path.join(FD, 'Poppins-Bold.ttf'); F_TXT = os.path.join(FD, 'Inter-SemiBold.otf')
W, H, FPS, SR = 1080, 1920, 30, 48000
GD_ORANGE, GD_DEEP, CREAM, INK = (255, 120, 40), (158, 61, 0), (255, 248, 238), (40, 28, 20)
GD_ICON = os.path.join(REPO, 'collab-reels', 'pankhuri-creations', 'gd-icon.png')
LEAD, PADT, SLIDE = 0.15, 0.30, 0.28

_fc = {}
def font(p, s):
    if (p, s) not in _fc: _fc[(p, s)] = ImageFont.truetype(p, s)
    return _fc[(p, s)]
def ease(x): x = min(1, max(0, x)); return 1 - (1 - x) ** 3
def back(x): x = min(1, max(0, x)); c = 1.8; return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2
def rp(p): return p if os.path.isabs(p) else os.path.join(REPO, p)
_lc = {}
def load(p):
    if p not in _lc: _lc[p] = ImageEnhance.Color(ImageOps.exif_transpose(Image.open(rp(p))).convert('RGB')).enhance(1.06)
    return _lc[p]
def circle(im, d):
    im = im.resize((d, d), Image.LANCZOS).convert('RGBA'); m = Image.new('L', (d, d), 0); ImageDraw.Draw(m).ellipse([0, 0, d - 1, d - 1], fill=255); im.putalpha(m); return im
def rounded(im, size, r):
    im = ImageOps.fit(im, size, Image.LANCZOS).convert('RGBA'); m = Image.new('L', size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, size[0] - 1, size[1] - 1], r, fill=255); im.putalpha(m); return im
def shadow(size, r, blur=28, alpha=90):
    s = Image.new('RGBA', (size[0] + 120, size[1] + 120), (0, 0, 0, 0)); ImageDraw.Draw(s).rounded_rectangle([60, 70, 60 + size[0], 70 + size[1]], r, fill=(0, 0, 0, alpha))
    return s.filter(ImageFilter.GaussianBlur(blur))
def paste_c(base, im, cx, cy, s=1.0, a=1.0):
    if s != 1.0: im = im.resize((max(1, int(im.width * s)), max(1, int(im.height * s))), Image.BICUBIC)
    if a < 1: im = im.copy(); im.putalpha(im.getchannel('A').point(lambda p: int(p * a)))
    base.paste(im, (int(cx - im.width / 2), int(cy - im.height / 2)), im)

def wrap_words(words, f, maxw):
    lines, line = [], []
    for w in words:
        t = ' '.join(x for x, _ in line + [(w, 0)]).replace('*', '')
        if f.getlength(t) <= maxw or not line: line.append((w, 0))
        else: lines.append(line); line = [(w, 0)]
    lines.append(line); return [[w for w, _ in l] for l in lines]

class Reel:
    def __init__(self, spec):
        self.s = spec; sel = spec['seller']; self.sel = sel
        self.navy = tuple(sel.get('navy', (30, 52, 96))); self.gold = tuple(sel.get('gold', (226, 170, 40)))
        self.logo = load(sel['logo']); self.gd = Image.open(GD_ICON).convert('RGBA')
        if sel.get('banner'):
            ban = load(sel['banner']); self.pattern = ban.crop((0, 0, int(ban.height * 1.2), ban.height))  # left strip: print only, no text box
        else: self.pattern = Image.new('RGB', (540, 450), self.navy)
        for k_, v_ in dict(font=font, load=load, circle=circle, rounded=rounded, F_BOLD=F_BOLD, F_TXT=F_TXT, F_HERO=F_HERO, gd=self.gd).items(): setattr(PH.Ctx, k_, staticmethod(v_) if callable(v_) and k_ != 'gd' else v_)
        # pill: GD icon x seller logo
        p = Image.new('RGBA', (330, 120), (0, 0, 0, 0)); d = ImageDraw.Draw(p); d.rounded_rectangle([0, 0, 329, 119], 60, fill=(255, 255, 255, 235))
        p.paste(circle(Image.alpha_composite(Image.new('RGBA', self.gd.size, CREAM + (255,)), self.gd).convert('RGB'), 92), (22, 14), circle(Image.alpha_composite(Image.new('RGBA', self.gd.size, CREAM + (255,)), self.gd).convert('RGB'), 92))
        d.text((148, 26), '×', font=font(F_BOLD, 48), fill=(120, 110, 100)); lg = circle(self.logo, 92); p.paste(lg, (216, 14), lg); self.pill = p
        if spec.get('pill') == 'gd':
            p = Image.new('RGBA', (450, 120), (0, 0, 0, 0)); d = ImageDraw.Draw(p); d.rounded_rectangle([0, 0, 449, 119], 60, fill=(255, 255, 255, 235))
            g = self.gd.resize((84, 84), Image.LANCZOS); p.paste(g, (26, 18), g); d.text((126, 30), 'GharDukaan', font=font(F_BOLD, 44), fill=GD_DEEP); self.pill = p
        self.bgcache = {}

    # ---------- shared pieces ----------
    def pattern_bg(self, u, dark=0.45, tint=None):
        k = ('pat', dark, tint)
        if k not in self.bgcache:
            t = self.pattern.resize((int(self.pattern.width * 2400 / self.pattern.height), 2400), Image.LANCZOS)
            big = Image.new('RGB', (W + 600, 2400)); x = 0
            while x < big.width: big.paste(t, (x, 0)); x += t.width
            ov = Image.new('RGB', big.size, tint or self.navy); self.bgcache[k] = Image.blend(big, ov, dark)
        b = self.bgcache[k]; ox = int(80 + 120 * u); oy = int(120 + 160 * u)
        return b.crop((ox, oy, ox + W, oy + H))
    def photo_bg(self, img, u, kb=1):
        k = ('ph', id(img))
        if k not in self.bgcache:
            cov = ImageOps.fit(img, (W, H)).filter(ImageFilter.GaussianBlur(40)); cov = Image.blend(cov, Image.new('RGB', (W, H), (20, 14, 10)), 0.35)
            fw = 980; fh = int(img.height * fw / img.width)
            if fh > 1350: fh = 1350; fw = int(img.width * fh / img.height)
            self.bgcache[k] = (cov, rounded(img, (fw, fh), 40), shadow((fw, fh), 40))
        cov, ph, sh = self.bgcache[k]; im = cov.copy(); s = 1.0 + 0.06 * u * kb
        paste_c(im, sh, W / 2, 820 + 10, s); paste_c(im, ph, W / 2, 820, s); return im
    def caption(self, im, text, u, dur, instant=False):
        if not text: return
        f = font(F_BOLD, 58); words = text.split(); lines = wrap_words(words, f, 880)
        lh = 76; ch = 60 + lh * len(lines); cy0 = 1540 - ch / 2; k = 1 if instant else ease(u * dur / 0.3)
        card = Image.new('RGBA', (980, int(ch)), (0, 0, 0, 0)); d = ImageDraw.Draw(card)
        d.rounded_rectangle([0, 0, 979, ch - 1], 36, fill=CREAM + (245,)); d.rectangle([0, 18, 10, ch - 18], fill=GD_ORANGE)
        spoken = (u * dur - LEAD) / max(0.1, dur - LEAD - PADT); nw = len(words); i = 0; inacc = False
        for li, line in enumerate(lines):
            x = (980 - f.getlength(' '.join(line).replace('*', ''))) / 2; y = 28 + li * lh
            for w in line:
                st = w.startswith('*'); acc = inacc or st or w.rstrip('?,.!').endswith('*')
                inacc = (inacc or st) and not w.rstrip('?,.!').endswith('*'); ww = w.replace('*', ''); said = i / nw <= spoken
                col = GD_DEEP if acc else (INK if said else (150, 135, 120))
                d.text((x, y), ww, font=f, fill=col); x += f.getlength(ww + ' '); i += 1
        sh = shadow(card.size, 36, 20, 70); paste_c(im, sh, W / 2, cy0 + ch / 2 + 40 * (1 - k) + 6); paste_c(im, card, W / 2, cy0 + ch / 2 + 40 * (1 - k), 1, k)
    def sticker(self, im, txt, cx, cy, k, rot=-10):
        st = Image.new('RGBA', (330, 330), (0, 0, 0, 0)); d = ImageDraw.Draw(st)
        d.ellipse([6, 6, 324, 324], fill=self.gold); d.ellipse([22, 22, 308, 308], outline=(255, 255, 255), width=5)
        f = font(F_HERO, 120)
        while f.getlength(txt) > 260: f = font(F_HERO, f.size - 6)
        d.text(((330 - f.getlength(txt)) / 2, 165 - f.size * 0.62), txt, font=f, fill=self.navy)
        st = st.rotate(rot, Image.BICUBIC); s = 1.8 - 0.8 * back(k) if k < 1 else 1.0
        if k > 0: paste_c(im, st, cx, cy, s, min(1, k * 3))
    def notif(self, im, title, body, k, y=1080, icon_col=(37, 170, 90), icon='chat'):
        c = Image.new('RGBA', (920, 210), (0, 0, 0, 0)); d = ImageDraw.Draw(c); d.rounded_rectangle([0, 0, 919, 209], 40, fill=(255, 255, 255, 250))
        d.ellipse([34, 45, 154, 165], fill=icon_col)
        if icon == 'chat':
            d.rounded_rectangle([62, 74, 126, 122], 16, fill='white'); d.polygon([(72, 118), (66, 140), (92, 120)], fill='white')
        else:
            fr = font(F_HERO, 82); d.text((94 - fr.getlength('₹') / 2, 52), '₹', font=fr, fill='white')
        d.text((184, 42), title, font=font(F_BOLD, 46), fill=INK); d.text((184, 112), body, font=font(F_TXT, 40), fill=(100, 90, 80))
        paste_c(im, shadow(c.size, 40, 24, 80), W / 2, y + 8 - 260 * (1 - ease(k))); paste_c(im, c, W / 2, y - 260 * (1 - ease(k)), 1, min(1, k * 2))

    # ---------- scenes ----------
    def scene(self, sc, u, dur):
        t = u * dur; typ = sc['type']
        if typ == 'hook':
            im = self.pattern_bg(u, 0.5)
            lg = circle(self.logo, 520); k = max(0.7, ease(t / 0.45))
            paste_c(im, shadow((520, 520), 260, 30, 120), W / 2, 760 + 20); paste_c(im, lg, W / 2, 760, 0.6 + 0.4 * back(t / 0.45), k)
            f = font(F_HERO, 84); tag = self.sel.get('city', '').split(',')[0].upper() + ' · GHAR SE ONLINE'
            d = ImageDraw.Draw(im); d.text(((W - f.getlength(tag)) / 2, 1080), tag, font=f, fill=(255, 255, 255))
        elif typ == 'product':
            im = self.photo_bg(load(sc['img']) if 'img_obj' not in sc else sc['img_obj'], u)
            self.sticker(im, sc['price'], 820, 1220, (t - 0.55) / 0.3)
        elif typ == 'storefront':
            im = self.pattern_bg(u, 0.62); k = ease(t / 0.4)
            cw, chh = 900, 1060; card = Image.new('RGBA', (cw, chh), (0, 0, 0, 0)); d = ImageDraw.Draw(card)
            d.rounded_rectangle([0, 0, cw - 1, chh - 1], 46, fill=(255, 255, 255, 255))
            bn = rounded(load(self.sel['banner']), (cw - 40, 200), 30); card.paste(bn, (20, 20), bn)
            lg = circle(self.logo, 150); d.ellipse([40, 150, 200, 310], fill='white'); card.paste(lg, (45, 155), lg)
            d.text((220, 230), self.sel['name'], font=font(F_BOLD, 50), fill=INK); d.text((222, 292), self.sel.get('city', ''), font=font(F_TXT, 32), fill=(120, 110, 100))
            link = f"{self.sel['slug']}.ghardukaan.shop"; fl = font(F_TXT, 34)
            d.rounded_rectangle([40, 350, cw - 40, 420], 35, fill=(255, 238, 222)); d.text(((cw - fl.getlength(link)) / 2, 364), link, font=fl, fill=GD_DEEP)
            prods = sc['products']; tw = (cw - 40 * 2 - 30) // 2
            for i, (pimg, nm, pr) in enumerate(prods[:2]):
                x = 40 + i * (tw + 30); th = rounded(load(pimg), (tw, 400), 26); card.paste(th, (x, 450), th)
                nmf = font(F_TXT, 30); nml = nm if nmf.getlength(nm) < tw else nm[:int(len(nm) * tw / nmf.getlength(nm)) - 2] + '…'
                d.text((x + 4, 864), nml, font=nmf, fill=INK); d.text((x + 4, 904), pr, font=font(F_BOLD, 40), fill=GD_DEEP)
            d.rounded_rectangle([40, 975, cw - 40, 1040], 32, fill=(37, 170, 90)); fb = font(F_BOLD, 36)
            d.text(((cw - fb.getlength('Order on WhatsApp')) / 2, 986), 'Order on WhatsApp', font=fb, fill='white')
            cy = 820 + 120 * (1 - k); paste_c(im, shadow((cw, chh), 46, 30, 120), W / 2, cy + 10); paste_c(im, card, W / 2, cy, 1, k)
            tap = (t - 2.2) / 0.5  # finger tap on the first product
            if 0 < tap < 1.4:
                d2 = ImageDraw.Draw(im, 'RGBA'); cx, cyy = W / 2 - 220, cy - 530 + 650; r = 40 + 60 * min(1, tap)
                d2.ellipse([cx - r, cyy - r, cx + r, cyy + r], fill=(255, 255, 255, int(150 * max(0, 1 - tap))), outline=(255, 255, 255, 220), width=6)
        elif typ == 'whatsapp':
            im = Image.new('RGB', (W, H), GD_ORANGE); d = ImageDraw.Draw(im)
            f = font(F_HERO, 150); y = 430
            for l in ['ORDER SEEDHA', 'WHATSAPP PE']: d.text(((W - f.getlength(l)) / 2, y), l, font=f, fill='white'); y += 170
            self.notif(im, 'New order · ' + sc['price'], sc['order'], (t - 0.35) / 0.35)
        elif typ == 'upi':
            im = Image.new('RGB', (W, H), self.navy); d = ImageDraw.Draw(im)
            f = font(F_HERO, 150); y = 430
            for l in ['PAISA SEEDHA', 'UPI MEIN']:
                ff = f
                while ff.getlength(l) > W - 80: ff = font(F_HERO, ff.size - 6)
                d.text(((W - ff.getlength(l)) / 2, y), l, font=ff, fill=self.gold if 'UPI' in l else (255, 255, 255)); y += 170
            self.notif(im, sc['price'] + ' received', 'Paid via UPI · to ' + self.sel['name'], (t - 0.3) / 0.35, icon_col=(30, 140, 230), icon='rupee')
        elif typ == 'zero':
            im = Image.new('RGB', (W, H), CREAM); d = ImageDraw.Draw(im)
            f = font(F_HERO, 130); d.text(((W - f.getlength('COMMISSION')) / 2, 470), 'COMMISSION', font=f, fill=INK)
            k = (t - 0.75) / 0.25
            if k > 0:
                z = Image.new('RGBA', (900, 640), (0, 0, 0, 0)); fz = font(F_HERO, 560); dz = ImageDraw.Draw(z)
                dz.text(((900 - fz.getlength('₹0')) / 2, -40), '₹0', font=fz, fill=GD_ORANGE)
                sx = 6 * math.sin(t * 60) * max(0, 1 - (t - 0.75) / 0.4)
                paste_c(im, z, W / 2 + sx, 1000, 2.0 - back(k) if k < 1 else 1.0, min(1, k * 3))
                rng = np.random.default_rng(3)
                for _ in range(40):  # confetti
                    a = rng.uniform(0, 2 * np.pi); v = rng.uniform(300, 900); tt = min(1.2, t - 0.75)
                    x = W / 2 + math.cos(a) * v * tt; y = 1000 + math.sin(a) * v * tt + 900 * tt * tt
                    c = [GD_ORANGE, self.gold, self.navy][_ % 3]; d.rectangle([x - 9, y - 9, x + 9, y + 9], fill=c)
        elif typ == 'phone':
            bgk = sc.get('bg', 'pattern')
            if bgk == 'pattern': im = self.pattern_bg(u, 0.62)
            elif bgk == 'grey': im = Image.new('RGB', (W, H), (70, 70, 76))
            elif bgk == 'navy': im = Image.new('RGB', (W, H), self.navy)
            else: im = Image.new('RGB', (W, H), GD_ORANGE)
            kw = {k_: v_ for k_, v_ in sc.items() if k_ not in ('type', 'screen', 'cap', 'bg', 'tag', 'vo', 'enter')}
            scr = PH.SCREENS[sc['screen']](self.sel, t, dur, **kw); fr = PH.phone_frame(scr); sc_ = 0.86
            k = ease(t / 0.35) if sc.get('enter') else 1
            paste_c(im, shadow((int(fr.width * sc_), int(fr.height * sc_)), 64, 30, 120), W / 2, 880 + 10); paste_c(im, fr, W / 2, 880 + 80 * (1 - k), sc_)
            if sc.get('tag'):
                tg = sc['tag']; ft = font(F_HERO, 64); tw = ft.getlength(tg) + 60; col = (220, 40, 40) if tg in ('PEHLE', 'BEFORE') else (37, 170, 90) if tg in ('AB', 'AFTER') else GD_DEEP
                tim = Image.new('RGBA', (int(tw), 100), (0, 0, 0, 0)); ImageDraw.Draw(tim).rounded_rectangle([0, 0, tw - 1, 99], 24, fill=col); ImageDraw.Draw(tim).text((30, 8), tg, font=ft, fill='white')
                paste_c(im, tim.rotate(-6, Image.BICUBIC, expand=True), 210, 300)
        elif typ == 'split':
            im = Image.new('RGB', (W, H)); d = ImageDraw.Draw(im); d.rectangle([0, 0, W / 2, H], fill=(70, 70, 76)); d.rectangle([W / 2, 0, W, H], fill=GD_ORANGE)
            L = PH.phone_frame(PH.SCREENS[sc['left']['screen']](self.sel, t + 2, 3, **{k_: v_ for k_, v_ in sc['left'].items() if k_ != 'screen'}))
            Rr = PH.phone_frame(PH.SCREENS[sc['right']['screen']](self.sel, t, 3, **{k_: v_ for k_, v_ in sc['right'].items() if k_ != 'screen'}))
            paste_c(im, L, W / 4, 900, 0.62); paste_c(im, Rr, 3 * W / 4, 900, 0.62)
            ft = font(F_HERO, 120)
            for txt, cx in (('PEHLE', W / 4), ('AB', 3 * W / 4)): d.text((cx - ft.getlength(txt) / 2, 250), txt, font=ft, fill='white')
        elif typ == 'end':
            im = Image.new('RGB', (W, H), GD_ORANGE); d = ImageDraw.Draw(im); k = ease(t / 0.4)
            ic = Image.new('RGBA', (360, 360), (0, 0, 0, 0)); di = ImageDraw.Draw(ic); di.rounded_rectangle([0, 0, 359, 359], 80, fill=CREAM)
            g = self.gd.resize((270, 270), Image.LANCZOS); ic.paste(g, (45, 45), g); paste_c(im, ic, W / 2, 560, 0.7 + 0.3 * back(t / 0.4), k)
            f1 = font(F_BOLD, 96); d.text(((W - f1.getlength('GharDukaan')) / 2, 790), 'GharDukaan', font=f1, fill='white')
            f2 = font(F_TXT, 48); s2 = 'Apni Dukaan. Apne Phone Se.'; d.text(((W - f2.getlength(s2)) / 2, 920), s2, font=f2, fill=(255, 236, 220))
            fl = font(F_HERO, 110); s3 = 'ghardukaan.shop'; d.rounded_rectangle([90, 1040, W - 90, 1200], 50, fill='white'); d.text(((W - fl.getlength(s3)) / 2, 1048), s3, font=fl, fill=GD_DEEP)
            f4 = font(F_BOLD, 46); s4 = 'Free setup · WhatsApp 78926 10562'; d.text(((W - f4.getlength(s4)) / 2, 1260), s4, font=f4, fill='white')
            f5 = font(F_TXT, 32); s5 = self.s.get('feature_line') or f"Featured: {self.sel['name']}, {self.sel.get('city', '')} · real GharDukaan shop"; d.text(((W - f5.getlength(s5)) / 2, 1700), s5, font=f5, fill=(255, 226, 205))
        else: raise SystemExit('unknown scene ' + typ)
        if typ not in ('end',): paste_c(im, self.pill, W / 2, 150)
        self.caption(im, sc.get('cap', ''), u, dur, instant=typ == 'hook')
        return im

def wav_of(p):
    out = p + '.w.wav'
    if not os.path.exists(out):
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', p, '-af', 'silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse',
                        '-ac', '1', '-ar', str(SR), out], check=True)
    with wave.open(out) as f: return np.frombuffer(f.readframes(f.getnframes()), np.int16).astype(np.float32) / 32768

def main():
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; spec = json.load(open(a[0])); out = a[1]
    base = os.path.dirname(os.path.abspath(a[0])); ad = spec['audio_dir'] if os.path.isabs(spec['audio_dir']) else os.path.join(base, spec['audio_dir'])
    R = Reel(spec); scs = spec['scenes']; vo = []; durs = []
    if '--print-vo' in sys.argv:
        for sc in scs: print(sc.get('vo', ''))
        return
    os.makedirs(ad, exist_ok=True); cli = None
    for i, sc in enumerate(scs):
        ap = os.path.join(ad, f'b{i + 1:02d}.mp3')
        if not os.path.exists(ap):  # make the line with AI Awaaz (v2) when the scene has "vo" and AIAWAAZ_KEY is set
            key = os.environ.get('AIAWAAZ_KEY', '').strip()
            if not (sc.get('vo') and key): raise SystemExit(f'missing {ap} (give the scene a "vo" and set AIAWAAZ_KEY, or put the mp3 there)')
            if cli is None:
                sys.path.insert(0, os.path.join(REPO, 'generator')); import voice as gv
                gv.AIAWAAZ_MODEL = 'v2'; cli = gv._AiAwaaz(key); cli.start()
            cli.speak(' '.join(sc['vo'].split()), ap + '.part', voice=spec.get('voice', 'AIA-93NF-GQ4P-2MWM'), title='GharDukaan spotlight', speed=spec.get('speed', 1.05))
            os.replace(ap + '.part', ap)
        v = wav_of(ap); vo.append(v); durs.append(LEAD + len(v) / SR + PADT + (0.9 if sc['type'] == 'end' else 0))
    starts = np.cumsum([0] + durs[:-1]); total = sum(durs)
    def frame(t):
        i = int(np.searchsorted(starts, t, side='right') - 1); i = max(0, min(i, len(scs) - 1)); u = (t - starts[i]) / durs[i]
        im = R.scene(scs[i], u, durs[i])
        if i > 0 and t - starts[i] < SLIDE:  # push transition from previous scene
            k = ease((t - starts[i]) / SLIDE); prev = R.scene(scs[i - 1], 1.0, durs[i - 1])
            canvas = Image.new('RGB', (W, H)); canvas.paste(prev, (int(-W * k), 0)); canvas.paste(im, (int(W * (1 - k)), 0)); im = canvas
        return im
    if '--stills' in sys.argv:
        ts = [s + d * 0.85 for s, d in zip(starts, durs)]; th = [frame(t).resize((270, 480)) for t in ts]
        sheet = Image.new('RGB', (270 * len(th), 480)); [sheet.paste(x, (i * 270, 0)) for i, x in enumerate(th)]; sheet.save(out + '.stills.png'); print('stills', out + '.stills.png'); return
    # audio: warm bed + whoosh + voice
    n = int(total * SR); mix = np.zeros(n, np.float32); bed = np.zeros(n, np.float32); beat = 60 / 100
    chords = [(196, 247, 294, 370), (220, 262, 330, 392), (175, 220, 262, 349), (196, 247, 294, 392)]
    for c in range(int(total / (beat * 4)) + 1):
        s = int(c * beat * 4 * SR); e = min(n, s + int(beat * 4 * SR))
        if s >= n: break
        seg = np.arange(e - s) / SR; env = np.minimum(1, seg * 3) * np.minimum(1, (beat * 4 - seg) * 3)
        bed[s:e] += sum(0.03 * np.sin(2 * np.pi * f * seg) * (1 + 0.3 * np.sin(2 * np.pi * 0.5 * seg)) for f in chords[c % 4]) * env
    for k in range(int(total / beat) + 1):
        s = int(k * beat * SR); L = min(int(0.3 * SR), n - s)
        if L <= 0: break
        seg = np.arange(L) / SR
        if k % 2 == 0: bed[s:s + L] += 0.25 * np.sin(2 * np.pi * (50 + 70 * np.exp(-seg * 22)) * seg) * np.exp(-seg * 8)
        else: bed[s:s + L] += 0.05 * np.random.default_rng(k).standard_normal(L) * np.exp(-seg * 30)
        hs = int((k + 0.5) * beat * SR); hl = min(int(0.04 * SR), n - hs)
        if hl > 0: bed[hs:hs + hl] += 0.025 * np.random.default_rng(k + 99).standard_normal(hl) * np.exp(-np.arange(hl) / SR * 90)
    duck = np.ones(n, np.float32); voice = np.zeros(n, np.float32)
    for i, st in enumerate(starts):
        s = int((st + LEAD) * SR); v = vo[i][: n - s]; voice[s:s + len(v)] += v; duck[s:s + len(v)] = 0.4
        if i > 0:  # whoosh
            L = int(0.3 * SR); s0 = int(st * SR); seg = np.arange(min(L, n - s0)) / SR
            wn = np.random.default_rng(i).standard_normal(len(seg)); wn = np.convolve(wn, np.ones(12) / 12, 'same')
            mix[s0:s0 + len(seg)] += 0.18 * wn * np.sin(np.pi * seg / 0.3)
        if scs[i]['type'] == 'product' or scs[i]['type'] == 'zero':  # sticker / slam thump
            s0 = int((st + (0.55 if scs[i]['type'] == 'product' else 0.75)) * SR); L = min(int(0.4 * SR), n - s0); seg = np.arange(L) / SR
            mix[s0:s0 + L] += 0.45 * np.sin(2 * np.pi * (60 + 90 * np.exp(-seg * 25)) * seg) * np.exp(-seg * 9)
        if scs[i]['type'] in ('whatsapp', 'upi'):  # notification ding
            s0 = int((st + 0.4) * SR); L = min(int(0.5 * SR), n - s0); seg = np.arange(L) / SR
            mix[s0:s0 + L] += 0.16 * (np.sin(2 * np.pi * 1174 * seg) + np.sin(2 * np.pi * 1568 * seg * (seg > 0.09))) * np.exp(-seg * 7)
    duck = np.convolve(duck, np.ones(2400) / 2400, 'same')
    mix = mix + bed * duck + voice * 1.05; mix = np.clip(mix / max(1.0, np.abs(mix).max() / 0.95), -1, 1)
    wavp = out + '.wav'
    with wave.open(wavp, 'wb') as f: f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR); f.writeframes((mix * 32767).astype(np.int16).tobytes())
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', wavp,
                          '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    for i in range(int(total * FPS)): p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close(); p.wait(); os.remove(wavp); print(f'duration {total:.2f}'); print('thumbnail_ms 600')

if __name__ == '__main__': main()

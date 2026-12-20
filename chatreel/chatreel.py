#!/usr/bin/env python3
"""chatreel: a phone-chat reel renderer (new format, 20 Dec 2026) — a different look from fastcut.

A conversation unfolds on a phone screen: typing dots, message pops, voice notes that really play (AI Awaaz),
order / payment cards, a big stamp at the end and a brand end card. Hook text sits in a band at the top from frame 1.
Sound-off friendly: voice notes show their transcript under the bubble.

Usage:
  python3 chatreel.py spec.json out.mp4 [--stills]
    --stills : writes <out>.stills.png (frames at key moments) to check layout; no video.

Spec (JSON):
{
  "brand": "gd" | "dnd" | "rr",
  "hook": "BIG HOOK TEXT (2 short lines max, \\n allowed)",
  "label": "small line under the hook, e.g. 'Sample chat · for illustration'",
  "header": {"name": "Neha", "sub": "customer", "initials": "N"},
  "messages": [
     {"from": "them"|"me", "type": "text", "text": "..."},
     {"from": "them"|"me", "type": "voice", "audio": "path.mp3", "text": "transcript shown under the bubble"},
     {"from": "them"|"me", "type": "card", "title": "NEW ORDER", "lines": [["Item", "₹480"], ...], "total": ["Total", "₹480"], "foot": "via shop link"},
     {"from": "them"|"me", "type": "pay", "amount": "₹480", "to": "Sharma Ji Ka Achaar", "foot": "Paid via UPI"},
     ... optional "gap": seconds to wait before this message (default 0.55), "hold": extra seconds after it
  ],
  "stamp": {"top": "COMMISSION", "big": "₹0"},          # optional
  "end": {"line1": "...", "big": "ghardukaan.shop", "line2": "..."}
}
"""
import sys, os, json, subprocess, math
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(HERE)
FONTS = os.path.join(REPO, 'fastcut', 'fonts')
F_HERO = os.path.join(FONTS, 'Anton-Regular.ttf'); F_BOLD = os.path.join(FONTS, 'Poppins-Bold.ttf'); F_TXT = os.path.join(FONTS, 'Inter-SemiBold.otf')
W, H, FPS, SR = 1080, 1920, 30, 48000
BRANDS = {
    'gd': dict(band=(255, 120, 40), band_txt=(40, 18, 6), head=(62, 32, 20), wall=(246, 236, 224), dot=(232, 214, 196),
               me=(255, 226, 199), them=(255, 255, 255), acc=(214, 88, 20), stamp=(214, 40, 30), end_bg=(255, 120, 40)),
    'dnd': dict(band=(255, 214, 0), band_txt=(10, 30, 28), head=(8, 60, 56), wall=(226, 240, 236), dot=(200, 222, 216),
                me=(204, 242, 232), them=(255, 255, 255), acc=(0, 150, 128), stamp=(220, 30, 60), end_bg=(8, 60, 56)),
    'rr': dict(band=(255, 176, 64), band_txt=(14, 18, 40), head=(14, 18, 40), wall=(232, 234, 242), dot=(214, 218, 232),
               me=(222, 228, 255), them=(255, 255, 255), acc=(90, 80, 200), stamp=(230, 70, 30), end_bg=(14, 18, 40)),
}
_fc = {}
def font(p, s):
    if (p, s) not in _fc: _fc[(p, s)] = ImageFont.truetype(p, s)
    return _fc[(p, s)]
def ease(x): x = min(1, max(0, x)); return 1 - (1 - x) ** 3
def back(x): x = min(1, max(0, x)); c = 1.7; return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2

BAND_H = 360; HEAD_H = 150; CHAT_TOP = BAND_H + HEAD_H; CHAT_BOT = H - 40
MAXW = 860; PAD = 34; R = 34; MSG_GAP = 22

def wrap(text, f, maxw):
    out = []
    for para in text.split('\n'):
        line = ''
        for w in para.split(' '):
            t = (line + ' ' + w).strip()
            if f.getlength(t) <= maxw or not line: line = t
            else: out.append(line); line = w
        out.append(line)
    return out

def bubble(w, h, col, tail_right):
    im = Image.new('RGBA', (w + 20, h + 8), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    x0 = 0 if tail_right else 20
    d.rounded_rectangle([x0 + 2, 6, x0 + w + 2, h + 6], R, fill=(0, 0, 0, 28))  # soft shadow
    d.rounded_rectangle([x0, 0, x0 + w, h], R, fill=col)
    if tail_right: d.polygon([(w - 30, h - 40), (w + 16, h), (w - 50, h - 6)], fill=col)
    else: d.polygon([(50, h - 40), (4, h), (70, h - 6)], fill=col)
    return im, x0

def tick(d, x, y, col, s=1.0):
    d.line([(x, y + 12 * s), (x + 9 * s, y + 21 * s), (x + 26 * s, y)], fill=col, width=int(5 * s))
    d.line([(x + 14 * s, y + 21 * s), (x + 34 * s, y)], fill=col, width=int(5 * s))

def make_msg(m, B, wave=None):
    """Returns (RGBA image, x position) for a finished message. Voice notes return a function of progress."""
    me = m['from'] == 'me'; col = B['me'] if me else B['them']; ft = font(F_TXT, 52); fs = font(F_TXT, 30)
    typ = m.get('type', 'text')
    if typ == 'text':
        lines = wrap(m['text'], ft, MAXW - 2 * PAD); lh = 66
        tw = max(ft.getlength(l) for l in lines); w = int(max(tw + 2 * PAD, 260)); h = lh * len(lines) + 2 * PAD + 26
        im, x0 = bubble(w, h, col, me); d = ImageDraw.Draw(im)
        for i, l in enumerate(lines): d.text((x0 + PAD, PAD + i * lh - 4), l, font=ft, fill=(25, 25, 25))
        d.text((x0 + w - PAD - (70 if me else 0) - fs.getlength(m.get('time', '6:41 pm')), h - 46), m.get('time', '6:41 pm'), font=fs, fill=(130, 120, 110))
        if me: tick(d, x0 + w - PAD - 44, h - 42, (40, 140, 230), 0.9)
        return im
    if typ == 'voice':
        w, h0 = 640, 150
        lines = wrap(m.get('text', ''), font(F_TXT, 34), w - 2 * PAD) if m.get('text') else []
        h = h0 + (len(lines) * 44 + 24 if lines else 0)
        def draw(p):
            im, x0 = bubble(w, h, col, me); d = ImageDraw.Draw(im)
            cx, cy = x0 + 80, 75
            d.ellipse([cx - 44, cy - 44, cx + 44, cy + 44], fill=B['acc'])
            if p < 1 and p > 0:  # pause icon while playing
                d.rectangle([cx - 14, cy - 18, cx - 4, cy + 18], fill='white'); d.rectangle([cx + 4, cy - 18, cx + 14, cy + 18], fill='white')
            else: d.polygon([(cx - 12, cy - 20), (cx - 12, cy + 20), (cx + 22, cy)], fill='white')
            bars = wave if wave is not None else np.ones(34) * 0.5
            n = len(bars); bx0 = x0 + 150; bw = (w - 200) / n
            for i, a in enumerate(bars):
                bh = 10 + a * 60; x = bx0 + i * bw
                c = B['acc'] if i / n < p else (170, 160, 150)
                d.rounded_rectangle([x, cy - bh / 2, x + bw * 0.55, cy + bh / 2], 4, fill=c)
            dur = m.get('_dur', 3.0); sec = dur * (p if 0 < p < 1 else 1)
            d.text((x0 + 150, h0 - 40), f"0:{int(round(sec)):02d}", font=fs, fill=(130, 120, 110))
            for i, l in enumerate(lines): d.text((x0 + PAD, h0 + 4 + i * 44), l, font=font(F_TXT, 34), fill=(95, 88, 80))
            return im
        return draw
    if typ == 'card':
        w = 700; rows = m.get('lines', []); h = 120 + 70 * len(rows) + (90 if m.get('total') else 0) + (70 if m.get('foot') else 0) + 20
        im, x0 = bubble(w, h, col, me); d = ImageDraw.Draw(im)
        d.rounded_rectangle([x0 + 20, 20, x0 + w - 20, 100], 22, fill=B['acc'])
        d.text((x0 + 44, 33), m.get('title', 'NEW ORDER'), font=font(F_BOLD, 40), fill='white')
        y = 125
        for a, b in rows:
            d.text((x0 + 40, y), a, font=font(F_TXT, 40), fill=(40, 40, 40)); d.text((x0 + w - 40 - font(F_TXT, 40).getlength(b), y), b, font=font(F_TXT, 40), fill=(40, 40, 40)); y += 70
        if m.get('total'):
            d.line([(x0 + 40, y + 4), (x0 + w - 40, y + 4)], fill=(220, 210, 200), width=3)
            a, b = m['total']; f = font(F_BOLD, 46)
            d.text((x0 + 40, y + 20), a, font=f, fill=(20, 20, 20)); d.text((x0 + w - 40 - f.getlength(b), y + 20), b, font=f, fill=B['acc']); y += 90
        if m.get('foot'): d.text((x0 + 40, y + 6), m['foot'], font=fs, fill=(130, 120, 110))
        return im
    if typ == 'pay':
        w, h = 640, 330; im, x0 = bubble(w, h, col, me); d = ImageDraw.Draw(im)
        d.ellipse([x0 + 40, 40, x0 + 130, 130], fill=(30, 170, 90)); tick(d, x0 + 62, 70, 'white', 1.3)
        d.text((x0 + 155, 42), m.get('foot', 'Paid via UPI'), font=font(F_TXT, 36), fill=(30, 140, 80))
        d.text((x0 + 155, 82), 'to ' + m.get('to', ''), font=fs, fill=(110, 100, 90))
        d.text((x0 + 40, 160), m['amount'], font=font(F_HERO, 120), fill=(20, 20, 20))
        return im
    raise SystemExit('unknown message type ' + typ)

def typing_img(B, k):
    w, h = 190, 100; im, x0 = bubble(w, h, B['them'], False); d = ImageDraw.Draw(im)
    for i in range(3):
        a = 0.5 + 0.5 * math.sin(k * 9 - i * 1.1); y = 50 - 8 * max(0, a - 0.5) * 2
        c = int(200 - 90 * a); d.ellipse([x0 + 48 + i * 38 - 11, y - 11, x0 + 48 + i * 38 + 11, y + 11], fill=(c, c, c))
    return im

def audio_info(p):
    wav = p + '.chat.wav'
    if not os.path.exists(wav):
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', p, '-af',
                        'silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse',
                        '-ac', '1', '-ar', str(SR), wav], check=True)
    import wave as wv
    with wv.open(wav) as f: a = np.frombuffer(f.readframes(f.getnframes()), np.int16).astype(np.float32) / 32768
    n = 34; seg = np.array_split(np.abs(a), n); env = np.array([s.mean() if len(s) else 0 for s in seg]); env = env / (env.max() + 1e-6)
    return a, len(a) / SR, env

def timeline(spec):
    t = 0.0; ev = []
    for m in spec['messages']:
        t += m.get('gap', 0.55)
        if m['from'] == 'them': ev.append(('typing', t, t + 0.75)); t += 0.75
        dur = 0.0
        if m.get('type') == 'voice': dur = m['_dur']
        ev.append(('msg', t, m)); t += 0.35 + dur + m.get('hold', 0.0) + (0.6 if m.get('type') in ('card', 'pay') else 0.25)
        m['_t'] = t - (0.35 + dur + m.get('hold', 0.0) + (0.6 if m.get('type') in ('card', 'pay') else 0.25))
    t += 0.5; st = t if spec.get('stamp') else None
    if st is not None: t += 1.7
    et = t; t += 2.6
    return ev, st, et, t

def static_bg(spec, B):
    im = Image.new('RGB', (W, H), B['wall']); d = ImageDraw.Draw(im)
    for y in range(CHAT_TOP + 30, H, 90):  # subtle dotted wallpaper (own pattern)
        for x in range(30 + (45 if (y // 90) % 2 else 0), W, 90): d.ellipse([x - 5, y - 5, x + 5, y + 5], fill=B['dot'])
    d.rectangle([0, 0, W, BAND_H], fill=B['band'])
    lines = spec['hook'].split('\n'); f = font(F_HERO, 112 if len(lines) > 1 else 128)
    y = 48 if len(lines) > 1 else 90
    for l in lines:
        while f.getlength(l) > W - 90: f = font(F_HERO, f.size - 6)
        d.text(((W - f.getlength(l)) / 2, y), l, font=f, fill=B['band_txt']); y += f.size + 6
    if spec.get('label'):
        fl = font(F_TXT, 28); d.text(((W - fl.getlength(spec['label'])) / 2, BAND_H - 50), spec['label'], font=fl, fill=B['band_txt'])
    return im

def header(spec, B, status):
    im = Image.new('RGB', (W, HEAD_H), B['head']); d = ImageDraw.Draw(im); hd = spec['header']
    d.line([(40, 75), (62, 52)], fill='white', width=6); d.line([(40, 75), (62, 98)], fill='white', width=6)
    d.ellipse([90, 30, 180, 120], fill=B['band']); fi = font(F_BOLD, 46)
    d.text((135 - fi.getlength(hd.get('initials', '?')) / 2, 44), hd.get('initials', '?'), font=fi, fill=B['band_txt'])
    d.text((205, 28), hd['name'], font=font(F_BOLD, 44), fill='white')
    d.text((205, 86), status, font=font(F_TXT, 30), fill=(200, 230, 200) if status.startswith('typing') else (220, 210, 200))
    return im

def stamp_img(spec, B):
    s = spec['stamp']; im = Image.new('RGBA', (820, 420), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([10, 10, 810, 410], 40, outline=B['stamp'], width=16, fill=(255, 255, 255, 235))
    ft = font(F_HERO, 92); d.text(((820 - ft.getlength(s['top'])) / 2, 40), s['top'], font=ft, fill=B['stamp'])
    fb = font(F_HERO, 210); d.text(((820 - fb.getlength(s['big'])) / 2, 140), s['big'], font=fb, fill=B['stamp'])
    return im.rotate(-8, resample=Image.BICUBIC, expand=True)

def end_img(spec, B):
    e = spec['end']; im = Image.new('RGB', (W, H), B['end_bg']); d = ImageDraw.Draw(im)
    light = sum(B['end_bg']) > 450; fg = (30, 16, 6) if light else (255, 255, 255)
    f1 = font(F_BOLD, 60); fb = font(F_HERO, 150); f2 = font(F_TXT, 44)
    y = 640
    for l in wrap(e.get('line1', ''), f1, W - 140): d.text(((W - f1.getlength(l)) / 2, y), l, font=f1, fill=fg); y += 78
    y += 30
    while fb.getlength(e['big']) > W - 100: fb = font(F_HERO, fb.size - 8)
    d.rounded_rectangle([60, y - 10, W - 60, y + fb.size + 40], 40, fill=(255, 255, 255) if not light else (40, 18, 6))
    d.text(((W - fb.getlength(e['big'])) / 2, y), e['big'], font=fb, fill=B['end_bg'] if not light else (255, 214, 0)); y += fb.size + 100
    for l in wrap(e.get('line2', ''), f2, W - 140): d.text(((W - f2.getlength(l)) / 2, y), l, font=f2, fill=fg); y += 60
    return im

def render(spec, out, stills=False):
    B = BRANDS[spec.get('brand', 'gd')]
    for m in spec['messages']:
        if m.get('type') == 'voice':
            a, dur, env = audio_info(os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])), m['audio']) if not os.path.isabs(m['audio']) else m['audio'])
            m['_a'], m['_dur'], m['_env'] = a, dur, env
    ev, st, et, total = timeline(spec)
    bg = static_bg(spec, B); imgs = {}
    for i, e in enumerate(ev):
        if e[0] == 'msg': imgs[i] = make_msg(e[2], B, e[2].get('_env'))
    stamp = stamp_img(spec, B) if st is not None else None; endc = end_img(spec, B)

    def frame(t):
        if t >= et:  # end card slides up over the chat
            k = ease((t - et) / 0.35); im = frame_chat(et - 0.001, True).copy(); im.paste(endc.crop((0, 0, W, H)), (0, int(H * (1 - k)))); return im
        return frame_chat(t)

    def frame_chat(t, final=False):
        im = bg.copy(); items = []; status = spec['header'].get('sub', 'online')
        for i, e in enumerate(ev):
            if e[0] == 'typing' and e[1] <= t < e[2]:
                items.append((typing_img(B, t), False, ease((t - e[1]) / 0.2))); status = 'typing...'
            elif e[0] == 'msg' and e[1] <= t:
                m = e[2]; k = (t - e[1]) / 0.22
                if callable(imgs[i]):
                    p = (t - e[1] - 0.25) / m['_dur'] if m['_dur'] else 1; p = 0 if p < 0 else (1 if p >= 1 else p)
                    if t - e[1] > 0.25 + m['_dur']: p = 1.0
                    items.append((imgs[i](p if p < 1 else 0), m['from'] == 'me', k))
                else: items.append((imgs[i], m['from'] == 'me', k))
        # layout top-down, then scroll so the newest sits above the bottom
        y = CHAT_TOP + 30; pos = []
        for img, me, k in items:
            hh = img.height * min(1, ease(k)); pos.append((img, me, k, y)); y += hh + MSG_GAP
        scroll = max(0, y - CHAT_BOT)
        for img, me, k, yy in pos:
            yy -= scroll
            if yy + img.height < CHAT_TOP - 40: continue
            s = 0.82 + 0.18 * back(k) if k < 1 else 1.0
            im2 = img if s == 1 else img.resize((max(1, int(img.width * s)), max(1, int(img.height * s))), Image.BILINEAR)
            x = (W - 36 - im2.width) if me else 36
            im.paste(im2, (int(x), int(yy + (img.height - im2.height) / 2)), im2)
        im.paste(bg.crop((0, 0, W, BAND_H)), (0, 0))
        im.paste(header(spec, B, status), (0, BAND_H))
        if st is not None and t >= st:
            k = (t - st) / 0.28; s = 1.6 - 0.6 * back(k) if k < 1 else 1.0
            sm = stamp.resize((int(stamp.width * s), int(stamp.height * s)), Image.BILINEAR) if s != 1 else stamp
            im.paste(sm, ((W - sm.width) // 2, 1050 - sm.height // 2), sm)
        return im

    if stills:
        ts = [0.05] + [e[1] + 0.6 for e in ev if e[0] == 'msg'] + ([st + 0.5] if st else []) + [et + 0.6]
        th = [frame(t).resize((270, 480)) for t in ts]; sheet = Image.new('RGB', (270 * min(6, len(th)), 480 * math.ceil(len(th) / 6)), 'black')
        for i, x in enumerate(th): sheet.paste(x, ((i % 6) * 270, (i // 6) * 480))
        sheet.save(out + '.stills.png'); print('stills', out + '.stills.png'); return

    # ---- audio: soft bed + pops + voice notes ----
    n = int(total * SR); mix = np.zeros(n, np.float32); tt = np.arange(n) / SR
    bpm = 96; beat = 60 / bpm
    for k in range(int(total / beat) + 1):
        s = int(k * beat * SR); L = int(0.25 * SR)
        if s >= n: break
        seg = np.arange(min(L, n - s)) / SR
        if k % 2 == 0: mix[s:s + len(seg)] += 0.22 * np.sin(2 * np.pi * (55 + 60 * np.exp(-seg * 25)) * seg) * np.exp(-seg * 9)
        hs = int((k * beat + beat / 2) * SR); hl = min(int(0.05 * SR), n - hs)
        if hl > 0: mix[hs:hs + hl] += 0.03 * np.random.randn(hl) * np.exp(-np.arange(hl) / SR * 80)
    chords = [(220, 277, 330), (196, 247, 294), (175, 220, 262), (196, 247, 294)]
    for c in range(int(total / (beat * 4)) + 1):
        s = int(c * beat * 4 * SR); e = min(n, s + int(beat * 4 * SR))
        if s >= n: break
        seg = np.arange(e - s) / SR; env = np.minimum(1, seg * 4) * np.minimum(1, (beat * 4 - seg) * 4)
        mix[s:e] += sum(0.025 * np.sin(2 * np.pi * f * seg) for f in chords[c % 4]) * env
    duck = np.ones(n, np.float32)
    def pop(t0, f0):
        s = int(t0 * SR); L = min(int(0.09 * SR), n - s)
        if L <= 0: return
        seg = np.arange(L) / SR; mix[s:s + L] += 0.35 * np.sin(2 * np.pi * (f0 + 900 * np.exp(-seg * 60)) * seg) * np.exp(-seg * 45)
    for e in ev:
        if e[0] == 'msg':
            m = e[2]; pop(e[1], 880 if m['from'] == 'me' else 620)
            if m.get('type') == 'voice':
                s = int((e[1] + 0.25) * SR); a = m['_a'][: n - s]; mix[s:s + len(a)] += a * 1.0
                d0 = max(0, s - int(0.1 * SR)); d1 = min(n, s + len(a) + int(0.15 * SR)); duck[d0:d1] = 0.35
            if m.get('type') in ('pay',):  # cash ding
                s = int((e[1] + 0.15) * SR); L = min(int(0.6 * SR), n - s); seg = np.arange(L) / SR
                mix[s:s + L] += 0.18 * (np.sin(2 * np.pi * 1318 * seg) + np.sin(2 * np.pi * 1760 * seg)) * np.exp(-seg * 6)
    if st is not None:
        s = int(st * SR); L = min(int(0.5 * SR), n - s); seg = np.arange(L) / SR
        mix[s:s + L] += 0.6 * np.sin(2 * np.pi * (50 + 80 * np.exp(-seg * 20)) * seg) * np.exp(-seg * 7)
    # bed ducked under voice; voices already added — rebuild: apply duck to everything except voices is fine enough
    bed_scale = np.convolve(duck, np.ones(2400) / 2400, mode='same').astype(np.float32)
    voices = np.zeros(n, np.float32)
    for e in ev:
        m = e[2] if e[0] == 'msg' else None
        if m and m.get('type') == 'voice':
            s = int((e[1] + 0.25) * SR); a = m['_a'][: n - s]; voices[s:s + len(a)] += a
    mix = (mix - voices) * bed_scale + voices
    mix = np.clip(mix / max(1.0, np.abs(mix).max() / 0.95), -1, 1)
    wav = out + '.wav'
    import wave as wv
    with wv.open(wav, 'wb') as f: f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR); f.writeframes((mix * 32767).astype(np.int16).tobytes())
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-i', wav, '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k',
                          '-shortest', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    for i in range(int(total * FPS)): p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close(); p.wait(); os.remove(wav)
    print(f'duration {total:.2f}'); print('thumbnail_ms 300')

if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]
    render(json.load(open(a[0])), a[1], stills='--stills' in sys.argv)

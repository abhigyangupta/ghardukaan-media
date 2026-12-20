#!/usr/bin/env python3
"""fastcut: the shared "fast-cut" reel renderer for Randomly Relevant, DNDTricks and GharDukaan (owner-approved style, 8 Dec 2026).

Every BEAT = one short voice line (ideally 1-2.5 s) + a NEW visual. Hard cut with a zoom punch + soft swoosh,
word-by-word captions (current word highlighted), optional HERO text that slams in, light generated beat under the voice.
The video ends WITHOUT a fade so it loops back into the hook (loops count as rewatches).

Usage:
  python3 fastcut.py spec.json out.mp4 [--audio-dir DIR] [--stills]
    --audio-dir DIR : voice made beforehand, one file per beat: DIR/b01.mp3, b02.mp3 ... (e.g. with the AI Awaaz connector)
    (otherwise, with AIAWAAZ_KEY set, the voice is generated here with generator/voice.py's client, cached in ~/.cache/fastcut)
    --stills        : no voice, no video: writes <out>.stills.png (one frame per beat) to check layout for free.
  --print-vo spec.json : print one cleaned voice line per beat (to generate them elsewhere).
Prints "duration <s>" and "thumbnail_ms <ms>" at the end.

Spec (JSON):
{
  "brand": "rr" | "dnd" | "gd",          # colours, tag, caption style
  "voice": "<AI Awaaz voice id>", "speed": 1.05,   # only needed when generating here
  "credit": "small line at the bottom (optional; Mars photos add their own NASA credit)",
  "beats": [
    { "vo": "spoken line (Devanagari ok; may start with ONE v2 tag like [excited]; <break time=\"0.4s\"/> ok)",
      "cap": "ROMAN on-screen caption, *accent words* in stars (empty for none)",
      "hero": "BIG TEXT (optional, short: <= 18 chars)",
      "flash": true, "shake": true, "strike": true, "cash": true, "count": true,   # optional effects
      "bg": one of
        {"img": "path (repo-relative ok)", "z": [1.0, 1.2], "pan": [x, y], "grade": "mars"|"none"}
        {"clip": "path.mp4", "t": 12.5, "box": [[cx, cy, w], [cx, cy, w]], "blur": 0}   # box in 1080x1920 px; zooms from first to second
        {"prod": "https://image url or path", "z": [1.0, 1.1], "tilt": 0, "spin": false, "focus": [0.5, 0.5]}
        {"kinetic": "WORD"}                                    # bold colour background with a huge word
      "store": {"slug": "amazon", "name": "Amazon"}   # optional (DNDTricks): store logo badge top-right, from fastcut/assets/stores/<slug>.png
    }, ... ]
}
Images under fastcut/assets/mars/ are real NASA/JPL-Caltech Curiosity rover photos (public domain).
"""
import sys, os, subprocess, math, wave, re, json, hashlib, urllib.request
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps

HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(HERE)
W, H, FPS, SR = 1080, 1920, 30, 48000
F_HERO = os.path.join(HERE, 'fonts', 'Anton-Regular.ttf')
F_CAP = os.path.join(HERE, 'fonts', 'Poppins-Bold.ttf')
F_SMALL = os.path.join(HERE, 'fonts', 'Inter-SemiBold.otf')
LEAD, GAP, TAIL = 0.12, 0.10, 0.7
CACHE = os.path.expanduser('~/.cache/fastcut'); os.makedirs(CACHE, exist_ok=True)
BRANDS = {
    'rr': dict(tag='RANDOMLY RELEVANT', accent=(255, 176, 64), hi=(255, 230, 90), scrim=False, grain=True,
               kin=[(14, 18, 40), (120, 40, 20), (10, 10, 10), (30, 60, 90)]),
    'dnd': dict(tag='DNDTRICKS', accent=(0, 200, 170), hi=(255, 214, 0), scrim=False, grain=False,
                kin=[(8, 60, 56), (14, 14, 14), (90, 20, 60), (8, 60, 56)]),
    'gd': dict(tag='GHARDUKAAN', accent=(255, 120, 40), hi=(255, 214, 0), scrim=True, grain=False,
               kin=[(120, 40, 10), (40, 20, 10), (200, 90, 30), (60, 30, 20)]),
}
_fc = {}
def font(p, s):
    k = (p, s)
    if k not in _fc: _fc[k] = ImageFont.truetype(p, s)
    return _fc[k]
def ease(x): x = min(1, max(0, x)); return 1 - (1 - x) ** 3
def back(x): x = min(1, max(0, x)); c = 1.9; return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2
def rp(p):
    if p.startswith('http') or os.path.isabs(p): return p
    if os.path.exists(p): return os.path.abspath(p)  # relative to the current folder
    q = os.path.join(REPO, p)
    return q if os.path.exists(q) else os.path.join(REPO, p.lstrip('./').replace('../', ''))
def wav_len(p):
    with wave.open(p) as w: return w.getnframes() / w.getframerate()
def load_wav(p):
    with wave.open(p) as w: return np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
def clean_vo(s): return re.sub(r'\s+', ' ', s).strip()

# ---------- voice ----------
TRIM = 'silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse'
def make_voice(spec, work, audio_dir):
    wavs = []; cli = None
    for i, b in enumerate(spec['beats']):
        wav = os.path.join(work, f'b{i + 1:02d}.wav')
        if audio_dir:
            src = next((os.path.join(audio_dir, f'b{i + 1:02d}{e}') for e in ('.mp3', '.wav', '.m4a') if os.path.exists(os.path.join(audio_dir, f'b{i + 1:02d}{e}'))), None)
            if not src: raise SystemExit(f'missing voice for beat {i + 1} in {audio_dir} (b{i + 1:02d}.mp3)')
        else:
            key = os.environ.get('AIAWAAZ_KEY', '').strip()
            if not key: raise SystemExit('no --audio-dir and AIAWAAZ_KEY not set')
            h = hashlib.sha1(f"{spec['voice']}|{spec.get('speed', 1.05)}|v2|{clean_vo(b['vo'])}".encode()).hexdigest()[:16]
            src = os.path.join(CACHE, h + '.mp3')
            if not os.path.exists(src) or os.path.getsize(src) < 1000:
                if cli is None:
                    sys.path.insert(0, os.path.join(REPO, 'generator')); import voice as gv
                    gv.AIAWAAZ_MODEL = 'v2'; cli = gv._AiAwaaz(key); cli.start()
                cli.speak(clean_vo(b['vo']), src + '.part', voice=spec['voice'], title=f"{spec.get('brand', '')} reel", speed=spec.get('speed', 1.05))
                os.replace(src + '.part', src)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-af', TRIM, '-ar', str(SR), '-ac', '1', wav], check=True)
        if wav_len(wav) < 0.2: raise SystemExit(f'voice for beat {i + 1} is empty')
        wavs.append(wav)
    return wavs

# ---------- looks ----------
def grade(im, kind):
    if kind == 'mars':
        g = np.asarray(ImageOps.autocontrast(im.convert('L'), cutoff=1), np.float32) / 255
        lo, mid, hi = np.array([22, 10, 8]), np.array([190, 88, 40]), np.array([255, 222, 180]); g3 = g[..., None]
        out = np.where(g3 < .55, lo + (mid - lo) * (g3 / .55), mid + (hi - mid) * ((g3 - .55) / .45))
        return Image.fromarray(out.clip(0, 255).astype(np.uint8))
    return im
def vignette():
    y, x = np.mgrid[0:H, 0:W]; d = np.sqrt(((x - W / 2) / (W * .75)) ** 2 + ((y - H / 2) / (H * .62)) ** 2)
    v = Image.new('RGBA', (W, H), (0, 0, 0, 0)); v.putalpha(Image.fromarray((np.clip(d - .55, 0, 1) * 1.1 * 255).clip(0, 200).astype(np.uint8))); return v

def fetch(url):
    if not url.startswith('http'): return rp(url)
    p = os.path.join(CACHE, hashlib.sha1(url.encode()).hexdigest()[:16] + os.path.splitext(url.split('?')[0])[1][:5])
    if not os.path.exists(p):
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=60) as r, open(p, 'wb') as f: f.write(r.read())
    return p

def cutout(path):
    """Remove a plain white/near-white studio background. Returns RGBA or None if the photo isn't a clean packshot."""
    try:
        import cv2
    except ImportError:
        subprocess.run([sys.executable, '-m', 'pip', 'install', '-q', '--break-system-packages', 'opencv-python-headless'], capture_output=True)
        try:
            import cv2
        except ImportError:
            return None
    im = cv2.imread(path)
    if im is None: return None
    h, w = im.shape[:2]; mask = np.zeros((h + 2, w + 2), np.uint8)
    for p in [(0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1), (w // 2, 0), (w // 2, h - 1), (0, h // 2), (w - 1, h // 2)]:
        if im[p[1], p[0]].min() > 225:
            cv2.floodFill(im.copy(), mask, p, (0, 0, 0), (6, 6, 6), (6, 6, 6), cv2.FLOODFILL_MASK_ONLY | (255 << 8))
    a = 255 - mask[1:-1, 1:-1]; frac = (a > 0).mean()
    if not (0.12 < frac < 0.9): return None
    a = cv2.GaussianBlur(cv2.morphologyEx(a, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)), (5, 5), 0)
    rgba = Image.fromarray(cv2.cvtColor(im, cv2.COLOR_BGR2RGB)).convert('RGBA'); rgba.putalpha(Image.fromarray(a))
    return rgba.crop(rgba.getbbox())

class ImgBG:
    def __init__(s, bg, dur, brand):
        p = rp(bg['img']); im = Image.open(p).convert('RGB')
        g = bg.get('grade', 'mars' if '/assets/mars/' in p else 'none'); s.credit = 'Mars surface · NASA/JPL-Caltech (Curiosity)' if '/assets/mars/' in p else None
        im = grade(im, g); sc = max(W / im.width, H / im.height) * 1.45
        s.im = im.resize((int(im.width * sc), int(im.height * sc)), Image.LANCZOS); s.base = 1.45
        s.z = bg.get('z', [1.0, 1.15]); s.pan = bg.get('pan', [0, 0]); s.dur = dur
    def frame(s, t):
        z = s.z[0] + (s.z[1] - s.z[0]) * (t / max(s.dur, .1)); k = z / s.base
        cw, ch = min(W / k, s.im.width), min(H / k, s.im.height)
        cx = s.im.width / 2 + s.pan[0] * (t / s.dur) * s.im.width * .06; cy = s.im.height / 2 + s.pan[1] * (t / s.dur) * s.im.height * .04
        x0 = min(max(0, cx - cw / 2), s.im.width - cw); y0 = min(max(0, cy - ch / 2), s.im.height - ch)
        return s.im.resize((W, H), Image.BILINEAR, box=(x0, y0, x0 + cw, y0 + ch))

class ClipBG:
    credit = None
    def __init__(s, bg, dur, brand):
        n = int(dur * FPS) + 2
        raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(bg.get('t', 0)), '-i', rp(bg['clip']), '-frames:v', str(n),
                              '-vf', f'fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'],
                             capture_output=True).stdout
        s.fr = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)
        if not len(s.fr): raise SystemExit(f"no frames from {bg['clip']} at {bg.get('t', 0)}s")
        s.box = bg.get('box') or [[540, 960, 1080], [540, 960, 960]]; s.dur = dur; s.blur = bg.get('blur', 0)
    def frame(s, t):
        f = Image.fromarray(s.fr[min(len(s.fr) - 1, int(t * FPS))]); e = ease(t / max(s.dur, .1) * 1.3)
        (ax, ay, aw), (bx, by, bw) = s.box
        cx, cy, w = ax + (bx - ax) * e, ay + (by - ay) * e, aw + (bw - aw) * e; h = w * 16 / 9
        if h > H: h = H; w = h * 9 / 16
        x0 = min(max(0, cx - w / 2), W - w); y0 = min(max(0, cy - h / 2), H - h)
        f = f.resize((W, H), Image.BICUBIC, box=(x0, y0, x0 + w, y0 + h))
        if s.blur: f = Image.blend(f, f.filter(ImageFilter.GaussianBlur(s.blur)), .85)
        return f

class ProdBG:
    credit = None; cache = {}
    def __init__(s, bg, dur, brand):
        src = bg['prod']
        if src not in ProdBG.cache:
            path = fetch(src); cut = cutout(path); card = cut is None
            if card:  # not a clean packshot: rounded photo card instead
                im = Image.open(path).convert('RGB'); side = max(im.size); sq = Image.new('RGB', (side, side), (255, 255, 255))
                sq.paste(im, ((side - im.width) // 2, (side - im.height) // 2)); m = Image.new('L', sq.size, 0)
                ImageDraw.Draw(m).rounded_rectangle([0, 0, side - 1, side - 1], radius=side // 18, fill=255); cut = sq.convert('RGBA'); cut.putalpha(m)
            y, x = np.mgrid[0:H, 0:W]; r = np.sqrt(((x - W / 2) / W) ** 2 + ((y - 760) / H) ** 2)
            c0, c1 = np.array([18, 96, 88]), np.array([4, 22, 24])
            g = (c0 + (c1 - c0) * np.clip(r * 1.9, 0, 1)[..., None]).astype(np.uint8); base = Image.fromarray(g)
            glow = cut.resize((cut.width * 2, cut.height * 2)).filter(ImageFilter.GaussianBlur(70)); bgim = base.copy()
            bgim.paste(glow, (W // 2 - glow.width // 2, 760 - glow.height // 2), glow); bgim = Image.blend(bgim, base, .55)
            ProdBG.cache[src] = (cut, bgim)
        s.im, s.bg = ProdBG.cache[src]; s.z = bg.get('z', [1, 1.1]); s.dur = dur
        s.focus = bg.get('focus', [.5, .5]); s.spin = bg.get('spin'); s.tilt = bg.get('tilt', 0)
    def frame(s, t):
        z = s.z[0] + (s.z[1] - s.z[0]) * ease(t / max(s.dur, .1)); f = s.bg.copy().convert('RGBA')
        hgt = int(880 * z * min(1, s.im.height / s.im.width * 1.25)); wid = int(s.im.width * hgt / s.im.height)
        if wid > 1000 * z: wid = int(1000 * z); hgt = int(s.im.height * wid / s.im.width)
        p = s.im.resize((max(1, wid), max(1, hgt)), Image.BILINEAR)
        ang = s.tilt + (-14 * (1 - ease(t / .45)) if s.spin else 0) + 1.5 * math.sin(t * 2.2)
        if abs(ang) > .1: p = p.rotate(ang, Image.BICUBIC, expand=True)
        sh = Image.new('RGBA', p.size, (0, 0, 0, 0)); sh.putalpha(p.getchannel('A').point(lambda v: v * .55)); sh = sh.filter(ImageFilter.GaussianBlur(30))
        x = int(W / 2 - p.width * s.focus[0]); y = int(760 - p.height * s.focus[1] + 10 * math.sin(t * 2.6))
        f.paste(sh, (x + 26, y + 46), sh); f.paste(p, (x, y), p)
        return f

class KinBG:
    credit = None; n = 0
    def __init__(s, bg, dur, brand):
        cols = BRANDS[brand]['kin']; c = np.array(cols[KinBG.n % len(cols)]); KinBG.n += 1
        y, x = np.mgrid[0:H, 0:W]; r = np.clip(np.sqrt(((x - W / 2) / W) ** 2 + ((y - H * .4) / H) ** 2) * 1.6, 0, 1)[..., None]
        s.base = Image.fromarray((c * (1.25 - .75 * r)).clip(0, 255).astype(np.uint8)); s.word = (bg.get('kinetic') or '').upper(); s.dur = dur
        s.rng = np.random.default_rng(KinBG.n); s.pts = s.rng.random((40, 3))
    def frame(s, t):
        f = s.base.copy(); d = ImageDraw.Draw(f, 'RGBA')
        for (px, py, sz) in s.pts:
            yy = (py * H - t * 60 * (0.3 + sz)) % H; d.ellipse([px * W - 3 - sz * 4, yy - 3 - sz * 4, px * W + 3 + sz * 4, yy + 3 + sz * 4], fill=(255, 255, 255, int(30 + 60 * sz)))
        if s.word:
            fs = font(F_HERO, int(min(520, 1500 / max(3, len(s.word))) * (1 + .06 * t / s.dur)))
            d.text((W / 2 + 30 - 60 * t / s.dur, 560), s.word, font=fs, fill=(255, 255, 255, 34), anchor='mm')
        return f

# ---------- text ----------
def parse_cap(cap):
    out = []
    for tok in re.findall(r'\*[^*]+\*|\S+', cap or ''):
        if tok.startswith('*'): out += [(w, True) for w in tok.strip('*').split()]
        else: out.append((tok, False))
    return out
def layout(words, f, maxw=900):
    lines, cur, cw = [], [], 0; sp = f.getlength(' ')
    for i, (w, a) in enumerate(words):
        lw = f.getlength(w.upper())
        if cur and cw + sp + lw > maxw: lines.append(cur); cur, cw = [], 0
        cur.append(i); cw += (sp if cw else 0) + lw
    if cur: lines.append(cur)
    return lines
def draw_caption(layer, words, times, t, br, y0):
    if not words or t < times[0]: return
    f = font(F_CAP, 76); d = ImageDraw.Draw(layer); sp = f.getlength(' '); lines = layout(words, f)
    if br['scrim']:
        mw = max(sum(f.getlength(words[i][0].upper()) for i in idx) + sp * (len(idx) - 1) for idx in lines)
        d.rounded_rectangle([W / 2 - mw / 2 - 40, y0 - 26, W / 2 + mw / 2 + 40, y0 + 104 * len(lines) + 4], radius=30, fill=(12, 8, 6, 190))
    cur = max([i for i, ts in enumerate(times) if ts <= t] or [-1])
    for li, idx in enumerate(lines):
        tw = sum(f.getlength(words[i][0].upper()) for i in idx) + sp * (len(idx) - 1); x = W / 2 - tw / 2; y = y0 + li * 104
        for i in idx:
            w, acc = words[i]; txt = w.upper(); lw = f.getlength(txt)
            if times[i] <= t:
                pop = 1 + .28 * (1 - ease((t - times[i]) / .12)); col = br['hi'] if i == cur else (br['accent'] if acc else (255, 255, 255))
                if pop > 1.01: d.text((x + lw / 2, y + 40), txt, font=font(F_CAP, int(76 * pop)), fill=col, stroke_width=9, stroke_fill=(0, 0, 0), anchor='mm')
                else: d.text((x, y), txt, font=f, fill=col, stroke_width=9, stroke_fill=(0, 0, 0))
            x += lw + sp
def draw_hero(layer, txt, t, col, shake, strike, y, big=False):
    if not txt: return
    n = len(txt); size = 220 if n <= 5 else 150 if n <= 9 else 118 if n <= 14 else 96 if n <= 18 else 80
    s = max(.01, 2.2 - 1.2 * back(t / .22)) if t < .22 else 1.0
    f = font(F_HERO, int(size * s)); d = ImageDraw.Draw(layer); dx = dy = 0
    if shake and t < .45: dx, dy = 14 * math.sin(t * 90) * (1 - t / .45), 9 * math.cos(t * 70) * (1 - t / .45)
    box = d.textbbox((W / 2, y), txt, font=f, anchor='mm'); pad = 34
    d.rounded_rectangle([box[0] - pad + dx, box[1] - pad * .7 + dy, box[2] + pad + dx, box[3] + pad * .7 + dy], radius=22, fill=tuple(col) + (235,))
    d.text((W / 2 + dx, y + dy), txt, font=f, fill=(16, 16, 16), anchor='mm')
    if strike and t > .35:
        e = ease((t - .35) / .2); ym = (box[1] + box[3]) / 2
        d.line([box[0] - 10, ym, box[0] - 10 + (box[2] - box[0] + 20) * e, ym], fill=(220, 20, 20), width=14)
def draw_count(layer, t, dur, col):
    k = min(2, int(max(0, t) / (dur / 3))); lt = max(0, t) - k * dur / 3
    f = font(F_HERO, int(330 * (1.8 - .8 * ease(lt / .15)))); d = ImageDraw.Draw(layer)
    d.text((W / 2, 760), str(3 - k), font=f, fill=col, stroke_width=12, stroke_fill=(0, 0, 0), anchor='mm')
_store_cache = {}
def store_badge(slug, name=None):
    """White pill top-right with the store's real logo from fastcut/assets/stores/<slug>.png (falls back to its name)."""
    if slug in _store_cache: return _store_cache[slug]
    p = os.path.join(HERE, 'assets', 'stores', slug + '.png'); fs = font(F_CAP, 34)
    if os.path.exists(p):
        lg = Image.open(p).convert('RGBA'); lg.thumbnail((260, 74), Image.LANCZOS)
        w = lg.width + 44; pill = Image.new('RGBA', (w, 96), (0, 0, 0, 0)); ImageDraw.Draw(pill).rounded_rectangle([0, 0, w - 1, 95], 30, fill=(255, 255, 255, 245))
        pill.alpha_composite(lg, (22, (96 - lg.height) // 2))
    else:
        txt = 'on ' + (name or slug.replace('-', ' ').title()); w = int(fs.getlength(txt) + 48)
        pill = Image.new('RGBA', (w, 80), (0, 0, 0, 0)); d = ImageDraw.Draw(pill); d.rounded_rectangle([0, 0, w - 1, 79], 30, fill=(255, 255, 255, 245)); d.text((24, 40), txt, font=fs, fill=(20, 20, 20), anchor='lm')
    _store_cache[slug] = pill; return pill
def chrome(layer, br, T, total, credit, store=None):
    if store: pb = store_badge(store['slug'], store.get('name')); layer.alpha_composite(pb, (W - 40 - pb.width, 60))
    d = ImageDraw.Draw(layer); d.rectangle([0, 0, W * T / total, 10], fill=br['accent'] + (255,))
    f = font(F_SMALL, 30); tw = f.getlength(br['tag'])
    d.rounded_rectangle([40, 70, 40 + tw + 36, 122], radius=26, fill=(0, 0, 0, 140)); d.text((58, 96), br['tag'], font=f, fill=(255, 255, 255), anchor='lm')
    if credit: d.text((W / 2, 1865), credit, font=font(F_SMALL, 26), fill=(255, 255, 255, 210), anchor='mm', stroke_width=2, stroke_fill=(0, 0, 0))

# ---------- audio ----------
def mix(spec, wavs, starts, total, out):
    N = int(total * SR) + SR; t = np.arange(N) / SR; rng = np.random.default_rng(7); voice = np.zeros(N, np.float32)
    for w, s in zip(wavs, starts):
        v = load_wav(w); a = int(s * SR); voice[a:a + len(v)] += v[:N - a]
    beat = 60 / 104; mus = np.zeros(N, np.float32); kt = np.arange(0, .35, 1 / SR)
    kick = np.sin(2 * np.pi * (48 + 90 * np.exp(-kt * 28)) * kt) * np.exp(-kt * 9); bt, k = 0.0, 0
    while bt < total - .3:
        a = int(bt * SR)
        if k % 2 == 0: mus[a:a + len(kick)] += kick[:N - a] * .55
        bt += beat; k += 1
    chords = [(110, 164.8, 220, 277.2), (98, 146.8, 196, 246.9), (87.3, 130.8, 174.6, 220), (98, 146.8, 196, 293.7)]; bar = beat * 4
    for i, ch in enumerate(chords * 30):
        s0 = int(i * bar * SR)
        if s0 >= N: break
        tt = t[s0:min(int((i + 1) * bar * SR), N)]
        seg = sum(np.sin(2 * np.pi * f * tt) * (.5 if j == 0 else .25) for j, f in enumerate(ch))
        mus[s0:s0 + len(tt)] += (seg * np.minimum(1, (tt - tt[0]) / .08) * np.exp(-(tt - tt[0]) * .5) * .16).astype(np.float32)
    sfx = np.zeros(N, np.float32)
    def put(at, x):
        s0 = max(0, int(at * SR)); sfx[s0:s0 + len(x)] += x[:max(0, N - s0)]
    def swoosh(at, g=.10):
        n = int(.28 * SR); x = rng.standard_normal(n).astype(np.float32)
        b = np.convolve(np.convolve(x, np.ones(160) / 160, 'same'), np.ones(160) / 160, 'same'); b /= np.abs(b).max() + 1e-6
        put(at - .14, b * np.sin(np.pi * np.linspace(0, 1, n)) ** 3 * g)
    def ping(at, f, g=.3, dec=6):
        tt = np.arange(int(.6 * SR)) / SR; put(at, np.sin(2 * np.pi * f * tt) * np.exp(-tt * dec) * g)
    def boom(at, g=.6):
        tt = np.arange(int(.6 * SR)) / SR; put(at, np.sin(2 * np.pi * (40 + 60 * np.exp(-tt * 12)) * tt) * np.exp(-tt * 5) * g)
    for i, (b, s) in enumerate(zip(spec['beats'], starts)):
        if i: swoosh(s)
        if b.get('hero'): ping(s + .2, 1320, .12, 14)
        if b.get('flash') or b.get('shake'): boom(s)
        if b.get('cash'): ping(s + 1.0, 1568, .22); ping(s + 1.08, 2093, .22)
        if b.get('count'):
            d = wav_len(wavs[i]) / 3
            for j in range(3): ping(s + j * d, 880, .2, 10)
    venv = np.convolve(np.abs(voice), np.ones(2400) / 2400, 'same')
    m = voice + mus * (1 - .6 * np.clip(venv / .04, 0, 1)) * .55 + sfx; m /= max(1, np.abs(m).max() / .95)
    with wave.open(out + '.raw.wav', 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((m * 32767).astype(np.int16).tobytes())
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', out + '.raw.wav', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=7', '-ar', '48000', out], check=True)

# ---------- main ----------
def make_bg(b, dur, brand):
    bg = b.get('bg') or {}
    if 'prod' in bg: return ProdBG(bg, dur, brand)
    if 'clip' in bg: return ClipBG(bg, dur, brand)
    if 'img' in bg: return ImgBG(bg, dur, brand)
    return KinBG(bg, dur, brand)

def render(spec, out, audio_dir=None, stills=False):
    brand = spec.get('brand', 'rr'); br = BRANDS[brand]; beats = spec['beats']
    assert 2 <= len(beats) <= 20, 'need 2-20 beats'
    work = out + '.work'; os.makedirs(work, exist_ok=True)
    if stills: lens = [max(.9, len(clean_vo(re.sub(r'\[[a-z]+\]|<[^>]+>', '', b['vo']))) / 16) for b in beats]; wavs = None
    else: wavs = make_voice(spec, work, audio_dir); lens = [wav_len(w) for w in wavs]
    starts, T = [], LEAD
    for L in lens: starts.append(T); T += L + GAP
    total = T + TAIL; ends = starts[1:] + [total]
    if not stills: mix(spec, wavs, starts, total, work + '/mix.wav')
    enc = None if stills else subprocess.Popen(
        ['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', work + '/mix.wav',
         '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '19', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', out],
        stdin=subprocess.PIPE)
    vig = vignette(); grain = np.random.default_rng(1).integers(-10, 10, (4, H // 2, W // 2, 1), dtype=np.int16) if br['grain'] else None
    fi, nfr, sheet = 0, int(total * FPS), []
    for bi, b in enumerate(beats):
        b0, b1 = (0 if bi == 0 else starts[bi]), ends[bi]; bg = make_bg(b, b1 - b0, brand)
        credit = bg.credit or spec.get('credit')
        words = parse_cap(b.get('cap')); wts = [len(w) + 2 for w, _ in words]
        times = [starts[bi] + .05 + lens[bi] * .92 * sum(wts[:k]) / max(1, sum(wts)) for k in range(len(words))]
        isprod = 'prod' in (b.get('bg') or {})
        hero_y = 1330 if isprod else 700; cap_y = (1510 if b.get('hero') else 1420) if isprod else 1180
        hero_t0 = starts[bi] - (.3 if bi == 0 else .05)   # first beat: hook already fully on screen at frame 0
        while fi < nfr and fi / FPS < b1:
            T_ = fi / FPS; lt = T_ - b0
            if stills and lt < (b1 - b0) * .7: fi += 1; continue
            f = bg.frame(lt).convert('RGB')
            if lt < .12 and bi:
                z = 1 + .10 * (1 - lt / .12); cw, ch = W / z, H / z
                f = f.resize((W, H), Image.BILINEAR, box=((W - cw) / 2, (H - ch) / 2, (W + cw) / 2, (H + ch) / 2))
            f = f.convert('RGBA'); f.alpha_composite(vig); layer = Image.new('RGBA', (W, H), (0, 0, 0, 0))
            if b.get('count'): draw_count(layer, T_ - starts[bi], lens[bi], br['hi'])
            draw_hero(layer, b.get('hero'), T_ - hero_t0, br['hi'] if isprod else br['accent'], b.get('shake'), b.get('strike'), hero_y)
            draw_caption(layer, words, times, T_, br, cap_y); chrome(layer, br, T_, total, credit, b.get('store')); f.alpha_composite(layer)
            if b.get('flash') and lt < .1 and bi: f = Image.blend(f, Image.new('RGBA', (W, H), (255, 255, 255, 255)), .7 * (1 - lt / .1))
            arr = np.asarray(f.convert('RGB'))
            if grain is not None: arr = (arr.astype(np.int16) + np.repeat(np.repeat(grain[fi % 4], 2, 0), 2, 1)).clip(0, 255).astype(np.uint8)
            if stills: sheet.append(Image.fromarray(arr).resize((270, 480))); fi = int(b1 * FPS); break
            enc.stdin.write(arr.tobytes()); fi += 1
    if stills:
        cols = min(7, len(sheet)); rows = math.ceil(len(sheet) / cols); c = Image.new('RGB', (270 * cols, 480 * rows))
        for k, im in enumerate(sheet): c.paste(im, ((k % cols) * 270, (k // cols) * 480))
        c.save(out + '.stills.png'); print('stills', out + '.stills.png')
    else:
        enc.stdin.close(); enc.wait()
        if enc.returncode: raise SystemExit('ffmpeg failed')
    print(f'duration {total:.1f}'); print('thumbnail_ms 400')
    return total

if __name__ == '__main__':
    a = sys.argv[1:]
    if a and a[0] == '--print-vo':
        for b in json.load(open(a[1]))['beats']: print(clean_vo(b['vo']))
        sys.exit(0)
    if len(a) < 2: print(__doc__); sys.exit(1)
    ad = a[a.index('--audio-dir') + 1] if '--audio-dir' in a else None
    render(json.load(open(a[0])), a[1], ad, '--stills' in a)

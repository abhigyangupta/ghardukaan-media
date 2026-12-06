"""Collab reel: GharDukaan x Glowkraft by Saumya. 1080x1920, 30 fps."""
import math, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps

sys.path.insert(0, '/home/claude/ghardukaan-media/generator')
from music import make_music

W, H, FPS = 1080, 1920, 30
HERE = os.path.dirname(os.path.abspath(__file__))
FD = '/home/claude/scratch/fonts/'
P = '/home/claude/ghardukaan-media/seller-photos/glowkraftbysaumya/glowkraftbysaumya--'
GD_ICON = Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gd-icon.png')).convert('RGB')
GK_LOGO = Image.open('/mnt/user-data/uploads/84e7d0dc-image.jpg').convert('RGB').crop((330, 30, 570, 215))

def tile(src, size, radius):
    t = src.resize(size, Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=1.5, percent=80)).convert('RGBA')
    m = Image.new('L', size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, size[0] - 1, size[1] - 1], radius, fill=255)
    t.putalpha(m); return t
def fade(im, a):
    im = im.copy(); im.putalpha(im.getchannel('A').point(lambda p: int(p * a))); return im
f = lambda n, s: ImageFont.truetype(FD + n, s)
PINK, DEEP, INK, CREAM, TERRA = (236, 120, 150), (158, 40, 74), (40, 26, 30), (255, 246, 240), (158, 61, 0)

from PIL import ImageEnhance
U = '/mnt/user-data/uploads/'
SRC = {'peony-rose-1': '59c759e9', 'peony-rose-2': '8fc5698e', 'lotus-candle': '84e7d0dc', 'rose-gel-glass': 'ac348639',
       'petite-gift-box': '8494698b', 'festive-gift-box': 'a6e19ecb', 'floral-platter': 'f38788d8',
       'mini-bubble-red-white': 'cc7ceaa1', 'mini-bubble-green-white': '8890996c', 'mini-bubble-christmas': 'ef7fe827'}
def load(name, crop=None):
    im = ImageOps.exif_transpose(Image.open(U + SRC[name] + '-image.jpg')).convert('RGB')
    if crop: im = im.crop(crop)
    im = ImageEnhance.Color(im).enhance(1.08); im = ImageEnhance.Contrast(im).enhance(1.04)
    return im
COVER = {'peony1', 'peony2', 'platter', 'gel', 'mini_rw', 'mini_gw', 'mini_x', 'petite', 'festive'}

IM = {
    'peony1': load('peony-rose-1'),
    'peony2': load('peony-rose-2'),
    'platter': load('floral-platter'),
    'gel': load('rose-gel-glass'),
    'lotus': load('lotus-candle', (0, 520, 900, 1320)),
    'mini_rw': load('mini-bubble-red-white'),
    'mini_gw': load('mini-bubble-green-white'),
    'mini_x': load('mini-bubble-christmas'),
    'petite': load('petite-gift-box'),
    'festive': load('festive-gift-box'),
}
_bg = {}
def frame_of(key, t, zoom_dir=1):
    """Photo filling a 1080x1920 frame: blurred cover behind, photo fit-to-width, slow zoom."""
    im = IM[key]
    if key in COVER:
        z = 1.0 + 0.07 * (t if zoom_dir > 0 else 1 - t)
        tw, th = int(W * z), int(H * z)
        ph = ImageOps.fit(im, (tw, th), Image.LANCZOS, centering=(0.5, 0.45))
        ph = ph.crop(((tw - W) // 2, (th - H) // 2, (tw - W) // 2 + W, (th - H) // 2 + H))
        ph = ph.filter(ImageFilter.UnsharpMask(radius=2, percent=60, threshold=2))
        return ph.convert('RGBA')
    if key not in _bg:
        _bg[key] = ImageOps.fit(im, (W // 4, H // 4)).filter(ImageFilter.GaussianBlur(12)).resize((W, H))
    base = _bg[key].copy()
    z = 1.0 + 0.06 * (t if zoom_dir > 0 else 1 - t)
    w = int(W * z); h = int(im.height * w / im.width)
    if h > H * z:  # tall photo: fit height instead
        h = int(H * z); w = int(im.width * h / im.height)
    ph = im.resize((w, h), Image.LANCZOS)
    base.paste(ph, ((W - w) // 2, (H - h) // 2 - 60))
    return base.convert('RGBA')


RUPEE_FONT = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def dtext(d, xy, s, font, fill, anchor='mm'):
    """Draw text centred at xy; the rupee sign comes from DejaVu (Jakarta lacks it)."""
    if '₹' not in s:
        d.text(xy, s, font=font, fill=fill, anchor=anchor); return
    rf = ImageFont.truetype(RUPEE_FONT, int(font.size * 0.92))
    parts = [(p, rf if p == '₹' else font) for p in s.replace('₹', '\0₹\0').split('\0') if p]
    w = sum(ft.getlength(p) for p, ft in parts); x = xy[0] - w / 2
    for p, ft in parts:
        d.text((x, xy[1]), p, font=ft, fill=fill, anchor='lm'); x += ft.getlength(p)

def tlen(d, s, font):
    rf = ImageFont.truetype(RUPEE_FONT, int(font.size * 0.92))
    return sum((rf if c == '₹' else font).getlength(c) for c in s)

def ease(x): x = max(0, min(1, x)); return 1 - (1 - x) ** 3

def card(img, lines, y, a=1.0):
    """Cream caption card with lines [(text, font, colour)], centred at y."""
    if a <= 0: return
    d0 = ImageDraw.Draw(img)
    hs = [ft.size * 1.25 for _, ft, _ in lines]
    wmax = max(tlen(d0, s, ft) for s, ft, _ in lines)
    bw, bh = wmax + 90, sum(hs) + 60
    lay = Image.new('RGBA', img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    off = int((1 - ease(a)) * 60)
    x0, y0 = (W - bw) / 2, y - bh / 2 + off
    d.rounded_rectangle([x0 + 6, y0 + 10, x0 + bw + 6, y0 + bh + 10], 34, fill=(0, 0, 0, int(70 * a)))
    d.rounded_rectangle([x0, y0, x0 + bw, y0 + bh], 34, fill=CREAM + (int(245 * a),))
    cy = y0 + 30
    for (s, ft, col), hh in zip(lines, hs):
        dtext(d, (W / 2, cy + hh / 2), s, ft, col + (int(255 * a),)); cy += hh
    img.alpha_composite(lay)

def pill(img, s, y, a=1.0, bg=DEEP, fg=(255, 255, 255), size=40):
    if a <= 0: return
    ft = f('pj800.ttf', size); d0 = ImageDraw.Draw(img)
    w = tlen(d0, s, ft) + 64; h = size + 40
    lay = Image.new('RGBA', img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    sc = 0.85 + 0.15 * ease(a)
    w2, h2 = w * sc, h * sc
    d.rounded_rectangle([(W - w2) / 2, y - h2 / 2, (W + w2) / 2, y + h2 / 2], h2 / 2, fill=bg + (int(255 * a),))
    dtext(d, (W / 2, y), s, f('pj800.ttf', int(size * sc)), fg + (int(255 * a),))
    img.alpha_composite(lay)

_TB = None
def topbar(img):
    global _TB
    if _TB is None:
        _TB = Image.new('RGBA', (W, 260), (0, 0, 0, 0)); d = ImageDraw.Draw(_TB)
        d.rounded_rectangle([250, 50, 830, 230], 40, fill=(255, 255, 255, 235))
        _TB.alpha_composite(tile(GD_ICON, (150, 150), 28), (285, 65))
        d.text((W / 2 - 5, 140), '×', font=f('pj700.ttf', 56), fill=(120, 80, 90, 255), anchor='mm')
        _TB.alpha_composite(tile(GK_LOGO, (200, 154), 28), (595, 63))
    img.alpha_composite(_TB, (0, 30))

# ---------- timeline from voice lines ----------
VO = [os.path.join(HERE, f'l{i}.mp3') for i in range(1, 8)]
dur = [float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', v])) for v in VO]
LEAD, GAP = 0.4, 0.35
starts, t = [], LEAD
for d_ in dur: starts.append(t); t += d_ + GAP
TOTAL = t + 1.6
bounds = [(starts[i] - (LEAD if i == 0 else GAP / 2), (starts[i + 1] - GAP / 2) if i < 6 else TOTAL) for i in range(7)]

H1, H2, B = f('pj800.ttf', 74), f('pj700.ttf', 46), f('pj500.ttf', 36)
GV = f('gv.ttf', 120)

def scene(i, lt, L):
    """lt: local time in scene, L: scene length."""
    u = lt / L
    if i == 0:
        keys = ['peony1', 'platter', 'gel', 'mini_x']
        k = min(3, int(lt / (L / 4)))
        img = frame_of(keys[k], (lt % (L / 4)) / (L / 4))
        topbar(img)
        card(img, [('Ye sab', H2, INK), ('haath se bani hain!', H1, DEEP)], 1520, lt / 0.4)
    elif i == 1:
        img = frame_of('festive', u)
        topbar(img)
        lay = Image.new('RGBA', img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        a = ease(lt / 0.5)
        d.rounded_rectangle([90, 1310, 990, 1720], 40, fill=CREAM + (int(245 * a),))
        d.text((W / 2, 1375), 'MEET SAUMYA  ·  GHAZIABAD', font=f('pj700.ttf', 34), fill=(120, 80, 90, int(255 * a)), anchor='mm')
        img.alpha_composite(lay); lay = Image.new('RGBA', img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        img.alpha_composite(fade(tile(GK_LOGO, (240, 185), 24), a), (420, 1428))
        d.text((W / 2, 1665), 'Handmade soy wax candles', font=B, fill=INK + (int(255 * a),), anchor='mm')
        img.alpha_composite(lay)
    elif i == 2:
        img = frame_of('peony1' if u < 0.5 else 'peony2', (u * 2) % 1)
        topbar(img)
        card(img, [('Peony Rose Candle', H2, INK), ('₹99', H1, DEEP)], 1560, lt / 0.4)
    elif i == 3:
        if u < 0.4:
            img = frame_of('lotus', u / 0.4); topbar(img)
            card(img, [('Lotus Candle', H2, INK), ('₹50', H1, DEEP)], 1560, lt / 0.4)
        else:
            v = (u - 0.4) / 0.6; k = ['mini_rw', 'mini_gw', 'mini_x'][min(2, int(v * 3))]
            img = frame_of(k, (v * 3) % 1); topbar(img)
            card(img, [('Mini Bubble Candles · 3 cm', H2, INK), ('₹25 each', H1, DEEP)], 1560, (lt - 0.4 * L) / 0.4)
    elif i == 4:
        img = frame_of('petite' if u < 0.5 else 'festive', (u * 2) % 1)
        topbar(img)
        card(img, [('Ready gift boxes', H2, INK), ('from ₹150', H1, DEEP)], 1560, lt / 0.4)
        pill(img, 'Christmas · Birthday · Return gifts', 1780, (lt - 0.6) / 0.4, size=34)
    elif i == 5:
        img = frame_of('platter' if u < 0.5 else 'gel', (u * 2) % 1)
        topbar(img)
        card(img, [('Colour & fragrance', H2, INK), ('aapki pasand ka', H1, DEEP)], 1480, lt / 0.4)
        pill(img, 'Delhi NCR delivery ₹49', 1720, (lt - 2.6) / 0.4, bg=TERRA)
    else:
        img = Image.new('RGBA', (W, H), (253, 236, 238, 255))
        d = ImageDraw.Draw(img)
        for (x, y, r) in [(120, 200, 260), (980, 1750, 300)]:
            d.ellipse([x - r, y - r, x + r, y + r], fill=(246, 205, 214, 255))
        img = img.filter(ImageFilter.GaussianBlur(30)).convert('RGBA')
        a = ease(lt / 0.5)
        # photo strip
        for j, k in enumerate(['peony1', 'mini_x', 'petite']):
            th = ImageOps.fit(IM[k], (300, 380)).convert('RGBA')
            m = Image.new('L', th.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, 299, 379], 28, fill=int(255 * a))
            img.paste(th, (60 + j * 330, 300 + int((1 - a) * 50)), m)
        lay = Image.new('RGBA', img.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
        img.alpha_composite(fade(tile(GK_LOGO, (480, 370), 36), a), (300, 735))
        b = ease((lt - 0.5) / 0.5)
        d.rounded_rectangle([70, 1150, 1010, 1320], 40, fill=(255, 255, 255, int(250 * b)))
        d.text((W / 2, 1200), 'Order online', font=f('pj700.ttf', 36), fill=(120, 80, 90, int(255 * b)), anchor='mm')
        d.text((W / 2, 1265), 'glowkraftbysaumya.ghardukaan.shop', font=f('pj800.ttf', 44), fill=DEEP + (int(255 * b),), anchor='mm')
        d.text((W / 2, 1375), 'Link in caption', font=f('pj700.ttf', 40), fill=INK + (int(255 * b),), anchor='mm')
        img.alpha_composite(lay)
        c = ease((lt - 1.2) / 0.5)
        if c > 0:
            img.alpha_composite(fade(tile(GD_ICON, (170, 170), 32), c), (290, 1450))
            d2 = ImageDraw.Draw(img)
            d2.text((490, 1505), 'GharDukaan', font=f('pj800.ttf', 60), fill=TERRA + (int(255 * c),), anchor='lm')
            d2.text((490, 1580), 'Apni Dukaan, Ab Online!', font=f('pj700.ttf', 34), fill=(120, 80, 90, int(255 * c)), anchor='lm')
    return img

def render(out_mp4):
    tmp = os.path.join(HERE, 'frames'); os.makedirs(tmp, exist_ok=True)
    N = int(TOTAL * FPS)
    proc = subprocess.Popen(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                             '-c:v', 'libx264', '-preset', 'slow', '-crf', '16', '-pix_fmt', 'yuv420p', os.path.join(HERE, 'video.mp4')], stdin=subprocess.PIPE)
    prev, fade = None, 6
    for n in range(N):
        t = n / FPS
        i = next(k for k, (a, b) in enumerate(bounds) if t < b or k == 6)
        a, b = bounds[i]
        img = scene(i, t - a, b - a).convert('RGB')
        proc.stdin.write(img.tobytes())
    proc.stdin.close(); proc.wait()
    # audio: voice lines placed at starts, music bed ducked
    filt, inputs = [], []
    for k, v in enumerate(VO):
        inputs += ['-i', v]
        filt.append(f'[{k}:a]aresample=44100,highpass=f=70,loudnorm=I=-16:TP=-2:LRA=7,aresample=44100,apad=pad_dur=0.3,adelay={int(starts[k]*1000)}|{int(starts[k]*1000)}[v{k}]')
    make_music(os.path.join(HERE, 'music.wav'), TOTAL, cues=[s for s in starts[1:-1]], seed=11, bpm=104)
    inputs += ['-i', os.path.join(HERE, 'music.wav'), '-i', os.path.join(HERE, 'video.mp4')]
    mix = ''.join(f'[v{k}]' for k in range(7))
    filt.append(f'{mix}amix=inputs=7:normalize=0[vo]')
    filt.append(f'[7:a]volume=0.16,afade=t=out:st={TOTAL-1.2}:d=1.2[mu]')
    filt.append('[vo][mu]amix=inputs=2:normalize=0:duration=longest,alimiter=limit=0.89:attack=5:release=80[a]')
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', *inputs, '-filter_complex', ';'.join(filt), '-map', '8:v', '-map', '[a]',
                    '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-t', f'{TOTAL:.2f}', '-movflags', '+faststart', out_mp4], check=True)

if __name__ == '__main__':
    if sys.argv[1] == 'preview':
        for i, (a, b) in enumerate(bounds):
            scene(i, (b - a) * 0.6, b - a).convert('RGB').save(os.path.join(HERE, f'prev{i}.jpg'), quality=80)
        print('total', round(TOTAL, 1), [round(x, 1) for x in starts])
    else:
        render(sys.argv[2])

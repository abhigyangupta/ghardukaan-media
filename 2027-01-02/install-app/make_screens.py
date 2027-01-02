#!/usr/bin/env python3
"""Drawn phone screens for the 'install the GharDukaan app' tutorial (2 Jan 2027).
Steps follow the app's own install guide (src/components/PWAInstallExperience.tsx):
Android Chrome: three-dot menu -> "Install app" / "Add to Home screen" -> Install.
iPhone Safari: Share -> "Add to Home Screen" -> Add. No Play Store / App Store download.
Usage: python3 make_screens.py OUT_DIR"""
import os, sys
from PIL import Image, ImageDraw, ImageFont

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
W, H = 1080, 1920
F = os.path.join(REPO, 'fastcut', 'fonts')
def fnt(n, s): return ImageFont.truetype(os.path.join(F, n), s)
BOLD = lambda s: fnt('Poppins-Bold.ttf', s)
SEMI = lambda s: fnt('Inter-SemiBold.otf', s)
SYM = Image.open(os.path.join(REPO, 'generator', 'assets', 'symbol.png')).convert('RGBA')
ORANGE, CREAM, INK, GREY = (158, 61, 0), (255, 248, 239), (30, 27, 19), (120, 112, 104)
HL = (255, 196, 0)
# phone: screen area
PX, PY, PW, PH = 170, 150, 740, 1330

def base(bg=(255, 236, 214)):
    im = Image.new('RGB', (W, H), bg); d = ImageDraw.Draw(im)
    d.rounded_rectangle([PX - 22, PY - 22, PX + PW + 22, PY + PH + 22], 70, fill=(24, 24, 28))
    d.rounded_rectangle([PX, PY, PX + PW, PY + PH], 52, fill=(255, 255, 255))
    d.rounded_rectangle([PX + PW // 2 - 80, PY + 14, PX + PW // 2 + 80, PY + 44], 15, fill=(24, 24, 28))
    d.text((PX + 44, PY + 14), '6:00', font=SEMI(26), fill=INK)
    return im, d

def icon(im, x, y, s, label=True, d=None):
    d = d or ImageDraw.Draw(im)
    d.rounded_rectangle([x, y, x + s, y + s], s // 4, fill=CREAM)
    lg = SYM.copy(); lg.thumbnail((int(s * .72), int(s * .72)))
    im.paste(lg, (x + (s - lg.width) // 2, y + (s - lg.height) // 2), lg)
    if label:
        t = 'GharDukaan'; f = SEMI(24); w = d.textlength(t, font=f)
        d.text((x + s / 2 - w / 2, y + s + 10), t, font=f, fill=(255, 255, 255))

def ring(d, box, r=22):
    x0, y0, x1, y1 = box
    for k in range(6): d.rounded_rectangle([x0 - 10 - k, y0 - 10 - k, x1 + 10 + k, y1 + 10 + k], r, outline=HL)

def page(d, im, top, bottom):
    """GharDukaan homepage look (simplified) between top and bottom y."""
    d.rectangle([PX, top, PX + PW, bottom], fill=CREAM)
    lg = SYM.copy(); lg.thumbnail((70, 70)); im.paste(lg, (PX + 40, top + 30), lg)
    d.text((PX + 125, top + 42), 'GharDukaan', font=BOLD(36), fill=ORANGE)
    d.text((PX + 40, top + 150), 'Apni Dukaan.', font=BOLD(58), fill=INK)
    d.text((PX + 40, top + 225), 'Apne Phone Se.', font=BOLD(58), fill=ORANGE)
    for i, w in enumerate([560, 600, 420]):
        d.rounded_rectangle([PX + 40, top + 340 + i * 40, PX + 40 + w, top + 360 + i * 40], 10, fill=(236, 224, 208))
    d.rounded_rectangle([PX + 40, top + 490, PX + 400, top + 570], 40, fill=ORANGE)
    d.text((PX + 80, top + 508), 'Dukaan banao', font=BOLD(32), fill=(255, 255, 255))
    for i in range(2):
        x = PX + 40 + i * 340
        d.rounded_rectangle([x, top + 640, x + 320, top + 940], 28, fill=(255, 255, 255), outline=(235, 220, 200), width=3)

def chrome_bar(d):
    y = PY + 60
    d.rectangle([PX, y, PX + PW, y + 100], fill=(245, 245, 245))
    d.rounded_rectangle([PX + 30, y + 18, PX + PW - 110, y + 82], 32, fill=(232, 232, 232))
    d.text((PX + 60, y + 32), 'ghardukaan.shop', font=SEMI(30), fill=INK)
    dots = (PX + PW - 60, y + 50)
    for k in (-18, 0, 18): d.ellipse([dots[0] - 6, dots[1] + k - 6, dots[0] + 6, dots[1] + k + 6], fill=INK)
    return dots

def safari_bar(d):
    y = PY + PH - 190
    d.rectangle([PX, y, PX + PW, PY + PH - 30], fill=(246, 246, 246))
    d.rounded_rectangle([PX + 40, y + 20, PX + PW - 40, y + 80], 20, fill=(228, 228, 228))
    t = 'ghardukaan.shop'; f = SEMI(28); w = d.textlength(t, font=f)
    d.text((PX + PW / 2 - w / 2, y + 33), t, font=f, fill=INK)
    # toolbar: back, forward, share, book, tabs
    ty = y + 118; xs = [PX + 90 + i * (PW - 180) / 4 for i in range(5)]
    d.line([xs[0] + 10, ty - 14, xs[0] - 6, ty, xs[0] + 10, ty + 14], fill=(0, 122, 255), width=5)
    d.line([xs[1] - 10, ty - 14, xs[1] + 6, ty, xs[1] - 10, ty + 14], fill=(190, 190, 190), width=5)
    sx = xs[2]  # share icon: box + up arrow
    d.rectangle([sx - 18, ty - 8, sx + 18, ty + 24], outline=(0, 122, 255), width=4)
    d.rectangle([sx - 8, ty - 12, sx + 8, ty - 4], fill=(246, 246, 246))
    d.line([sx, ty - 30, sx, ty + 8], fill=(0, 122, 255), width=4)
    d.line([sx - 11, ty - 19, sx, ty - 30, sx + 11, ty - 19], fill=(0, 122, 255), width=4)
    d.rectangle([xs[3] - 18, ty - 16, xs[3] + 18, ty + 18], outline=(0, 122, 255), width=4)
    d.rounded_rectangle([xs[4] - 16, ty - 16, xs[4] + 16, ty + 16], 5, outline=(0, 122, 255), width=4)
    return (sx, ty)

def dim(im, a):
    m = Image.new('L', im.size, 0); ImageDraw.Draw(m).rounded_rectangle([PX, PY, PX + PW, PY + PH], 52, fill=int(255 * a))
    return Image.composite(Image.new('RGB', im.size, (0, 0, 0)), im, m)

def save(im, n): im.save(os.path.join(OUT, n)); print(n)

# 01 home screen with GharDukaan icon
def home(n, highlight=False):
    im, d = base()
    d.rounded_rectangle([PX, PY, PX + PW, PY + PH], 52, fill=(52, 86, 140))
    d.rounded_rectangle([PX + PW // 2 - 80, PY + 14, PX + PW // 2 + 80, PY + 44], 15, fill=(24, 24, 28))
    d.text((PX + 44, PY + 14), '6:00', font=SEMI(26), fill=(255, 255, 255))
    s, gx, gy = 130, PX + 60, PY + 140
    for r in range(4):
        for c in range(4):
            x, y = gx + c * 165, gy + r * 200
            if (r, c) == (1, 1):
                icon(im, x, y, s, d=d)
                if highlight: ring(d, (x, y, x + s, y + s), 36)
            else:
                d.rounded_rectangle([x, y, x + s, y + s], 32, fill=(255, 255, 255, ) if False else (96, 128, 178))
    save(im, n)
home('01_home.png'); home('11_home_tap.png', True)

# 03 Android Chrome page, 04 dots highlighted
for n, hl in (('03_chrome.png', False), ('04_chrome_dots.png', True)):
    im, d = base(); dots = chrome_bar(d); page(d, im, PY + 160, PY + PH - 30)
    if hl: ring(d, (dots[0] - 26, dots[1] - 34, dots[0] + 26, dots[1] + 34), 20)
    save(im, n)

# 05 Chrome menu open
im, d = base(); dots = chrome_bar(d); page(d, im, PY + 160, PY + PH - 30)
d.rectangle([PX, PY + 160, PX + PW, PY + PH - 30], fill=(0, 0, 0))
im = Image.blend(Image.open(os.path.join(OUT, '03_chrome.png')), im, 0.35); d = ImageDraw.Draw(im)
mx0, my0, mx1 = PX + PW - 470, PY + 90, PX + PW - 20
items = ['New tab', 'History', 'Bookmarks', 'Install app', 'Add to Home screen', 'Settings']
d.rounded_rectangle([mx0, my0, mx1, my0 + 90 * len(items) + 30], 24, fill=(255, 255, 255))
for i, t in enumerate(items):
    y = my0 + 20 + i * 90
    d.text((mx0 + 40, y + 20), t, font=SEMI(32), fill=INK)
    if t in ('Install app', 'Add to Home screen'): ring(d, (mx0 + 20, y + 6, mx1 - 20, y + 80), 16)
save(im, '05_chrome_menu.png')

# 06 Install dialog
im = Image.open(os.path.join(OUT, '03_chrome.png')).copy()
im = dim(im, 0.45); d = ImageDraw.Draw(im)
bx0, by0, bx1, by1 = PX + 50, PY + 470, PX + PW - 50, PY + 860
d.rounded_rectangle([bx0, by0, bx1, by1], 30, fill=(255, 255, 255))
d.text((bx0 + 40, by0 + 36), 'Install app', font=BOLD(40), fill=INK)
icon(im, bx0 + 40, by0 + 120, 100, label=False, d=d)
d.text((bx0 + 165, by0 + 130), 'GharDukaan', font=BOLD(34), fill=INK)
d.text((bx0 + 165, by0 + 180), 'ghardukaan.shop', font=SEMI(28), fill=GREY)
d.text((bx1 - 330, by1 - 90), 'Cancel', font=BOLD(32), fill=(26, 115, 232))
d.rounded_rectangle([bx1 - 180, by1 - 105, bx1 - 30, by1 - 35], 35, fill=(26, 115, 232))
d.text((bx1 - 150, by1 - 94), 'Install', font=BOLD(32), fill=(255, 255, 255))
ring(d, (bx1 - 180, by1 - 105, bx1 - 30, by1 - 35), 35)
save(im, '06_chrome_install.png')

# 07 Safari page, 08 share highlighted
for n, hl in (('07_safari.png', False), ('08_safari_share.png', True)):
    im, d = base(); page(d, im, PY + 60, PY + PH - 190); sh = safari_bar(d)
    if hl: ring(d, (sh[0] - 34, sh[1] - 40, sh[0] + 34, sh[1] + 34), 18)
    save(im, n)

# 09 Share sheet with Add to Home Screen
im = Image.open(os.path.join(OUT, '07_safari.png')).copy()
im = dim(im, 0.4); d = ImageDraw.Draw(im)
sy = PY + 520
d.rounded_rectangle([PX, sy, PX + PW, PY + PH], 40, fill=(242, 242, 247))
d.text((PX + 40, sy + 40), 'ghardukaan.shop', font=BOLD(32), fill=INK)
rows = ['Copy', 'Add to Reading List', 'Add Bookmark', 'Add to Home Screen', 'Find on Page']
for i, t in enumerate(rows):
    y = sy + 120 + i * 110
    d.rounded_rectangle([PX + 30, y, PX + PW - 30, y + 95], 18, fill=(255, 255, 255))
    d.text((PX + 60, y + 28), t, font=SEMI(32), fill=INK)
    if t == 'Add to Home Screen':
        d.rounded_rectangle([PX + PW - 110, y + 22, PX + PW - 60, y + 72], 10, outline=INK, width=4)
        d.text((PX + PW - 97, y + 16), '+', font=BOLD(40), fill=INK)
        ring(d, (PX + 30, y, PX + PW - 30, y + 95), 18)
save(im, '09_share_sheet.png')

# 10 Add to Home Screen confirm
im, d = base((255, 236, 214)); d.rounded_rectangle([PX, PY + 60, PX + PW, PY + PH], 40, fill=(242, 242, 247))
ty = PY + 90
d.text((PX + 40, ty), 'Cancel', font=SEMI(32), fill=(0, 122, 255))
t = 'Add to Home Screen'; f = BOLD(32); w = d.textlength(t, font=f); d.text((PX + PW / 2 - w / 2, ty), t, font=f, fill=INK)
d.text((PX + PW - 110, ty), 'Add', font=BOLD(34), fill=(0, 122, 255))
ring(d, (PX + PW - 125, ty - 8, PX + PW - 30, ty + 48), 14)
d.rounded_rectangle([PX + 30, ty + 110, PX + PW - 30, ty + 330], 20, fill=(255, 255, 255))
icon(im, PX + 60, ty + 150, 140, label=False, d=d)
d.text((PX + 230, ty + 165), 'GharDukaan', font=BOLD(36), fill=INK)
d.text((PX + 230, ty + 225), 'ghardukaan.shop', font=SEMI(28), fill=GREY)
save(im, '10_add_confirm.png')

# Framed copies for the reel: zoom k around a focus point, placed at (tx, ty), clear of the caption (y ~1180).
def frame(src, dst, k, f, t):
    im = Image.open(os.path.join(OUT, src)); big = im.resize((int(W * k), int(H * k)), Image.LANCZOS)
    x0 = min(max(0, int(f[0] * k - t[0])), big.width - W); y0 = min(max(0, int(f[1] * k - t[1])), big.height - H)
    big.crop((x0, y0, x0 + W, y0 + H)).save(os.path.join(OUT, dst)); print(dst)
frame('04_chrome_dots.png', 'f04.png', 1.6, (850, 260), (760, 480))
frame('05_chrome_menu.png', 'f05.png', 1.45, (755, 520), (560, 640))
frame('08_safari_share.png', 'f08.png', 1.9, (540, 1400), (540, 850))
frame('09_share_sheet.png', 'f09.png', 1.25, (540, 1110), (540, 760))
frame('10_add_confirm.png', 'f10.png', 1.5, (720, 300), (600, 560))

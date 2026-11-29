"""DNDTricks vertical reel renderer (1080x1920 @30fps). PIL frames piped to ffmpeg, one file per scene."""
import math, os, subprocess, sys, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
TEAL = (29, 158, 117); DEEP = (15, 110, 86); DARK = (8, 58, 46)
AMBER = (239, 159, 39); INK = (44, 44, 42); GREY = (120, 119, 114)
TINT = (225, 245, 238); WHITE = (255, 255, 255); CREAM = (247, 247, 245)
GLOW = AMBER

# Background themes. The DNDTricks logo, teal chips and amber accents stay the same in every theme;
# only the background colours and glow change, so reels look different but stay on-brand.
THEMES = {
    "teal":  {"DEEP": (15, 110, 86), "DARK": (8, 58, 46),  "GLOW": AMBER},          # brand default
    "night": {"DEEP": (30, 41, 99),  "DARK": (11, 15, 38), "GLOW": (29, 158, 117)},
    "berry": {"DEEP": (120, 24, 64), "DARK": (48, 8, 26),  "GLOW": AMBER},
    "ink":   {"DEEP": (44, 44, 54),  "DARK": (14, 14, 18), "GLOW": (29, 158, 117)},
}

def set_theme(name, *modules):
    """Switch the background theme. Pass every module that did `from reel import *` (e.g. scenes)."""
    global _BG
    th = THEMES.get(name or "teal", THEMES["teal"])
    for m in (sys.modules[__name__],) + modules:
        for k, v in th.items(): setattr(m, k, v)
    _BG = None

GF = "/usr/share/fonts/truetype/google-fonts/"
_fc = {}
def F(size, w="Bold"):
    k = (size, w)
    if k not in _fc:
        _fc[k] = ImageFont.truetype(GF + f"Poppins-{w}.ttf", size)
    return _fc[k]

# ---------- easing ----------
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def prog(t, start, dur): return clamp((t - start) / dur)
def out_cubic(x): return 1 - (1 - x) ** 3
def out_back(x, s=1.7):
    x -= 1; return x * x * ((s + 1) * x + s) + 1
def in_out(x): return 4*x*x*x if x < .5 else 1 - (-2*x+2)**3/2

# ---------- assets ----------
_emo = {}
def emoji(ch, size):
    k = (ch, size)
    if k not in _emo:
        f = ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf", 109)
        im = Image.new("RGBA", (160, 160), (0, 0, 0, 0))
        ImageDraw.Draw(im).text((80, 80), ch, font=f, embedded_color=True, anchor="mm")
        im = im.crop(im.getbbox())
        r = size / max(im.size)
        _emo[k] = im.resize((max(1, int(im.width*r)), max(1, int(im.height*r))), Image.LANCZOS)
    return _emo[k]

def logo(size):
    s = 4; S = size * s
    im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, S-1, S-1], radius=int(S*9/34), fill=TEAL)
    pts = [(18.842,6.5),(11.742,17.9),(17.0,17.9),(15.158,27.5),(22.258,16.1),(17.0,16.1)]
    d.polygon([(x/34*S, y/34*S) for x, y in pts], fill=AMBER)
    return im.resize((size, size), Image.LANCZOS)

def make_bg(seed=1):
    bg = Image.new("RGB", (W, H), DARK)
    px = Image.linear_gradient("L").resize((W, H))
    top = Image.new("RGB", (W, H), DEEP)
    bg = Image.composite(DARK and Image.new("RGB", (W, H), DARK), top, px)
    glow = Image.new("L", (W, H), 0); g = ImageDraw.Draw(glow)
    g.ellipse([W-520, -380, W+420, 520], fill=90)
    g.ellipse([-480, H-700, 420, H+200], fill=55)
    glow = glow.filter(ImageFilter.GaussianBlur(160))
    amb = Image.new("RGB", (W, H), GLOW)
    bg = Image.composite(amb, bg, glow.point(lambda v: int(v*0.55)))
    return bg

def dots_layer(t, seed=3):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    rnd = random.Random(seed)
    for _ in range(46):
        x0, y0 = rnd.uniform(0, W), rnd.uniform(0, H)
        sp = rnd.uniform(12, 30); r = rnd.choice([3, 4, 5, 6])
        a = rnd.choice([40, 60, 85])
        y = (y0 - t*sp) % H; x = x0 + 14*math.sin(t*0.6 + y0)
        col = (255, 255, 255, a) if rnd.random() < .7 else (*AMBER, a+40)
        d.ellipse([x-r, y-r, x+r, y+r], fill=col)
    return lay

_BG = None
def base(t):
    global _BG
    if _BG is None:
        _BG = make_bg()
    im = _BG.copy().convert("RGBA")
    im.alpha_composite(dots_layer(t))
    return im

def header(im, date_txt="28 NOV"):
    lg = logo(84); im.alpha_composite(lg, (72, 96))
    d = ImageDraw.Draw(im)
    d.text((176, 138), "DNDTricks", font=F(52), fill=WHITE, anchor="lm")
    if date_txt:
        f = F(34, "Medium"); tw = d.textlength(date_txt, font=f)
        x1 = W - 72; x0 = x1 - tw - 56
        d.rounded_rectangle([x0, 108, x1, 168], radius=30, outline=AMBER, width=3)
        d.text(((x0+x1)/2, 139), date_txt, font=f, fill=AMBER, anchor="mm")

def shadow_card(im, box, radius=56, fill=WHITE, blur=40, alpha=110, dy=26):
    x0, y0, x1, y1 = box
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([x0, y0+dy, x1, y1+dy], radius=radius, fill=(0, 20, 14, alpha))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(blur)))
    ImageDraw.Draw(im).rounded_rectangle(box, radius=radius, fill=fill)

def wrap(d, text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        test = (cur + " " + w).strip()
        if d.textlength(test, font=font) <= maxw: cur = test
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def rupee(v): return "₹" + f"{int(round(v)):,}"

def text_rise(im, xy, txt, font, fill, p, anchor="mm", dist=60):
    """text that fades + rises in with progress p (0..1)."""
    if p <= 0: return
    e = out_cubic(p)
    lay = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(lay).text((xy[0], xy[1] + dist*(1-e)), txt, font=font, fill=(*fill[:3], int(255*e)), anchor=anchor)
    im.alpha_composite(lay)

def paste_scaled(im, sprite, cx, cy, scale, alpha=1.0, rot=0):
    if scale <= 0.01 or alpha <= 0: return
    sp = sprite
    if rot: sp = sp.rotate(rot, resample=Image.BICUBIC, expand=True)
    w, h = max(1, int(sp.width*scale)), max(1, int(sp.height*scale))
    sp = sp.resize((w, h), Image.LANCZOS)
    if alpha < 1:
        a = sp.getchannel("A").point(lambda v: int(v*alpha)); sp.putalpha(a)
    im.alpha_composite(sp, (int(cx - w/2), int(cy - h/2)))

def badge_sprite(pct):
    S = 300; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    # starburst
    n = 18; pts = []
    for i in range(n*2):
        r = 146 if i % 2 == 0 else 128
        a = math.pi*i/n
        pts.append((S/2 + r*math.cos(a), S/2 + r*math.sin(a)))
    d.polygon(pts, fill=AMBER)
    d.text((S/2, S/2 - 22), f"{pct}%", font=F(96), fill=(65, 36, 2), anchor="mm")
    d.text((S/2, S/2 + 58), "OFF", font=F(48), fill=(65, 36, 2), anchor="mm")
    return im

# ---------- encoder ----------
def encode(path, nframes, draw):
    tmp = path[:-4] + ".part.mp4"
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
           "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast",
           "-crf", "18", "-pix_fmt", "yuv420p", "-r", str(FPS), tmp]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for i in range(nframes):
        p.stdin.write(draw(i / FPS).convert("RGB").tobytes())
    p.stdin.close()
    if p.wait() == 0: os.replace(tmp, path)
    else: raise SystemExit(f"ffmpeg failed for {path}")

def concat(parts, out):
    lst = out + ".txt"
    with open(lst, "w") as f:
        for pth in parts: f.write(f"file '{os.path.abspath(pth)}'\n")
    tmp = out[:-4] + ".part.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst,
                    "-c", "copy", "-movflags", "+faststart", tmp], check=True)
    os.replace(tmp, out)

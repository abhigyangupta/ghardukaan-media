"""Randomly Relevant reel renderer (smooth documentary motion-graphics style, owner-approved 3 Dec 2026).

python3 make_rr.py spec.json out.mp4 [--dry]      (--dry = silent placeholder audio, spends no AI Awaaz characters)
python3 make_rr.py spec.json out.mp4 --stills     (draws 2 frames per scene into ./stills for checking; uses --dry timing)
python3 make_rr.py spec.json out.mp4 --audio-dir DIR   (use DIR/s1.mp3..sN.mp3 made beforehand, one per scene; the LAST
                                                        file must include end_vo. Make them with the AI Awaaz connector:
                                                        generate_speech with the voice_id + language that --print-vo
                                                        shows for the spec's "lang", model v2, speed 1.05,
                                                        text = each line printed by --print-vo)
python3 make_rr.py spec.json - --print-vo          (prints the exact VO line per scene, as JSON; voice settings go to stderr)

Languages ("lang", default "en"), from 6 Dec 2026:
  "en"       English VO, voice "Suresh" AIA-STFX-F2JT-6HWQ, language en-IN.
  "hinglish" Everyday Hindi-English mix, voice "Mohit" AIA-R4HQ-HV3J-XPQP (calm Hindi narrator), language hi-IN.
  "hi"       Simple spoken Hindi (no heavy Sanskrit words), same voice and language as "hinglish".
  For "hinglish" and "hi", write every "vo" (and "end_vo") in DEVANAGARI so the voice reads it right (English words
  too: "साइंटिस्ट्स", numbers as Hindi words), and write every "sub", "end_sub", headline and on-screen text in ROMAN
  letters (Hinglish), because the fonts are Latin-only. The renderer refuses Devanagari on screen.
  Suggested ending: "end_vo": "रैंडम... या रेलेवेंट?", "end_sub": "Random… ya relevant?".

Needs env AIAWAAZ_KEY for the voice (AI Awaaz "Suresh", Indian-English narrator, model v2 Studio). No fallback voice:
if AI Awaaz fails the render stops (the brand voice must stay consistent).

spec.json
{
  "id": "mars-jellyfish",                       # slug, used for file names / posted.json
  "pillar": "space" | "science" | "india" | "myth",   # picks the background + accent
  "scenes": [                                    # 4-7 scenes, ~25-50 s total VO
    {"type": "title",    "headline": ["NASA'S", "JELLYFISH ON MARS?"], "accent": "IT WASN'T THERE", "glyph": "?", "vo": "..."}   # glyph: big faint background mark (default "?", "" for none),
    {"type": "stat",     "headline": ["..",".."], "value": "~750°C", "label": "surface temperature", "count": true, "vo": "..."},
    {"type": "compare",  "headline": [".."], "left": ["MOST SHOWERS", "comet dust"], "right": ["GEMINIDS", "a rock"], "vo": "..."},
    {"type": "timeline", "headline": [".."], "nodes": [["26 APR", "captured"], ["AUG", "spotted"], ["29 OCT", "announced"]], "vo": "..."},
    {"type": "bars",     "headline": [".."], "bars": [["Normal ice", 1, "1×"], ["Super ice", 10, "10×"]], "vo": "..."},
    {"type": "card",     "headline": [".."], "rows": [["PEAK NIGHT", "13–14 DEC"], ["LOOK UP", "~2 AM"]], "vo": "..."},
    {"type": "verdict",  "headline": [".."], "claim": "A jellyfish floating on Mars", "verdict": "FALSE", "note": "a cosmic ray hit the camera", "vo": "..."},
    {"type": "quote",    "headline": [".."], "text": "The system should not exist.", "who": "Patrick Dufour, astrophysicist", "vo": "..."}
  ],
  "end_vo": "Random... or relevant?",           # spoken at the end of the last scene; the end card is automatic
  "end_sub": "Random… or relevant?",            # optional: subtitle for end_vo (required when end_vo is Devanagari)
  "lang": "en" | "hinglish" | "hi",             # optional, default "en" (see Languages above)
  "format": "story"                              # optional label for posted.json (story, quiz, top3, myth, vs, rapid...)
}
Optional per scene: "sub" = on-screen subtitle text when it should differ from "vo" (numerals, °C, ₹...).
Headlines: 1-2 short lines, UPPERCASE, max ~18 characters per line. Every claim must be sourced (see README).
"""
import json, math, os, random, re, subprocess, sys, tempfile, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
W, H, FPS = 1080, 1920, 30
FD = os.path.join(HERE, "fonts")
ANTON, INTER_B, INTER_SB, INTER_M = (os.path.join(FD, f) for f in ("Anton-Regular.ttf", "Inter-Bold.otf", "Inter-SemiBold.otf", "Inter-Medium.otf"))
WHITE, MUTED, NAVY = (242, 240, 234), (150, 160, 185), (11, 16, 32)
PILLARS = {  # top colour, bottom colour, accent, particle colour
    "space":   ((6, 9, 22), (18, 26, 52), (255, 181, 71), (235, 235, 245)),
    "science": ((4, 18, 22), (10, 40, 48), (90, 225, 200), (190, 240, 235)),
    "india":   ((24, 8, 14), (58, 20, 30), (255, 170, 60), (255, 220, 170)),
    "myth":    ((14, 14, 18), (34, 30, 38), (255, 95, 80), (220, 220, 225)),
}
GREEN, RED = (90, 210, 130), (255, 95, 80)
VOICE, SPEED, TEMPO = "AIA-STFX-F2JT-6HWQ", 1.05, 1.07
LANGS = {"en": ("AIA-STFX-F2JT-6HWQ", "en-IN", "Suresh"), "hinglish": ("AIA-R4HQ-HV3J-XPQP", "hi-IN", "Mohit"),
         "hi": ("AIA-R4HQ-HV3J-XPQP", "hi-IN", "Mohit")}
DEVA = re.compile("[\u0900-\u097F]")
LEAD, GAP, TAIL = 0.4, 0.3, 1.6

_fc = {}
def font(p, s):
    if (p, s) not in _fc: _fc[(p, s)] = ImageFont.truetype(p, s)
    return _fc[(p, s)]
def ease(t): t = max(0.0, min(1.0, t)); return 1 - (1 - t) ** 3
def ramp(t, a, b): return max(0.0, min(1.0, (t - a) / (b - a))) if b > a else float(t >= a)
def rgba(c, a): return tuple(c[:3]) + (int(255 * max(0, min(1, a))),)

# ---------------- background ----------------
_BG = {}
def background(pillar, seed):
    k = (pillar, seed)
    if k in _BG: return _BG[k]
    top, bot, acc, pc = PILLARS[pillar]
    yy = np.linspace(0, 1, H)[:, None, None]
    arr = np.array(top, np.float32) * (1 - yy) + np.array(bot, np.float32) * yy
    img = Image.fromarray(np.broadcast_to(arr, (H, W, 3)).clip(0, 255).astype(np.uint8))
    d = ImageDraw.Draw(img); rng = random.Random(seed)
    if pillar == "space":
        for _ in range(420):
            x, y, r, b = rng.uniform(0, W), rng.uniform(0, H), rng.choice([1, 1, 1, 1.5, 2, 2.5]), rng.randint(120, 255)
            d.ellipse([x - r, y - r, x + r, y + r], fill=(b, b, min(255, b + 15)))
        band = Image.new("L", (W, H), 0)
        ImageDraw.Draw(band).polygon([(-200, 1500), (W + 200, 300), (W + 200, 700), (-200, 1900)], fill=38)
        img = Image.composite(Image.new("RGB", (W, H), (70, 80, 130)), img, band.filter(ImageFilter.GaussianBlur(160)))
    elif pillar == "science":
        for x in range(0, W, 90): d.line([x, 0, x, H], fill=tuple(int(c * 1.6) for c in top), width=1)
        for y in range(0, H, 90): d.line([0, y, W, y], fill=tuple(int(c * 1.6) for c in top), width=1)
    elif pillar == "india":
        for r in range(140, 1400, 90):
            d.ellipse([W / 2 - r, 980 - r, W / 2 + r, 980 + r], outline=tuple(min(255, int(c * 1.35)) for c in bot), width=2)
    else:
        for _ in range(160):
            x, y = rng.uniform(0, W), rng.uniform(0, H)
            d.line([x, y, x + rng.uniform(20, 80), y], fill=(40, 40, 48), width=2)
    vig = Image.new("L", (W, H), 0); ImageDraw.Draw(vig).ellipse([-300, -200, W + 300, H + 200], fill=255)
    img = Image.composite(img, Image.new("RGB", (W, H), (3, 5, 10)), vig.filter(ImageFilter.GaussianBlur(220)))
    _BG[k] = img.convert("RGBA")
    return _BG[k]

def particles(lay, pillar, t, seed, n=40):
    d = ImageDraw.Draw(lay); rng = random.Random(seed); pc = PILLARS[pillar][3]
    for _ in range(n):
        x0, y0, sp, r = rng.uniform(0, W), rng.uniform(0, H), rng.uniform(6, 22), rng.choice([1.5, 2, 2.5, 3])
        x = (x0 + t * sp * 0.4) % W; y = (y0 - t * sp) % H
        a = 0.25 + 0.25 * math.sin(t * 1.3 + x0)
        d.ellipse([x - r, y - r, x + r, y + r], fill=rgba(pc, a))

def glow(layer, radius=16): return Image.alpha_composite(layer.filter(ImageFilter.GaussianBlur(radius)), layer)

# ---------------- text helpers ----------------
def text_c(d, y, s, f, col, a=1.0, x=None):
    if a > 0: d.text((W / 2 if x is None else x, y), s, font=f, fill=rgba(col, a), anchor="ma")

def fit(d, s, path, size, maxw):
    while size > 30 and d.textlength(s, font=font(path, size)) > maxw: size -= 4
    return font(path, size)

def headline(d, lines, t, y0=240, size=112):
    for i, ln in enumerate(lines[:2]):
        a = ease(ramp(t, i * 0.18, i * 0.18 + 0.45))
        f = fit(d, ln, ANTON, size, 980)
        text_c(d, y0 + i * size * 1.08 + (1 - a) * 40, ln, f, WHITE, a)

def pill(d, cx, y, s, f, fg, bg, a=1.0, pad=(26, 14)):
    if a <= 0: return
    tw = d.textlength(s, font=f); asc, desc = f.getmetrics(); h = asc + desc
    d.rounded_rectangle([cx - tw / 2 - pad[0], y - pad[1], cx + tw / 2 + pad[0], y + h + pad[1]], radius=(h + 2 * pad[1]) // 2, fill=rgba(bg, 0.9 * a))
    d.text((cx, y), s, font=f, fill=rgba(fg, a), anchor="ma")

def wrap(d, s, f, maxw):
    out, cur = [], ""
    for w in s.split():
        t2 = (cur + " " + w).strip()
        if d.textlength(t2, font=f) > maxw and cur: out.append(cur); cur = w
        else: cur = t2
    return out + ([cur] if cur else [])

def watermark(d): d.text((W - 70, 120), "RR", font=font(ANTON, 54), fill=WHITE + (60,), anchor="ra")

# ---------------- scenes (y range for content: ~520-1360; subtitles live at 1430+) ----------------
def sc_title(d, s, t, T, acc, lay):
    g = s.get("glyph", "?")
    if g:
        ga = ease(ramp(t, 0.2, 1.0)) * 0.16
        text_c(d, 560 + (1 - ga / 0.16) * 30, g, fit(d, g, ANTON, 520, 900), acc, ga)
    a = ease(ramp(t, 0.9, 1.4))
    if s.get("accent"):
        text_c(d, 980, s["accent"], fit(d, s["accent"], ANTON, 96, 980), acc, a)
        d.line([W / 2 - 200 * a, 1110, W / 2 + 200 * a, 1110], fill=rgba(acc, a), width=6)

def sc_stat(d, s, t, T, acc, lay):
    a = ease(ramp(t, 0.6, 1.1)); v = s["value"]
    if s.get("count"):
        m = re.search(r"[\d,.]+", v)
        if m:
            num = float(m.group(0).replace(",", "")); cur = num * ease(ramp(t, 0.6, min(T - 0.5, 3.6)))
            fmt = f"{cur:,.0f}" if "." not in m.group(0) else f"{cur:,.1f}"
            v = v[:m.start()] + fmt + v[m.end():]
    text_c(d, 760, v, fit(d, s["value"], ANTON, 220, 1000), acc, a)
    for i, ln in enumerate(wrap(d, s.get("label", ""), font(INTER_M, 42), 900)[:3]):
        text_c(d, 1030 + i * 56, ln, font(INTER_M, 42), MUTED, ease(ramp(t, 1.0, 1.5)))

def sc_compare(d, s, t, T, acc, lay):
    for k, (side, x, col, st) in enumerate([(s["left"], 290, MUTED, 0.5), (s["right"], 790, acc, max(1.6, T * 0.4))]):
        a = ease(ramp(t, st, st + 0.5))
        d.rounded_rectangle([x - 220, 620, x + 220, 1260], radius=28, outline=rgba(col, a), width=5, fill=rgba((0, 0, 0), 0.35 * a))
        for i, ln in enumerate(wrap(d, side[0], font(ANTON, 72), 400)[:3]):
            text_c(d, 700 + i * 82, ln, font(ANTON, 72), col if k else WHITE, a, x=x)
        for i, ln in enumerate(wrap(d, side[1], font(INTER_M, 40), 390)[:4]):
            text_c(d, 1000 + i * 52, ln, font(INTER_M, 40), WHITE, a, x=x)
    text_c(d, 905, "vs", font(ANTON, 70), MUTED, ease(ramp(t, 0.9, 1.3)))

def sc_timeline(d, s, t, T, acc, lay):
    nodes = s["nodes"][:4]; x0, x1, y = 150, 930, 900
    prog = ease(ramp(t, 0.2, T - 0.6))
    d.line([x0, y, x1, y], fill=(80, 90, 120, 255), width=6)
    d.line([x0, y, x0 + (x1 - x0) * prog, y], fill=rgba(acc, 1), width=6)
    for i, n in enumerate(nodes):
        f = i / max(1, len(nodes) - 1); x = x0 + (x1 - x0) * f
        a = ease(ramp(prog, f - 0.12, f)) if i else ease(ramp(t, 0.2, 0.7))
        d.ellipse([x - 16, y - 16, x + 16, y + 16], fill=rgba(acc if a > 0.5 else (80, 90, 120), 1))
        text_c(d, y - 120, n[0], fit(d, n[0], ANTON, 62, 250), WHITE, a, x=x)
        for j, ln in enumerate(wrap(d, n[1], font(INTER_M, 32), 240)[:3]):
            text_c(d, y + 46 + j * 42, ln, font(INTER_M, 32), MUTED, a, x=x)

def sc_bars(d, s, t, T, acc, lay):
    bars = s["bars"][:4]; mx = max(b[1] for b in bars) or 1
    for i, (lab, val, disp) in enumerate(bars):
        st = 0.5 + i * 0.7; a = ease(ramp(t, st, st + 0.4)); g = ease(ramp(t, st, st + 1.2))
        y = 640 + i * 170
        d.text((110, y), lab, font=font(INTER_SB, 38), fill=rgba(WHITE, a))
        wbar = max(14, 860 * val / mx) * g
        d.rounded_rectangle([110, y + 56, 110 + wbar, y + 120], radius=12, fill=rgba(acc if i == len(bars) - 1 else (120, 130, 160), a))
        fl = font(ANTON, 58); la = ease(ramp(t, st + 1.0, st + 1.3)); lw = d.textlength(disp, font=fl)
        if 130 + wbar + lw > W - 40:  # label would leave the frame: draw it inside the bar's end instead
            d.text((110 + wbar - 20, y + 56), disp, font=fl, fill=rgba(NAVY, la), anchor="ra")
        else:
            d.text((130 + wbar, y + 56), disp, font=fl, fill=rgba(acc if i == len(bars) - 1 else WHITE, la))

def sc_card(d, s, t, T, acc, lay):
    rows = s["rows"][:5]
    for i, (k, v) in enumerate(rows):
        st = 0.3 + i * min(1.2, (T - 1) / max(1, len(rows))); a = ease(ramp(t, st, st + 0.4)); y = 660 + i * 120
        d.text((110, y + 14), k, font=font(INTER_SB, 34), fill=rgba(MUTED, a))
        d.text((430, y), v, font=fit(d, v, ANTON, 66, 560), fill=rgba(acc if i == 0 else WHITE, a))

def sc_verdict(d, s, t, T, acc, lay):
    a = ease(ramp(t, 0.3, 0.8))
    d.rounded_rectangle([110, 600, 970, 880], radius=24, fill=rgba((0, 0, 0), 0.4 * a), outline=rgba(MUTED, a), width=3)
    text_c(d, 625, "THE CLAIM", font(INTER_SB, 32), MUTED, a)
    for i, ln in enumerate(wrap(d, "“" + s["claim"] + "”", font(INTER_B, 46), 780)[:3]):
        text_c(d, 685 + i * 60, ln, font(INTER_B, 46), WHITE, a)
    v = s["verdict"].upper(); col = {"FALSE": RED, "TRUE": GREEN}.get(v, acc)
    b = ease(ramp(t, max(1.2, T * 0.45), max(1.2, T * 0.45) + 0.35))
    if b > 0:
        stamp = Image.new("RGBA", (700, 240), (0, 0, 0, 0)); sd = ImageDraw.Draw(stamp)
        sd.rounded_rectangle([10, 10, 690, 230], radius=20, outline=rgba(col, b), width=12)
        sd.text((350, 40), v, font=fit(sd, v, ANTON, 150, 640), fill=rgba(col, b), anchor="ma")
        sc = 1.6 - 0.6 * b; stamp = stamp.resize((int(700 * sc), int(240 * sc))).rotate(-6, expand=True)
        lay.alpha_composite(stamp, (int(W / 2 - stamp.width / 2), int(1060 - stamp.height / 2)))
        if s.get("note"):
            for i, ln in enumerate(wrap(d, s["note"], font(INTER_M, 40), 880)[:2]):
                text_c(d, 1230 + i * 52, ln, font(INTER_M, 40), WHITE, ease(ramp(t, max(1.2, T * 0.45) + 0.5, max(1.2, T * 0.45) + 0.9)))

def sc_quote(d, s, t, T, acc, lay):
    a = ease(ramp(t, 0.4, 0.9))
    text_c(d, 560, "“", font(ANTON, 200), acc, a)
    for i, ln in enumerate(wrap(d, s["text"], font(INTER_B, 58), 880)[:5]):
        text_c(d, 790 + i * 74, ln, font(INTER_B, 58), WHITE, ease(ramp(t, 0.6 + i * 0.15, 1.0 + i * 0.15)))
    text_c(d, 1250, "— " + s.get("who", ""), font(INTER_M, 36), MUTED, ease(ramp(t, 1.4, 1.8)))

SCENES = {"title": sc_title, "stat": sc_stat, "compare": sc_compare, "timeline": sc_timeline,
          "bars": sc_bars, "card": sc_card, "verdict": sc_verdict, "quote": sc_quote}

def draw_frame(spec, i, t, T, is_last):
    s = spec["scenes"][i]; pillar = spec.get("pillar", "space"); acc = PILLARS[pillar][2]
    img = background(pillar, 10 + i).copy()
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    particles(lay, pillar, t + i * 7, 100 + i)
    d = ImageDraw.Draw(lay)
    if i == 0 and t < 0.9:  # brand flip card
        a = 1 - ramp(t, 0.55, 0.9); flip = ramp(t, 0.15, 0.45); word = "RANDOM" if flip < 0.5 else "RELEVANT"
        card = Image.new("RGBA", (W, 200), (0, 0, 0, 0))
        ImageDraw.Draw(card).text((W / 2, 40), word, font=font(ANTON, 86), fill=rgba(acc if word == "RELEVANT" else WHITE, a), anchor="ma")
        hh = max(2, int(200 * abs(math.cos(flip * math.pi)))); lay.alpha_composite(card.resize((W, hh)), (0, 860 - hh // 2))
    else:
        tt = t - (0.7 if i == 0 else 0.0)
        headline(d, s.get("headline", []), tt)
        SCENES[s["type"]](d, s, tt, T - (0.7 if i == 0 else 0), acc, lay)
    if is_last:
        e = ease(ramp(t, T - 2.6, T - 2.0))
        if e > 0:
            lay = Image.alpha_composite(lay, Image.new("RGBA", (W, H), NAVY + (int(248 * e),))); d = ImageDraw.Draw(lay)
            text_c(d, 760, "RANDOM…", font(ANTON, 150), WHITE, e)
            text_c(d, 930, "OR RELEVANT?", font(ANTON, 150), acc, ease(ramp(t, T - 1.9, T - 1.4)))
            text_c(d, 1140, "Comment below  ·  @randomleerelevant", font(INTER_SB, 40), MUTED, e)
    watermark(d)
    return Image.alpha_composite(img, glow(lay, 3) if pillar == "space" else lay)

# ---------------- subtitles ----------------
def chunk(text, mx=34):
    out = []
    for snt in [x.strip() for x in re.split(r"(?<=[.?…!,])\s+", text) if x.strip()]:
        words, n = snt.split(), max(1, math.ceil(len(snt) / mx))
        while True:
            target, cur, parts = len(snt) / n, "", []
            for w in words:
                t2 = (cur + " " + w).strip()
                if cur and len(t2) > target + 4: parts.append(cur); cur = w
                else: cur = t2
            parts.append(cur)
            if (all(len(p) <= mx + 4 for p in parts) and len(parts[-1]) >= 8) or n > 6: break
            n += 1
        out += parts
    return out

def draw_sub(fr, txt):
    d = ImageDraw.Draw(fr); f = font(INTER_B, 48); y = 1430
    for ln in wrap(d, txt, f, 860):
        w = d.textlength(ln, font=f)
        d.rounded_rectangle([W / 2 - w / 2 - 22, y - 10, W / 2 + w / 2 + 22, y + 62], radius=14, fill=(0, 0, 0, 150))
        d.text((W / 2, y), ln, font=f, fill=WHITE + (255,), anchor="ma"); y += 70

# ---------------- audio ----------------
def vo_lines(spec):
    lines = [s["vo"].strip() for s in spec["scenes"]]
    if spec.get("end_vo"): lines[-1] = lines[-1] + " " + spec["end_vo"].strip()
    subs = [s.get("sub", s["vo"]).strip() for s in spec["scenes"]]
    if spec.get("end_vo"): subs[-1] = subs[-1] + " " + spec.get("end_sub", spec["end_vo"]).replace("...", "…").strip()
    return lines, subs

def tts(lines, work, dry, audio_dir=None):
    outs = []
    if audio_dir:  # voice made beforehand (e.g. with the AI Awaaz connector): <audio_dir>/s1.mp3 ... sN.mp3, one per scene
        for i in range(len(lines)):
            src = os.path.join(audio_dir, f"s{i+1}.mp3"); wav = os.path.join(work, f"v{i}.wav")
            if not os.path.exists(src): raise SystemExit("missing " + src)
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-af",
                            "silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,"
                            f"atempo={TEMPO}", "-ar", "48000", "-ac", "1", wav], check=True)
            outs.append(wav)
        return outs
    if not dry:
        sys.path.insert(0, os.path.join(HERE, "..", "..", "generator"))
        from voice import _AiAwaaz
        key = os.environ.get("AIAWAAZ_KEY", "").strip()
        if not key: raise SystemExit("AIAWAAZ_KEY is not set")
        cli = _AiAwaaz(key); cli.start()
    for i, ln in enumerate(lines):
        wav = os.path.join(work, f"v{i}.wav")
        if dry:
            dur = max(1.5, len(ln) / 15.0)
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", f"anullsrc=r=48000:cl=mono", "-t", f"{dur:.2f}", wav], check=True)
        else:
            mp3 = os.path.join(work, f"s{i}.mp3")
            cli.speak(ln, mp3, voice=VOICE, title="Randomly Relevant reel", speed=SPEED)
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", mp3, "-af",
                            "silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,"
                            f"atempo={TEMPO}", "-ar", "48000", "-ac", "1", wav], check=True)
        outs.append(wav)
    return outs

def load(p, sr=48000):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-f", "s16le", "-ac", "1", "-ar", str(sr), "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768

def mix(wavs, starts, end, out, seed=3):
    SR = 48000; N = int(end * SR) + SR // 10; t = np.arange(N) / SR
    voice = np.zeros(N, np.float32)
    for w, s in zip(wavs, starts):
        v = load(w); a = int(s * SR); voice[a:a + len(v)] += v[:N - a]
    pad = np.zeros(N, np.float32)  # original ambient pad (generated, no licence needed)
    for f, amp in [(110, 1), (164.81, .7), (220, .5), (261.63, .35), (246.94, .25), (329.63, .2)]:
        pad += amp * np.sin(2 * np.pi * f * t + np.sin(2 * np.pi * 0.07 * t) * 0.8) * (0.75 + 0.25 * np.sin(2 * np.pi * 0.11 * t + f))
    pad /= np.abs(pad).max(); pad *= np.minimum(1, t / 2.5) * np.clip(np.minimum(1, (end - t) / 2.0), 0, 1) * 10 ** (-27 / 20)
    rng = np.random.default_rng(seed); sfx = np.zeros(N, np.float32)
    for at, g in [(0.05, -18)] + [(s, -24) for s in starts[1:]] + [(end - 2.6, -20)]:
        n = int(0.7 * SR); x = rng.standard_normal(n).astype(np.float32); c = np.cumsum(np.r_[0, x]); k = np.linspace(40, 6, n).astype(int)
        o = np.array([(c[j + 1] - c[max(0, j - k[j])]) / (j + 1 - max(0, j - k[j])) for j in range(n)], np.float32)
        o = o / np.abs(o).max() * np.sin(np.pi * np.linspace(0, 1, n)) ** 2 * 10 ** (g / 20)
        s0 = int(max(0, at) * SR); sfx[s0:s0 + n] += o[:N - s0]
    venv = np.convolve(np.abs(voice), np.ones(4800) / 4800, "same")
    m = voice * 0.95 + pad * (1 - 0.45 * np.clip(venv / 0.05, 0, 1)) + sfx
    m /= max(1, np.abs(m).max() / 0.95)
    raw = out + ".raw.wav"
    with wave.open(raw, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((m * 32767).astype(np.int16).tobytes())
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", raw, "-af", "loudnorm=I=-14:TP=-1.5:LRA=7", "-ar", "48000", out], check=True)

def dur(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True).stdout)

# ---------------- main ----------------
def main():
    spec_path, out = sys.argv[1], sys.argv[2]
    dry, stills = "--dry" in sys.argv or "--stills" in sys.argv, "--stills" in sys.argv
    spec = json.load(open(spec_path)); n = len(spec["scenes"])
    for s in spec["scenes"]:
        if s["type"] not in SCENES: raise SystemExit("unknown scene type " + s["type"])
    work = tempfile.mkdtemp(prefix="rr_")
    lang = spec.get("lang", "en")
    if lang not in LANGS: raise SystemExit("unknown lang " + lang + " (use en, hinglish or hi)")
    lines, subs = vo_lines(spec)
    onscreen = json.dumps([{k: v for k, v in s.items() if k != "vo"} for s in spec["scenes"]], ensure_ascii=False) + " ".join(subs)
    if DEVA.search(onscreen): raise SystemExit("Devanagari found in on-screen text/subtitles: write sub/end_sub/headlines in Roman letters")
    if "--print-vo" in sys.argv:
        v = LANGS[lang]
        print(f"voice: {v[2]} voice_id {v[0]}, language {v[1]}, model v2, speed {SPEED}", file=sys.stderr)
        print(json.dumps(lines, ensure_ascii=False, indent=1)); return
    print("VO characters:", sum(len(l) for l in lines))
    ad = sys.argv[sys.argv.index("--audio-dir") + 1] if "--audio-dir" in sys.argv else None
    wavs = tts(lines, work, dry and not ad, ad)
    d = [dur(w) for w in wavs]; starts, t = [], LEAD
    for x in d: starts.append(t); t += x + GAP
    end = starts[-1] + d[-1] + TAIL
    spans = [(0.0 if i == 0 else starts[i], starts[i + 1] if i < n - 1 else end) for i in range(n)]
    cues = []
    for i in range(n):
        ch = chunk(subs[i]); wts = [len(c) + 6 for c in ch]; tt = starts[i]
        for c, w in zip(ch, wts):
            dd = d[i] * w / sum(wts); cues.append((tt, tt + dd, c)); tt += dd
    print(f"duration {end:.1f}s")
    if stills:
        os.makedirs("stills", exist_ok=True)
        for i, (a, b) in enumerate(spans):
            for frac in (0.5, 0.92):
                tt = (b - a) * frac; fr = draw_frame(spec, i, tt, b - a, i == n - 1)
                for c0, c1, c in cues:
                    if c0 <= a + tt < c1: draw_sub(fr, c)
                fr.convert("RGB").save(f"stills/s{i+1}_{int(frac*100)}.jpg", quality=88)
        print("stills in ./stills"); return
    files = []
    for i, (a, b) in enumerate(spans):
        T = b - a; fn = os.path.join(work, f"scene{i}.mp4")
        p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                              "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", fn], stdin=subprocess.PIPE)
        for fi in range(int(round(T * FPS))):
            tt = fi / FPS; fr = draw_frame(spec, i, tt, T, i == n - 1)
            for c0, c1, c in cues:
                if c0 <= a + tt < c1: draw_sub(fr, c)
            p.stdin.write(fr.convert("RGB").tobytes())
        p.stdin.close()
        if p.wait(): raise SystemExit(f"scene {i} failed")
        files.append(fn)
    lst = os.path.join(work, "list.txt"); open(lst, "w").write("".join(f"file '{f}'\n" for f in files))
    vid = os.path.join(work, "video.mp4"); aud = os.path.join(work, "mix.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", vid], check=True)
    mix(wavs, starts, end, aud)
    tmp = out + ".tmp.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", vid, "-i", aud, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
                    "-shortest", "-movflags", "+faststart", tmp], check=True)
    os.replace(tmp, out)
    print("wrote", out)

if __name__ == "__main__":
    main()

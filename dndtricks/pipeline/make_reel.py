"""DNDTricks reel maker.  python3 make_reel.py spec.json out.mp4

spec.json:
{
  "date_chip": "29 NOV",
  "price_note": "Prices as on 29 Nov 2026 · may change",
  "theme": "teal" (brand default) | "night" | "berry" | "ink"   (background colours; vary them between reels),
  "lang": "en" (default) | "hi"   (hi = Hindi VO written in Devanagari; needs the AI Awaaz voice),
  "voice": "muskaan" (default) | "neha" | "raunak"   (AI Awaaz voice; see tts.VOICES),
  "format": "list" (default) or "guess" (quiz: per-deal VO must end with ask line, countdown line, reveal line)
            or "tips" (hack/explainer reel: "tips": [{"emoji","title","body","chip"?}] instead of "deals",
            "vo": {"hook","tips":[[...] per tip],"outro"}, optional "tip_label" e.g. "TRICK" / "STEP" / "SIGN"),
  "hook": {"chip": "TODAY'S PICKS", "big": "5 deals", "big2": "under ₹500", "sub": "Amazon · picked by DNDTricks"},
  "outro": ["More deals like this,", "checked every day"],
  "deals": [ {"name": "Saffola Honey Active Pure Honey", "mrp": 570, "price": 224, "pct": 61,
              "emoji": "🍯", "store": "Amazon", "img": "https://m.media-amazon.com/images/I/....jpg"} ],
  "vo": {"hook": ["Five Amazon deals under five hundred rupees.", "Save this one!"],
         "deals": [["Saffola honey, just two twenty-four. Sixty-one percent off."], ...],   # one list per deal
         "outro": ["Prices change fast.", "Grab them on D N D Tricks dot com. Link in bio!"]}
}
Voice: AI Awaaz "Muskaan" when AIAWAAZ_KEY is set, else Kokoro (see tts.py).
VO rules: write prices as spoken words, brands phonetically (Lakmé -> Lakmay, DNDTricks -> D N D Tricks, MRP -> M R P).
"""
import sys, os, json, hashlib, urllib.request, subprocess
import numpy as np, soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import scenes
from scenes import *
import tts

SR, GAP = 24000, 0.18
AW_TAG = lambda: tts.AW_VOICE.replace(":", "")

def fetch(deals, cache):
    os.makedirs(cache, exist_ok=True)
    for d in deals:
        u = d.get("img")
        if not u: continue
        f = os.path.join(cache, hashlib.md5(u.encode()).hexdigest()[:12] + ".jpg")
        if not os.path.exists(f):
            try:
                req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"})
                with urllib.request.urlopen(req, timeout=30) as r, open(f + ".part", "wb") as o: o.write(r.read())
                os.replace(f + ".part", f)
            except Exception as e:
                print("photo failed, using emoji:", d["name"], e); continue
        d["local_img"] = f

def synth(lines, work):
    out = []
    for i, s in enumerate(lines):
        f = os.path.join(work, tts.engine() + (AW_TAG() if tts.USE_AW else "") + "_" + hashlib.md5(s.encode()).hexdigest()[:12] + ".wav")
        if not os.path.exists(f): tts.say(s, f)
        a, sr = sf.read(f)
        nz = np.where(np.abs(a) > 0.01)[0]
        out.append(a[max(0, nz[0]-240): nz[-1]+480] if len(nz) else a)
    return out

def main(spec_path, out):
    spec = json.load(open(spec_path))
    scenes.DATE_CHIP = spec.get("date_chip", scenes.DATE_CHIP)
    scenes.PRICE_NOTE = spec.get("price_note", scenes.PRICE_NOTE)
    import reel; reel.set_theme(spec.get("theme", "teal"), scenes)
    tts.set_voice(spec.get("voice"))
    if spec.get("lang") == "hi" and not tts.USE_AW:
        raise SystemExit("Hindi VO needs AI Awaaz (AIAWAAZ_KEY); the Kokoro fallback only speaks English")
    work = os.path.join(os.path.dirname(os.path.abspath(out)), "work"); os.makedirs(work, exist_ok=True)
    tips = spec.get("format") == "tips"
    deals = spec["tips"] if tips else spec["deals"]
    if not tips: fetch(deals, os.path.join(work, "img"))
    vo = spec["vo"]
    if tips: vo["deals"] = vo.get("tips", vo.get("deals"))
    groups = [vo["hook"]] + vo["deals"] + [vo["outro"]]
    assert len(vo["deals"]) == len(deals), "need one VO entry per deal"
    try:
        clips = [synth(g, work) for g in groups]
    except Exception as e:  # AI Awaaz failed: redo the whole reel in Kokoro so voices never mix
        if not tts.USE_AW: raise
        if spec.get("lang") == "hi":
            raise SystemExit("AI Awaaz failed and the Kokoro fallback cannot speak Hindi: rewrite the VO in English "
                             "(lang en) and render again. Error: %s" % e)
        print("AI Awaaz failed, falling back to Kokoro:", e, flush=True)
        tts.USE_AW = False
        clips = [synth(g, work) for g in groups]
    print("voice engine:", tts.engine(), flush=True)
    lay = []
    for si, cl in enumerate(clips):
        lead = 0.12 if si == 0 else 0.3
        starts, t = [], lead
        for c in cl: starts.append(t); t += len(c)/SR + GAP
        dur = t - GAP + (0.9 if si == len(clips)-1 else (1.4 if spec.get("format") == "guess" and 0 < si < len(clips)-1 else (1.5 if spec.get("format") == "tips" and 0 < si < len(clips)-1 else 0.3)))
        lay.append((round(dur*FPS)/FPS, starts))
    total = sum(d for d, _ in lay)
    audio = np.zeros(int(total*SR) + SR)
    h = spec["hook"]; o = spec.get("outro", ["More deals like this,", "checked every day"])
    sc, t0 = [], 0
    for si, ((dur, starts), cl) in enumerate(zip(lay, clips)):
        for st, c in zip(starts, cl):
            i = int((t0+st)*SR); audio[i:i+len(c)] += c
        if si == 0: sc.append(hook_scene(h["chip"], h["big"], h["big2"], h["sub"], emojis=[d["emoji"] for d in deals], dur=dur, t0=t0))
        elif si <= len(deals):
            if tips:
                sc.append(tip_scene(deals[si-1], si-1, len(deals), dur, t0=t0, label=spec.get("tip_label", "TRICK")))
            elif spec.get("format") == "guess":
                # VO per deal: [intro..., "Guess the deal price!", "Three, two, one!", "Just <price>!"]
                assert len(starts) >= 3, "guess format needs >=3 VO lines per deal: ..., ask, countdown, reveal"
                sc.append(guess_scene(deals[si-1], si-1, len(deals), dur, t0=t0, ask_at=starts[-3], count_at=starts[-2], reveal_at=starts[-1]))
            else:
                sc.append(deal_scene(deals[si-1], si-1, len(deals), dur, t0=t0))
        else: sc.append(outro_scene(o[0], o[1], dur, t0))
        t0 += dur
    audio = audio[:int(total*SR)]; audio = audio / max(1e-6, np.abs(audio).max()) * 0.89
    wav = os.path.join(work, "vo.wav"); sf.write(wav, audio, SR)
    parts = []
    for si, (s, (d, _)) in enumerate(zip(sc, lay)):
        p = os.path.join(work, f"part_{si:02d}.mp4"); encode(p, int(round(d*FPS)), s); parts.append(p)
    silent = os.path.join(work, "silent.mp4"); concat(parts, silent)
    tmp = out[:-4] + ".part.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", silent, "-i", wav, "-map", "0:v", "-map", "1:a",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-af", "loudnorm=I=-14:TP=-1.5:LRA=7", "-ar", "48000",
                    "-shortest", "-movflags", "+faststart", tmp], check=True)
    os.replace(tmp, out)
    print(f"done {out} {total:.1f}s")

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])

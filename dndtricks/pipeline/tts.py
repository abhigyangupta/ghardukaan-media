"""DNDTricks voice-over.

Primary: AI Awaaz voice "Muskaan" (platform:5309, Indian-English female), chosen by the owner on 2026-11-29.
Model v2 (AI Awaaz Studio): VO lines may start with an emotion tag like [excited]; Kokoro strips tags.
Used when the AIAWAAZ_KEY environment variable holds an AI Awaaz API key; each line costs its length in
AI Awaaz plan characters. The client lives in ../../generator/voice.py (shared with GharDukaan reels).

Fallback: Kokoro-82M offline TTS (af_heart). Model files live in $KOKORO_DIR (default ~/kokoro), created by
setup.sh. make_reel.py switches the WHOLE reel to Kokoro if AI Awaaz fails on any line, so voices never mix.
"""
import os, sys, glob, subprocess, numpy as np, soundfile as sf

D = os.environ.get("KOKORO_DIR", os.path.expanduser("~/kokoro"))
NPZ = os.path.join(D, "voices.npz")
# AI Awaaz voices picked for DNDTricks (Indian voices). Vary them between reels.
VOICES = {"muskaan": "platform:5309", "neha": "platform:5282", "raunak": "platform:5306"}
AW_VOICE = VOICES["muskaan"]
AW_SPEED = 1.08
USE_AW = bool(os.environ.get("AIAWAAZ_KEY", "").strip())
_k = None
_aw = None


def set_voice(name):
    global AW_VOICE
    if name: AW_VOICE = VOICES.get(str(name).lower(), name)


def engine():
    return "aiawaaz" if USE_AW else "kokoro"


def _aiawaaz(text, out):
    global _aw
    if _aw is None:
        sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "generator"))
        from voice import _AiAwaaz
        _aw = _AiAwaaz(os.environ["AIAWAAZ_KEY"].strip()); _aw.start()
        # Model v2 (AI Awaaz Studio, emotion tags) on the Clone Pro plan; override with AIAWAAZ_MODEL.
        _rpc0 = _aw._rpc
        def _rpc_model(method, params, _r=_rpc0):
            if method == "tools/call" and params.get("name") == "generate_speech":
                params["arguments"].setdefault("model", os.environ.get("AIAWAAZ_MODEL", "v2"))
            return _r(method, params)
        _aw._rpc = _rpc_model
    mp3 = out[:-4] + ".mp3"
    _aw.speak(text, mp3 + ".part", voice=AW_VOICE, title="DNDTricks reel", speed=AW_SPEED)
    os.replace(mp3 + ".part", mp3)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", mp3, "-ac", "1", "-ar", "24000", out], check=True)
    return sf.info(out).duration


def _kokoro(text, out, voice="af_heart", speed=1.08):
    global _k
    import re
    text = re.sub(r"\s+", " ", re.sub(r"\[[a-zA-Z ]{2,20}\]|<break[^>]*/>", " ", text)).strip()  # v2 tags
    from kokoro_onnx import Kokoro
    if _k is None:
        if not os.path.exists(NPZ):
            vs = {os.path.basename(f)[:-4]: np.fromfile(f, dtype=np.float32).reshape(-1, 1, 256)
                  for f in glob.glob(os.path.join(D, "rt/package/voices/*.bin"))}
            np.savez(NPZ, **vs)
        _k = Kokoro(os.path.join(D, "kokoro-fp16.onnx"), NPZ)
    # fp16 model occasionally returns empty audio at some speeds: retry nearby speeds
    for sp in (speed, 1.1, 1.12, 1.06, 1.04, 1.0, 1.14, 1.02):
        audio, sr = _k.create(text, voice=voice, speed=sp, lang="en-us")
        if len(audio) / sr >= 0.045 * len(text) and np.isfinite(audio).all(): break
    else: raise RuntimeError("TTS failed: " + text)
    sf.write(out, audio, sr)
    return len(audio) / sr


def say(text, out):
    return _aiawaaz(text, out) if USE_AW else _kokoro(text, out)

"""Kokoro-82M offline TTS. Model files live in $KOKORO_DIR (default ~/kokoro), created by setup.sh."""
import os, glob, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
D = os.environ.get("KOKORO_DIR", os.path.expanduser("~/kokoro"))
NPZ = os.path.join(D, "voices.npz")
_k = None
def say(text, out, voice="af_heart", speed=1.08):
    global _k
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

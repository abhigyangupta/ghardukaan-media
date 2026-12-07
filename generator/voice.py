"""Hindi voice-over + studio polish via ffmpeg.

Primary voice: AI Awaaz (app.aiawaaz.io), model v2 (AI Awaaz Studio, emotion tags + pauses). GharDukaan voice:
"Tara" (AIA-93NF-GQ4P-2MWM, Hindi reels explainer), chosen by the owner on 2026-12-07 (was Neha).
Lines may carry v2 emotion tags like [excited] / [warm] and pauses like <break time="0.5s"/>; tags are not
charged, and they are stripped for the Kokoro fallback.
It is used when the AIAWAAZ_KEY environment variable holds an AI Awaaz API key (create one at
app.aiawaaz.io -> Connect your AI tool). Each line costs its length in plan characters (Clone Pro plan:
150,000/month, models v1/v2/v3), so lines are cached by voice+model+text in .cache/aiawaaz/ and a re-render
never pays twice.

Fallback: Kokoro hf_alpha (offline ONNX) when no key is set or AI Awaaz fails for any line, so a daily
run never breaks. The whole video then uses Kokoro, never a mix of two voices.
"""
import hashlib, json, os, re, subprocess, tempfile, urllib.request
import numpy as np, soundfile as sf

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(HERE, '.cache')
VOICE, SPEED, SR = 'hf_alpha', 1.0, 24000
LEAD, GAP = 0.35, 0.3

AIAWAAZ_URL = 'https://app.aiawaaz.io/api/mcp'
AIAWAAZ_VOICE = os.environ.get('AIAWAAZ_VOICE', 'AIA-93NF-GQ4P-2MWM')  # Tara (GharDukaan default)
AIAWAAZ_MODEL = os.environ.get('AIAWAAZ_MODEL', 'v2')  # v2 = AI Awaaz Studio (emotion tags)
# Indian AI Awaaz voices. GharDukaan always uses Tara (owner's choice, 2026-12-07); the others are for DNDTricks.
VOICES = {'tara': 'AIA-93NF-GQ4P-2MWM', 'neha': 'platform:5282', 'muskaan': 'platform:5309',
          'raunak': 'platform:5306'}
TAGS = re.compile(r'\[[a-zA-Z ]{2,20}\]|<break[^>]*/>')  # v2 emotion tags and pauses
LAST_ENGINE = None  # 'aiawaaz' or 'kokoro', set by make_voiceover

# Pronunciation fixes applied to every line before synthesis (needed for Kokoro).
FIXES = {'GharDukaan': 'घरदुकान', 'घरदुकान': 'घर-दुकान', 'UPI': 'यू-पी-आई', 'यूपीआई': 'यू-पी-आई',
         'WhatsApp': 'व्हाट्सऐप', 'QR': 'क्यू-आर', '₹99': 'निन्यानवे रुपये', '₹199': 'एक सौ निन्यानवे रुपये'}
# AI Awaaz reads English brand words and ₹ amounts well; only spell out the prices.
AW_FIXES = {'₹99': 'निन्यानवे रुपये', '₹199': 'एक सौ निन्यानवे रुपये'}

# Studio polish: clean lows, gentle presence lift, de-ess, compression, light room, loudness to -16 LUFS.
POLISH = ('highpass=f=75,lowpass=f=11500,equalizer=f=220:t=q:w=1.2:g=-2,equalizer=f=3200:t=q:w=1.0:g=3,'
          'deesser=i=0.35,acompressor=threshold=-20dB:ratio=3:attack=8:release=120:makeup=3,'
          'aecho=0.8:0.5:22:0.12,loudnorm=I=-16:TP=-1.5:LRA=7,aresample=44100')
# AI Awaaz audio is already clean: only level it.
AW_POLISH = 'highpass=f=70,loudnorm=I=-16:TP=-1.5:LRA=7,aresample=44100'


def _clean(s, fixes=FIXES):
    for a, b in fixes.items(): s = s.replace(a, b)
    return s


class _AiAwaaz:
    """Minimal MCP-over-HTTP client for the AI Awaaz generate_speech tool."""

    def __init__(self, key):
        self.key, self.sid, self.n = key, None, 0

    def _post(self, msg):
        h = {'Authorization': 'Bearer ' + self.key, 'Content-Type': 'application/json',
             'Accept': 'application/json, text/event-stream'}
        if self.sid: h['Mcp-Session-Id'] = self.sid
        req = urllib.request.Request(AIAWAAZ_URL, json.dumps(msg).encode(), h)
        with urllib.request.urlopen(req, timeout=120) as r:
            self.sid = r.headers.get('Mcp-Session-Id') or self.sid
            body = r.read().decode('utf-8', 'replace')
        if 'id' not in msg: return None
        for chunk in [body] + re.findall(r'^data:\s*(.+)$', body, re.M):
            try:
                j = json.loads(chunk)
                if j.get('id') == msg['id']: return j
            except ValueError:
                pass
        raise RuntimeError('AI Awaaz: unreadable reply: ' + body[:200])

    def _rpc(self, method, params):
        self.n += 1
        j = self._post({'jsonrpc': '2.0', 'id': self.n, 'method': method, 'params': params})
        if 'error' in j: raise RuntimeError('AI Awaaz: ' + str(j['error'])[:200])
        return j['result']

    def start(self):
        self._rpc('initialize', {'protocolVersion': '2025-06-18', 'capabilities': {},
                                 'clientInfo': {'name': 'ghardukaan-generator', 'version': '1'}})
        self._post({'jsonrpc': '2.0', 'method': 'notifications/initialized'})

    def speak(self, text, mp3, voice=None, title='GharDukaan reel', speed=None):
        args = {'text': text, 'voice': voice or AIAWAAZ_VOICE, 'title': title}
        if speed: args['speed'] = speed
        args['model'] = AIAWAAZ_MODEL  # v2 Studio by default (Clone Pro plan allows v1/v2/v3)
        res = self._rpc('tools/call', {'name': 'generate_speech', 'arguments': args})
        txt = ' '.join(c.get('text', '') for c in res.get('content', []))
        if res.get('isError'): raise RuntimeError('AI Awaaz: ' + txt[:200])
        m = re.search(r'https://\S+', txt)
        if not m: raise RuntimeError('AI Awaaz: no audio link in reply: ' + txt[:200])
        with urllib.request.urlopen(m.group(0).rstrip(').,'), timeout=120) as r, open(mp3, 'wb') as f:
            f.write(r.read())


def _aiawaaz_lines(lines, key, voice=None):
    """Return one float32 mono array at SR per line, using the text cache."""
    d = os.path.join(CACHE, 'aiawaaz'); os.makedirs(d, exist_ok=True)
    cli, out = None, []
    for line in lines:
        text = _clean(line, AW_FIXES).strip()
        h = hashlib.sha1(((voice or AIAWAAZ_VOICE) + '|' + AIAWAAZ_MODEL + '|' + text).encode()).hexdigest()[:16]
        mp3 = os.path.join(d, h + '.mp3')
        if not os.path.exists(mp3) or os.path.getsize(mp3) < 1000:
            if cli is None: cli = _AiAwaaz(key); cli.start()
            cli.speak(text, mp3 + '.part', voice=voice); os.replace(mp3 + '.part', mp3)
        wav = tempfile.mktemp(suffix='.wav')
        subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', mp3, '-ac', '1', '-ar', str(SR), wav], check=True)
        s, _ = sf.read(wav, dtype='float32'); os.remove(wav)
        out.append(s)
    return out


def _kokoro_lines(lines, lang='hi'):
    from kokoro_onnx import Kokoro
    k = Kokoro(os.path.join(CACHE, 'kokoro-v1.0.onnx'), os.path.join(CACHE, 'voices-v1.0.bin'))
    lines = [re.sub(r'\s+', ' ', TAGS.sub(' ', line)).strip() for line in lines]
    if lang == 'en':
        return [k.create(line, voice='af_heart', speed=1.05, lang='en-us')[0].astype(np.float32) for line in lines]
    return [k.create(_clean(line), voice=VOICE, speed=SPEED, lang='hi')[0].astype(np.float32) for line in lines]


def make_voiceover(lines, out_wav, pauses=None, voice=None, lang='hi'):
    """Synthesize lines in order; returns marks [{start,end}] in seconds and total length.
    pauses: optional extra silence (seconds) after each line, e.g. for a quiz countdown.
    voice: a VOICES name (tara/neha/muskaan/raunak) or an AI Awaaz voice id; lang: 'hi' (Devanagari) or 'en'.
    Sets voice.LAST_ENGINE to 'aiawaaz' or 'kokoro'."""
    global LAST_ENGINE
    pauses = pauses or [0] * len(lines)
    key = os.environ.get('AIAWAAZ_KEY', '').strip()
    clips, polish = None, POLISH
    if key:
        try:
            vid = VOICES.get(str(voice).lower(), voice) if voice else None
            clips, polish, LAST_ENGINE = _aiawaaz_lines(lines, key, vid), AW_POLISH, 'aiawaaz'
        except Exception as e:  # never break the daily run over the voice
            print('AI Awaaz failed, falling back to Kokoro:', e, flush=True)
    if clips is None:
        clips, LAST_ENGINE = _kokoro_lines(lines, lang), 'kokoro'
    print('voice engine:', LAST_ENGINE, flush=True)
    parts = [np.zeros(int(LEAD * SR), np.float32)]; t = LEAD; marks = []
    for li, s in enumerate(clips):
        idx = np.where(np.abs(s) > 0.01)[0]
        if len(idx): s = s[max(0, idx[0] - 600): idx[-1] + 1500]
        # 8 ms fades avoid clicks at the cut points
        f = int(0.008 * SR); s = s.copy(); s[:f] *= np.linspace(0, 1, f); s[-f:] *= np.linspace(1, 0, f)
        marks.append({'start': round(t, 3), 'end': round(t + len(s) / SR, 3)})
        g = GAP + pauses[li]
        parts += [s, np.zeros(int(g * SR), np.float32)]; t += len(s) / SR + g
    raw = tempfile.mktemp(suffix='.wav'); sf.write(raw, np.concatenate(parts), SR)
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', raw, '-af', polish, '-ac', '1', out_wav], check=True)
    os.remove(raw)
    total = sf.info(out_wav).duration
    return marks, round(total, 3)

"""Make one daily GharDukaan video.

  python make.py next [--date YYYY-MM-DD]     render the next unposted topic
  python make.py <topic_id> [--date ...]       render a specific topic
  python make.py preview <topic_id>            write still frames only (fast check)
  python make.py mark-posted <topic_id> <date> <json-of-post-ids> [--slot am|pm]
  python make.py status --date YYYY-MM-DD [--slot am|pm]   prints DONE <id> or TODO

Output goes to ../<date>/daily_<topic_id>.mp4 plus ../<date>/daily_<topic_id>.json (captions for each platform).
"""
import datetime, json, os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(HERE)
sys.path.insert(0, HERE)
TOPICS = os.path.join(HERE, 'topics.json'); POSTED = os.path.join(HERE, 'posted.json')
CTA = 'Dukaan Pro ₹99/month • Pehle 30 din FREE'
CTA_EN = 'Dukaan Pro ₹99/month • First 30 days FREE'

def load(p, d): return json.load(open(p, encoding='utf-8')) if os.path.exists(p) else d

FORMATS = ('tips', 'skit', 'quiz', 'myth', 'demo')

def fmt(t): return t.get('format', 'tips')

def next_topic():
    """Next unposted topic, skipping ahead so the same format never runs twice in a row (and,
    when possible, not one of the last 2 formats used)."""
    posted = load(POSTED, []); done = {p['id'] for p in posted}; topics = load(TOPICS, [])
    by_id = {t['id']: t for t in topics}
    recent = [fmt(by_id[p['id']]) for p in posted[-2:] if p['id'] in by_id][::-1]
    todo = [t for t in topics if t['id'] not in done]
    for avoid in (recent[:2], recent[:1], []):
        for t in todo:
            if fmt(t) not in avoid: return t
    raise SystemExit('NO_TOPICS_LEFT: add new topics to topics.json (see TOPICS_GUIDE.md)')

def captions(t):
    body, tags = t['caption'].strip(), t['hashtags'].strip()
    CTA_ = CTA_EN if t.get('lang') == 'en' else CTA
    title = t['yt_title'].strip()
    if '#Shorts' not in title: title = (title + ' | GharDukaan #Shorts')
    # Tagged links let the site credit sign-ups to the channel and the daily topic.
    link = lambda src, med: f"https://www.ghardukaan.shop/?utm_source={src}&utm_medium={med}&utm_campaign=daily_{t['id']}"
    return {'instagram': f'{body}\n\n{CTA_}\n👉 Link in bio: www.ghardukaan.shop\n\n{tags}',
            'facebook': f'{body}\n\n{CTA_}\n👉 {link("facebook", "reel")}\n\n{tags}',
            'youtube': f'{body}\n\n{CTA_}\n👉 {link("youtube", "shorts")}\n\n{tags} #Shorts',
            'youtube_title': title[:100]}

def v1_compat(t):
    """The old Pillow renderer only knows hook/list/stat/vs; map the newer scene kinds onto those."""
    out = []
    for sc in t['scenes']:
        k = sc['kind']; base = {'kind': 'list', 'vo': sc['vo'], 'cap': sc['cap']}
        if k == 'chat': out.append({**base, 'head': sc.get('head') or ['Customer', 'ki baat'], 'items': [[str(j + 1), m[1][:34]] for j, m in enumerate(sc['msgs'])]})
        elif k == 'quiz': out.append({**base, 'head': ['Quiz', sc['q'][:28]], 'items': [[str(j + 1), o + (' (sahi)' if sc.get('reveal') and j == sc.get('ans') else '')] for j, o in enumerate(sc['opts'])]})
        elif k == 'myth': out.append({'kind': 'vs', 'vo': sc['vo'], 'cap': sc['cap'], 'head': ['Myth ya', 'Sach?'], 'rows': [[sc['myth'], sc['fact']]]})
        elif k == 'demo': out.append({**base, 'head': sc['head'], 'items': [[str(j + 1), x] for j, x in enumerate(sc.get('steps') or [sc['head'][1]])]})
        else: out.append(sc)
    return {**t, 'scenes': out}

def build(t, date, preview=False):
    from voice import make_voiceover
    from render import Video, outro_for
    OUTRO = outro_for(t)
    from music import make_music
    outdir = os.path.join(REPO, date); os.makedirs(outdir, exist_ok=True)
    work = os.path.join(HERE, '.cache', 'work'); os.makedirs(work, exist_ok=True)
    lines = [s['vo'] for s in t['scenes']] + [OUTRO['vo']]
    # A quiz question gets 3.2 s of silence after it for the on-screen 3-2-1 countdown.
    pauses = [3.2 if s.get('kind') == 'quiz' and not s.get('reveal') else 0 for s in t['scenes']] + [0]
    vo = os.path.join(work, 'vo.wav'); marks, total = make_voiceover(lines, vo, pauses, voice=os.environ.get('GHARDUKAAN_VOICE', 'tara'), lang=t.get('lang', 'hi'))
    silent = os.path.join(work, 'video.mp4'); engine = 'v2'
    times = [round((m['start'] + m['end']) / 2 + 0.6, 2) for m in marks]
    # v2 = animated presenter (v2/engine.py). Falls back to the old Pillow renderer if it cannot run.
    try:
        if os.environ.get('GD_ENGINE') == 'v1': raise RuntimeError('v1 requested')
        from v2.engine import Animation
        v = Animation(t, marks, total, vo)
        if preview: v.stills(times, work)
        else: v.render(silent)
    except Exception as e:
        print(f'v2 renderer unavailable ({e}); using v1', file=sys.stderr); engine = 'v1'
        v = Video(v1_compat(t), marks, total)
        if preview:
            for i, ts in enumerate(times): v.frame(ts).resize((540, 960)).save(os.path.join(work, f'preview_{i}.png'))
        else: v.render(silent)
    if preview:
        print(json.dumps({'preview': work, 'engine': engine, 'marks': marks, 'total': total})); return
    mus = os.path.join(work, 'music.wav')
    make_music(mus, v.dur, cues=[m['start'] for m in marks[1:]], seed=sum(map(ord, t['id'])) % 1000, key_semi=[0, 2, -3, 5][len(t['id']) % 4])
    out = os.path.join(outdir, f"daily_{t['id']}.mp4")
    fc = ('[2:a]apad,volume=1.0,aformat=channel_layouts=stereo,asplit=2[vo][sc];'
          '[1:a]apad,volume=0.5[mus];[mus][sc]sidechaincompress=threshold=0.03:ratio=8:attack=20:release=400[duck];'
          '[duck][vo]amix=inputs=2:normalize=0,alimiter=limit=0.95[a]')
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', silent, '-i', mus, '-i', vo, '-filter_complex', fc, '-map', '0:v', '-map', '[a]',
                    '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-t', str(v.dur), '-movflags', '+faststart', out], check=True)
    meta = {'id': t['id'], 'date': date, 'format': fmt(t), 'engine': engine, 'video': os.path.relpath(out, REPO), 'duration': v.dur,
            'thumbnail_ms': int(((marks[0]['start'] + marks[0]['end']) / 2 + 0.4) * 1000), **captions(t)}
    json.dump(meta, open(out.replace('.mp4', '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(json.dumps(meta, ensure_ascii=False))

if __name__ == '__main__':
    a = sys.argv[1:]; date = datetime.date.today().isoformat()
    if '--date' in a: i = a.index('--date'); date = a[i + 1]; a = a[:i] + a[i + 2:]
    slot = None
    if '--slot' in a: i = a.index('--slot'); slot = a[i + 1]; a = a[:i] + a[i + 2:]
    if a[0] == 'status':
        # DONE if this date (and slot, when given) is already in posted.json. Entries without a slot count as 'pm'.
        hit = [p for p in load(POSTED, []) if p['date'] == date and (slot is None or p.get('slot', 'pm') == slot)]
        print('DONE ' + hit[0]['id'] if hit else 'TODO')
    elif a[0] == 'mark-posted':
        log = load(POSTED, []); e = {'id': a[1], 'date': a[2], 'posts': json.loads(a[3]) if len(a) > 3 else {}}
        if slot: e['slot'] = slot
        log.append(e)
        json.dump(log, open(POSTED, 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print('logged', a[1])
    elif a[0] == 'preview':
        build(next(t for t in load(TOPICS, []) if t['id'] == a[1]), date, preview=True)
    else:
        t = next_topic() if a[0] == 'next' else next(t for t in load(TOPICS, []) if t['id'] == a[0])
        build(t, date)

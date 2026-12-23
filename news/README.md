# Randomly Relevant News

One ~30 s Hinglish news reel a day: three real Indian stories (#3, #2, #1) read by a serious
anchor and acted out by our own cartoon cast (cat, dog, monkey). Started 23 Dec 2026.

## Content rules
1. Real news from today or last night only. Every fact in at least two independent reports (or one
   official source: IMD, ISRO, PTI/ANI copy, WMO). Open the pages; use only what they state.
   If reports disagree on a number, use the cautious one or drop it.
2. The source is shown on screen for each story (`SRC`). Ticker lines are facts too: same rule.
3. Pick for reach and lightness: weather, cricket and sport, space/science, railways and travel,
   tech, animals, records, festivals. Three different topics per reel.
4. Never: deaths, accidents, crime, communal issues, party politics or elections, court cases about
   people, health or money advice, celebrity rumours. Jokes are never at a victim's expense.
5. Never draw or imitate a real person. Name them in text if needed; the cast acts it out.
   No team, broadcaster or company logos.
6. The joke is in the picture; the voice stays factual. Never show an invented number, even mid-animation.

## Making an episode
- Copy the latest `episodes/<date>.py`, set DATE, SOURCES, scenes, captions, ticker.
- Voice: AI Awaaz v2, Suresh `AIA-STFX-F2JT-6HWQ`, hi-IN, Devanagari with numbers spelled out,
  8 lines: h (hook), a1 a2 (story 3), b1 b2 (story 2, starts "नंबर दो।"), c1 c2 (story 1, starts
  "नंबर एक।"), d (follow line). Trim silence at both ends, save as `voice/<date>/<line>.mp3`.
- Measure line lengths and pauses (`silencedetect=-35dB:d=0.12`) BEFORE writing the timings.
  Leave 0.1-0.2 s between lines. Set T, VOICE, SC, CAP, SRC, NUM from them.
- Scenes are functions `(g, t)` with t in reel seconds. Action area is y 300-1300; y 1370-1606 is
  the headline and ticker, below that is covered by the app. Draw new scenes for new stories:
  use `cat, cathead, doghead, monkey, man, banana, specs, room, outdoor, wall, fridge, desk, pop`.
- CAP must cover every moment from 0 to 99 with no gaps; Roman Hinglish, max ~28 letters.
- SFX: ('ding', midi) ('thud', hz) ('slide', hz0, hz1, seconds) ('win'). No whoosh or noise sounds.
- `python3 engine.py episodes/<date>.py stills <12-15 times>` and look at stills.jpg; fix overlaps,
  then `python3 engine.py episodes/<date>.py render /tmp/news.mp4`.
- Needs: `pip install --break-system-packages cairocffi numpy opencv-python-headless`; fonts Anton
  and Poppins (check `fc-list`; Anton is in randomly-relevant/pipeline/fonts).

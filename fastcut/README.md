# fastcut — the reel style for all three pages (from 8 Dec 2026)

The owner approved this "fast-cut" style on 8 Dec 2026 after the old reels looked "AI generated".
It copies what big faceless pages do: a new visual every 1.5–2.5 s, word-by-word captions, a hook that is
on screen from the first frame, punchy sound effects, and an ending that loops straight back into the hook.

`fastcut.py` docstring = the spec format. Check layout for free with `--stills` (writes `<out>.stills.png`; look at it).

## Viral rules (every page)
1. **Hook in the first second.** Beat 1 has a `hero` (≤ 18 chars) and a spoken line ≤ 1.8 s that opens a curiosity gap
   ("Mars par fingerprint?", "₹978 for 1 litre A2 ghee?", "Quiz: 30 din FREE kaise?"). No intros, no "hi guys", no brand name first.
2. **Short beats.** One idea per beat, voice line 0.8–2.5 s (≈ 3–9 words). Total 15–30 s, 8–14 beats.
3. **Every beat gets a different visual** (new image/clip/zoom box/product angle). Never the same background twice in a row.
4. **Captions** = the spoken words in Roman letters, 3–9 words, 1–3 `*accent*` words (numbers, names, the surprise).
5. **Hero text** only on 3–5 beats (hook, the big number, the reveal, the end). Use `flash`/`shake` on at most 2 beats.
6. **Payoff before the end + a reason to SEND it** ("Ye us dost ko bhejo jo…", "Tag the ghee lover…"). Sends are the
   strongest reach signal on Instagram, then saves, then comments.
7. **Loop ending:** the last beat uses the **same background as beat 1** and a short line; no fade (the renderer never fades).
8. Facts only from the sources; on-screen text never contains v2 tags; numbers spelled out in `vo`, numerals in `cap`.

## Captions for the post (all pages)
- Line 1 = the hook as a question or bold claim with the main search keyword (Instagram search reads captions).
- 2–4 short lines of value, then ONE share line ("Send this to…") and ONE comment question.
- 3–5 hashtags only (specific > generic). No "link in bio" spam more than once.

## Page notes
- **Randomly Relevant:** Mars stories → photos from `fastcut/assets/mars/` (real NASA/JPL-Caltech Curiosity rover photos,
  public domain; the renderer adds the credit and the warm Mars grade). Any other story → `{"kinetic": "WORD"}` backgrounds
  (bold colour + one huge word that fits the beat: "PAKKA?", "1 SEC", "INDIA"). Never show a Mars photo for a non-Mars story,
  and never claim a library photo is the exact thing in the news (they are "Mars surface" shots).
- **DNDTricks:** every deal beat uses `{"prod": "<deal image_url>"}`; the renderer downloads it and cuts a white packshot out
  of its background (otherwise shows a rounded photo card). Vary `z` (0.75–2.3: 2+ = close-up of the label), `tilt` (-8..8),
  `spin` on the hook. Price beat: `hero` "₹978", `cash`, `flash`. MRP beat: `strike`. Set `credit` to the price note.
- **GharDukaan:** backgrounds are REAL app screen recordings from `tutorials/*.mp4` (`{"clip", "t", "box"}`) — no cartoon.
  Make a contact sheet to pick moments: `ffmpeg -i tutorials/X.mp4 -vf "fps=1/2,scale=216:-1,tile=9x3" /tmp/sheet.png`
  (frame k = second 2k). `box` = [[cx, cy, w], [cx, cy, w]] in 1080×1920 px: from the whole screen `[540, 960, 1080]`
  zoom into the part being talked about (w 560–800). Known good moments in `t1c_upi_and_approval.mp4`:
  t=13 trial card "30-Day Free Trial Active ₹0 Today · ₹99/month or ₹999/year" at [540, 600, 700];
  plans "Start with Pro ₹99/month" at [575, 1135, 560]; t=2 WhatsApp + UPI setup; t=16 "Badhai ho! dukaan ban gayi" at [570, 1100, 820];
  t=24 launch checklist; t=30.5 brand end card (use full screen). The 3-2-1 beat: `"count": true` + `blur` 12–16.

## Different caption per platform (all pages, from 20 Dec 2026)
Same video everywhere, but write a separate caption for each platform. Each must keep every fact true and match the video.
- **Instagram:** hook line with the search keyword, 2–3 short value lines, ONE "Send this to…" line, ONE comment
  question, 3–5 specific hashtags. Sends and saves matter most here.
- **Facebook:** a little more context and a friendly, conversational tone (older and more Hindi-first audience);
  start with a relatable question or a short story line, end with a comment question. 1–3 hashtags only, no "link in bio"
  (Facebook links are clickable, so give the plain link once if there is one).
- **YouTube Shorts:** the title does the work (curiosity hook + keyword, ≤90 chars, no hashtags in it). Description:
  1–2 searchable sentences with the keyword in the first line, then 2–3 hashtags (#shorts is added automatically).
Never paste the same text to all three.

## Voice
- With `AIAWAAZ_KEY` set, fastcut makes each beat with AI Awaaz v2 itself (cached by text in ~/.cache/fastcut).
- Or make `b01.mp3 … bNN.mp3` beforehand (AI Awaaz connector `generate_speech`, model v2) and pass `--audio-dir`.
  `--print-vo spec.json` prints the lines.
- Voices: RR en "Suresh" AIA-STFX-F2JT-6HWQ, RR hi/hinglish "Mohit" AIA-R4HQ-HV3J-XPQP; GharDukaan "Tara" AIA-93NF-GQ4P-2MWM;
  DNDTricks muskaan platform:5309, raunak platform:5306, neha platform:5282.

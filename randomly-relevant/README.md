# Randomly Relevant reels

Instagram @randomleerelevant. Brand: real, verified stories that sound made up, ~30–50 s, smooth documentary
motion graphics (no punch-in/zoom cuts: the owner rejected that style on 3 Dec 2026), calm Indian-English narrator
(AI Awaaz "Suresh" for English, "Mohit" for Hindi/Hinglish), subtitles burned in, "Random… or relevant?" end card.

Twice a day: 12:30 PM and 7:30 PM IST, by the two scheduled tasks "Randomly Relevant reel (12:30 PM / 7:30 PM)".

## Files
- `pipeline/make_rr.py` – renderer (spec format in its docstring). `--stills` draws check frames for free.
- `pipeline/buffer_post.py` – posts to Randomly Relevant's own Buffer (needs RR_BUFFER_KEY). Instagram only for now.
- `topics.json` – `prerendered` (finished videos with a fixed date/slot), `ready` (checked specs), `ideas` (sourced angles).
- `specs/<id>.json` – the spec actually rendered. `<date>/<slot>.mp4` – hosted videos.
- `posted.json` – one entry per post: date, slot, id, pillar, lang, format, video, sources, buffer ids.

## Content rules (non-negotiable)
1. Every claim comes from a page actually opened in the run (search snippets are not sources). Prefer 2 sources,
   or 1 primary (journal, NASA/ESA/ISRO, official body, company statement). Put the URLs in posted.json.
2. Nothing misleading: the hook must be literally true; say "about", "most likely", "close to" when the source does.
   Old stories that are resurfacing are called old in the VO and caption.
3. Never: politics, elections, religion disputes, crime/violence, disasters with victims, health or money advice,
   real private individuals, rumours about celebrities, anything a source calls unconfirmed presented as fact.
4. Pillars rotate (never the same pillar twice in a row): space · science · india · myth (viral claim checked).
5. No real people's photos, no copyrighted footage or music. Visuals are the template scenes only.
6. VO 300–550 characters in total (~20–40 s finished reel). Numbers spelled out in "vo", numerals in "sub".
7. A quiz answer, a "top 3" ranking or a "vs" result must come straight from the sources (no invented rankings).

## Languages (from 6 Dec 2026; owner asked for Hindi and Hinglish reels)
Rotate the spec's "lang" per post in this cycle: en → hinglish → hi → en … (next after the last posted.json entry's
"lang"; an entry without "lang" counts as "en"). Hinglish/Hindi VO is written in Devanagari for the voice; subtitles,
headlines and the caption are in Roman letters (see make_rr.py docstring). Hindi = simple spoken Hindi, the way a
friend explains it, not news-anchor Hindi. The end card stays "Random… or relevant?" in every language.

## Formats (from 6 Dec 2026; built for how Reels are ranked)
Never the same "format" twice in a row (check posted.json). Pick the one that fits the facts:
- story – the documentary reel (hook → 3–4 fact scenes → twist).
- quiz – "Guess karo": scene 1 asks a true question, a card shows 2–3 options, the VO says "comment your answer"
  and counts down, the next scene reveals (verdict or stat). Comments are the point.
- top3 – a sourced countdown of 3 (3 → 2 → 1, best last), one scene each.
- myth – a viral claim checked (verdict scene: TRUE / FALSE / MISLEADING).
- vs – two things compared (India vs world, then vs now, size/speed/cost), compare or bars scenes.
- rapid – 3 surprising facts on one theme, one per scene, fast.
Ranking notes Instagram has stated: watch time, sends (shares by DM) and likes per reach are the main Reels signals;
original content is favoured over reposts; hashtags don't add reach and are capped at 5. So:
- The hook is on screen AND spoken in the first 2 seconds; no slow intro.
- Shorter wins on completion: aim for a 20–40 s reel; cut any scene that doesn't add a surprise.
- Give one reason to SEND it: the last scene's VO says who to send it to ("send this to the friend who…",
  "ye us dost ko bhejo jo…"), then the end card. Ask for a comment in quiz/vs/myth reels.
- First caption line = the hook in searchable words (what someone would type in Instagram search).

## Caption format
Hook line with 1–2 emoji · 2–3 short lines of the story · a question that invites comments · blank line ·
3–5 hashtags (Instagram's limit is 5): specific search terms plus #RandomlyRelevant; never unrelated trending tags.
Hinglish and Hindi reels get a Hinglish caption (Roman letters); English reels an English caption.

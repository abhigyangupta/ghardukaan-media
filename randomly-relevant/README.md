# Randomly Relevant reels

Instagram @randomleerelevant. Brand: real, verified stories that sound made up, ~30–50 s, smooth documentary
motion graphics (no punch-in/zoom cuts: the owner rejected that style on 3 Dec 2026), calm Indian-English narrator
(AI Awaaz "Suresh"), subtitles burned in, "Random… or relevant?" end card.

Twice a day: 12:30 PM and 7:30 PM IST, by the two scheduled tasks "Randomly Relevant reel (12:30 PM / 7:30 PM)".

## Files
- `pipeline/make_rr.py` – renderer (spec format in its docstring). `--stills` draws check frames for free.
- `pipeline/buffer_post.py` – posts to Randomly Relevant's own Buffer (needs RR_BUFFER_KEY). Instagram only for now.
- `topics.json` – `prerendered` (finished videos with a fixed date/slot), `ready` (checked specs), `ideas` (sourced angles).
- `specs/<id>.json` – the spec actually rendered. `<date>/<slot>.mp4` – hosted videos.
- `posted.json` – one entry per post: date, slot, id, pillar, format, video, buffer ids.

## Content rules (non-negotiable)
1. Every claim comes from a page actually opened in the run (search snippets are not sources). Prefer 2 sources,
   or 1 primary (journal, NASA/ESA/ISRO, official body, company statement). Put the URLs in posted.json.
2. Nothing misleading: the hook must be literally true; say "about", "most likely", "close to" when the source does.
   Old stories that are resurfacing are called old in the VO and caption.
3. Never: politics, elections, religion disputes, crime/violence, disasters with victims, health or money advice,
   real private individuals, rumours about celebrities, anything a source calls unconfirmed presented as fact.
4. Pillars rotate (never the same pillar twice in a row): space · science · india · myth (viral claim checked).
5. No real people's photos, no copyrighted footage or music. Visuals are the template scenes only.
6. VO 400–650 characters in total (~30–50 s). Numbers spelled out in "vo", numerals in "sub".
   Hinglish touches are fine ("sach mein", "matlab"), at most one per reel.

## Caption format
Hook line with 1–2 emoji · 2–3 short lines of the story · a question that invites comments · blank line ·
8–12 hashtags (search terms people use, plus #RandomlyRelevant; never unrelated trending names or tags).

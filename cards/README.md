# cards — new DNDTricks and Randomly Relevant formats (owner-approved 20 Dec 2026)

`cards.py` = one renderer, two brands, a different look from fastcut (cards, meters, receipts, quiz buttons,
timelines; caption card with karaoke words; vertical push transitions). Docstring = spec format.
```
python3 cards/cards.py spec.json out.mp4 --stills      # free layout check (no voice needed)
python3 cards/cards.py spec.json out.mp4 --print-vo    # one voice line per scene
AIAWAAZ_KEY=... python3 cards/cards.py spec.json out.mp4   # makes missing lines (audio_dir/b01.mp3...) and renders
```
Voice files can also be made elsewhere (AI Awaaz connector) and dropped into `audio_dir` as b01.mp3, b02.mp3 … in scene order.

## DNDTricks (brand "dnd")
Real DNDTricks icon (green #1D9E75 rounded square, orange #EF9F27 bolt, from the website's app-icon.svg) and colours.
Store badge = real store logo from `fastcut/assets/stores/<store slug>.png` when present, else "on <Store>" text.
| format | example | scenes |
|---|---|---|
| `budget` | `examples/dnd_budget_999.json` | budget_hook (₹499 / ₹999 / ₹1499) → budget_item × 3–5 (cart meter fills, "Bacha ₹…") → budget_total (MRP total + BACHAT stamp) → end |
| `receipt` | — | receipt_hook ("MRP ₹X… maine diye?") → receipt (prints line by line) → receipt_total (SAVED stamp) → end |
| `versus` | — | versus (two deals of the same kind, "Kaunsa loge?", prices revealed at 55 %) → (second versus pair optional) → end |
| `coupons` | `examples/dnd_coupons.json` | offer_hook → coupon × 3–4 → coupon_list → end (see `OFFERS.md`) |
| `cards` | `examples/dnd_credit_cards.json` | offer_hook → cc × 2–3 → cc_vs → cc_tip → end (see `OFFERS.md`) |
Rules: deals only from the database rules in the scheduled task (approved, live, unexpired, discount 25–80 %, real image);
prices in whole rupees exactly as in the database; budget items must really add up to ≤ the budget; totals are computed
by the renderer from the deal data (never type them by hand); always set "credit": "Prices as on <d Mon YYYY> · may change".

## Randomly Relevant (brand "rr")
Light editorial look (cream notebook lines, black type, orange highlights), "RANDOMLY RELEVANT" pill (no logo file yet).
| format | example | scenes |
|---|---|---|
| `quiz_cards` | `examples/rr_quiz_celosia.json` | title → quiz (A/B/C + 3-2-1 ring) → reveal (+ note) → timeline / fact / compare → source → end |
| `timeline_cards` | — | title → timeline (upto 0) → timeline (upto 1) → … → fact → source → end |
| `compare_cards` | — | title → fact (count) → compare (2–3 bars) → fact → source → end |
Rules: every fact from the opened source pages (same as randomly-relevant/README.md); quiz wrong options must be clearly
wrong but plausible; compare bars only for numbers in the same unit; always include a `source` scene naming the
publication(s); the end scene is "Random... ya relevant?".

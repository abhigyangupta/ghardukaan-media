# Coupon and credit card reels for DNDTricks (owner request, 2 Jan 2027)

The 8 PM slot alternates: `coupons` one day, `cards` the next. Scene fields are in the `offers.py` docstring.
Examples: `examples/dnd_coupons.json`, `examples/dnd_credit_cards.json`. Every fact in an example is out of date: take fresh data.

## Coupons reel (20–35 s)
Data: table `coupons` joined to `stores` in the DNDTricks database, SELECT only:
live (`is_active`), `is_verified`, `source = 'official'`, `last_seen_at` within 2 days, `expires_at` empty or at least 36 hours away.
- One theme that is true for every coupon shown: travel, beauty, first order, bank card offers, ending soon, this week's codes.
- 3–4 coupons from different stores, known stores first. Prefer real codes. At most one "no code needed" offer.
- `offer` = `discount_text`, `code` = the exact code, `on` = who or what it is for. Copy them, never improve them.
  "Up to" stays "up to". Put the main condition (new users, minimum bill, bank) in `on`, and say it in the voice too.
- `note` = "Until <date>" when there is an end date, otherwise "No end date shown by <store>".
- Never say "tested", "guaranteed", "100% working" or "hidden trick". True wording: "checked on the store's page".
- Do not repeat a code shown in the last 14 days.
- Credit: `Checked on <d Mon YYYY> · terms apply · some links pay us`, using the oldest `last_seen_at` date shown.

## Credit cards reel (25–40 s)
Data: `src/lib/credit-cards.ts` in the DNDTricks project (what the site shows). Use only figures from that file.
- Rotate themes, never the one used last time: online shopping, no yearly fee, UPI, petrol, food and groceries, travel,
  one bank's cards compared, "is the yearly fee worth it?".
- 2–3 cards, chosen because they fit the theme, not because they pay us. Cards without an `apply` link are welcome.
- Always show for each card: the rate and where it applies, the yearly fee, and one real catch (limit, points not cash, condition).
- Points are "points", not "cashback". Rates in coins (POP-CLUB, novio) stay out of these reels.
- Include the `cc_tip` scene: pay the full bill on time, interest can be around 3.75% a month.
- `"ad": true` in the spec (shows an AD label) and credit
  `Ad · We may earn if you apply · Card details as on <CHECKED_ON> · T&C apply`.
- Never promise approval, "free money", a credit limit or income. Never tell viewers to take a loan, apply for many cards,
  or spend more to earn rewards. No real card artwork or bank logos: the renderer draws a plain card.
- Card count in the end scene = the number of cards in the file that day.

## Post captions
Per platform, as in `fastcut/README.md`. Links: `dndtricks.com/coupons` or `dndtricks.com/credit-cards`.
- Coupons: list "<store>: <offer> – code <CODE> (<condition>)", then "Some links may earn us a commission."
- Cards: the FIRST line starts with "Ad |". List "<card>: <rate> on <where>, fee <fee>". Then "We may earn a commission if you apply.
  Check the bank's page for current terms." Include #ad.

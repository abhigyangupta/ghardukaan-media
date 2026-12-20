# spotlight — GharDukaan "show how useful it is" reels (owner-approved 20 Dec 2026)

Renderer: `spotlight.py` (+ `phone.py` for the phone screens). Real GharDukaan logo, real seller logos/photos,
real product names and prices. Different look from fastcut: cream caption card with karaoke words, slide transitions,
logo pill at the top, price stickers, phone screens. Voice: AI Awaaz "Tara" (AIA-93NF-GQ4P-2MWM), v2, speed 1.05.

```
python3 spotlight/spotlight.py spec.json out.mp4 --stills   # free layout check -> out.mp4.stills.png
AIAWAAZ_KEY=... python3 spotlight/spotlight.py spec.json out.mp4   # makes missing voice lines, then renders
```
Lines are made once per scene into the spec's `audio_dir` (b01.mp3, b02.mp3 ...). Delete a file to remake that line.

## The four formats (copy the example in `examples/` and change the shop/products)
| format | example | what it shows |
|---|---|---|
| `spotlight` | `examples/ksr-bedsheetz.json` | one real shop: logo hook → 2 products with price stickers → mini shop card with its link → order on WhatsApp → payment to their UPI → commission ₹0 → end card |
| `customer_view` | `examples/customer-view-glowkraft.json` | phone POV: Insta-style profile with the shop link → storefront scroll with prices → product → "Order on WhatsApp" → order chat → UPI payment → ₹0 → end card |
| `before_after` | `examples/before-after-khiyansh.json` | split hook → PEHLE: unread "Price? / Catalog bhejo" chats, photos one by one → AB: one shop link with prices → order on WhatsApp → UPI + commission zero → end card |
| `free_setup` | `examples/free-setup-pankhuri.json` | STEP 1 photos+names+prices to WhatsApp 78926 10562 → STEP 2 team builds the shop → STEP 3 claim link, Google sign-in, UPI check, terms (no password/OTP) → reviewed, live → end card |

Scene types: `hook`, `product`, `storefront`, `whatsapp`, `upi`, `zero`, `end`, `split`, and `phone` with
`screen` = profile | store | product | chat_order | upi | chatlist | mess | sendphotos | build | claim | live.
Optional per phone scene: `bg` (pattern | gd | navy | grey), `tag` (PEHLE / AB / STEP 1…), and the screen's data
(`prods` = [[image, name, "₹price", "₹MRP" or null], ...], `prod`, `amount`, `rows`, `photos`, `asks`, `lines`,
`bio`, `posts`, `scroll_to`). Spec `pill: "gd"` = GharDukaan-only top pill (before_after, free_setup).

## Rules (non-negotiable)
1. **Only shops whose folder is in `seller-photos/`** — the owner confirmed those sellers agreed to be featured
   (KSR Bedsheetz, Khiyansh Collection, Pankhuri Creations, Glowkraft by Saumya; Dec 2026). Never feature another shop.
2. **Real data only.** Product names, prices and MRPs come from the database at render time (Supabase project
   fevcpmfyocgsvqhvyfrl, `public.shops` + `public.products`, SELECT only, `is_live` products of an approved,
   published shop). Use only photos in that shop's `seller-photos/<slug>/` folder and match each photo to its product.
   Never invent prices, discounts, reviews, order counts or earnings. MRP only if `original_price` is set.
3. GharDukaan facts allowed: shop link, orders on WhatsApp, payment directly to the seller's UPI, 0% commission,
   free setup (photos + names + prices to WhatsApp 78926 10562, team builds the shop, claim link + Google sign-in +
   UPI check + terms, no password/OTP), shops reviewed before going live, Dukaan Pro ₹99/month with 30-day free trial.
4. The phone screens are drawn from real data (not recorded), so keep them faithful: no fake numbers, no fake features.
   The "PEHLE" chats in before_after are generic illustrations: never put a real person's name or a real shop there.
5. `free_setup` uses a real shop only as an example: keep `"feature_line": "Example shop: <name>, <city> · real GharDukaan shop"`
   and never say that shop used free setup unless the owner confirmed it.
6. Seller logo: `seller-photos/<slug>/<slug>--logo.jpg` (Glowkraft's is cropped from its banner). No banner = solid colour.
   `navy`/`gold` in the spec = two colours taken from the seller's logo/banner.
7. Voice lines in Devanagari, short (one idea), at most one v2 tag. Captions (`cap`) in Roman Hinglish with 1–3 `*accent*`
   words, and must say the same thing as the voice line.
8. Check `--stills` before rendering, and 4+ frames of the final video. Duration 18–32 s.

# DNDTricks daily reels

Twice-daily run (1 PM + 8 PM IST posts). Each run makes ONE reel and queues it to DNDTricks Buffer
(Instagram dnd_tricks, Facebook "Deals and discount tricks", YouTube DNDTricks).

1. `./setup.sh` (installs TTS + Kokoro voice from npm, ~15 s)
2. Pick deals from the DNDTricks Lovable DB (project 218387b6-8505-4fe5-bfa9-05943a3d480a):
   approved, not dead, not expired, discount 25-80% (NEVER 81%+: inflated-MRP risk), real MRP > price,
   https image, newest + highest quality_score first. Skip slugs posted in the last 7 days (../posted.json).
3. Write spec.json (see make_reel.py docstring). 3-5 deals; short clean names (<=45 chars); VO prices as spoken
   words; phonetic brands (Lakmé->Lakmay, DNDTricks->D N D Tricks, MRP->M R P). Hook must be true
   (e.g. "under ₹500" only if every price is under 500).
4. `python3 make_reel.py spec.json out.mp4`, then look at 2-3 frames before posting.
5. Copy to ../<YYYY-MM-DD>/<slot>.mp4, commit + push to main. URL:
   https://raw.githubusercontent.com/abhigyangupta/ghardukaan-media/main/dndtricks/<date>/<slot>.mp4
6. `DND_BUFFER_KEY=... python3 buffer_post.py <url> <dueAt+05:30> caption.txt "<YT title>"`
   (sets the Instagram reel cover to the hook frame at 1.5 s; override with env DND_COVER_MS)
7. Append the slugs to ../posted.json, commit + push.

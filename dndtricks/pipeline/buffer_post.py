"""Queue a hosted reel to DNDTricks Buffer (IG reel + FB reel + YouTube Short).
python3 buffer_post.py <video_url> <dueAt ISO with +05:30 | now> caption.txt "<YouTube title>"
Needs env DND_BUFFER_KEY. Optional env DND_CHANNELS=instagram,facebook to post to only some channels.
Per-platform captions: if caption.instagram.txt / caption.facebook.txt / caption.youtube.txt exist next to
caption.txt (same name with .<platform> before .txt), that platform uses its own file; otherwise caption.txt."""
import sys, json, os, urllib.request
URL, DUE, CAP, TITLE = sys.argv[1], sys.argv[2], open(sys.argv[3]).read().strip(), sys.argv[4][:100]
NOW = DUE == "now"  # pass "now" as dueAt to publish immediately
COVER_MS = int(os.environ.get("DND_COVER_MS", "1500"))  # Instagram cover frame (ms); the hook is fully on screen by 1.5 s
CH = {"instagram": "6a12f119c687a22dd41f8421", "facebook": "6a8b32d3ccaf649a67007b58", "youtube": "6a86fd1cccaf649a67e123da"}
META = {"instagram": {"instagram": {"type": "reel", "shouldShareToFeed": True}},
        "facebook": {"facebook": {"type": "reel"}},
        "youtube": {"youtube": {"type": "short", "title": TITLE, "categoryId": "22", "privacy": "public", "madeForKids": False, "notifySubscribers": True}}}
M = "mutation($input: CreatePostInput!) { createPost(input: $input) { __typename ... on PostActionSuccess { post { id status dueAt } } ... on MutationError { message } } }"
ONLY = [c for c in os.environ.get("DND_CHANNELS", "").split(",") if c]  # e.g. DND_CHANNELS=instagram,facebook
ok = True
for svc, cid in CH.items():
    if ONLY and svc not in ONLY: continue
    base, ext = os.path.splitext(sys.argv[3])
    own = f"{base}.{svc}{ext}"
    text = (open(own).read().strip() if os.path.exists(own) else CAP) + ("\n#shorts" if svc == "youtube" else "")
    video = {"url": URL}
    if svc == "instagram":  # IG reel cover: frame 0 is a blank background, so pick the fully drawn hook screen
        video["metadata"] = {"thumbnailOffset": COVER_MS}
    inp = {"channelId": cid, "text": text, "mode": "shareNow" if NOW else "customScheduled", **({} if NOW else {"dueAt": DUE}), "schedulingType": "automatic",
           "needsApproval": False, "assets": [{"video": video}], "metadata": META[svc]}
    req = urllib.request.Request("https://api.buffer.com", data=json.dumps({"query": M, "variables": {"input": inp}}).encode(),
          headers={"Authorization": "Bearer " + os.environ["DND_BUFFER_KEY"], "Content-Type": "application/json"})
    r = json.load(urllib.request.urlopen(req, timeout=60))
    res = (r.get("data") or {}).get("createPost") or r
    print(svc, json.dumps(res)); ok &= res.get("__typename") == "PostActionSuccess"
sys.exit(0 if ok else 1)

"""Post a hosted reel to Randomly Relevant's OWN Buffer: Instagram @randomleerelevant, Facebook page RandomleeRelevant, YouTube Shorts.
python3 buffer_post.py <video_url> <dueAt ISO with +05:30 | now> caption.txt ["<YouTube title, max 100 chars>"]
Without a title, the caption's first line is used. Optional env RR_CHANNELS=facebook,youtube posts only to those
(use it to retry only the ones that failed, so nothing is posted twice).
Needs env RR_BUFFER_KEY. Optional env RR_COVER_MS (Instagram cover frame, default 3200 ms = hook fully on screen).
Free Buffer plan: no first comment, max 10 scheduled posts per channel."""
import sys, json, os, urllib.request
URL, DUE, CAP = sys.argv[1], sys.argv[2], open(sys.argv[3]).read().strip()
NOW = DUE == "now"
TITLE = (sys.argv[4] if len(sys.argv) > 4 else CAP.splitlines()[0]).strip()[:100]
CH = {"instagram": "6b1188488541f09ecb314512", "facebook": "6b2bb88001be4a856cc68839", "youtube": "6b2bb85901be4a856cc683c1"}
ONLY = [c.strip() for c in os.environ.get("RR_CHANNELS", "").split(",") if c.strip()]
if set(ONLY) - set(CH): sys.exit("unknown channel in RR_CHANNELS")
if ONLY: CH = {k: v for k, v in CH.items() if k in ONLY}
META = {"instagram": {"instagram": {"type": "reel", "shouldShareToFeed": True, "isAiGenerated": True}},
        "facebook": {"facebook": {"type": "reel"}},
        "youtube": {"youtube": {"type": "short", "title": TITLE, "categoryId": "25", "privacy": "public", "madeForKids": False, "notifySubscribers": True}}}
M = "mutation($input: CreatePostInput!) { createPost(input: $input) { __typename ... on PostActionSuccess { post { id status dueAt } } ... on MutationError { message } } }"
ok = True
for svc, cid in CH.items():
    video = {"url": URL, "metadata": {"thumbnailOffset": int(os.environ.get("RR_COVER_MS", "3200"))}}
    inp = {"channelId": cid, "text": CAP, "mode": "shareNow" if NOW else "customScheduled", **({} if NOW else {"dueAt": DUE}),
           "schedulingType": "automatic", "assets": [{"video": video}], "metadata": META[svc]}
    req = urllib.request.Request("https://api.buffer.com", data=json.dumps({"query": M, "variables": {"input": inp}}).encode(),
          headers={"Authorization": "Bearer " + os.environ["RR_BUFFER_KEY"], "Content-Type": "application/json"})
    r = json.load(urllib.request.urlopen(req, timeout=60))
    res = (r.get("data") or {}).get("createPost") or r
    print(svc, json.dumps(res)); ok &= res.get("__typename") == "PostActionSuccess"
sys.exit(0 if ok else 1)

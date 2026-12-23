"""Post a hosted reel to Randomly Relevant's OWN Buffer: Instagram @randomleerelevant, Facebook page RandomleeRelevant, YouTube Shorts.
python3 buffer_post.py <video_url> <dueAt ISO with +05:30 | now> caption.txt ["<YouTube title, max 100 chars>"]
Without a title, the caption's first line is used. Optional env RR_CHANNELS=facebook,youtube posts only to those
(use it to retry only the ones that failed, so nothing is posted twice).
Needs env RR_BUFFER_KEY. Optional env RR_COVER_MS (Instagram cover frame, default 3200 ms = hook fully on screen).
YouTube: Buffer's free plan allows 1 Short per rolling 24 h, so if the last one is too recent this moves ONLY the YouTube post
to 24 h after it and prints the new time. RR_DRY=1 shows what would be posted without posting.
Free Buffer plan: no first comment, max 10 scheduled posts per channel."""
import sys, json, os, urllib.request
from datetime import datetime, timedelta, timezone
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
def api(q, v=None):
    req = urllib.request.Request("https://api.buffer.com", data=json.dumps({"query": q, "variables": v or {}}).encode(),
          headers={"Authorization": "Bearer " + os.environ["RR_BUFFER_KEY"], "Content-Type": "application/json"})
    return json.load(urllib.request.urlopen(req, timeout=60))
def youtube_due():
    """dueAt for YouTube, or None to keep the requested time."""
    q = 'query { posts(first:20, input:{organizationId:"6b1188095beb24b7944fb73d", filter:{status:[scheduled,sent,sending], channelIds:["%s"]}, sort:[{field:dueAt,direction:desc}]}) { edges { node { status dueAt } } } }' % CH["youtube"]
    r = api(q)
    if r.get("errors"): print("youtube: could not check the 24 h limit:", json.dumps(r["errors"])[:300]); return None
    p = lambda x: datetime.fromisoformat(x.replace("Z", "+00:00"))
    want = datetime.now(timezone.utc) if NOW else p(DUE)
    past = [p(e["node"]["dueAt"]) for e in r["data"]["posts"]["edges"] if e["node"]["dueAt"]]
    if not past or want - max(past) >= timedelta(hours=23, minutes=58): return None
    new = (max(past) + timedelta(hours=24, minutes=2)).astimezone(timezone(timedelta(hours=5, minutes=30)))
    print("youtube: free-plan limit (1 per 24 h), moved to", new.isoformat(timespec="seconds")); return new.isoformat(timespec="seconds")
ok = True
for svc, cid in CH.items():
    video = {"url": URL, "metadata": {"thumbnailOffset": int(os.environ.get("RR_COVER_MS", "3200"))}}
    due, now = DUE, NOW
    if svc == "youtube":
        y = youtube_due()
        if y: due, now = y, False
    inp = {"channelId": cid, "text": CAP, "mode": "shareNow" if now else "customScheduled", **({} if now else {"dueAt": due}),
           "schedulingType": "automatic", "assets": [{"video": video}], "metadata": META[svc]}
    if os.environ.get("RR_DRY"): print("DRY", svc, inp["mode"], inp.get("dueAt")); continue
    r = api(M, {"input": inp})
    res = (r.get("data") or {}).get("createPost") or r
    print(svc, json.dumps(res)); ok &= res.get("__typename") == "PostActionSuccess"
sys.exit(0 if ok else 1)

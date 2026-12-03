"""Post a hosted reel to Randomly Relevant's OWN Buffer (Instagram @randomleerelevant, as a Reel shared to the feed).
python3 buffer_post.py <video_url> <dueAt ISO with +05:30 | now> caption.txt
Needs env RR_BUFFER_KEY. Optional env RR_COVER_MS (Instagram cover frame, default 3200 ms = hook fully on screen).
Free Buffer plan: no first comment, max 10 scheduled posts. Only Instagram is connected for now; add channel ids to CH
when YouTube/Facebook are connected to the Randomly Relevant Buffer account."""
import sys, json, os, urllib.request
URL, DUE, CAP = sys.argv[1], sys.argv[2], open(sys.argv[3]).read().strip()
NOW = DUE == "now"
CH = {"instagram": "6b1188488541f09ecb314512"}
META = {"instagram": {"instagram": {"type": "reel", "shouldShareToFeed": True, "isAiGenerated": True}}}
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

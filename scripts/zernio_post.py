"""Post one vertical video to many channels through Zernio (API v2), across one or more Zernio keys.

usage:
  python zernio_post.py accounts [--key NAME]                      connected accounts per key (all keys by default)
  python zernio_post.py post VIDEO --caption TEXT --to KEY:PLATFORM[:USERNAME] [--to ...]
                         [--title TEXT] [--schedule 2027-01-01T09:00 --tz Asia/Ho_Chi_Minh] [--draft] [--private] [--ai] [--confirm]
  python zernio_post.py status KEY POST_ID

--to   KEY is a name from zernio_keys.py list. PLATFORM is tiktok, youtube, instagram, facebook... or "all"
       (every connected account of that key). USERNAME picks one account when a key has several on that platform.
--title YouTube and Facebook Reel title (defaults to the first line of the caption).
--ai   label the video as AI-made where the platform supports it (TikTok, YouTube, Instagram, Facebook).
--private  TikTok SELF_ONLY, YouTube private: for a test post.
Without --confirm, post only prints the plan and sends nothing.
"""
import argparse, json, mimetypes, os, sys, uuid

import requests

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from zernio_keys import API, get_key, load_keys  # noqa: E402


def call(key, method, path, **kw):
    h = {"Authorization": f"Bearer {key}", **kw.pop("headers", {})}
    r = requests.request(method, API + path, headers=h, timeout=120, **kw)
    try:
        data = r.json()
    except ValueError:
        data = {"raw": r.text[:500]}
    if not r.ok:
        sys.exit(f"{method} {path} -> HTTP {r.status_code}: {json.dumps(data, ensure_ascii=False)[:800]}")
    return data


def accounts(key):
    out, cursor = [], None
    while True:
        d = call(key, "GET", "/accounts", params={"limit": 100, **({"cursor": cursor} if cursor else {})})
        out += d.get("data", [])
        cursor = (d.get("pagination") or {}).get("nextCursor")
        if not cursor:
            return out


def cmd_accounts(name):
    names = [name] if name else sorted(load_keys())
    for n in names:
        try:
            accs = accounts(get_key(n))
        except SystemExit as e:
            print(f"{n:<20} skipped: {str(e)[:120]}")
            continue
        for a in accs:
            flag = "" if a.get("isActive", True) and not a.get("needsReconnection") else "  (needs reconnect)"
            print(f"{n:<20} {a.get('platform', ''):<12} {a.get('username') or a.get('displayName', ''):<28} {a['id']}{flag}")


def options(platform, title, private, ai):
    if platform == "tiktok":
        return {"privacyLevel": "SELF_ONLY" if private else "PUBLIC_TO_EVERYONE", "allowComment": True, "allowDuet": True, "allowStitch": True,
                "contentPreviewConfirmed": True, "expressConsentGiven": True, "videoMadeWithAi": ai}
    if platform == "youtube":
        return {"title": title[:100], "visibility": "private" if private else "public", "madeForKids": False, "containsSyntheticMedia": ai}
    if platform == "instagram":
        return {"shareToFeed": True, "isAiGenerated": ai}
    if platform == "facebook":
        return {"contentType": "reel", "title": title, "isAiGenerated": ai}
    return None


def resolve(targets):
    """{key name: [account, ...]} for every --to."""
    plan = {}
    for t in targets:
        parts = t.split(":")
        if len(parts) not in (2, 3):
            sys.exit(f"bad --to '{t}': use KEY:PLATFORM or KEY:PLATFORM:USERNAME")
        name, platform = parts[0].lower(), parts[1].lower()
        accs = [a for a in accounts(get_key(name)) if a.get("isActive", True)]
        hit = [a for a in accs if platform == "all" or a.get("platform") == platform]
        if len(parts) == 3:
            hit = [a for a in hit if (a.get("username") or "").lower().lstrip("@") == parts[2].lower().lstrip("@")]
        if not hit:
            sys.exit(f"--to '{t}': no matching connected account. Run: python zernio_post.py accounts --key {name}")
        if platform != "all" and len(parts) == 2 and len(hit) > 1:
            sys.exit(f"--to '{t}' matches {len(hit)} accounts ({', '.join(a.get('username', a['id']) for a in hit)}): add :USERNAME")
        seen = {a["id"] for a in plan.setdefault(name, [])}
        plan[name] += [a for a in hit if a["id"] not in seen]
    return plan


def upload(key, path):
    ctype = mimetypes.guess_type(path)[0] or "video/mp4"
    u = call(key, "POST", "/media/uploads", headers={"Idempotency-Key": str(uuid.uuid4())},
             json={"filename": os.path.basename(path), "contentType": ctype, "size": os.path.getsize(path)})
    with open(path, "rb") as f:
        r = requests.put(u["uploadUrl"], data=f, headers={"Content-Type": ctype}, timeout=600)
    if not r.ok:
        sys.exit(f"upload to storage failed: HTTP {r.status_code}")
    done = call(key, "POST", f"/media/uploads/{u['id']}/complete")
    return done.get("url") or u["url"]


def cmd_post(a):
    if not os.path.isfile(a.video):
        sys.exit(f"no file {a.video}")
    title = a.title or a.caption.splitlines()[0]
    plan = resolve(a.to)
    when = "draft" if a.draft else f"scheduled {a.schedule} {a.tz or ''}".strip() if a.schedule else "publish now"
    print(f"video: {a.video} ({os.path.getsize(a.video) / 1e6:.1f} MB), {when}{', PRIVATE test' if a.private else ''}{', AI label' if a.ai else ''}")
    for n, accs in plan.items():
        for acc in accs:
            print(f"  {n:<20} {acc['platform']:<12} {acc.get('username', '')}")
    if not a.confirm:
        print("dry run: nothing sent. Add --confirm to post.")
        return
    for n, accs in plan.items():
        key = get_key(n)
        url = upload(key, a.video)
        legs = []
        for acc in accs:
            leg = {"platform": acc["platform"], "accountId": acc["id"]}
            o = options(acc["platform"], title, a.private, a.ai)
            if o:
                leg["platformOptions"] = o
            legs.append(leg)
        body = {"content": a.caption, "mediaItems": [{"type": "video", "url": url}], "platforms": legs}
        if a.draft:
            body["isDraft"] = True
        elif a.schedule:
            body["scheduledFor"] = a.schedule
            if a.tz:
                body["timezone"] = a.tz
        else:
            body["publishNow"] = True
        d = call(key, "POST", "/posts", headers={"Idempotency-Key": str(uuid.uuid4())}, json=body)
        pid = d.get("id") or (d.get("data") or {}).get("id") or (d.get("post") or {}).get("id")
        print(f"{n}: post {pid} sent to {len(legs)} accounts. Check: python zernio_post.py status {n} {pid}")


def cmd_status(name, pid):
    d = call(get_key(name), "GET", f"/posts/{pid}")
    p = d.get("data", d)
    print(f"post {pid}: {p.get('status')}")
    for leg in p.get("platforms", []):
        print(f"  {leg.get('platform', ''):<12} {leg.get('status', ''):<11} {leg.get('platformPostUrl') or ''} {leg.get('error') or ''}")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("accounts")
    s.add_argument("--key")
    s = sub.add_parser("post")
    s.add_argument("video")
    s.add_argument("--caption", required=True)
    s.add_argument("--to", action="append", required=True)
    s.add_argument("--title")
    s.add_argument("--schedule")
    s.add_argument("--tz")
    s.add_argument("--draft", action="store_true")
    s.add_argument("--private", action="store_true")
    s.add_argument("--ai", action="store_true")
    s.add_argument("--confirm", action="store_true")
    s = sub.add_parser("status")
    s.add_argument("key")
    s.add_argument("post_id")
    a = ap.parse_args()
    if a.cmd == "accounts":
        cmd_accounts(a.key)
    elif a.cmd == "post":
        cmd_post(a)
    else:
        cmd_status(a.key, a.post_id)

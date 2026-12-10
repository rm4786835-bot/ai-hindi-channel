"""Upload a built day to YouTube with the official API (free).

Needs env: YT_CLIENT_ID, YT_CLIENT_SECRET and the channel's refresh token
(YT_TOKEN_TECH / YT_TOKEN_ENGLISH / YT_TOKEN_MONEY).

Usage: python upload_youtube.py dayNN            (reads scripts/dayNN.json and output/dayNN*)
       python upload_youtube.py --check          (only checks every token works)
The day's json must contain "channel": "tech" | "english" | "money"; otherwise nothing is uploaded.
Optional json keys: "publish_long" / "publish_short" as ISO time (e.g. 2026-10-27T18:00:00+05:30).
If a publish time is in the future the video is uploaded private and YouTube makes it public then.
"""
import datetime as dt, json, os, sys, time
import requests

TOKEN_ENV = {"tech": "YT_TOKEN_TECH", "english": "YT_TOKEN_ENGLISH", "money": "YT_TOKEN_MONEY", "action": "YT_TOKEN_ACTION"}
CATEGORY = {"tech": "28", "english": "27", "money": "27", "action": "24"}  # 24 Entertainment  # 28 Science & Tech, 27 Education
DONE_DIR = "uploaded"


def access_token(channel):
    r = requests.post("https://oauth2.googleapis.com/token", data={
        "client_id": os.environ["YT_CLIENT_ID"].strip(), "client_secret": os.environ["YT_CLIENT_SECRET"].strip(),
        "refresh_token": os.environ[TOKEN_ENV[channel]].strip(), "grant_type": "refresh_token"}, timeout=60)
    if r.status_code != 200:
        try:
            e = r.json(); msg = f"{e.get('error')}: {e.get('error_description', '')}"
        except Exception:
            msg = r.text[:200]
        print(f"::error::[{channel}] token refresh failed ({r.status_code}) {msg}")
        sys.exit(1)
    return r.json()["access_token"]


def upload(tok, path, title, desc, tags, category, publish_at, synthetic=False):
    # synthetic=True: realistic AI-made scenes -> YouTube's "altered or synthetic content" label
    status = {"privacyStatus": "public", "selfDeclaredMadeForKids": False, "containsSyntheticMedia": bool(synthetic)}
    if publish_at and dt.datetime.fromisoformat(publish_at) > dt.datetime.now(dt.timezone.utc) + dt.timedelta(minutes=10):
        status["privacyStatus"] = "private"
        status["publishAt"] = dt.datetime.fromisoformat(publish_at).astimezone(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    # YouTube rejects "<" and ">" in titles/descriptions (invalidTitle/invalidDescription)
    title = title.replace("<", "‹").replace(">", "→")
    desc = desc.replace("<", "‹").replace(">", "→")
    meta = {"snippet": {"title": title[:100], "description": desc[:4900], "tags": tags,
                        "categoryId": category, "defaultLanguage": "hi", "defaultAudioLanguage": "hi"},
            "status": status}
    size = os.path.getsize(path)
    h = {"Authorization": f"Bearer {tok}", "Content-Type": "application/json; charset=UTF-8",
         "X-Upload-Content-Type": "video/mp4", "X-Upload-Content-Length": str(size)}
    r = requests.post("https://www.googleapis.com/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status",
                      headers=h, data=json.dumps(meta), timeout=60)
    if r.status_code not in (200, 201):
        sys.exit(f"start upload failed: {r.status_code} {r.text[:500]}")
    url = r.headers["Location"]
    for attempt in range(5):
        with open(path, "rb") as f:
            r = requests.put(url, headers={"Authorization": f"Bearer {tok}", "Content-Type": "video/mp4"}, data=f, timeout=1800)
        if r.status_code in (200, 201):
            v = r.json()
            print(f"::notice::Uploaded {os.path.basename(path)}: https://youtu.be/{v['id']} publishAt={v['status'].get('publishAt')}")
            with open("output/links.txt", "a", encoding="utf-8") as lf:
                lf.write(f"{os.path.basename(path)} https://youtu.be/{v['id']} {v['status'].get('publishAt') or 'now'}\n")
            print(f"Uploaded {path}: https://youtu.be/{v['id']}  status={v['status'].get('privacyStatus')} "
                  f"publishAt={v['status'].get('publishAt')} uploadStatus={v['status'].get('uploadStatus')}")
            return v["id"]
        print(f"retry {attempt+1}: {r.status_code} {r.text[:200]}"); time.sleep(10 * (attempt + 1))
    sys.exit("upload failed after retries")


def set_thumb(tok, vid, path):
    with open(path, "rb") as f:
        r = requests.post(f"https://www.googleapis.com/upload/youtube/v3/thumbnails/set?videoId={vid}",
                          headers={"Authorization": f"Bearer {tok}", "Content-Type": "image/jpeg"}, data=f, timeout=120)
    print("thumbnail:", r.status_code, "" if r.ok else r.text[:300])


def main():
    if "--check" in sys.argv:
        print(f"::notice::client id length {len(os.environ.get('YT_CLIENT_ID',''))}, ends with googleusercontent.com: "
              f"{os.environ.get('YT_CLIENT_ID','').strip().endswith('googleusercontent.com')}; secret length {len(os.environ.get('YT_CLIENT_SECRET',''))}, "
              f"starts GOCSPX-: {os.environ.get('YT_CLIENT_SECRET','').strip().startswith('GOCSPX-')}")
        for ch, env in TOKEN_ENV.items():
            if os.environ.get(env):
                tok = access_token(ch)
                r = requests.get("https://www.googleapis.com/youtube/v3/channels?part=snippet&mine=true",
                                 headers={"Authorization": f"Bearer {tok}"}, timeout=60)
                items = r.json().get("items", []) if r.ok else []
                print(f"::notice::[{ch}] token OK")
            else:
                print(f"::notice::[{ch}] secret {env} not set yet")
        return
    day = sys.argv[1]
    meta = json.load(open(f"scripts/{day}.json", encoding="utf-8"))
    ch = meta.get("channel")
    if not ch:
        print(f"{day}: no 'channel' in json, skipping YouTube API upload"); sys.exit(2)
    if not (os.environ.get("YT_CLIENT_ID") and os.environ.get(TOKEN_ENV[ch])):
        print(f"::warning::{day}: secrets for '{ch}' not set yet, upload will retry on next run"); sys.exit(2)
    os.makedirs(DONE_DIR, exist_ok=True)
    tok = access_token(ch)
    cat = CATEGORY[ch]
    skip = set(meta.get("already_uploaded", []))  # files uploaded by an earlier, partly failed run
    if os.path.exists(f"output/{day}.mp4") and f"{day}.mp4" not in skip:
        desc = open(f"output/{day}_description.txt", encoding="utf-8").read()
        vid = upload(tok, f"output/{day}.mp4", meta["title"], desc, meta.get("tags", []), cat, meta.get("publish_long"),
                     synthetic=meta.get("visuals") == "real" and bool(os.environ.get("CF_ACCOUNT_ID")))
        if os.path.exists(f"output/{day}_thumb.jpg"):
            set_thumb(tok, vid, f"output/{day}_thumb.jpg")
    shorts = [("", meta.get("short_title") or meta["title"], meta.get("short_description", ""), meta.get("publish_short"))]
    for i, ex in enumerate(meta.get("extra_shorts", []), start=2):
        shorts.append((str(i), ex.get("title") or meta.get("short_title") or meta["title"],
                       ex.get("description", meta.get("short_description", "")), ex.get("publish")))
    for suffix, title, desc, pub in shorts:
        path = f"output/{day}_short{suffix}.mp4"
        if not os.path.exists(path) or os.path.basename(path) in skip:
            continue
        if "#shorts" not in title.lower():
            title = (title[:90] + " #shorts")
        upload(tok, path, title, desc, meta.get("tags", []), cat, pub)


if __name__ == "__main__":
    main()

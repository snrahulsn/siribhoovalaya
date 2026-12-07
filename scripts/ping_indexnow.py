"""After each deploy, tell IndexNow (Bing, Yandex, Seznam, Naver) that every sitemap URL may have changed."""
import json, re, sys, time, urllib.request

KEY = "7903a19cdb471ef806c544254585913e"
HOST = "siribhoovalaya.com"
urls = re.findall(r"<loc>([^<]+)</loc>", open("site/sitemap.xml", encoding="utf-8").read())
body = json.dumps({"host": HOST, "key": KEY, "keyLocation": f"https://{HOST}/{KEY}.txt", "urlList": urls}).encode()
for attempt in range(3):
    try:
        req = urllib.request.Request("https://api.indexnow.org/indexnow", data=body,
                                     headers={"Content-Type": "application/json; charset=utf-8"})
        with urllib.request.urlopen(req, timeout=30) as r:
            print(f"IndexNow: {r.status} for {len(urls)} URLs"); sys.exit(0)
    except Exception as e:
        print(f"IndexNow attempt {attempt + 1}: {e}"); time.sleep(20)
sys.exit(0)  # never fail the deploy over a ping

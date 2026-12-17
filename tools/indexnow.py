#!/usr/bin/env python3
"""Tell IndexNow search engines (Bing, Yandex, Seznam, Naver) which pages changed.

Run after each deploy. Sends every URL in sitemap.xml whose file changed in the
last commit (or every URL with --all). Bing shares IndexNow pings with its index,
which also feeds Copilot, ChatGPT search and others that use Bing results.

The key file at the site root (<key>.txt) proves we own talkcx.co.uk. It is meant
to be public; it is not a secret.
"""
import json, re, subprocess, sys, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HOST = "talkcx.co.uk"
KEY = next(p.stem for p in ROOT.glob("*.txt") if re.fullmatch(r"[0-9a-f]{32}", p.stem))


def sitemap_urls():
    return re.findall(r"<loc>([^<]+)</loc>", (ROOT / "sitemap.xml").read_text())


def url_to_file(url):
    path = url.split(HOST, 1)[1].lstrip("/")
    if path == "" or path.endswith("/"):
        path += "index.html"
    return path


def changed_files():
    out = subprocess.run(["git", "diff", "--name-only", "HEAD~1", "HEAD"],
                         cwd=ROOT, capture_output=True, text=True)
    return set(out.stdout.split()) if out.returncode == 0 else None


def main():
    urls = sitemap_urls()
    if "--all" not in sys.argv:
        changed = changed_files()
        if changed is not None:
            urls = [u for u in urls if url_to_file(u) in changed]
    if not urls:
        print("IndexNow: no changed pages to submit")
        return
    body = json.dumps({"host": HOST, "key": KEY,
                       "keyLocation": f"https://{HOST}/{KEY}.txt",
                       "urlList": urls}).encode()
    req = urllib.request.Request("https://api.indexnow.org/indexnow", data=body,
                                 headers={"Content-Type": "application/json; charset=utf-8"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            print(f"IndexNow: HTTP {r.status}, {len(urls)} URLs")
    except urllib.error.HTTPError as e:
        print(f"IndexNow: HTTP {e.code} {e.read()[:200]!r}")
    for u in urls:
        print(" ", u)


if __name__ == "__main__":
    main()

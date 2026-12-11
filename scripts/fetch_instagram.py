"""Refresh the Instagram strip on the homepage with Tony's newest posts.

Runs in GitHub Actions before the site is built (see .github/workflows/deploy.yml):
  1. reads the INSTAGRAM_TOKEN secret from the environment,
  2. asks Instagram for the newest posts (read-only),
  3. saves a small picture of each in content/images/instagram/,
  4. rewrites data/instagram.json with the picture and the link to each post.

The token is never written to any file. If there is no token, or Instagram
doesn't answer, the script leaves the files alone and the site is built with
the posts already in the repo, so a build never fails because of Instagram.

    python scripts/fetch_instagram.py            # refresh posts

The token is a never-expiring, read-only (instagram_basic) system-user token
from the "Tony Kalavanal Website" Meta app (Instagram API with Unified login,
business portfolio "Tony Jose Kalavanal"). Revoke it any time in Instagram:
Settings > Website permissions > Apps and websites.
"""

import io
import json
import os
import re
import sys
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "instagram.json"
IMAGES = ROOT / "content" / "images" / "instagram"
API = "https://graph.facebook.com/v24.0"
HOW_MANY = 12
SIZE = (480, 640)  # 3:4, like Instagram's profile grid


def get(url, params):
    query = urllib.parse.urlencode(params)
    with urllib.request.urlopen(f"{url}?{query}", timeout=30) as response:
        return response.read()


def short_alt(caption):
    """First line of the caption, without emoji, for the picture's alt text."""
    first = (caption or "").strip().split("\n", 1)[0]
    first = re.sub(r"[^\w\s$,.!?'’&:;()–—-]", "", first).strip()
    return first[:110] or "Instagram post"


def crop_3x4(raw):
    from PIL import Image  # only needed here, so the rest of the site doesn't depend on it

    image = Image.open(io.BytesIO(raw)).convert("RGB")
    width, height = image.size
    if width / height > 3 / 4:
        new_width = int(height * 3 / 4)
        left = (width - new_width) // 2
        image = image.crop((left, 0, left + new_width, height))
    else:
        new_height = int(width * 4 / 3)
        top = (height - new_height) // 2
        image = image.crop((0, top, width, top + new_height))
    out = io.BytesIO()
    image.resize(SIZE, Image.LANCZOS).save(out, "JPEG", quality=80, progressive=True)
    return out.getvalue()


def refresh_posts(token):
    fields = "id,caption,media_type,media_url,thumbnail_url,permalink"
    user_id = json.loads(DATA.read_text(encoding="utf-8"))["user_id"]
    reply = json.loads(get(f"{API}/{user_id}/media", {"fields": fields, "limit": HOW_MANY, "access_token": token}))
    posts, keep = [], set()
    for item in reply.get("data", [])[:HOW_MANY]:
        # Videos and reels have a cover picture in thumbnail_url.
        picture = item.get("thumbnail_url") or item.get("media_url")
        if not picture or not item.get("permalink", "").startswith("https://www.instagram.com/"):
            continue
        name = f"ig-{item['id']}.jpg"
        path = IMAGES / name
        if not path.exists():
            path.write_bytes(crop_3x4(get(picture, {})))
        keep.add(name)
        posts.append({
            "image": f"images/instagram/{name}",
            "url": item["permalink"],
            "type": "reel" if item.get("media_type") == "VIDEO" else "post",
            "alt": short_alt(item.get("caption")),
        })
    if not posts:
        raise RuntimeError("Instagram returned no posts")
    # Remove pictures of posts that dropped off the strip.
    for old in IMAGES.glob("ig-*.jpg"):
        if old.name not in keep:
            old.unlink()
    saved = json.loads(DATA.read_text(encoding="utf-8"))
    saved["posts"] = posts
    DATA.write_text(json.dumps(saved, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return len(posts)


def main():
    token = os.environ.get("INSTAGRAM_TOKEN", "").strip()
    if not token:
        print("No INSTAGRAM_TOKEN: keeping the posts already in the repo.")
        return 0
    try:
        count = refresh_posts(token)
    except Exception as error:  # never break the build because of Instagram
        # Only the error type: the message could contain the request address.
        print(f"Instagram refresh skipped ({type(error).__name__}); keeping the posts already in the repo.")
        return 0
    print(f"Instagram strip refreshed with {count} posts.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

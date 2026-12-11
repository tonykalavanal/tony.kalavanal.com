"""Pelican settings for tony.kalavanal.com (local development).

Build locally:   pelican content
Preview:         pelican --listen   (then open http://localhost:8000)
Production build uses publishconf.py, which imports everything here.
"""

import json
from pathlib import Path

AUTHOR = "Tony Jose Kalavanal"
SITENAME = "Tony Jose Kalavanal"
SITEURL = ""  # empty for local preview; set in publishconf.py

PATH = "content"
THEME = "themes/dawn"

TIMEZONE = "America/Halifax"
DEFAULT_LANG = "en"
DEFAULT_DATE_FORMAT = "%B %-d, %Y"

# --- Who Tony is (used across templates) -----------------------------------
LICENSED_NAME = "Tony Jose"            # name on the real-estate licence
BROKERAGE = "REMAX Nova"            # no slash, as the brokerage asked
HEADLINE = "Real estate as a service, not a sale"
SUBLINE = (
    "Honest advice and no pressure, whether you're ready now, "
    "next year, or just curious."
)
ROLE_LINE = ["REALTOR®", "Software Engineer", "Startup Co-Founder"]
HEADSHOT = "images/tony-headshot.jpg"  # replace the file to change the photo

CONTACT_EMAIL = "tonyjose@remaxnova.ca"
# Phone numbers. Tony prefers texts, so his own number is offered as "Text".
# The office number is the brokerage's front desk.
TEXT_PHONE = "902-440-9313"
TEXT_PHONE_LINK = "sms:+19024409313"
OFFICE_PHONE = "902-453-9300"
OFFICE_PHONE_LINK = "tel:+19024539300"
LINKEDIN_URL = "https://www.linkedin.com/in/tonykalavanal/"
GITHUB_URL = "https://github.com/tonykalavanal"
INSTAGRAM_URL = "https://www.instagram.com/tonyjosekalavanal/"
TEYOME_URL = "https://teyome.com"
HOMEBASE_URL = "https://homebaseplatform.com"
# Homebase 15-minute walkthrough calendar (same link as every booking button on homebaseplatform.com)
HOMEBASE_WALKTHROUGH_URL = "https://calendar.app.google/eBLD671Gn5VEMa75A"

# BoldTrail (RE/MAX MAXTech) website and embeds
BOLDTRAIL_SITE = "https://tonyjose.remax-ns.ca"
BOLDTRAIL_SEARCH_EMBED = "https://tonyjose.remax-ns.ca/embed.php"

# Areas I serve. "pak" is BoldTrail's area code (from the Featured Areas links on
# tonyjose.remax-ns.ca), used to open a search filtered to that area.
# "image" is the hand-drawn illustration in content/images/areas/.
AREAS = [
    {"name": "Bedford", "pak": "g20_dxfwrnmv", "image": "bedford",
     "caption": "Bedford Basin waterfront"},
    {"name": "Halifax", "pak": "g20_dxftzzrk", "image": "halifax",
     "caption": "Harbourfront and Central Library"},
    {"name": "Dartmouth", "pak": "g20_dxfy1xn4", "image": "dartmouth",
     "caption": "Paddling on Lake Banook"},
    {"name": "Fall River", "pak": "g20_dxfybx75", "image": "fall-river",
     "caption": "Shubenacadie Canal and Lake Thomas"},
    {"name": "Hammonds Plains", "pak": "g20_dxfwkwzr", "image": "hammonds-plains",
     "caption": "Lakes, woods and golf"},
    {"name": "Lower Sackville", "pak": "g20_dxfwxnj1", "image": "lower-sackville",
     "caption": "Parks, trails and family homes"},
    {"name": "Cole Harbour", "pak": "g20_dxfy5dud", "image": "cole-harbour",
     "caption": "Heritage farm and salt marsh"},
    {"name": "Eastern Passage", "pak": "g20_dxfvg8u9", "image": "eastern-passage",
     "caption": "Fisherman's Cove"},
    {"name": "Timberlea", "pak": "g20_dxfwj7yz", "image": "timberlea",
     "caption": "BLT Trail and Governor's Lake"},
]
SERVICE_AREAS = [a["name"] for a in AREAS]

# Search filters shown in the hero search bar
PRICE_OPTIONS = [300000, 400000, 500000, 600000, 750000, 1000000, 1500000]
BEDS_OPTIONS = [1, 2, 3, 4, 5]

# Top navigation: (label, url)
MENU = [
    ("Listings", "listings/"),
    ("Buy & sell", "buy-sell/"),
    ("About", "about/"),
    ("Homebase", "homebase/"),
    ("Blog", "blog/"),
    ("Contact", "contact/"),
]

# --- Blog -----------------------------------------------------------------
# Categories: Real estate, Homebase, Engineering, Founder
DEFAULT_CATEGORY = "Real estate"
ARTICLE_PATHS = ["blog"]
ARTICLE_URL = "blog/{slug}/"
ARTICLE_SAVE_AS = "blog/{slug}/index.html"

PAGE_PATHS = ["pages"]
PAGE_URL = "{slug}/"
PAGE_SAVE_AS = "{slug}/index.html"

CATEGORY_URL = "blog/category/{slug}/"
CATEGORY_SAVE_AS = "blog/category/{slug}/index.html"

# Pages we don't use
CATEGORIES_SAVE_AS = ""
TAGS_SAVE_AS = ""
TAG_SAVE_AS = ""
AUTHORS_SAVE_AS = ""
AUTHOR_SAVE_AS = ""
ARCHIVES_SAVE_AS = ""

# index = homepage, blog = list of all posts at /blog/
DIRECT_TEMPLATES = ["index", "blog", "join"]
BLOG_SAVE_AS = "blog/index.html"
BLOG_URL = "blog/"

# /join/ forwards to Tony's Homebase community. The QR code on his business
# card points at https://tony.kalavanal.com/join/, so the destination can change
# here at any time without reprinting cards. Invite code EB4V.
JOIN_SAVE_AS = "join/index.html"
HOMEBASE_COMMUNITY_URL = (
    "https://homebase.onelink.me/R47W/ow1gmjr3?pid=test_source"
    "&deep_link_value=splash-screen&deep_link_sub1=register"
    "&deep_link_sub2=EB4V&af_sub1=EB4V"
)
HOMEBASE_INVITE_CODE = "EB4V"
# QR code on the homepage: same code as the business card. Rebuild it with
# scripts/make_qr.py whenever HOMEBASE_COMMUNITY_URL changes.
HOMEBASE_QR = "images/homebase-qr.svg"

# --- Instagram strip on the homepage -----------------------------------------
# data/instagram.json lists the newest posts (image saved in content/images/
# instagram/, link to the post). The nightly "Refresh Instagram posts" workflow
# rewrites it with scripts/fetch_instagram.py; the site itself never calls Instagram.
_INSTAGRAM_FILE = Path(__file__).resolve().parent / "data" / "instagram.json"
INSTAGRAM_POSTS = json.loads(_INSTAGRAM_FILE.read_text(encoding="utf-8"))["posts"]

DEFAULT_PAGINATION = False
SUMMARY_MAX_LENGTH = 40

# --- Static files -------------------------------------------------------------
# Files in content/extra/ are copied to the site root (favicons must live at /favicon.ico).
ROOT_FILES = [
    "CNAME", "robots.txt",
    "favicon.ico", "favicon.svg", "apple-touch-icon.png",
    "icon-192.png", "icon-512.png", "site.webmanifest",
]
STATIC_PATHS = ["images"] + [f"extra/{name}" for name in ROOT_FILES]
EXTRA_PATH_METADATA = {f"extra/{name}": {"path": name} for name in ROOT_FILES}

# --- Search engines -----------------------------------------------------------
# sitemap.xml lists every page and post so Google can find them.
# robots.txt (content/extra/robots.txt) points search engines at it.
PLUGINS = ["pelican.plugins.sitemap"]
SITEMAP = {
    "format": "xml",
    "priorities": {"indexes": 1.0, "pages": 0.8, "articles": 0.6},
    "changefreqs": {"indexes": "weekly", "pages": "monthly", "articles": "monthly"},
    "exclude": ["^join/"],  # a redirect, not a page
}

# Link previews (Open Graph) and Google's business details (schema.org)
SOCIAL_IMAGE = "images/social-card.png"  # 1200x630, shown when the site is shared
SAME_AS = [LINKEDIN_URL, GITHUB_URL, INSTAGRAM_URL, BOLDTRAIL_SITE]

# No feeds while developing
FEED_ALL_ATOM = None
CATEGORY_FEED_ATOM = None
TRANSLATION_FEED_ATOM = None
AUTHOR_FEED_ATOM = None
AUTHOR_FEED_RSS = None

MARKDOWN = {
    "extension_configs": {
        "markdown.extensions.extra": {},
        "markdown.extensions.smarty": {},
        "markdown.extensions.toc": {},
    },
    "output_format": "html5",
}

RELATIVE_URLS = True

"""Pelican settings for tony.kalavanal.com (local development).

Build locally:   pelican content
Preview:         pelican --listen   (then open http://localhost:8000)
Production build uses publishconf.py, which imports everything here.
"""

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
BROKERAGE = "RE/MAX Nova"
HEADLINE = "Real estate as a service, not a sale"
SUBLINE = (
    "Honest advice and no pressure, whether you're ready now, "
    "next year, or just curious."
)
ROLE_LINE = ["REALTOR®", "Software Engineer", "Startup Co-Founder"]
HEADSHOT = "images/tony-headshot.jpg"  # replace the file to change the photo

CONTACT_EMAIL = "tonyjose@remaxnova.ca"
LINKEDIN_URL = "https://www.linkedin.com/in/tonykalavanal/"
GITHUB_URL = "https://github.com/tonykalavanal"
TEYOME_URL = "https://teyome.com"
HOMEBASE_URL = "https://homebaseplatform.com"

# BoldTrail (RE/MAX MAXTech) website and embeds
BOLDTRAIL_SITE = "https://tonyjose.remax-ns.ca"
BOLDTRAIL_SEARCH_EMBED = "https://tonyjose.remax-ns.ca/embed.php"

SERVICE_AREAS = [
    "Bedford",
    "Lower Sackville",
    "Halifax",
    "Dartmouth",
    "Cole Harbour",
    "Timberlea",
    "Eastern Passage",
    "Hammonds Plains",
    "Fall River",
]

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
DIRECT_TEMPLATES = ["index", "blog"]
BLOG_SAVE_AS = "blog/index.html"
BLOG_URL = "blog/"

DEFAULT_PAGINATION = False
SUMMARY_MAX_LENGTH = 40

# --- Static files -------------------------------------------------------------
STATIC_PATHS = ["images", "extra/CNAME"]
EXTRA_PATH_METADATA = {"extra/CNAME": {"path": "CNAME"}}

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

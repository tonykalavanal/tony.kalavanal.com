"""Build the site with the production settings and check the important pages.

Run with:  pytest -q

Files are always read as UTF-8 (encoding="utf-8"), so the tests give the same
result on Windows, macOS and Linux.
"""

import os
import re
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent


@pytest.fixture(scope="session")
def site(tmp_path_factory):
    out = tmp_path_factory.mktemp("output")
    result = subprocess.run(
        [sys.executable, "-m", "pelican", "content", "-s", "publishconf.py", "-o", str(out)],
        cwd=ROOT,
        capture_output=True,
        # Read Pelican's output as UTF-8 on every OS. Windows would otherwise
        # use its legacy code page and misread characters like "®".
        encoding="utf-8",
        errors="replace",
        env={**os.environ, "PYTHONIOENCODING": "utf-8"},
    )
    assert result.returncode == 0, result.stdout + result.stderr
    assert "ERROR" not in result.stdout + result.stderr, result.stdout + result.stderr
    return out


def read(site, path):
    file = site / path
    assert file.exists(), f"missing page: {path}"
    return file.read_text(encoding="utf-8")


@pytest.mark.parametrize(
    "path",
    [
        "index.html",
        "about/index.html",
        "listings/index.html",
        "buy-sell/index.html",
        "homebase/index.html",
        "contact/index.html",
        "blog/index.html",
        "blog/be-on-your-leads-phone/index.html",
        "blog/no-ai-can-take-our-relationships/index.html",
        "blog/category/homebase/index.html",
    ],
)
def test_page_exists(site, path):
    read(site, path)


def test_homepage_has_headline_and_role_line(site):
    html = read(site, "index.html")
    assert "Real estate as a service, not a sale" in html
    for role in ["REALTOR®", "Software Engineer", "Startup Co-Founder"]:
        assert role in html


def test_real_estate_pages_show_licensed_name_and_brokerage(site):
    # Best practice: the licensed name and brokerage appear on every page (footer).
    for path in ["index.html", "listings/index.html", "buy-sell/index.html"]:
        html = read(site, path)
        assert "Tony Jose, REALTOR®" in html
        assert "REMAX Nova" in html


def test_listings_page_has_search_bar_linked_to_boldtrail(site):
    html = read(site, "listings/index.html")
    assert 'action="https://tonyjose.remax-ns.ca/index.php"' in html
    assert "embed.php" not in html  # the old boxy iframe is gone


def test_search_anywhere_sends_no_area_label(site):
    # With no area chosen, BoldTrail treats "display" as a place to search for:
    # "display=Halifax region" returned 1 listing instead of every listing.
    # So "Anywhere" must send neither the area nor the label.
    for page in ["index.html", "listings/index.html"]:
        html = read(site, page)
        assert '<option value="">Anywhere</option>' in html
        assert "Halifax region" not in html
        assert "All areas I serve" not in html
        assert "display.disabled = true;" in html
        assert "area.disabled = true;" in html


AREA_CODES = {
    "Bedford": "g20_dxfwrnmv", "Halifax": "g20_dxftzzrk", "Dartmouth": "g20_dxfy1xn4",
    "Fall River": "g20_dxfybx75", "Hammonds Plains": "g20_dxfwkwzr", "Lower Sackville": "g20_dxfwxnj1",
    "Cole Harbour": "g20_dxfy5dud", "Eastern Passage": "g20_dxfvg8u9", "Timberlea": "g20_dxfwj7yz",
}


@pytest.mark.parametrize("path", ["index.html", "listings/index.html"])
def test_every_area_card_opens_its_boldtrail_search(site, path):
    html = read(site, path)
    for name, code in AREA_CODES.items():
        assert f"pak=area:{code}" in html, f"{name} card missing on {path}"
        assert f'value="area:{code}"' in html, f"{name} missing from the search dropdown on {path}"


def test_homepage_has_big_search_and_portrait(site):
    html = read(site, "index.html")
    assert "Search homes" in html
    assert 'class="portrait-card"' in html
    assert "halifax-hero.svg" in html


def test_illustrations_exist(site):
    names = ["bedford", "halifax", "dartmouth", "fall-river", "hammonds-plains", "lower-sackville",
             "cole-harbour", "eastern-passage", "timberlea", "buying", "selling", "just-curious"]
    for n in names:
        assert (site / "images" / "areas" / f"{n}.svg").exists(), n
    assert (site / "images" / "halifax-hero.svg").exists()


def test_wording_software_engineer_and_homebase_tool(site):
    # Decisions (29 Nov 2026): "Software Engineer", not DevOps; Homebase is a tool, not an app.
    for page in site.rglob("*.html"):
        text = page.read_text(encoding="utf-8")
        rel = page.relative_to(site)
        assert "DevOps" not in text, f"DevOps found in {rel}"
        for phrase in ["Homebase, an app", "Homebase is an app", "an app that gives realtors", "an app that helps real estate"]:
            assert phrase not in text, f"'{phrase}' found in {rel}"


def test_contact_details(site):
    html = read(site, "contact/index.html")
    assert "mailto:tonyjose@remaxnova.ca" in html
    assert "linkedin.com/in/tonykalavanal" in html
    assert "github.com/tonykalavanal" in html


def test_cname_for_custom_domain(site):
    assert read(site, "CNAME").strip() == "tony.kalavanal.com"


def test_no_faith_mentions(site):
    # Decision (29 Nov 2026): no mention of faith anywhere on the site.
    words = ["catholic", "church", "ministry", "faith"]
    for page in site.rglob("*.html"):
        text = page.read_text(encoding="utf-8").lower()
        for word in words:
            assert word not in text, f"'{word}' found in {page.relative_to(site)}"


def test_selling_card_goes_to_selling_section(site):
    html = read(site, "index.html")
    assert 'href="/buy-sell/#selling"' in html or 'buy-sell/#selling"' in html


def test_footer_does_not_credit_mls_to_brokerage(site):
    # The MLS® system belongs to the real estate board, not REMAX Nova.
    html = read(site, "index.html")
    assert "REMAX Nova's MLS" not in html
    assert "deemed reliable but not guaranteed" in html


def test_teyome_title_is_co_founder(site):
    # Decision (29 Nov 2026): the site says Co-Founder, matching LinkedIn.
    for page in site.rglob("*.html"):
        text = page.read_text(encoding="utf-8")
        assert "Founder and CEO" not in text, f"old title found in {page.relative_to(site)}"
    assert "Co-Founder, Teyome" in read(site, "about/index.html")


# --- Search engines and link previews -----------------------------------------

def test_sitemap_lists_every_page(site):
    sitemap = (site / "sitemap.xml").read_text(encoding="utf-8")
    for path in ["", "about/", "listings/", "buy-sell/", "contact/", "homebase/", "blog/"]:
        assert f"<loc>https://tony.kalavanal.com/{path}</loc>" in sitemap
    assert "be-on-your-leads-phone" in sitemap  # blog posts too


def test_robots_points_to_sitemap(site):
    robots = (site / "robots.txt").read_text(encoding="utf-8")
    assert "Sitemap: https://tony.kalavanal.com/sitemap.xml" in robots
    assert "Disallow: /" not in robots


def test_canonical_and_link_preview_tags(site):
    about = (site / "about" / "index.html").read_text(encoding="utf-8")
    assert '<link rel="canonical" href="https://tony.kalavanal.com/about/">' in about
    assert '<meta property="og:url" content="https://tony.kalavanal.com/about/">' in about
    assert 'og:image" content="https://tony.kalavanal.com/images/social-card.png"' in about
    assert '<meta property="og:title" content="About | Tony Jose Kalavanal">' in about
    home = (site / "index.html").read_text(encoding="utf-8")
    assert '<link rel="canonical" href="https://tony.kalavanal.com/">' in home
    assert (site / "images" / "social-card.png").exists()


def test_homepage_title_names_licence_and_brokerage(site):
    home = (site / "index.html").read_text(encoding="utf-8")
    assert "<title>Tony Jose, REALTOR® in Halifax | REMAX Nova | Tony Jose Kalavanal</title>" in home
    listings = (site / "listings" / "index.html").read_text(encoding="utf-8")
    assert "<title>Homes for sale in Halifax, Dartmouth and Bedford | Tony Jose, REALTOR®</title>" in listings


def test_homepage_structured_data_is_valid(site):
    import json
    import re

    home = (site / "index.html").read_text(encoding="utf-8")
    block = re.search(r'<script type="application/ld\+json">(.*?)</script>', home, re.S)
    assert block, "homepage needs schema.org data"
    data = json.loads(block.group(1))
    assert data["@type"] == "RealEstateAgent"
    assert data["name"] == "Tony Jose, REALTOR®"
    assert data["parentOrganization"]["name"] == "REMAX Nova"
    assert data["telephone"] == "+1-902-440-9313"
    assert len(data["areaServed"]) == 9
    # only the homepage carries it
    assert "application/ld+json" not in (site / "about" / "index.html").read_text(encoding="utf-8")


def test_favicon_files_and_tags(site):
    for name in ["favicon.ico", "favicon.svg", "apple-touch-icon.png",
                 "icon-192.png", "icon-512.png", "site.webmanifest"]:
        assert (site / name).exists(), name
    import json
    manifest = json.loads((site / "site.webmanifest").read_text(encoding="utf-8"))
    assert {i["sizes"] for i in manifest["icons"]} == {"192x192", "512x512"}
    svg = (site / "favicon.svg").read_text(encoding="utf-8")
    assert "<text" not in svg  # letters are paths, so no font is needed
    for page in ["index.html", "about/index.html", "blog/be-on-your-leads-phone/index.html"]:
        html = (site / page).read_text(encoding="utf-8")
        assert '<link rel="icon" href="https://tony.kalavanal.com/favicon.ico"' in html
        assert 'href="https://tony.kalavanal.com/favicon.svg" type="image/svg+xml"' in html
        assert '<link rel="apple-touch-icon" href="https://tony.kalavanal.com/apple-touch-icon.png">' in html


# Old "Teyome dawn" palette (periwinkle, lilac, butter, navy ink). The site moved
# to Espresso & Honey on Dec 6, 2026; none of these should come back.
OLD_PALETTE = ["#26304A", "#5B6582", "#FBFBFF", "#EEF0FF", "#F1EEFF", "#8FA6FF",
               "#7D96FB", "#101A4A", "#C7B8FF", "#FFDB7D", "#3B4FB8", "#5B6FD6",
               "#A9B9FF", "#C9D4FF", "#B5C4FF", "#DDE5FF", "#E6E1F7"]


def test_espresso_and_honey_palette(site):
    css = (site / "theme" / "css" / "style.css").read_text(encoding="utf-8")
    for colour in ["#3B2A22", "#A07A5E", "#EFE2D3", "#E9B44C", "#FBF6EF"]:
        assert colour in css, f"palette colour missing from the theme: {colour}"
    files = [site / "theme" / "css" / "style.css", site / "favicon.svg",
             site / "site.webmanifest", site / "index.html"]
    files += list((site / "images").rglob("*.svg"))
    for file in files:
        text = file.read_text(encoding="utf-8").upper()
        for colour in OLD_PALETTE:
            assert colour not in text, f"old palette colour {colour} in {file.name}"


def test_homepage_has_github_card(site):
    html = read(site, "index.html")
    assert 'class="cards two-by-two"' in html
    card = html.split('class="card photo-card link-card github-card"', 1)[1].split("</a>", 1)[0]
    assert 'href="https://github.com/tonykalavanal"' in card
    assert "images/github-code.svg" in card
    assert "github.com/tonykalavanal" in card
    assert (site / "images" / "github-code.svg").exists()


# Homebase wording (The Homebase Philosophy and Positioning & Messaging, Dec 5, 2026).
# Lines Homebase retired; none of them should appear anywhere on the site.
RETIRED_LINES = ["close more deals", "closes more deals", "warm leads instantly",
                 "follow-up happens automatically", "without lifting a finger",
                 "join in seconds", "guaranteed impressions", "revolutionize your events",
                 "hand-picked", "curated", "your own app"]
WALKTHROUGH = "https://calendar.app.google/eBLD671Gn5VEMa75A"


def test_homebase_described_as_relationship_tool(site):
    page = read(site, "homebase/index.html")
    assert "Your next listing is someone you already know." in page
    assert "relationship tool for realtors" in page
    assert WALKTHROUGH in page
    assert "relationship tool for realtors" in read(site, "index.html")
    assert "relationship tool for realtors" in read(site, "about/index.html")


def test_philosophy_post_links_to_walkthrough(site):
    post = read(site, "blog/no-ai-can-take-our-relationships/index.html")
    assert "No AI can take our relationships" in post
    assert WALKTHROUGH in post
    assert "images/blog/kitchen-table.svg" in post


def test_walkthrough_links_match_setting(site):
    # The link is typed into Markdown pages (they can't read settings), so check
    # every Google Calendar booking link on the site is the one in pelicanconf.py.
    import re
    sys.path.insert(0, str(ROOT))
    import pelicanconf
    assert pelicanconf.HOMEBASE_WALKTHROUGH_URL == WALKTHROUGH
    for page in site.rglob("*.html"):
        for link in re.findall(r"https://calendar\.app\.google/[A-Za-z0-9]+", page.read_text(encoding="utf-8")):
            assert link == WALKTHROUGH, f"{page.relative_to(site)} links to {link}"


def test_no_retired_homebase_lines(site):
    for page in site.rglob("*.html"):
        text = page.read_text(encoding="utf-8").lower()
        for line in RETIRED_LINES:
            assert line not in text, f"retired line {line!r} in {page.relative_to(site)}"


def test_realtor_pages_end_with_homebase_band(site):
    # Homebase posts and the Homebase page are for realtors: they end with the
    # walkthrough band, not the buy-or-sell band meant for home buyers.
    for path in ["homebase/index.html", "blog/no-ai-can-take-our-relationships/index.html",
                 "blog/be-on-your-leads-phone/index.html"]:
        html = read(site, path)
        assert "Book a 15-minute walkthrough" in html and WALKTHROUGH in html, path
        assert "Thinking of buying or selling?" not in html, path
    for path in ["index.html", "about/index.html", "buy-sell/index.html", "listings/index.html"]:
        assert "Thinking of buying or selling?" in read(site, path), path


def test_no_green_in_theme(site):
    # Green belongs to the Homebase logo only (.brand-homebase, #138D68). Any other
    # green-hued colour in the theme fails, so a stray green can't creep back in.
    import colorsys
    import re
    css = (site / "theme" / "css" / "style.css").read_text(encoding="utf-8")
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)  # drop comments
    for rule in re.findall(r"[^{}]+\{[^}]*\}", css):
        if rule.strip().startswith(".brand-homebase"):
            continue
        for colour in re.findall(r"#([0-9A-Fa-f]{6})\b", rule):
            r, g, b = (int(colour[i:i + 2], 16) / 255 for i in (0, 2, 4))
            hue, lightness, saturation = colorsys.rgb_to_hls(r, g, b)
            assert not (75 <= hue * 360 <= 175 and saturation > 0.2), \
                f"green #{colour} in: {rule.strip()[:60]}"


def test_social_card_is_small(site):
    # Link previews (LinkedIn, texts) load this image; keep it light.
    card = site / "images" / "social-card.png"
    assert card.stat().st_size < 300_000, f"social-card.png is {card.stat().st_size} bytes"


# --- Business card QR code: /join/ --------------------------------------------

def test_join_forwards_to_homebase_community(site):
    # The business card QR code points at tony.kalavanal.com/join/, so this page
    # must forward to the community link set in pelicanconf.py.
    sys.path.insert(0, str(ROOT))
    import pelicanconf
    target = pelicanconf.HOMEBASE_COMMUNITY_URL
    assert target.startswith("https://homebase.onelink.me/") and "EB4V" in target
    page = read(site, "join/index.html")
    import html
    import json
    import re
    # In HTML attributes the link is escaped ("&" becomes "&amp;"); browsers read it back as the link.
    refresh = re.search(r'<meta http-equiv="refresh" content="0; url=([^"]*)">', page)
    assert refresh and html.unescape(refresh.group(1)) == target
    link = re.search(r'<a href="([^"]*)">Tap here if nothing happens</a>', page)
    assert link and html.unescape(link.group(1)) == target
    script = re.search(r'window\.location\.replace\(("(?:[^"\\]|\\.)*")\);', page)
    assert script and json.loads(script.group(1)) == target  # "&" is written \u0026 in the script
    assert "EB4V" in page
    assert '<meta name="robots" content="noindex, nofollow">' in page


def test_join_is_not_in_sitemap(site):
    sitemap = (site / "sitemap.xml").read_text(encoding="utf-8")
    assert "/join/" not in sitemap


def test_brokerage_written_without_slash(site):
    # Decision (Dec 2026, brokerage review): write "REMAX Nova", never "RE/MAX Nova".
    for page in site.rglob("*.html"):
        text = page.read_text(encoding="utf-8")
        assert "RE/MAX Nova" not in text, f"'RE/MAX Nova' found in {page.relative_to(site)}"


def test_text_and_office_numbers_on_every_page(site):
    # Tony prefers texts: every page offers "Text" (his number) in the footer and
    # in the phone-only bar, plus the office number in the footer.
    for page in site.rglob("*.html"):
        rel = str(page.relative_to(site))
        if rel.startswith("join/"):
            continue  # a redirect, not a page
        html = page.read_text(encoding="utf-8")
        assert 'href="sms:+19024409313"' in html, rel
        assert 'class="text-bar"' in html, rel
        assert 'href="tel:+19024539300"' in html, rel


def test_contact_band_offers_text_and_email(site):
    html = read(site, "index.html")
    band = html.split('class="contact-band"', 1)[1].split("</section>", 1)[0]
    assert 'href="sms:+19024409313"' in band
    assert "mailto:tonyjose@remaxnova.ca" in band


def test_contact_page_offers_text(site):
    html = read(site, "contact/index.html")
    assert 'href="sms:+19024409313"' in html


def test_text_bar_is_phone_only(site):
    # Hidden by default; shown only inside the phone-size media query.
    css = read(site, "theme/css/style.css")
    assert ".text-bar { display: none; }" in css
    phone = css.split("@media (max-width: 760px)")
    assert any(".text-bar {" in block and "position: fixed" in block for block in phone[1:])


def test_menu_button_is_big_enough_and_becomes_x(site):
    css = read(site, "theme/css/style.css")
    assert ".nav-toggle-label { display: block; width: 44px; height: 44px;" in css
    assert ".nav-toggle:checked + .nav-toggle-label span::before { transform:" in css


def test_homepage_shows_homebase_qr_with_invite_code(site):
    html = read(site, "index.html")
    join = html.split('id="join"', 1)[1].split("</section>", 1)[0]
    assert "images/homebase-qr.svg" in join
    assert "EB4V" in join
    # Phones get a button that opens the community (same link as the QR code).
    assert 'href="https://homebase.onelink.me/R47W/ow1gmjr3?' in join
    assert (site / "images" / "homebase-qr.svg").exists()


def test_homebase_qr_matches_the_community_link():
    # The QR picture is made by scripts/make_qr.py from HOMEBASE_COMMUNITY_URL.
    # Rebuilding it must give the same picture, so the two never drift apart.
    # Nothing is written: the test only compares.
    import importlib.util

    svg = ROOT / "content" / "images" / "homebase-qr.svg"
    spec = importlib.util.spec_from_file_location("make_qr", ROOT / "scripts" / "make_qr.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    assert module.build_svg() == svg.read_text(encoding="utf-8"), "run: python scripts/make_qr.py"


def test_instagram_strip_on_homepage(site):
    import json

    posts = json.loads((ROOT / "data" / "instagram.json").read_text(encoding="utf-8"))["posts"]
    assert posts
    html = read(site, "index.html")
    strip = html.split('class="section ig-section"', 1)[1].split("</section>", 1)[0]
    for post in posts:
        assert post["url"].startswith("https://www.instagram.com/")
        assert f'href="{post["url"]}"' in strip
        assert (site / post["image"]).exists(), post["image"]
    # The loop is written twice; the copy is hidden from screen readers and the keyboard.
    assert strip.count('class="ig-list"') == 2
    assert 'aria-hidden="true"' in strip and 'tabindex="-1"' in strip


def test_instagram_strip_respects_reduced_motion(site):
    css = read(site, "theme/css/style.css")
    reduced = css.split("@media (prefers-reduced-motion: reduce)", 1)[1].split("}\n}", 1)[0]
    assert ".ig-track { animation: none; }" in reduced


def test_instagram_in_footer(site):
    html = read(site, "about/index.html")
    assert 'href="https://www.instagram.com/tonyjosekalavanal/"' in html


def test_no_instagram_token_in_repo():
    # The token only ever lives in GitHub's Actions secrets.
    for path in ROOT.rglob("*"):
        if ".git" in path.parts or ".venv" in path.parts or not path.is_file() or path.suffix in {".jpg", ".png", ".ico"}:
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        assert not re.search(r"\bIG[A-Za-z0-9]{40,}", text), path

"""Build the site with the production settings and check the important pages.

Run with:  pytest -q
"""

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
        text=True,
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
        assert "RE/MAX Nova" in html


def test_listings_page_has_search_bar_linked_to_boldtrail(site):
    html = read(site, "listings/index.html")
    assert 'action="https://tonyjose.remax-ns.ca/index.php"' in html
    assert "embed.php" not in html  # the old boxy iframe is gone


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
    # The MLS® system belongs to the real estate board, not RE/MAX Nova.
    html = read(site, "index.html")
    assert "RE/MAX Nova's MLS" not in html
    assert "deemed reliable but not guaranteed" in html


def test_teyome_title_is_co_founder(site):
    # Decision (29 Nov 2026): the site says Co-Founder, matching LinkedIn.
    for page in site.rglob("*.html"):
        text = page.read_text(encoding="utf-8")
        assert "Founder and CEO" not in text, f"old title found in {page.relative_to(site)}"
    assert "Co-Founder, Teyome" in read(site, "about/index.html")

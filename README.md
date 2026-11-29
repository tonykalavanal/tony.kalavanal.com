# tony.kalavanal.com

Personal website of Tony Jose Kalavanal: REALTOR® with RE/MAX Nova, software engineer, and co-founder of Teyome.

Built with [Pelican](https://getpelican.com) (Python) and a custom theme ("Teyome dawn"). Hosted on GitHub Pages.

## Run it locally

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

pelican content          # build into output/
pelican --listen         # preview at http://localhost:8000
pytest -q                # build with production settings and check key pages
```

## Where things live

| What | Where |
|---|---|
| Settings (name, headline, contact, areas, menu) | `pelicanconf.py` |
| Production settings (domain, feeds) | `publishconf.py` |
| Pages (About, Listings, Buy & sell, Homebase, Contact) | `content/pages/*.md` |
| Blog posts | `content/blog/*.md` |
| Photo | `content/images/tony-headshot.jpg` |
| Theme HTML (Jinja2) | `themes/dawn/templates/` |
| Theme colours and layout | `themes/dawn/static/css/style.css` |
| Custom domain | `content/extra/CNAME` |
| Build and deploy | `.github/workflows/deploy.yml` |

## Write a blog post

Create `content/blog/YYYY-MM-DD-short-title.md`:

```markdown
Title: Your post title
Date: 2026-12-01
Category: Real estate
Slug: short-title
Summary: One or two sentences shown on the blog list.

Your post in Markdown...
```

Categories: `Real estate`, `Homebase`, `Engineering`, `Founder`.

## Deploying

Every push to `main` runs the tests, builds the site, and publishes it to GitHub Pages. Pull requests run the tests and build only.

One-time setup on GitHub: **Settings → Pages → Source: GitHub Actions**, then set the custom domain to `tony.kalavanal.com`.

DNS (GoDaddy): remove the forward to RE/MAX and add a `CNAME` record for `tony` pointing to `tonykalavanal.github.io`.

## Listings and search

Listings come from BoldTrail (RE/MAX MAXTech) on tonyjose.remax-ns.ca. The site has its own search bar (`themes/dawn/templates/partials/search_form.html`) and area cards (`partials/area_cards.html`). Both open filtered results on BoldTrail using its search URL:

`https://tonyjose.remax-ns.ca/index.php?advanced=1&rtype=grid&display=<Area>&pak=area:<code>&beds=<n>&baths=0&min=0&max=<price>`

Each area's `<code>` is in `AREAS` in `pelicanconf.py` (taken from the Featured Areas links on the BoldTrail site).

## Illustrations

All pictures are hand-drawn SVGs in the Teyome dawn palette: `content/images/halifax-hero.svg`, `content/images/areas/*.svg` (one per area, plus buying/selling/just-curious) and `content/images/blog/*.svg`. A blog post shows one with `Image: images/blog/<file>.svg` in its header.

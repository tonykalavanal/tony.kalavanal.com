# tony.kalavanal.com

Personal website of Tony Jose Kalavanal: REALTOR® with RE/MAX Nova, software engineer, and founder and CEO of Teyome.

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

## Listings

Listings come from BoldTrail (RE/MAX MAXTech). The Listings page embeds the BoldTrail property search (`https://tonyjose.remax-ns.ca/embed.php`). Embed codes live in BoldTrail under **Web & IDX → Embeds**.

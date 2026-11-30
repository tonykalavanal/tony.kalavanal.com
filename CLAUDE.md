# Working on tony.kalavanal.com

Plan and decisions: the "Personal Website Plan — tony.kalavanal.com" doc in the Side Projects project.

## Workflow (same as Homebase)
- One change, one branch, one focused PR.
- Claude maps the code and proposes a plan before coding.
- Changes come with tests where it makes sense (`tests/test_build.py`).
- Claude writes code and PR text; Tony reviews, runs tests, pushes and merges, and should understand every line.

## Decisions to respect
- Real estate first. Headline: "Real estate as a service, not a sale".
- Brand name "Tony Jose Kalavanal"; licensed name "Tony Jose, REALTOR®" with "RE/MAX Nova" on all real-estate content.
- Teyome title: Co-Founder. No details about anyone else at Teyome.
- No mention of faith anywhere on the site (a test checks this).
- Don't recreate RE/MAX's red-over-white-over-blue bar as decoration.
- Colour palette: Teyome dawn (see `themes/dawn/static/css/style.css`).
- Listings: our own hero search bar and area cards send people to BoldTrail search results (tonyjose.remax-ns.ca); no iframes, no WordPress.
- SEO: sitemap.xml (pelican-sitemap), robots.txt, canonical + Open Graph tags, RealEstateAgent schema on the homepage. Keep these when changing base.html.
- Contact: email, LinkedIn, GitHub only.
- Say "Software Engineer", never "DevOps Engineer". Homebase is a "tool" (web dashboard, app and more), never "an app". Tests check both.
- Pictures are hand-drawn SVG illustrations in the Teyome dawn palette, not stock photos.

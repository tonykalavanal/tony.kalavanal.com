# Working on tony.kalavanal.com

Plan and decisions: the "Personal Website Plan — tony.kalavanal.com" doc in the Side Projects project.

## Workflow (same as Homebase)
- One change, one branch, one focused PR.
- Claude maps the code and proposes a plan before coding.
- Changes come with tests where it makes sense (`tests/test_build.py`).
- Claude writes code and PR text; Tony reviews, runs tests, pushes and merges, and should understand every line.

## Decisions to respect
- Real estate first. Headline: "Real estate as a service, not a sale".
- Brand name "Tony Jose Kalavanal"; licensed name "Tony Jose, REALTOR®" with "REMAX Nova" on all real-estate content. Write REMAX without a slash (brokerage review, Dec 2026); a test checks this.
- Teyome title: Co-Founder. No details about anyone else at Teyome.
- No mention of faith anywhere on the site (a test checks this).
- Don't recreate RE/MAX's red-over-white-over-blue bar as decoration.
- Colour palette: Espresso & Honey (espresso #3B2A22, clay #A07A5E, latte #EFE2D3, honey #E9B44C, cream #FBF6EF; see `themes/dawn/static/css/style.css`). Homebase green and RE/MAX red/blue appear only inside their own logos. A test fails if the old Teyome dawn colours come back.
- Listings: our own hero search bar and area cards send people to BoldTrail search results (tonyjose.remax-ns.ca); no iframes, no WordPress.
- SEO: sitemap.xml (pelican-sitemap), robots.txt, canonical + Open Graph tags, RealEstateAgent schema on the homepage. Keep these when changing base.html.
- Contact: Text (902-440-9313, Tony prefers texts), email, Instagram, LinkedIn, GitHub. The footer also shows the office number (902-453-9300). On phones a "Text Tony" bar stays at the bottom of the screen; computers don't show it.
- Phone layout: the hero photo is small on phones so "Search homes" shows on the first screen; buttons and links are at least 44px tall on phones.
- The site is Tony's own: real estate comes first, but it also shows his software work. Keep the multi-role line and the "I build software, too" section.
- Say "Software Engineer", never "DevOps Engineer". Homebase is a "tool" (web dashboard, app and more), never "an app". Tests check both.
- Pictures are hand-drawn SVG illustrations in the Espresso & Honey palette, not stock photos. Water stays a natural slate blue; hills are olive-sage, not Homebase green.
- Homebase community QR on the homepage: the same OneLink code as the business card (EB4V in the middle), made by `scripts/make_qr.py` from HOMEBASE_COMMUNITY_URL; a test fails if the picture and the link drift apart. Computers show the QR; phones show a "Join my community" button instead.
- Instagram strip on the homepage: newest posts slide right to left (pauses on hover, stops for people who turn off motion). The nightly build pulls the newest posts with `scripts/fetch_instagram.py`; the never-expiring, read-only (instagram_basic) token from the "Tony Kalavanal Website" Meta app lives only in the INSTAGRAM_TOKEN Actions secret, never in a file. Without it the build uses the posts in `data/instagram.json`.

# Sunshine Tree & Stump (demo site)

Fictional tree service company in Miami, FL. Built by [Denvasweb](https://denvasweb.com) as a sample of a well-made local-service website.

**This is a demo.** The company, phone number, stats and reviews are made up. The estimate form is visual only and sends nothing.

## What's inside (short version)

- Home
- 3 service pages: tree removal, tree trimming, stump grinding
- 4 city pages: Coral Gables, Miami Beach, Hialeah, Homestead
- Contact page

Plain HTML, CSS and JS. No frameworks and no build step needed to host it. Images are served from Cloudinary.

## Hosting on GitHub Pages

Settings → Pages → Deploy from a branch → `main` / root. The site will be at `https://denvasweb.github.io/sunshinetree/`.

## Not indexed on purpose

Every page has `<meta name="robots" content="noindex, nofollow, noarchive">` and `robots.txt` blocks all crawlers.
To turn this into a real client site, remove that meta tag from the page head and change `robots.txt` to allow crawling, then add the `Sitemap:` line.

## SEO features

- Unique title, description and canonical on every page
- Schema.org: `LocalBusiness`, `Service`, `FAQPage`, `BreadcrumbList`
- One H1 per page, logical heading order, descriptive image alt text
- Service pages link to every city page, and city pages link to every service page
- Open Graph and Twitter card tags, `sitemap.xml`

## Motion and design

- Word-by-word headline reveal, Ken Burns hero image, floating blobs and cards
- Scroll reveals, animated counters, marquee, cursor-follow glow on cards
- Scroll progress bar, sticky header, sticky call bar on mobile
- Cross-page View Transitions where the browser supports them
- Respects `prefers-reduced-motion`

## Going from demo to full version

The pages are generated from data, so adding cities and services is quick: Doral, Kendall, Pinecrest, Aventura, North Miami, Miami Gardens, Cutler Bay, Miramar, plus palm care, storm cleanup and land clearing.

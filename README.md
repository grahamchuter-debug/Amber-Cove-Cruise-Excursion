# Amber Cove Cruise Excursion

Authority website for cruise passengers visiting **Amber Cove, Puerto Plata, Dominican Republic**.

**Domain:** [ambercovecruiseexcursion.com](https://ambercovecruiseexcursion.com)

## Local development

```bash
npm install
npm run build
npm run images   # download hero and content images
npm run preview  # http://localhost:8905
```

Open `http://localhost:8905` — partials load via `fetch()`, so use the preview server (not `file://`).

## Deploy to Cloudflare Pages

### Option A — GitHub + Cloudflare Pages (recommended)

1. Push this repo to GitHub `main`.
2. In Cloudflare Dashboard → **Workers & Pages** → **Create** → **Pages** → **Connect to Git**.
3. Select the repository; build settings:
   - **Build command:** `npm run build && npm run images`
   - **Build output directory:** `/` (site root)
4. Add custom domain `ambercovecruiseexcursion.com` in Pages → **Custom domains**.

### Option B — Wrangler CLI

```bash
npm install
npm run build
npm run images
npx wrangler deploy
```

## Site structure

- **Homepage** — `index.html`
- **16 tour pages** — Damajagua, Puerto Plata, beaches, zip lines, wildlife
- **8 guide pages** — port guide, one-day itinerary, safety, beaches, Damajagua, Puerto Plata
- **SEO** — unique titles, meta descriptions, canonical URLs, Open Graph, JSON-LD schema
- **Sitemap** — `sitemap.xml` · **Robots** — `robots.txt`

Rebuild after editing content in `scripts/`:

```bash
npm run build
```

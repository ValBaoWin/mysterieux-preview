# Mystérieux — launch checklist

The site is SEO-ready but still a private preview (hidden from Google, with the blue preview banner).

## 1. Go live
```
python3 launch.py --domain https://www.THEIR-DOMAIN.com --ga G-XXXXXXXXXX
git commit -am "Launch" && git push
```
- Create the GA4 property at analytics.google.com (Admin → Data streams → Web) to get the `G-` ID.
- In GA4, mark `book_click` and `begin_checkout` as **key events** so bookings and checkouts show up as conversions.
- If the shop also uses mysterieuxbrand.com for Shopify, keep checkout there and point the main domain at this site.

## 2. Tell Google (day of launch)
- Google Search Console: add the domain, verify it, and submit `/sitemap.xml`.
- Use "URL inspection → Request indexing" on the homepage and shop page.
- Check the structured data at search.google.com/test/rich-results (barbershop, products, FAQ).

## 3. Google Business Profile (biggest lever for "barber near me")
- Primary category **Barber shop**; add services with the same prices as the site.
- Website field → the new domain; booking link → Squire.
- Upload new photos every week; post weekly (cuts, merch drops, the Best of SV award).
- Reply to every review.

## 4. Same name, address, phone everywhere
`Mystérieux · 28 N Almaden Ave, Suite 30, San Jose, CA 95110 · (408) 296-9079`
Google, Yelp, Apple Maps (Apple Business Connect), Bing Places, Squire, Instagram bios, Facebook.

## 5. Track where customers come from
Add UTM tags to every link you hand out, for example:
- QR at the front desk: `?utm_source=qr&utm_medium=print&utm_campaign=front_desk`
- Instagram bio: `?utm_source=instagram&utm_medium=social&utm_campaign=bio`
- Google Business Profile: `?utm_source=google&utm_medium=organic&utm_campaign=gbp`

GA4 will show each one as its own source.

## What's already done in the code
- Keyword-focused titles and descriptions on every page; a main H1 on the homepage.
- Structured data: barbershop (address, hours, services and prices, barbers, booking), FAQ, and Product + breadcrumbs on all 26 product pages.
- Share previews (Open Graph) with a custom 1200×630 image; apple touch icon.
- Services & prices section and FAQ with long-tail search terms.
- sitemap.xml, robots.txt, canonical links.
- Images recompressed; hero image preloaded.
- GA4 events: `book_click` (with barber name), `call_click`, `directions_click`, `instagram_click`, `view_item`, `add_to_cart`, `begin_checkout`.

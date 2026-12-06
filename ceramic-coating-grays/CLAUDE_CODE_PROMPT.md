# Paste this into Claude Code (with the whole pack folder open)

---

You are deploying and finishing the local SEO website for **Adonai Ceramic Coating Grays**: a car detailing studio at Unit 2, Direct Properties, Grays, Essex RM16 4LL. Phone/WhatsApp: 07979 152568. Owner: Fabio. Main keyword: **ceramic coating Grays**. Domain: **ceramiccoatinggrays.co.uk**.

The site is already built to the Primo Local SEO Playbook. Don't redesign or rewrite it. Your job is to deploy it, finish the items below, and keep every rule.

## What's in this folder

- `website/`: the built static site, ready to deploy.
  - **Pages (37):** home, prices, instant quote, 10 service pages, areas hub + 8 area pages, Our Work, reviews, about, contact, FAQ (22 questions), trade partners, blog + 5 guides, privacy, 404.
  - **Schema and SEO:** a full JSON-LD @graph on every page (business, geo, GeoCircle, offers, FAQPage, Service, BreadcrumbList, ImageObject, BlogPosting), plus sitemap, robots and llms.txt.
  - **Lead capture:** a 2-step estimator that sends leads to WhatsApp, a printable paint check, a sticky mobile bar, speculation rules and GA4 events.
- `generator/`: the Python that builds `website/`. **Make all changes there, then rebuild:**
  ```
  cd generator && python3 build.py   # outputs to ../website automatically
  ```
  - `config.py` holds the switches: GA4, GBP links, socials/sameAs, YouTube, job logs, My Map, confirmed offers.
  - `static/` holds the CSS, JS, images and favicons.
- `brand/`: logos. `gbp/`: product images + infographic. `photos-original/`: originals.

## Do these in order

1. **Set up the generator.**
   - `OUT` in `generator/lib.py` already points at `../website`.
   - Run `python3 build.py`. It should print `pages: 37`.
2. **Blur number plates.**
   - Blur them in every image in `generator/static/img/` (both the full-size and the `-640` versions) and in `gbp/*.jpg`. Keep the filenames.
   - Plates are visible on at least: 01 Bentayga, 02 G63, 03 R8 Spyder, 04 Ferrari, 08 F-Type, 14 Panamera, 19 SVR, 30 white R8. Check every image.
   - Rebuild afterwards.
3. **Register the domain and deploy.**
   - Register `ceramiccoatinggrays.co.uk`.
   - Deploy `website/` to Cloudflare Pages (root = `website/`). Force HTTPS and redirect the bare domain to `www`.
   - Add a Cache Rule so `utm_*` parameters are ignored in the cache key (playbook #50/#67). Test the GBP UTM link on mobile 4G.
4. **Analytics.**
   - Create a GA4 property and put the Measurement ID in `config.GA4_ID`. Rebuild.
   - In GA4, mark `form_lead`, `whatsapp_click`, `phone_click` and `quote_click` as key events (#118).
5. **Search Console + Bing Webmaster Tools.**
   - Verify the domain and submit `/sitemap.xml`. Check that the URL count matches the build.
   - Request indexing for: `/`, `/ceramic-coating-prices-grays/`, `/instant-quote/`, `/paint-correction-grays/`, `/swirl-mark-removal-grays/`, `/suv-ceramic-coating-essex/`, `/ceramic-coating-thurrock/`, `/ceramic-coating-chadwell-st-mary/`, `/ceramic-coating-tilbury/`, `/ceramic-coating-stanford-le-hope/`.
   - Turn on IndexNow (#117, #69).
6. **When the Google Business Profile is live**, fill in `config.py` and rebuild:
   - `GBP_MAPS_URL`, `GBP_REVIEW_URL`, `GBP_MAP_EMBED`.
   - Every live profile URL into `SOCIALS`: Google Maps, Facebook, Instagram, YouTube, Bing Places, Apple Maps, Yell, Trustpilot, the Google Site, Notion, Medium. This fills schema `sameAs` and the footer "Follow us" icons (#29, #116, #121).
7. **Every week, after real jobs:**
   - Add each job to `JOBS` (date, area slug, car, work, photo id). It appears on that area page and on Our Work (#10, #23, #114).
   - Add YouTube Shorts to `VIDEOS` for the matching page, and set `YOUTUBE_PLAYLIST` (#24, #74).
   - Add new photos with `generator/photos.py` (keyword + area filenames).
   - Bump `MODIFIED` / `UPDATED_LABEL`, rebuild, deploy, and request indexing for the changed pages.
8. **Every Monday (#119):**
   - In Search Console, look at the last 7 days of queries ranking in positions 8–30.
   - Add an FAQ or H2 that answers each one on the best-matching page (in `build_services.py`, `build_areas.py` or `build.py`).
   - Rebuild and request indexing.
9. **Check PageSpeed.** Aim for 90+ on mobile and LCP under 2.5 seconds. If needed, self-host the Google Fonts (Cardo, Montserrat).
10. **Validate.** Run the Rich Results Test on `/`, one service page, one area page, `/faq/` and one blog post. Fix any errors without removing schema types.

## Rules: never break these

- **One keyword per page.** Only the homepage targets "ceramic coating Grays" in its title and H1. Area pages use "Ceramic Coating [Town] [Postcode]". Every "Ceramic coating Grays" anchor links to `/`.
- **NAP must be identical everywhere:** `Adonai Ceramic Coating Grays · Unit 2, Direct Properties, Grays, Essex RM16 4LL · 07979 152568`.
- **Same first sentence everywhere:** "Adonai Ceramic Coating Grays is a car detailing studio in Grays, Essex that specialises in ceramic coating and paint correction."
- **No keyword stuffing**, no hidden text, no doorway pages, no copy-paste area pages.
- **Only real photos.** No stock or AI images.
- **No invented facts.** Never add guarantees, warranties, deposits, years in business, coating brands, review counts or ratings unless Fabio confirms them.
  - Confirmed offers go in `CONFIRMED_OFFERS`.
  - The site's 8 reviews were left under the old name, Adonai Auto Spa. They are labelled honestly. **Don't add AggregateRating/Review schema** until reviews appear on the renamed profile; then use the real count.
- **No competitor reporting.**
- **Don't change the page URLs.** If one must change, add a 301 in `website/_redirects`.

## Tell me when you're done

Report: the live URL, the PageSpeed mobile score, the Rich Results Test results, the sitemap URL count, and a list of anything still waiting on Fabio.

# Playbook coverage map: every point, and where it's handled

**Key:**
- **SITE**: built into the website code.
- **CONFIG**: in the site, switched on by filling `generator/config.py`.
- **GBP**: in GBP_LAUNCH_KIT.md.
- **PLAN**: a task in SEO_STRIKE_PLAN.md (off-site work, done by hand).
- **N/A**: doesn't apply to a single-studio detailer, or would need a claim Fabio hasn't confirmed.

Competitor reporting (Hacks 16b, 18, 63, 83 and Step 12a) is **left out on purpose**, following Hack 155 and your own rule: we win on our own work.

## Hacks 1–17 (non-negotiables)

| # | Point | Where | How |
|---|---|---|---|
| 1 | Photos, videos, renamed files | SITE + GBP | 34 real photos, keyword-and-area WebP names, alt text. Upload list in GBP kit |
| 2 | Find missing services | GBP + PLAN | Predefined + 15 custom services. Copy competitors' lists with GMB Everywhere |
| 3 | Mine competitor reviews | PLAN | Add the pain points found to service pages and FAQs |
| 4 | Services with keywords + pain points | SITE + GBP | Every service page has a "Problems we fix" list. GBP descriptions follow the same pattern |
| 5 | Real address, hours | SITE + GBP | NAP in every footer, hours table, map pin, Open 7 days |
| 6 | Posts, products | GBP | 6 posts, 8 product images (gbp/ folder) |
| 7 | UTM on GBP links | GBP + SITE | UTM links in the kit. Canonicals have no parameters |
| 8 | Recent reviews, keywords, other platforms | GBP + PLAN | Review message asks for service + area + photo |
| 9 | Every GBP service gets a page | SITE | 10 service pages + prices page + instant quote |
| 10 | Blue-link and area pages | SITE | 8 area pages with routes, roads and landmarks. Real job logs via `JOBS` in config |
| 11 | Keywords in the right places | SITE | Name, domain, title, H1, H2s, image names, alt text, anchors |
| 12 | Testimonials page + Q&A | SITE | /reviews/ in the main menu, FAQs with schema on every page, /faq/ (22 Qs) |
| 13 | Mobile-first, books customers | SITE | Sticky Call / WhatsApp / Instant-quote bar, 2-step estimator, WebP, preloaded hero image |
| 14 | Blogs answering questions | SITE | 5 guides, each linked to its money page |
| 15 | Backlinks | PLAN | Suppliers, dealers, body shops, local press, sponsorship |
| 16 | Low-competition keywords first | SITE | Micro pages (swirl removal, SUV coating, supercar) and area pages with postcodes |
| 17 | Make AI recommend you | SITE + PLAN | Same first sentence everywhere, llms.txt, schema, FAQs, prices, owner page |

## Strike set 18–55

| # | Point | Where | How |
|---|---|---|---|
| 18 | Report map spam | **Left out** | Your rule |
| 19 | De-cannibalise | SITE | Home owns "ceramic coating Grays". Area titles are "Ceramic Coating [Town] [Postcode]" |
| 20 | 2-step quote above the fold | SITE | Estimator in the hero of home, service, area and instant-quote pages. Sticky bar |
| 21 | Fill products, services, hours | GBP | 7-day hours, priced services, 8 products |
| 22 | Branded search signals | PLAN | Branded search link in WhatsApp replies; education posts |
| 23 | Job logs + real photos | CONFIG + GBP | `JOBS` list shows on area pages and Our Work. Post template in GBP kit |
| 24 | Q&A + YouTube geo-videos | GBP + CONFIG | 10 Q&As. `VIDEOS` embeds Shorts per page with VideoObject schema |
| 25 | Extra categories + directories | GBP + PLAN | Category test list; UK directories |
| 26 | Partner page | SITE | /dealer-trade-partners/ for dealers, body shops, garages |
| 27 | Reviews that trigger justifications | GBP | Message asks for the service + town + one photo |
| 28 | Primary category split-test | PLAN | Only with grid scans before and after |
| 29 | Cloud entity stacking + sameAs | CONFIG + PLAN | Add Google Site / Notion / Medium URLs to `SOCIALS` and they go into sameAs |
| 30 | Money-area links on the homepage | SITE | Area pills directly under the hero |
| 31 | Dwell-time tools | SITE | Interactive estimator + printable 30-second paint check |
| 32 | Image filenames + ImageObject | SITE | ImageObject with contentLocation (town + postcode) on every page |
| 33 | Every GBP button on | GBP | WhatsApp chat, booking link → /instant-quote/, call |
| 34 | Win on competitors' weak spots | PLAN + SITE | Promises under the form. Add competitor complaints to the H1 sub-line once mined |
| 35 | Micro-vertical sweep | SITE + GBP | 3 new pages + 15 custom services |
| 36 | High-DR parasite assets | PLAN | YouTube Shorts, LinkedIn/Medium, Gumtree, Facebook Marketplace, Bark |
| 37 | Referral blitz | PLAN | Dealers, body shops and tyre centres in Thurrock (detailing version) |
| 38 | Intercept + gap-fill posts | PLAN | Essex/Thurrock car Facebook groups |
| 39 | Price tables + missed-call SMS | SITE + PLAN | HTML price tables with FAQPage on every money page. Missed-call text via WhatsApp Business / GoHighLevel |
| 40 | Multi-hub expansion | N/A | One real studio. Only with a real second unit later |
| 41 | Instant slot-locking | SITE | /instant-quote/ is the GBP booking link: date + morning/afternoon slot. Deposit wording only once Fabio confirms (`CONFIRMED_OFFERS`) |
| 42 | 3-touch follow-up | PLAN | GoHighLevel sequence (mobile number is captured in the form) |
| 43 | 4-spot page-1 stack | PLAN | GBP + page + YouTube Short + directory/Medium guide |
| 44 | Risk-reversing offer | SITE (safe version) | "Price confirmed from photos · nothing added without your OK". Add guarantees only when confirmed |
| 45 | Tower/precinct pages | N/A | Bond-cleaning specific |
| 46 | Crew network / surge pricing | N/A | Owner-run studio |
| 47 | Upsell + referral | SITE + PLAN | Add-on extras in the estimator. Referral credit only if Fabio offers one |
| 48 | Place Topics chips | PLAN | Rotate review prompts: "ceramic coating", "paint correction", town names |
| 49 | Predefined service saturation | GBP | Tick every one under Car detailing service |
| 50 | UTM cache bypass | PLAN (Claude Code) | Cloudflare Cache Rule ignoring utm_* |
| 51 | Page pruning | PLAN | After 14–30 days in Search Console |
| 52 | Position-0 answers | SITE | 5 exact-question H2s with ~45-word answers + tables on the homepage; one on every service and area page |
| 53 | "$0 today" options | CONFIG | Only once Fabio confirms (`CONFIRMED_OFFERS`) |
| 54 | NAP-safe call tracking | PLAN | Optional: tracking number as primary on GBP, real number as additional |
| 55 | Uni boards / property software | N/A | Bond-cleaning specific |

## Week-1 arsenal 56–83

| # | Point | Where | How |
|---|---|---|---|
| 56 | Open 24 hours | **No** | Only if answered 24/7. Real hours are already 7 days |
| 57 | Multi-brand split | N/A | Not now |
| 58 | PMD / aged domain | N/A | Exact-match domain ceramiccoatinggrays.co.uk |
| 59 | Physical hub | Done | Real signed unit in Grays |
| 60 | Google My Map | CONFIG | `MY_MAP_EMBED` shows on area pages |
| 61 | .edu/.org links | PLAN | Local schools, clubs, charities |
| 62 | Dynamic area headline | SITE | `?area=Tilbury` personalises the sub-line and the form (H1 stays fixed) |
| 63 | Review ceiling + spam takedown | Reviews only | Spam part left out |
| 64 | Driving-directions links | SITE | Directions link in every footer and NAP block |
| 65 | WhatsApp as a GBP contact | GBP | Yes |
| 66 | 1:1 thumbnails | Done | gbp/ product images, 1200×1200 |
| 67 | Fast GBP landing | PLAN | Cloudflare cache rule |
| 68 | Deep entity schema | SITE | knowsAbout with Wikipedia links, GBP PriceSpecification, GeoCircle |
| 69 | Re-index burst | PLAN | Search Console + IndexNow on every update |
| 70 | Broken-link hijack | PLAN | Closed detailers on directories |
| 71 | Front-load the description | GBP | Name, services, towns in the first 250 characters |
| 72 | Service-area matrix | GBP + SITE | Up to 20 towns; areaServed schema |
| 73 | Anchor lock | SITE | Every "Ceramic coating Grays" anchor → homepage |
| 74 | YouTube playlist | CONFIG | `YOUTUBE_PLAYLIST` embeds on the homepage |
| 75 | Spoken-transcript keywords | PLAN | Fabio says "Adonai Ceramic Coating Grays" + town in the first 10 seconds |
| 76 | 3-tier price anchor | SITE | Enhancement £300 · 3-year (most popular) · 5-year |
| 77 | Handover directory | N/A | Bond-cleaning specific |
| 78 | 15-minute review trigger | GBP | Send after the handover photos |
| 79 | Priced GBP services | GBP | Every service priced |
| 80 | 48-hour follow-up text | PLAN | Check-in + review reminder |
| 81 | Friday slot post | PLAN | "2 weekend slots left in Grays" |
| 82 | Quote toggle | SITE | Car size + paint condition toggles |
| 83 | Weekly spam sweep | **Left out** | Your rule. A weekly geo-grid of our own rank stays in |

## Final vault 84–110

| # | Point | Where | How |
|---|---|---|---|
| 84 | QR to GBP | PLAN | QR card at handover (make it once the GBP Maps URL exists) |
| 85 | Min–max price ranges | GBP + SITE | Ranges everywhere |
| 86 | 9:16 videos in GBP | PLAN | Film every job |
| 87 | All attributes | GBP | Listed |
| 88 | Competitor Q&A audit | PLAN | Answer what they leave unanswered |
| 89 | Holiday hours ahead | GBP | Christmas / New Year / bank holidays, 14 days ahead |
| 90 | llms.txt | SITE | /llms.txt |
| 91 | Speculation rules | SITE | Prerenders /instant-quote/, /contact/ and /ceramic-coating-prices-grays/ |
| 92 | robots.txt pruning | SITE | Static site, so no WordPress archives to block |
| 93 | en-GB + GeoCircle | SITE | lang en-GB, GeoCircle 25 km from 51.4806, 0.3776 |
| 94 | Breadcrumbs | SITE | BreadcrumbList: Home › Areas › Tilbury |
| 95 | dateModified + stamp | SITE | "Updated December 2026" + WebPage dateModified (from `MODIFIED`) |
| 96 | Distance micro-copy | SITE | "Around 10 minutes up the Dock Road" on each area page |
| 97 | Google Sheet/Site stack | PLAN | Price-checklist Sheet inside a Google Site |
| 98 | LinkedIn newsletter | PLAN | Optional |
| 99 | Pinterest boards | PLAN | Infographic + before/after pins |
| 100 | Forums | PLAN | Reddit r/CarTalkUK, r/detailing, PistonHeads (helpful answers, no spam) |
| 101 | PR wire | PLAN | "New name, same studio" story to Thurrock Nub News, Your Thurrock |
| 102 | Slot picker | SITE | Morning / Afternoon buttons |
| 103 | Live crew banner | N/A | Needs a live calendar; no fake scarcity |
| 104 | WhatsApp 3-photo hatch | SITE | Under every form |
| 105 | Price-match hook | SITE (safe version) | "Send another studio's quote, Fabio will tell you honestly what's included" |
| 106 | Pre-job intake | PLAN | WhatsApp message after booking |
| 107 | Add-on checkboxes | SITE | Interior / calipers / ambient extras |
| 108 | Investor pivot | PLAN | Dealers' pre-sale prep (trade page) |
| 109 | Peak-season waves | PLAN | Pre-spring and new-plate months (March, September) |
| 110 | 5-photo QC | PLAN | Before/during/after photos every job |

## Case file 111–155

| # | Point | Where | How |
|---|---|---|---|
| 111 | Beat table vs #1 site | PLAN | Run it on the #1 organic result for "ceramic coating Grays" |
| 112 | Keyword first in title, brand last | SITE | Yes |
| 113 | 22 FAQs | SITE | /faq/ has exactly 22 + FAQPage |
| 114 | 700+ word area pages | SITE (grows) | ~900 words each now, about half unique. Each real job log adds more |
| 115 | Safe promise wording | SITE | Only confirmed facts. Unconfirmed items left out |
| 116 | Full schema + sameAs | SITE + CONFIG | sameAs fills from `SOCIALS` |
| 117 | Sitemap, IndexNow, request indexing | SITE + PLAN | sitemap.xml with the full page count |
| 118 | GA4 key events | SITE | form_lead, phone_click, whatsapp_click, quote_click (+ quote_step1, paint_check). Paste the ID into `GA4_ID` |
| 119 | Weekly query-mining | PLAN | Every Monday |
| 120 | Own the answers | SITE | /faq/ |
| 121 | Footer "Follow us" | CONFIG | Shows when `SOCIALS` has entries |
| 122 | Instant quote + WhatsApp photo quotes | SITE | /instant-quote/ + wa.me everywhere |
| 123 | Address reality check | GBP | Real unit; rename the old profile |
| 124 | WhatsApp + booking link | GBP | Yes |
| 125 | Hours = real coverage | GBP | Fabio's real hours |
| 126 | Custom services < 300 chars | GBP | 15 listed |
| 127 | Branded product images | Done | gbp/ folder, 8 images |
| 128 | Offers with photos | PLAN | Only real offers Fabio agrees |
| 129 | Before/after cover, batched uploads | GBP | Upload in batches |
| 130 | Review replies | GBP | Within 24–48 hours |
| 131 | Protect the exact-match name | PLAN | Register "Adonai Ceramic Coating Grays" (Companies House), keep the certificate |
| 132 | Day-0 baselines | PLAN | Grid + Search Console + GBP numbers before launch |
| 133–134 | AI data sources + AI test | PLAN | Bing, Apple, Yelp, Foursquare, Trustpilot, Yell; weekly AI test |
| 135–136 | Geo-blocked sign-ups, code windows | PLAN | Fabio creates UK-only listings himself |
| 137 | Apple legal document | PLAN | Registration certificate |
| 138 | LinkedIn the right way | PLAN | Company Page under a real person |
| 139 | Web 2.0 stack | PLAN | Notion, Google Sites, Medium, Substack. URLs → `SOCIALS` |
| 140–141 | Quora, Reddit | PLAN | Rewritten per platform |
| 142 | Next-year titles | SITE | Cost guide dated 2027 |
| 143 | Infographic with cited prices | Done | gbp/infographic-ceramic-coating-prices-grays-2027.jpg |
| 144 | YouTube Shorts kit | PLAN | "Ceramic Coating Grays: [Car] Before & After" |
| 145 | Houzz | N/A | Not a detailing platform |
| 146–150 | Journalists, resources, dead links, suppliers, partners | PLAN | Coating supplier testimonial (e.g. Nasiol if that's the brand) and dealer partners |
| 151 | Launch order: socials → site → GBP | PLAN | Day 1–3 order |
| 152 | Photos beat videos on Facebook | PLAN | Photo-first Facebook posts |
| 153 | Daily task message | PLAN | Daily WhatsApp list to Fabio |
| 154 | One guide, eight platforms | PLAN | Rewrite each guide |
| 155 | No competitor reporting | Followed | Throughout |

## Steps 1–12, Field Lessons and checklist

All covered: intake and audit (BUSINESS_INFO + PLAN), keyword map (SEO_STRIKE_PLAN), GBP setup (kit), website (SITE), citations, reviews, content, links and AI visibility (PLAN), and safety. The safety rules are in place: one sensitive edit at a time, never two profiles, no stock or AI photos, no review gating.

"""EDIT THIS FILE as profiles go live, then rebuild with: python3 build.py
Everything here feeds the schema, footer, embeds and llms.txt automatically."""

# Studio location (postcodes.io for RM16 4LL: Chadwell St Mary ward, Thurrock)
GEO_LAT = 51.480644
GEO_LNG = 0.37758
SERVICE_RADIUS_M = 25000          # GeoCircle for the service area (playbook #93)

# Dates shown in the "Updated" stamp and WebPage dateModified (playbook #95). Bump on every content review.
UPDATED_LABEL = "December 2026"
MODIFIED = "2026-12-06"
PUBLISHED = "2026-12-04"

# Analytics (playbook #118). Paste the GA4 Measurement ID, e.g. "G-ABC123XYZ". Empty = no tag.
GA4_ID = ""

# Google Business Profile links, once live (playbook #7, #64, #84)
GBP_MAPS_URL = ""          # the profile's "Share" link, e.g. https://maps.app.goo.gl/...
GBP_REVIEW_URL = ""        # the "Ask for reviews" link, e.g. https://g.page/r/.../review
GBP_MAP_EMBED = ""         # GBP "Share > Embed a map" iframe src. Empty = address search embed

# Every live PROFILE (never single posts) goes here. Feeds schema sameAs + footer icons (playbook #29, #116, #121)
SOCIALS = [
    # ("Google Maps", "https://maps.app.goo.gl/..."),
    # ("Facebook", "https://www.facebook.com/..."),
    # ("Instagram", "https://www.instagram.com/..."),
    # ("YouTube", "https://www.youtube.com/@..."),
    # ("TikTok", "https://www.tiktok.com/@..."),
    # ("Bing Places", "https://www.bing.com/maps?..."),
    # ("Apple Maps", "https://maps.apple.com/?..."),
    # ("Yell", "https://www.yell.com/biz/..."),
    # ("Trustpilot", "https://uk.trustpilot.com/review/ceramiccoatinggrays.co.uk"),
    # ("Google Site", "https://sites.google.com/view/..."),   # cloud entity pages (#29)
    # ("Notion", "https://....notion.site/..."),
    # ("Medium", "https://medium.com/@..."),
]

# YouTube (playbook #24, #74): playlist ID of "Ceramic Coating Grays – Before & After". Empty = hidden.
YOUTUBE_PLAYLIST = ""
# Per-page videos: page path -> list of YouTube video IDs (Shorts work). Shown on that page with VideoObject schema.
VIDEOS = {
    # "/ceramic-coating-tilbury/": [("VIDEO_ID", "Ceramic Coating Tilbury RM18 | Range Rover Before & After", "2026-12-10")],
}

# Real job logs (playbook #10, #23, #114). Add one per finished job. They show on the area page + Our Work.
# area = the area slug (e.g. "tilbury"); photo = a photo id from photos.json or None.
JOBS = [
    # dict(date="2026-12-12", area="tilbury", car="Black Range Rover Sport", work="Decontamination, 1-stage correction, 3-year ceramic coating", photo="20"),
]

# Google My Map with area pins (playbook #60). Paste the embed src. Empty = hidden.
MY_MAP_EMBED = ""

# Offers Fabio has CONFIRMED (playbook #53, #105, #128). Leave empty until he agrees the exact wording.
CONFIRMED_OFFERS = [
    # "Pay on collection: no deposit for bookings this month",
]

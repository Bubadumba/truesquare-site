"""TrueSquare site kit (redesign 2026-12): constants, the shared page shell and the components every main page uses.

tools/build.py re-exports everything here, so tools/build_blog.py keeps calling build.page(), build.book(), build.SITE,
build.PHONE_T, build.PHONE, build.BIZ_ID, build.LASTMOD_FILE, build.SITEMAP_URLS and build.content_hash() as before.

Rules baked in here (owner brief 2026-12-08):
- Facts only from the brief, content/business-facts.md and 05_STRATEGY. No street address anywhere (service-area business).
- Trust line "Licensed & Bonded · WA L&I TRUESRL759QK". Never "bonded and insured".
- The booking form keeps the exact ids and field names public/js/site.js reads (lead path to the GHL webhook).
- The ad landings are frozen: they keep public/css/site.css, the old font files and their own HTML. This kit uses
  public/css/main.css and the new subset fonts, so nothing here changes them.
"""
import datetime
import html
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PUB = os.path.join(ROOT, "public")
SITE = "https://truesquareremodel.com"
PHONE_T = "+12062222328"
PHONE = "(206) 222-2328"
PHONE_FULL = "+1 206-222-2328"
EMAIL = "info@truesquareremodel.com"
LNI = "TRUESRL759QK"
LNI_URL = "https://secure.lni.wa.gov/verify/Detail.aspx?UBI=606001506&amp;LIC=TRUESRL759QK&amp;SAW="
LNI_URL_RAW = LNI_URL.replace("&amp;", "&")
GOOGLE = "https://www.google.com/maps?cid=7556474326958598816"
GOOGLE_REVIEW = "https://search.google.com/local/writereview?placeid=ChIJC5T5CPJvG4gRoOq5TF393Wg"
THUMBTACK = "https://www.thumbtack.com/wa/seattle/bathroom-remodeling/truesquare-remodel-llc/service/562919809761304593"
TRUST_LINE = "Licensed &amp; Bonded · WA L&amp;I TRUESRL759QK"
# Live ratings, read 2026-12-08 (Google via the GBP API, Thumbtack public profile). Update the numbers and the date together.
RATINGS = {"google": ("5.0", 12, GOOGLE), "thumbtack": ("5.0", 24, THUMBTACK)}
RATINGS_CHECKED = "December 2026"
PRICE_RANGE = "$16,000–$28,500"
SHOWER_RANGE = "$9,000–$14,000"  # shower-only remodel or tub-to-shower conversion, rest of the bathroom kept (owner decision 2026-12-11)
PRICE_NOTE = "+ tax. Smaller bathrooms fall at the lower end. Larger or more complex projects may exceed this range. Your final price comes after the free visit."
TIMELINE = "Typically 2–4 weeks of construction, depending on scope"
HOURS = "Mon–Sat, 7:00 AM to 7:00 PM"
# Service area (brief 2026-12-08): 12 cities, service areas only, never "cities with completed projects".
CITIES = ["Seattle", "Bellevue", "Kirkland", "Redmond", "Sammamish", "Issaquah", "Mercer Island", "Renton",
          "Bothell", "Woodinville", "Newcastle", "Shoreline"]
CITY_LL = {"Seattle": (47.6062, -122.3321), "Bellevue": (47.6101, -122.2015), "Kirkland": (47.6769, -122.2060),
           "Redmond": (47.6740, -122.1215), "Sammamish": (47.6163, -122.0356), "Issaquah": (47.5301, -122.0326),
           "Mercer Island": (47.5707, -122.2221), "Renton": (47.4829, -122.2171), "Bothell": (47.7601, -122.2054),
           "Woodinville": (47.7543, -122.1635), "Newcastle": (47.5390, -122.1557), "Shoreline": (47.7557, -122.3415)}
BIZ_ID = SITE + "/#business"
ASSET_V = "11"   # site.js cache version (the file itself is shared with the landings and unchanged)

import profiles  # noqa: E402  footer links + schema sameAs


def esc(s):
    return html.escape(str(s), quote=True)


def _min_css(path):
    c = open(path, encoding="utf-8").read()
    c = re.sub(r"/\*.*?\*/", "", c, flags=re.S)
    c = re.sub(r"\s*\n\s*", "", c)
    return c


MAIN_CSS = _min_css(os.path.join(PUB, "css", "main.css"))
SITE_CSS = MAIN_CSS  # name kept for older imports
TRUST = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "partials", "trust.html"), encoding="utf-8").read().strip()

FONT_FACES = ('@font-face{font-family:"Bricolage Grotesque";font-style:normal;font-weight:700 800;font-display:swap;'
              'src:url(/fonts/bricolage-800.woff2) format("woff2")}'
              '@font-face{font-family:"Inter";font-style:normal;font-weight:400 700;font-display:swap;'
              'src:url(/fonts/inter-v2.woff2) format("woff2")}')

# ---------------------------------------------------------------- icons
SVG_DEFS = """<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>
<symbol id="star" viewBox="0 0 24 24"><path d="M12 2l3 6.9 7.5.6-5.7 4.9 1.8 7.3L12 17.8 5.4 21.7l1.8-7.3L1.5 9.5 9 8.9z"/></symbol>
<symbol id="chk" viewBox="0 0 24 24"><path d="M4 12.5l5 5L20 6.5" fill="none" stroke="#121314" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></symbol>
<symbol id="ph" viewBox="0 0 24 24"><path d="M5 3h4l2 5-2.5 1.5a11 11 0 0 0 6 6L16 13l5 2v4a2 2 0 0 1-2 2A17 17 0 0 1 3 5a2 2 0 0 1 2-2z" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linejoin="round"/></symbol>
<symbol id="shield" viewBox="0 0 24 24"><path d="M12 3l7 3v5c0 5-3.5 8.5-7 10-3.5-1.5-7-5-7-10V6z" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linejoin="round"/><path d="M8.5 12l2.5 2.5 4.5-5" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></symbol>
</defs></svg>"""


def stars(n=5):
    return '<span class="st" aria-hidden="true">' + '<svg><use href="#star"/></svg>' * n + "</span>"


def tick():
    return '<span class="tick" aria-hidden="true"><svg><use href="#chk"/></svg></span>'


# ---------------------------------------------------------------- images
IMG_OUT = os.path.join(PUB, "img", "r")
_IMG_CACHE = {}


def _variants(src):
    """src like '/img/p/b10.jpg'. Makes /img/r/<name>-<w>.avif and .webp for a few widths (once; files are committed,
    so CI only reads them). Returns (width, height, [widths])."""
    if src in _IMG_CACHE:
        return _IMG_CACHE[src]
    from PIL import Image
    path = os.path.join(PUB, src.lstrip("/").split("?")[0])
    im = Image.open(path)
    w, h = im.size
    cands = [360, 560, 800, 1080]
    widths = [x for x in cands if x < w - 40] + [min(w, 1200)]
    name = os.path.splitext(os.path.basename(path))[0]
    os.makedirs(IMG_OUT, exist_ok=True)
    rgb = None
    for x in widths:
        for ext, kw in (("avif", {"quality": 45}), ("webp", {"quality": 74, "method": 6})):
            out = os.path.join(IMG_OUT, f"{name}-{x}.{ext}")
            if os.path.exists(out):
                continue
            if rgb is None:
                rgb = im.convert("RGB")
            r = rgb if x == w else rgb.resize((x, round(h * x / w)), Image.LANCZOS)
            r.save(out, ext.upper(), **kw)  # no exif argument: EXIF/GPS are not copied
    _IMG_CACHE[src] = (w, h, widths)
    return _IMG_CACHE[src]


def srcset(src, ext):
    w, h, widths = _variants(src)
    name = os.path.splitext(os.path.basename(src.split("?")[0]))[0]
    return ", ".join(f"/img/r/{name}-{x}.{ext} {x}w" for x in widths)


def picture(src, alt, sizes="100vw", eager=False, cls="", width=None, height=None):
    w, h, widths = _variants(src)
    name = os.path.splitext(os.path.basename(src.split("?")[0]))[0]
    fallback = f"/img/r/{name}-{widths[-1]}.webp"
    load = ' fetchpriority="high" decoding="async"' if eager else ' loading="lazy" decoding="async"'
    c = f' class="{cls}"' if cls else ""
    return (f'<picture><source type="image/avif" srcset="{srcset(src, "avif")}" sizes="{sizes}">'
            f'<source type="image/webp" srcset="{srcset(src, "webp")}" sizes="{sizes}">'
            f'<img src="{fallback}" alt="{esc(alt)}" width="{width or w}" height="{height or h}"{load}{c}></picture>')


def preload_img(src, sizes):
    return (f'<link rel="preload" as="image" type="image/avif" imagesrcset="{srcset(src, "avif")}" imagesizes="{sizes}" fetchpriority="high">')


# ---------------------------------------------------------------- navigation
NAV_SERVICES = [
    ("/seattle-bathroom-remodeling", "Bathroom Remodeling", "Seattle and the Eastside"),
    ("/bathroom-remodeling", "Full Bathroom Remodel", "Down to the studs, then rebuilt"),
    ("/tub-to-walk-in-shower", "Tub to Walk-In Shower", "Old tub out, tiled shower in"),
    ("/shower-remodeling", "Shower Remodel", "Rebuild the shower you have"),
    ("/walk-in-shower", "Walk-In Showers", "Low curb, glass, niche, bench"),
    ("/small-bathroom-remodel", "Small Bathroom Remodel", "Hall baths and 5x8 rooms"),
    ("/bathtub-replacement", "Bathtub Replacement", "New tub and tile surround"),
    ("/aging-in-place-bathroom", "Safer Bathroom for Aging in Place", "Easier entry, grab bar backing"),
]
NAV_MORE = [("/kitchen-renovations", "Kitchen Remodeling", "Cabinets, counters, backsplash"),
            ("/tile-flooring", "Tile Installation", "Floors, showers, backsplashes")]
NAV_MAIN = [("/bathroom-remodel-cost-seattle", "Cost"), ("/portfolio", "Projects"), ("/our-process", "How It Works"),
            ("/reviews", "Reviews")]
NAV_COMPANY = [("/about", "About TrueSquare", "Serhii and our crew"), ("/service-area", "Service Area", "Seattle and 11 Eastside cities"),
               ("/faq", "FAQ", "Straight answers"), ("/blog/", "Guides", "Permits, costs, timelines"),
               ("/contact", "Contact", "Call, text or send a request")]


def header(path):
    def cur(h):
        return ' aria-current="page"' if h == path else ""
    dd = "\n".join(f'        <a href="{h}"{cur(h)}>{t}<small>{s}</small></a>' for h, t, s in NAV_SERVICES + NAV_MORE)
    co = "\n".join(f'        <a href="{h}"{cur(h)}>{t}<small>{s}</small></a>' for h, t, s in NAV_COMPANY)
    main = "\n".join(f'    <a href="{h}"{cur(h)}>{t}</a>' for h, t in NAV_MAIN)
    dsvc = "\n".join(f'    <a class="dl sub" href="{h}">{t}</a>' for h, t, s in NAV_SERVICES + NAV_MORE)
    dmain = "\n".join(f'    <a class="dl" href="{h}">{t}</a>' for h, t in NAV_MAIN + [(h, t) for h, t, s in NAV_COMPANY])
    return f"""<a class="skip" href="#top">Skip to content</a>
<header class="top"><div class="wrap hbar">
  <a class="logo" href="/" aria-label="TrueSquare Remodel, home"><img src="/img/logo.svg" alt="TrueSquare Bathroom Remodeling" width="242" height="60"></a>
  <nav class="desk" aria-label="Main">
    <div class="dd"><button type="button" aria-haspopup="true">Services</button>
      <div class="ddm">
{dd}
        <a class="all" href="/services"{cur('/services')}>All services</a>
      </div>
    </div>
{main}
    <div class="dd"><button type="button" aria-haspopup="true">Company</button>
      <div class="ddm one">
{co}
      </div>
    </div>
  </nav>
  <div class="desk-right">
    <a class="hphone" href="tel:{PHONE_T}" data-cta="header-call"><svg aria-hidden="true"><use href="#ph"/></svg>{PHONE}</a>
    <a class="btn" href="#book" data-cta="header">Free estimate</a>
  </div>
  <div class="hright">
    <a class="callbtn" href="tel:{PHONE_T}" data-cta="header-call"><svg aria-hidden="true"><use href="#ph"/></svg>Call</a>
    <button class="burger" type="button" id="openMenu" aria-label="Open menu" aria-controls="drawer" aria-expanded="false"><span></span></button>
  </div>
</div></header>

<div class="drawer" id="drawer" hidden>
  <div class="dpanel" role="dialog" aria-modal="true" aria-label="Menu">
    <div class="dtop"><img src="/img/logo.svg" alt="TrueSquare" width="130" height="32"><button class="dclose" type="button" id="closeMenu" aria-label="Close menu">×</button></div>
    <p class="dgroup">Services</p>
{dsvc}
    <a class="dl sub" href="/services">All services</a>
    <p class="dgroup">TrueSquare</p>
    <a class="dl" href="/">Home</a>
{dmain}
    <div class="dcta">
      <a class="btn block" href="#book" data-cta="menu">Get my free estimate <span class="arr">→</span></a>
      <a class="btn outline block" href="tel:{PHONE_T}">Call {PHONE}</a>
    </div>
  </div>
</div>"""


def footer():
    svc = "".join(f'<a href="{h}">{t}</a>' for h, t, s in NAV_SERVICES)
    more = "".join(f'<a href="{h}">{t}</a>' for h, t, s in NAV_MORE)
    return f"""<footer><div class="wrap">
  <div class="fgrid">
    <div class="fbrand">
      <img src="/img/logo-reverse.svg" alt="TrueSquare Bathroom Remodeling" width="242" height="60" loading="lazy">
      <p>TrueSquare Remodel LLC. Bathroom remodeling in Seattle and on the Eastside. One point of contact from the first visit to the final walk-through.</p>
      <a class="btn" href="#book" data-cta="footer">Get my free estimate <span class="arr">→</span></a>
    </div>
    <div class="fcols">
      <div class="fcol"><h2>Bathrooms</h2>{svc}</div>
      <div class="fcol"><h2>Plan</h2><a href="/bathroom-remodel-cost-seattle">Cost guide</a><a href="/our-process">How it works</a><a href="/faq">FAQ</a><a href="/blog/">Guides</a><a href="/portfolio">Projects</a>{more}<a href="/services">All services</a></div>
      <div class="fcol"><h2>Company</h2><a href="/about">About</a><a href="/reviews">Reviews</a><a href="/service-area">Service area</a><a href="/contact">Contact</a><a href="/how-we-write/">How we write guides</a></div>
      <div class="fcol"><h2>Contact</h2><a href="tel:{PHONE_T}"><b>{PHONE}</b></a><a href="sms:{PHONE_T}">Text us</a><a href="mailto:{EMAIL}">{EMAIL}</a><span>{HOURS}</span><span>Seattle, WA</span></div>
    </div>
  </div>
  <div class="ftrustline"><b>{TRUST_LINE}</b><a href="{LNI_URL}" target="_blank" rel="noopener">Verify on the L&amp;I website ↗</a><span>Google {RATINGS['google'][0]} ({RATINGS['google'][1]} reviews) · Thumbtack {RATINGS['thumbtack'][0]} ({RATINGS['thumbtack'][1]} reviews), checked {RATINGS_CHECKED}</span></div>
  <p class="fareas"><b>Service area:</b> {", ".join(CITIES[:-1])} and {CITIES[-1]}, WA.</p>
  <p class="findus"><b>Find us on:</b> {profiles.footer_links()}</p>
  <div class="legal"><span>© {datetime.date.today().year} TrueSquare Remodel LLC</span><a href="/privacy">Privacy Policy</a><a href="/terms">Terms of Service</a></div>
</div></footer>

<div class="sticky" id="sticky" aria-hidden="true">
  <a class="s2" href="tel:{PHONE_T}" data-cta="sticky-call" tabindex="-1"><svg aria-hidden="true"><use href="#ph"/></svg>Call</a>
  <a class="s1" href="#book" data-cta="sticky" tabindex="-1">Free estimate</a>
</div>

<div class="lb" id="lb" hidden role="dialog" aria-label="Photo"><img id="lbImg" alt=""><button type="button" id="lbClose" aria-label="Close">×</button></div>"""


# ---------------------------------------------------------------- booking form (ids and names read by public/js/site.js)
BATH_TILES = ["Full bathroom remodel", "Tub to walk-in shower", "Shower remodel", "Not sure yet"]


def book(tiles=BATH_TILES, default="", title='Get your written price. <span class="grad-text">Free.</span>',
         lead="Tell us about the bathroom. Serhii calls to set a time for a free visit at your home. Within 5 hours after the visit you get an itemized written price. No decision needed at the visit."):
    t = "\n".join(f'          <button type="button" class="tile" data-v="{esc(v)}" aria-pressed="false">{esc(v)}</button>' for v in tiles)
    dflt = f' data-default="{esc(default)}"' if default else ""
    return f"""<section class="book" id="book"><div class="wrap bgrid">
  <div class="bside">
    <p class="kicker">Free in-home estimate</p>
    <h2>{title}</h2>
    <p class="lead">{lead}</p>
    <ul class="checks">
      <li>{tick()}<span><b>Serhii measures every project himself</b>The person who writes your price is the owner.</span></li>
      <li>{tick()}<span><b>Itemized written price within 5 hours after the visit</b>Yours to keep and compare.</span></li>
      <li>{tick()}<span><b>Nothing extra without your written OK</b>Upgrades or hidden damage: photos and a written price first.</span></li>
    </ul>
    <p class="callline">Prefer to talk? Call or text <a href="tel:{PHONE_T}">{PHONE}</a></p>
  </div>
  <form class="form" id="bookForm" novalidate data-clarity-mask="True"{dflt}>
    <div id="formBody">
      <fieldset>
        <legend>What are you planning?</legend>
        <div class="tiles" id="tiles">
{t}
        </div>
      </fieldset>
      <div class="fields">
        <label class="f" for="fName">Your name<input class="t" id="fName" name="full_name" autocomplete="name"></label>
        <label class="f" for="fPhone">Phone <small>(so Serhii can call you back)</small><input class="t" id="fPhone" name="phone" type="tel" inputmode="tel" autocomplete="tel"></label>
        <label class="f" for="fZip">ZIP code<input class="t" id="fZip" name="zip" inputmode="numeric" autocomplete="postal-code" maxlength="5"></label>
        <label class="consent" for="fMkt"><input type="checkbox" id="fMkt" name="marketing_consent"><span id="mktText">Also send me occasional bathroom tips and offers by text (optional).</span></label>
        <p class="err" id="fErr" hidden></p>
        <button class="btn block" type="submit" id="fSubmit"><span id="fLabel">Request my free visit</span> <span class="arr">→</span></button>
        <p class="legal-mini" id="consentText">By tapping Request my free visit, you agree TrueSquare Remodel may call and text you about your request at the number you entered. Msg &amp; data rates may apply. Reply STOP to opt out. <a href="/privacy" target="_blank">Privacy Policy</a> · <a href="/terms" target="_blank">Terms</a></p>
        <p class="next">Serhii will call to arrange a time. No obligation.</p>
        {TRUST}
      </div>
    </div>
    <div class="done" id="formDone" hidden>
      <p class="kicker">Request received</p>
      <p class="big" id="doneTitle">Thanks. We received your request. Serhii will call to arrange a time.</p>
      <p style="color:var(--text)">He calls from <span class="phone">{PHONE}</span>. Have photos? Text 2 or 3 to that number.</p>
      <a class="btn block" href="/truesquare-remodel.vcf">Save Serhii's number</a>
    </div>
  </form>
</div></section>"""


def sheet_html(body):
    """Pop-up form shell (owner 28.10): free-estimate buttons open the page's form in this sheet (site.js). It opens only on a tap."""
    if 'id="book"' not in body:
        return ""
    return f"""
<div class="sheet" id="sheet" role="dialog" aria-modal="true" aria-labelledby="sheetTitle" hidden>
  <div class="sheet-panel" id="sheetPanel">
    <div class="sheet-head">
      <p class="sheet-title" id="sheetTitle" tabindex="-1">Get your <span class="grad-text">written price</span></p>
      <button type="button" class="sheet-x" id="sheetClose" aria-label="Close"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg></button>
    </div>
    <div class="sheet-who"><img src="/img/serhii-avatar.jpg" alt="" width="44" height="44" loading="lazy"><p><b>Serhii will call you to set a time.</b><span>Free visit. No decision at the visit.</span></p></div>
    <div class="sheet-body" id="sheetBody"></div>
  </div>
</div>
"""


# ---------------------------------------------------------------- schema
def _hull(points):
    pts = sorted(set(points))
    if len(pts) <= 2:
        return pts

    def cross(o, a, b):
        return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    lower, upper = [], []
    for p in pts:
        while len(lower) >= 2 and cross(lower[-2], lower[-1], p) <= 0:
            lower.pop()
        lower.append(p)
    for p in reversed(pts):
        while len(upper) >= 2 and cross(upper[-2], upper[-1], p) <= 0:
            upper.pop()
        upper.append(p)
    return lower[:-1] + upper[:-1]


def service_poly(pad=0.035):
    import math
    pts = []
    for lat, lng in CITY_LL.values():
        for k in range(8):
            a = k * math.pi / 4
            pts.append((round(lat + pad * math.sin(a), 4), round(lng + pad * 1.45 * math.cos(a), 4)))
    return [[a, b] for a, b in _hull(pts)]


def area_served():
    return [{"@type": "City", "name": c, "containedInPlace": {"@type": "State", "name": "Washington"}} for c in CITIES] + \
           [{"@type": "AdministrativeArea", "name": "King County, WA"}]


SERVICE_CATALOG = [
    ("Bathroom remodeling", "/seattle-bathroom-remodeling"),
    ("Full bathroom remodel", "/bathroom-remodeling"),
    ("Tub to walk-in shower conversion", "/tub-to-walk-in-shower"),
    ("Shower remodel", "/shower-remodeling"),
    ("Walk-in shower installation", "/walk-in-shower"),
    ("Small bathroom remodel", "/small-bathroom-remodel"),
    ("Bathtub replacement", "/bathtub-replacement"),
    ("Kitchen remodeling", "/kitchen-renovations"),
    ("Tile installation", "/tile-flooring"),
]


# City-level address only, never a street (service-area business, owner decision). It sits on every page's business
# node because Google's LocalBusiness check reads each page on its own (Ahrefs Site Audit 2026-12-09: 33 pages without it).
BIZ_ADDRESS = {"@type": "PostalAddress", "addressLocality": "Seattle", "addressRegion": "WA", "addressCountry": "US"}


def biz_node(full=False):
    n = {"@type": "GeneralContractor", "@id": BIZ_ID, "name": "TrueSquare Remodel LLC", "url": SITE + "/",
         "telephone": "+1-206-222-2328", "address": BIZ_ADDRESS, "sameAs": profiles.SAME_AS}
    if full:
        n.update({
            "email": EMAIL, "logo": SITE + "/img/logo-512.png", "image": [SITE + "/img/p/b13.jpg", SITE + "/img/p/b19.jpg", SITE + "/img/p/ba01.jpg"],
            "description": "Bathroom remodeling in Seattle and on the Eastside: full bathroom remodels, tub to walk-in shower conversions and shower remodels. "
                           "The owner measures every project and writes every price; licensed subcontractor crews do the work. WA L&I contractor registration TRUESRL759QK.",
            "priceRange": "$16,000–$28,500 + tax for a full bathroom remodel; $9,000–$14,000 + tax for a shower-only remodel or tub-to-shower conversion",
            "areaServed": area_served(),
            "founder": {"@type": "Person", "@id": SITE + "/about#person", "name": "Serhii Tomilov"},
            "openingHoursSpecification": [{"@type": "OpeningHoursSpecification",
                                           "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"],
                                           "opens": "07:00", "closes": "19:00"}],
            "contactPoint": [{"@type": "ContactPoint", "telephone": "+1-206-222-2328", "contactType": "customer service",
                              "areaServed": "US-WA", "availableLanguage": ["English", "Russian", "Ukrainian"]}],
            "knowsLanguage": ["en", "ru", "uk"],
            "hasCredential": {"@type": "EducationalOccupationalCredential", "credentialCategory": "Washington L&I contractor registration",
                              "identifier": LNI, "url": LNI_URL_RAW,
                              "recognizedBy": {"@type": "GovernmentOrganization", "name": "Washington State Department of Labor & Industries"}},
            "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Remodeling services", "itemListElement": [
                {"@type": "Offer", "itemOffered": {"@type": "Service", "name": nm, "url": SITE + u}} for nm, u in SERVICE_CATALOG]},
        })
    return n


def crumbs_ld(trail):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + u} for i, (n, u) in enumerate(trail)]}


def _plain(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub("<[^>]+>", "", s))).strip()


def faq_ld(faqs):
    return {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": _plain(q), "acceptedAnswer": {"@type": "Answer", "text": _plain(a)}} for q, a in faqs]}


def svc_ld(name, path, desc, stype):
    return {"@type": "Service", "@id": SITE + path + "#service", "name": name, "serviceType": stype, "description": desc,
            "url": SITE + path, "provider": {"@id": BIZ_ID}, "areaServed": area_served()}


# ---------------------------------------------------------------- page shell
def page(path, title, desc, body, ld_extra=(), crumbs=None, page_id="home", robots="index,follow",
         og_image="/img/p/b13.jpg", full_biz=False, og_type="website", head_extra="", body_class="", biz_extra=None,
         preload=""):
    """Wrap a body in the shared head/header/footer. Signature kept for tools/build_blog.py."""
    url = SITE + ("" if path == "/" else path) if path != "/" else SITE + "/"
    body_attr = f' class="{body_class}"' if body_class else ""
    extra = ("\n" + head_extra) if head_extra else ""
    bn = biz_node(full_biz)
    if biz_extra:
        bn.update(biz_extra)
    graph = [bn,
             {"@type": "WebSite", "@id": SITE + "/#website", "url": SITE + "/", "name": "TrueSquare Remodel",
              "publisher": {"@id": BIZ_ID}, "inLanguage": "en-US"},
             {"@type": "WebPage", "@id": url + "#webpage", "url": url, "name": title, "description": desc,
              "isPartOf": {"@id": SITE + "/#website"}, "about": {"@id": BIZ_ID}, "inLanguage": "en-US"}]
    if crumbs:
        graph.append(crumbs_ld(crumbs))
    graph += list(ld_extra)
    if 'id="book"' not in body:
        body = body.replace('href="#book"', 'href="/#book"')
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, separators=(",", ":"))
    ogi = og_image if og_image.startswith("http") else SITE + og_image.split("?")[0]
    pre = ("\n" + preload) if preload else ""
    hdr = header(path) if 'id="book"' in body else header(path).replace('href="#book"', 'href="/#book"')
    ftr = footer() if 'id="book"' in body else footer().replace('href="#book"', 'href="/#book"')
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{url}">
<link rel="preload" href="/fonts/bricolage-800.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/fonts/inter-v2.woff2" as="font" type="font/woff2" crossorigin>{pre}
<style>{FONT_FACES}</style>
<style>{MAIN_CSS}</style>
<link rel="icon" type="image/svg+xml" href="/img/favicon.svg">
<meta name="theme-color" content="#121314">
<meta property="og:site_name" content="TrueSquare Remodel">
<meta property="og:locale" content="en_US">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:type" content="{og_type}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{ogi}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{ogi}">
<script type="application/ld+json">{ld}</script>
<script>window.TSR_TAGS_WAIT=4000</script>{extra}
</head>
<body data-page="{page_id}"{body_attr}>
{SVG_DEFS}

{hdr}

<main id="top">
{body}
</main>

{ftr}
{sheet_html(body)}
<script src="/js/site.js?v={ASSET_V}" defer></script>
<script src="https://stats.bigresultsai.com/t.js?c=tsr" defer></script>
</body>
</html>
"""


# ---------------------------------------------------------------- components
def rating_chips(extra_license=True):
    g, t = RATINGS["google"], RATINGS["thumbtack"]
    items = [f'<li><a class="chip" href="{g[2]}" target="_blank" rel="noopener" data-cta="rating-google">{stars()}<b>{g[0]}</b> Google <span class="m">({g[1]})</span></a></li>',
             f'<li><a class="chip" href="{t[2]}" target="_blank" rel="noopener" data-cta="rating-thumbtack">{stars()}<b>{t[0]}</b> Thumbtack <span class="m">({t[1]})</span></a></li>']
    if extra_license:
        items.append(f'<li><a class="chip" href="{LNI_URL}" target="_blank" rel="noopener"><svg class="lic" aria-hidden="true"><use href="#shield"/></svg>{TRUST_LINE}</a></li>')
    return '<ul class="proof">' + "".join(items) + "</ul>"


def crumbs_html(trail):
    items = "".join((f'<li><a href="{u}">{esc(n)}</a></li>' if i < len(trail) - 1 else f'<li aria-current="page">{esc(n)}</li>')
                    for i, (n, u) in enumerate(trail))
    return f'<nav aria-label="Breadcrumb"><ol class="crumbs">{items}</ol></nav>'


def cta_pair(label="Get my free estimate", cta="hero"):
    return (f'<div class="hcta"><a class="btn" href="#book" data-cta="{cta}">{label} <span class="arr">→</span></a>'
            f'<a class="btn ghost" href="tel:{PHONE_T}" data-cta="{cta}-call"><svg aria-hidden="true"><use href="#ph"/></svg>Call {PHONE}</a></div>')


HERO_SIZES = "(min-width: 1200px) 520px, (min-width: 960px) 44vw, 92vw"


def phero(trail, kicker, h1, sub, img=None, img_alt="", cta_label="Get my free estimate", extra=""):
    pic = (f'<figure class="phimg">{picture(img, img_alt, HERO_SIZES, eager=True)}</figure>' if img else "")
    grid = "" if img else ' style="grid-template-columns:1fr"'
    return f"""<section class="phero">
  <div class="wrap phgrid"{grid}>
    <div class="phtext">
      {crumbs_html(trail)}
      <p class="kicker">{kicker}</p>
      <h1>{h1}</h1>
      <p class="sub">{sub}</p>
      <div>{cta_pair(cta_label)}</div>
      <div>{rating_chips()}</div>{extra}
    </div>
    {pic}
  </div>
</section>"""


def sec(inner, cls="", sid=""):
    c = f' class="{cls}"' if cls else ""
    i = f' id="{sid}"' if sid else ""
    return f"<section{c}{i}><div class=\"wrap\">\n{inner}\n</div></section>"


def head(kicker, h2, lead="", center=False):
    ld = f'<p class="lead">{lead}</p>' if lead else ""
    return f'<div class="head{" center" if center else ""}"><p class="kicker">{kicker}</p><h2>{h2}</h2>{ld}</div>'


def checks(items):
    return '<ul class="checks">' + "".join(f"<li>{tick()}<span><b>{a}</b>{b}</span></li>" for a, b in items) + "</ul>"


def incl(items, two=False):
    return f'<ul class="incl{" two" if two else ""}">' + "".join(
        f'<li>{tick()}<span><b>{a}</b><span class="d">{b}</span></span></li>' for a, b in items) + "</ul>"


def steps(items, three=False):
    lis = "".join(f'<li class="step"><span class="n">{i + 1}</span><h3>{t}</h3><p>{p}</p></li>' for i, (t, p) in enumerate(items))
    return f'<ol class="steps{" three" if three else ""}">{lis}</ol>'


PROCESS_STEPS = [
    ("Call or send a request", "Tell us what you want to change. Serhii calls back and offers two times for a visit."),
    ("Free visit at your home", "Serhii measures the room, looks at what is there and listens. No decision needed at the visit."),
    ("Itemized written price in 5 hours", "Within 5 hours after the visit you get the scope of work and an itemized written price. Yours to keep and compare."),
    ("Our crew builds it", f"{TIMELINE}. Serhii stays your one point of contact and sends progress photos if you want them."),
]


def faq_html(faqs, title="Questions homeowners ask.", kicker="FAQ", cls="alt", sid="faq"):
    items = "\n".join(f"    <details><summary>{q}</summary><div><p>{a}</p></div></details>" for q, a in faqs)
    return f"""<section class="{cls}" id="{sid}"><div class="wrap">
  {head(kicker, title)}
  <div class="faq">
{items}
  </div>
</div></section>"""


def gallery(items, cls="pgal", grid_id=None):
    gid = f' id="{grid_id}"' if grid_id else ""
    out = []
    for it in items:
        src, alt, cap = it[0], it[1], it[2]
        cat = f' data-cat="{it[3]}"' if len(it) > 3 else ""
        full = "/img/p/" + src
        out.append(f'<button class="ph" type="button" data-full="{full}"{cat}>'
                   f'{picture(full, alt, "(min-width: 760px) 30vw, 46vw")}<span class="cap"><i></i>{esc(cap)}</span></button>')
    return f'<div class="{cls}"{gid}>' + "\n".join(out) + "</div>"


CARD = {
    "/seattle-bathroom-remodeling": ("/img/p/b19.jpg", "Bathroom with green subway tile around a new soaking tub", "Bathroom remodeling", "Full and partial bathroom remodels in Seattle and on the Eastside."),
    "/bathroom-remodeling": ("/img/p/b14.jpg", "Remodeled bathroom with a vessel sink vanity and large-format wall tile", "Full bathroom remodel", "Everything out to the studs. New tile, fixtures, vanity and lighting."),
    "/tub-to-walk-in-shower": ("/img/p/ba01.jpg", "Before and after: an old tub replaced with a tiled walk-in shower", "Tub to walk-in shower", "The tub comes out. A tiled walk-in shower goes in its place."),
    "/shower-remodeling": ("/img/p/b07.jpg", "Shower with glass door and patterned tile under a skylight", "Shower remodel", "New tile, valve, niche and glass for the shower you already have."),
    "/walk-in-shower": ("/img/p/b17.jpg", "Walk-in shower with large marble-look tile and a lit niche", "Walk-in showers", "Low curb or curbless where the floor allows, glass panel, niche, bench."),
    "/small-bathroom-remodel": ("/img/p/b01.jpg", "Small bathroom with a floating white vanity and black-framed mirror", "Small bathroom remodel", "Hall baths, guest baths and 5x8 rooms that work harder."),
    "/bathtub-replacement": ("/img/p/b12.jpg", "New tub with marble-look tile surround and a mosaic niche", "Bathtub replacement", "A new tub with a tiled surround, valve and fresh waterproofing."),
    "/aging-in-place-bathroom": ("/img/p/b23.jpg", "Walk-in shower with a low curb and a sliding glass door", "Safer bathroom for aging in place", "Easier entry, grab bar backing in the walls, better light."),
    "/kitchen-renovations": ("/img/p/k06.jpg", "White kitchen with quartz counters and a marble-look backsplash", "Kitchen remodeling", "Cabinets, counters, backsplash and fixtures."),
    "/tile-flooring": ("/img/p/b15.jpg", "Hexagon mosaic tile floor in a laundry room", "Tile installation", "Tile floors, shower walls and backsplashes."),
}


def cards(keys, three=True, title_tag="h3"):
    out = []
    for k in keys:
        img, alt, t, p = CARD[k]
        out.append(f'<a class="card" href="{k}"><div class="cimg">{picture(img, alt, "(min-width: 1040px) 380px, (min-width: 700px) 46vw, 92vw")}</div>'
                   f'<div class="cb"><{title_tag}>{t}</{title_tag}><p>{p}</p><span class="go">Learn more →</span></div></a>')
    return f'<div class="cards{" three" if three else ""}">' + "".join(out) + "</div>"


def related(keys, title="Related services.", kicker="Related", cls=""):
    return sec(head(kicker, title) + cards(keys, three=len(keys) >= 3), cls)


# Blog guides linked from money pages (static list so main pages never change when a post is published).
GUIDES = {
    "seattle-bathroom-permit": "Do you need a permit for a bathroom remodel in Seattle?",
    "bathroom-permits-seattle-renton-bellevue": "Bathroom remodel permits in Seattle, Renton, Bellevue and King County",
    "sales-tax-remodeling-washington": "Why your Seattle bathroom estimate has a sales tax line",
    "asbestos-bathroom-remodel-seattle": "Asbestos in a Seattle bathroom remodel: what the rules say",
    "unpermitted-bathroom-work-seattle": "Unpermitted bathroom remodel in Seattle: fines and resale",
    "basement-bathroom-permit-seattle": "Basement bathroom permit in Seattle: what you need",
    "compare-bathroom-remodel-quotes": "How to compare bathroom remodel quotes line by line",
    "walk-in-shower-vs-tub": "Walk-in shower or bathtub: which fits your home",
    "curbless-shower-older-home": "Curbless shower in an older Seattle home: what it takes",
    "grab-bar-placement-shower": "Grab bars in a walk-in shower: height, placement and backing",
}


def guides(slugs, title="Read before you remodel.", kicker="Guides", cls=""):
    rows = []
    for s in slugs:
        if s in GUIDES and os.path.exists(os.path.join(ROOT, "content", "blog", s + ".md")):
            rows.append(f'<a class="lk" href="/blog/{s}/">{esc(GUIDES[s])}</a>')
    if not rows:
        return ""
    return sec(head(kicker, title) + '<div class="links">' + "".join(rows) + "</div>", cls)


def band(h2, lead, cta="band"):
    return f"""<section class="ink band"><div class="wrap">
  <h2>{h2}</h2>
  <p class="lead">{lead}</p>
  <div class="cta-row"><a class="btn" href="#book" data-cta="{cta}">Get my free estimate <span class="arr">→</span></a><a class="btn ghost" href="tel:{PHONE_T}" data-cta="{cta}-call"><svg aria-hidden="true"><use href="#ph"/></svg>Call {PHONE}</a></div>
</div></section>"""


def reasons_section():
    return f"""<section class="ink" id="pricing"><div class="wrap">
  {head("How your price works", 'Your price moves for <span class="grad-text">two reasons only.</span>', "Serhii measures and writes a fixed, itemized price before anything starts. After that, the number changes only in these two cases. You see each change in writing and approve it first.")}
  <div class="reasons">
    <div class="reason"><span class="rn">1</span><h3>An upgrade you choose</h3><p>Different tile, a bigger vanity, a niche you add halfway through. You get the new price in writing before we order or build anything.</p></div>
    <div class="reason"><span class="rn">2</span><h3>Hidden damage we find</h3><p>Rot under the old tub, a leak behind the tile. We stop, photograph it, and give you a written price for the fix. Nothing moves forward without your OK.</p></div>
  </div>
  <p class="rule"><b>The rest of your price stays the same.</b> No allowances to fill in later and no line items that show up after demolition.</p>
</div></section>"""


def price_card(note=PRICE_NOTE):
    return f"""<div class="pricecard">
  <span class="pl">Full bathroom remodel, Seattle area</span>
  <span class="pv">{PRICE_RANGE}</span>
  <span class="pt">{note}</span>
  <span class="pn">Partial updates are priced separately. The visit and the written price are free.</span>
  <a class="btn" href="#book" data-cta="price">Get my written price <span class="arr">→</span></a>
</div>"""


def owner_section(cls="alt"):
    return f"""<section class="{cls}" id="owner"><div class="wrap owner">
  <figure class="ophoto">{picture("/img/serhii.jpg", "Serhii Tomilov, owner of TrueSquare Remodel, in a finished bathroom", "(min-width: 960px) 420px, 92vw", width=1024, height=1536)}<figcaption><b>Serhii Tomilov</b>Owner, TrueSquare Remodel LLC</figcaption></figure>
  <div class="prose">
    <p class="kicker">No sales reps. Just Serhii.</p>
    <h2>The person who writes your price is the owner.</h2>
    <p>Serhii comes to your home, measures, listens to what you want and writes your price himself. There is no salesperson, and no number that changes after demolition.</p>
    <p>Our crew of licensed subcontractors does the construction. Serhii stays your one point of contact by phone and text from the first visit to the final walk-through.</p>
    {checks([("1-year written workmanship warranty", "Plus the manufacturer warranties on fixtures and materials."),
              ("Permits handled", "Plumbing and electrical work is done with permits. We handle the paperwork."),
              ("Progress photos", "Every day of the project, if you want them.")])}
    <a class="verify" href="{LNI_URL}" target="_blank" rel="noopener"><span class="vi"><svg aria-hidden="true"><use href="#shield"/></svg></span><span><b>{TRUST_LINE}</b><span class="s">Check our registration on the L&amp;I website ↗</span></span></a>
  </div>
</div></section>"""


def reviews_section(cls=""):
    g, t = RATINGS["google"], RATINGS["thumbtack"]
    return f"""<section class="{cls}" id="reviews"><div class="wrap">
  {head("Rated by homeowners", "What customers say.", f"Ratings as shown on Google and Thumbtack in {RATINGS_CHECKED}. The reviews live on those sites; tap to read all of them.")}
  <div class="rvgrid">
    <a class="rvcard" href="{g[2]}" target="_blank" rel="noopener"><span class="kicker">Google</span>{stars()}<span class="big">{g[0]}</span><span class="m">{g[1]} reviews</span><span class="go">Read our Google reviews ↗</span></a>
    <a class="rvcard" href="{t[2]}" target="_blank" rel="noopener"><span class="kicker">Thumbtack</span>{stars()}<span class="big">{t[0]}</span><span class="m">{t[1]} reviews</span><span class="go">Read our Thumbtack reviews ↗</span></a>
  </div>
  <div class="split" style="margin-top:22px;align-items:stretch">
    <blockquote class="quote"><p>"I didn't feel pressured to hire them."</p><cite>Vitaliy S., <a href="{g[2]}" target="_blank" rel="noopener">Google review</a>, January 2026</cite></blockquote>
    <blockquote class="quote"><p>"Sergey and the crew were friendly and really listened to my ideas."</p><cite>Artyom S., <a href="{g[2]}" target="_blank" rel="noopener">Google review</a>, January 2026</cite></blockquote>
  </div>
</div></section>"""


def area_block(cls="", sid="service-areas", title='Seattle and the <span class="grad-text">Eastside.</span>'):
    chips = '<ul class="cities">' + "".join(f"<li>{c}</li>" for c in CITIES) + "</ul>"
    return f"""<section class="{cls}" id="{sid}"><div class="wrap split">
  <div class="prose">
    <p class="kicker">Service area</p>
    <h2>{title}</h2>
    <p>We remodel bathrooms in Seattle and in 11 cities east and north of the lake. Not sure about your address? Call or text <a href="tel:{PHONE_T}">{PHONE_FULL}</a>.</p>
    {chips}
    <p><a class="tlink" href="/service-area">See the service area map →</a></p>
  </div>
  <div>{picture("/img/p/b06.jpg", "Remodeled bathroom with a wood vanity, round mirror and marble-look floor tile", "(min-width: 960px) 520px, 92vw", cls="")}</div>
</div></section>"""

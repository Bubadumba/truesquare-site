"""Process, service area, about, reviews, portfolio, FAQ hub and contact."""
import json
from sitekit import (page, phero, sec, head, checks, incl, steps, faq_html, faq_ld, gallery, book, reasons_section, owner_section,
                     reviews_section, related, guides, picture, preload_img, rating_chips, cta_pair, crumbs_html, service_poly,
                     HERO_SIZES, PRICE_RANGE, SHOWER_RANGE, TIMELINE, CITIES, PHONE, PHONE_T, PHONE_FULL, EMAIL, HOURS, LNI, LNI_URL, TRUST_LINE,
                     RATINGS, RATINGS_CHECKED, GOOGLE, GOOGLE_REVIEW, THUMBTACK, SITE, BIZ_ID, esc)

ALL_TILES = ["Full bathroom remodel", "Tub to walk-in shower", "Shower remodel", "Kitchen or tile"]


# ---------------------------------------------------------------- /our-process
def process():
    trail = [("Home", "/"), ("How It Works", "/our-process")]
    detail = [
        ("Your request", "Call, text or send the form. Tell us what you want to change and attach two or three photos if you have them. Serhii calls back and offers two times for a visit."),
        ("The free visit", "Serhii comes to your home, measures the bathroom and looks at the floor, walls, plumbing and ventilation. You talk through what you want. No decision needed at the visit, and no pressure to sign."),
        ("Your written price within 5 hours", "Within 5 hours after the visit you get the scope of work and an itemized written price, with WA sales tax on its own line. It is yours to keep and compare."),
        ("Contract and schedule", "When you are ready, you sign the contract and pay the deposit. You get the start date in writing. For residential projects of $1,000 or more you also receive the Washington contractor disclosure statement (RCW 18.27.114)."),
        ("Permits and materials", "We apply for the plumbing and electrical permits your project needs and handle the paperwork. Materials are ordered so the work does not stall halfway."),
        ("Demolition and the open-wall check", "The old room comes out. With the walls and floor open, we check the framing, subfloor and drain. If we find damage, you get photos and a written price before anything extra is done."),
        ("Rough-in and inspection", "New drain, valve and wiring go in. The inspector checks the work. Your next payment is due only after the rough-in inspection passes."),
        ("Waterproofing, tile and fixtures", "A continuous membrane goes on the wet areas, then the tile, the grout, the vanity, the toilet, the fixtures, the glass and the lights."),
        ("Final walk-through", "We walk through the finished bathroom together. Anything that needs attention goes on a list and gets fixed. The final payment comes after the walk-through."),
        ("Warranty", "You get a 1-year written workmanship warranty on our work, plus the manufacturer warranties on fixtures and materials."),
    ]
    lis = "".join(f'<li class="step"><span class="n">{i + 1}</span><h3>{t}</h3><p>{p}</p></li>' for i, (t, p) in enumerate(detail))
    faqs = [
        ("How long does the whole process take?", f"{TIMELINE}. Before that, allow time for the visit, your decision, permits and materials. You get the start date in writing."),
        ("How do payments work?", "A deposit when you sign, the next payment after the rough-in inspection passes, and the final payment after the walk-through together."),
        ("What is a change order?", "A written change to the scope and price. With us there are only two reasons for one: an upgrade you choose, or hidden damage we find. You approve each one in writing before the work."),
        ("Will I get updates during the work?", "Yes. Serhii is your one point of contact by phone and text, and you get progress photos every day if you want them."),
        ("Who pulls the permits?", "We do. Plumbing and electrical work is done with permits, and we schedule the inspections."),
    ]
    body = phero(trail, "How it works", 'From first call to final walk-through, <span class="grad-text">in writing.</span>',
                 f"Ten steps, one point of contact. Serhii measures, writes an itemized price within 5 hours after the visit and stays your contact until the final walk-through. {TIMELINE}.",
                 "/img/process-tile.jpg", "Large-format tile being set with leveling clips on a TrueSquare project") + \
        sec(head("The process", "Ten steps. You always know the next one.") + f'<ol class="steps">{lis}</ol>') + reasons_section() + \
        sec(f"""<div class="split" style="align-items:start">
  <div class="prose">
    {head("Payments", "Three payments, tied to real milestones.")}
    {checks([("Deposit at signing", "Reserves the schedule and the materials."), ("After the rough-in inspection passes", "The plumbing and electrical work is inspected first."), ("After the walk-through", "The final payment comes after we walk through the finished bathroom together.")])}
    <p>The visit and the written price are free. WA sales tax is a separate line on the price.</p>
  </div>
  <div class="prose">
    {head("Communication", "One person, by phone and text.")}
    {checks([("Serhii answers", f"Call or text {PHONE_FULL}. He is your contact from the first visit to the final walk-through."), ("Daily progress photos", "If you want them, you get photos of the work every day."), ("Changes in writing", "Upgrades and hidden damage are priced in writing and approved before the work.")])}
  </div>
</div>""", "alt") + faq_html(faqs, "Process questions.", cls="") + guides(["seattle-bathroom-permit", "compare-bathroom-remodel-quotes", "sales-tax-remodeling-washington"], cls="alt") + book(tiles=ALL_TILES)
    howto = {"@type": "HowTo", "name": "How a TrueSquare bathroom remodel works", "step": [{"@type": "HowToStep", "position": i + 1, "name": t, "text": p} for i, (t, p) in enumerate(detail)]}
    html = page("/our-process", "How Our Bathroom Remodel Process Works | TrueSquare",
                "How a TrueSquare bathroom remodel works: free visit, itemized written price in 5 hours, permits, inspections, milestone payments, final walk-through.",
                body, ld_extra=[howto, faq_ld(faqs)], crumbs=trail, page_id="our-process", og_image="/img/process-tile.jpg",
                preload=preload_img("/img/process-tile.jpg", HERO_SIZES))
    return ("our-process.html", "/our-process", html)


# ---------------------------------------------------------------- /service-area
PERMITS = {
    "Seattle": 'City of Seattle (SDCI) for building and electrical; <a href="https://kingcounty.gov/en/dept/dph/health-safety/environmental-health/plumbing-gas-piping/applications-and-permits" target="_blank" rel="noopener">Public Health, Seattle and King County</a> for plumbing',
    "Bellevue": '<a href="https://bellevuewa.gov/city-government/departments/development/permits/faqs/work-requiring-permits" target="_blank" rel="noopener">City of Bellevue</a> (MyBuildingPermit)',
    "Kirkland": "City of Kirkland (MyBuildingPermit)", "Sammamish": "City of Sammamish (MyBuildingPermit)",
    "Issaquah": "City of Issaquah (MyBuildingPermit)", "Mercer Island": "City of Mercer Island (MyBuildingPermit)",
    "Bothell": "City of Bothell (MyBuildingPermit)",
    "Renton": '<a href="https://rentonwa.gov/City-Services/Permit-Center/Residential-Interior-Remodels" target="_blank" rel="noopener">City of Renton</a>',
    "Newcastle": "City of Newcastle",
    "Redmond": "City of Redmond", "Woodinville": "City of Woodinville", "Shoreline": "City of Shoreline",
}
# combined sales tax: Q4 2026 and from 2027-01-01 (King County +0.11 points; DOR notices checked 2026-12-08)
TAX = {"Seattle": ("10.55%", "10.66%"), "Bellevue": ("10.30%", "10.41%"), "Kirkland": ("10.40%", "10.51%"), "Redmond": ("10.40%", "10.51%"),
       "Sammamish": ("10.30%", "10.41%"), "Issaquah": ("10.50%", "10.61%"), "Mercer Island": ("10.30%", "10.41%"), "Renton": ("10.50%", "10.61%"),
       "Bothell": ("10.30% (King) / 10.50% (Snohomish)", "10.41% (King part)"), "Woodinville": ("10.40%", "10.51%"),
       "Newcastle": ("10.30%", "10.41%"), "Shoreline": ("10.50%", "10.61%")}


def area():
    trail = [("Home", "/"), ("Service Area", "/service-area")]
    poly = json.dumps(service_poly())
    rows = "".join(f"<tr><td><b>{c}</b></td><td>{TAX[c][0]}</td><td>{TAX[c][1]}</td><td>{PERMITS[c]}</td></tr>" for c in CITIES)
    faqs = [
        ("Do you work outside these 12 cities?", f"Our service area is Seattle and the 11 cities listed here. If you are close to the edge, call or text {PHONE_FULL} with your address and Serhii will tell you."),
        ("Do you have an office in each city?", "No. TrueSquare Remodel LLC is based in Seattle and comes to your home. The visit is free."),
        ("Does the permit office change by city?", "Yes. Seattle splits plumbing permits to Public Health, Seattle and King County. Bellevue, Kirkland, Sammamish, Issaquah, Mercer Island and Bothell use the MyBuildingPermit system. We apply with the right office for your address."),
        ("Why does the sales tax differ between cities?", "Washington sales tax on a remodel is charged at the rate of the job address, and local rates differ. We use the rate for your address on the written price."),
    ]
    body = phero(trail, "Service area", 'Seattle and 11 cities <span class="grad-text">on the Eastside and north.</span>',
                 f"We remodel bathrooms in {', '.join(CITIES[:-1])} and {CITIES[-1]}. Serhii comes to your home for a free visit and sends an itemized written price within 5 hours.",
                 "/img/p/b06.jpg", "Remodeled bathroom with a wood vanity, round mirror and marble-look floor tile") + \
        sec(f"""<div class="split" id="service-areas" style="align-items:start">
  <div class="prose">
    {head("Where we work", "Twelve cities, one point of contact.")}
    <ul class="cities">{"".join(f"<li>{c}</li>" for c in CITIES)}</ul>
    <p>All 12 are in King County, except the north part of Bothell, which is in Snohomish County. These are the areas we serve; the list says nothing about where past projects were.</p>
    <p>Close to the edge of the map? Call or text <a href="tel:{PHONE_T}">{PHONE_FULL}</a> and Serhii will tell you.</p>
  </div>
  <figure class="areamap"><div id="areaMap" data-poly='{poly}' role="img" aria-label="Map of the TrueSquare Remodel service area: Seattle and 11 nearby cities"></div><figcaption>Approximate service area. The map loads when you scroll to it.</figcaption></figure>
</div>""") + \
        sec(f"""{head("By city", "Sales tax and permit office for each city.", "Both change with your address, so we check them for every job. Tax rates are WA DOR combined rates for Q4 2026 and from January 1, 2027.")}
  <div class="tblwrap"><table class="tbl"><thead><tr><th>City</th><th>Sales tax, Q4 2026</th><th>From Jan 1, 2027</th><th>Permits issued by</th></tr></thead><tbody>{rows}</tbody></table></div>
  <p class="src" style="margin-top:12px">Sources: <a href="https://dor.wa.gov/sites/default/files/2026-08/Q426_LSU-flyer-by-county.pdf" target="_blank" rel="noopener">WA DOR Q4 2026 rates</a>; <a href="https://dor.wa.gov/sites/default/files/2026-11/Q127_King_County_CFS_TBD.pdf" target="_blank" rel="noopener">King County change from January 1, 2027</a>; <a href="https://mybuildingpermit.com/sites/default/files/TS-00_Permits%20Required%20and%20Not%20Required_FINAL_6.11.26.pdf" target="_blank" rel="noopener">MyBuildingPermit tip sheet (June 2026)</a>; city pages linked in the table. Checked December 2026. For Redmond, Woodinville, Shoreline and Newcastle we confirm the permit path with the city for each job.</p>""", "alt") + \
        faq_html(faqs, "Service area questions.", cls="") + related(["/seattle-bathroom-remodeling", "/tub-to-walk-in-shower", "/shower-remodeling"], "What we do in these cities.", cls="alt") + book()
    html = page("/service-area", "Service Area: Seattle and Eastside | TrueSquare Remodel",
                "TrueSquare Remodel serves Seattle, Bellevue, Kirkland, Redmond, Sammamish, Issaquah, Mercer Island, Renton, Bothell, Woodinville, Newcastle and Shoreline.",
                body, ld_extra=[faq_ld(faqs)], crumbs=trail, page_id="service-area", og_image="/img/p/b06.jpg",
                preload=preload_img("/img/p/b06.jpg", HERO_SIZES))
    return ("service-area.html", "/service-area", html)


# ---------------------------------------------------------------- /about
def about():
    trail = [("Home", "/"), ("About", "/about")]
    body = phero(trail, "About TrueSquare", 'One owner. One written price. <span class="grad-text">One person to call.</span>',
                 "TrueSquare Remodel LLC is a Seattle bathroom remodeling company run by its owner, Serhii Tomilov. He measures every project, writes every price and stays your point of contact until the final walk-through.",
                 "/img/serhii.jpg", "Serhii Tomilov, owner of TrueSquare Remodel, standing in a finished bathroom") + \
        sec(f"""<div class="split wide-l" style="align-items:start">
  <div class="prose">
    {head("How we work", "The person who gives you the price is the owner.")}
    <p>With many remodelers, a salesperson visits, gives a number and you never see them again. At TrueSquare, Serhii comes to your home himself. He measures, listens to what you want and writes your price.</p>
    <p>Our crew of licensed subcontractors does the construction. Serhii coordinates the work, answers your calls and texts and sends progress photos if you want them. You never have to chase a status update.</p>
    <p>The price in your agreement is the price you pay. It changes only if you choose an upgrade or we find hidden damage, and you see each change in writing and approve it first.</p>
    <p>We speak English, Russian and Ukrainian.</p>
  </div>
  <div class="facts">
    <div class="fact"><b>Licensed &amp; Bonded</b><span>WA L&amp;I registration {LNI}</span></div>
    <div class="fact"><b>$1M general liability</b><span>Policy shown on our L&amp;I record</span></div>
    <div class="fact"><b>Owner measures</b><span>Every project, every price</span></div>
    <div class="fact"><b>Within 5 hours</b><span>Itemized written price after the visit</span></div>
    <div class="fact"><b>1-year</b><span>Written workmanship warranty, plus manufacturer warranties</span></div>
    <div class="fact"><b>Permits</b><span>For plumbing and electrical work</span></div>
    <div class="fact"><b>2–4 weeks</b><span>Typical construction, depending on scope</span></div>
    <div class="fact"><b>Daily photos</b><span>Of the progress, if you want them</span></div>
    <div class="fact"><b>{HOURS}</b><span>Call or text {PHONE}</span></div>
  </div>
</div>""") + \
        sec(f"""<div class="split">
  <div class="prose">
    {head("Check us", "Don't take our word for it. Verify it.")}
    <p>Every Washington contractor must register with the Department of Labor &amp; Industries. The L&amp;I verify page shows our registration status, bond and history. Washington L&amp;I suggests every homeowner checks a contractor there before hiring.</p>
    <a class="verify" href="{LNI_URL}" target="_blank" rel="noopener"><span class="vi"><svg aria-hidden="true"><use href="#shield"/></svg></span><span><b>{TRUST_LINE}</b><span class="s">Open our record on the L&amp;I website ↗</span></span></a>
  </div>
  <div class="prose">
    {head("Ratings", "What homeowners say.")}
    <p>Google {RATINGS['google'][0]} from {RATINGS['google'][1]} reviews and Thumbtack {RATINGS['thumbtack'][0]} from {RATINGS['thumbtack'][1]} reviews, as shown on those sites in {RATINGS_CHECKED}.</p>
    {rating_chips(extra_license=False).replace('class="proof"', 'class="proof light"')}
    <p><a class="tlink" href="/reviews">Read reviews →</a></p>
  </div>
</div>""", "alt") + reasons_section() + \
        sec(head("What we do", "Bathrooms, mostly.") + '<p class="lead" style="margin-bottom:22px">About 95% of our work is bathrooms: full remodels, tub to walk-in shower conversions and shower remodels. We also take on kitchens and tile work.</p>' +
            '<div class="links">' + "".join(f'<a class="lk" href="{h}">{t}</a>' for h, t in [("/seattle-bathroom-remodeling", "Bathroom remodeling in Seattle"), ("/tub-to-walk-in-shower", "Tub to walk-in shower"),
                                                                                         ("/shower-remodeling", "Shower remodel"), ("/bathroom-remodel-cost-seattle", "Cost guide"),
                                                                                         ("/our-process", "How it works"), ("/service-area", "Service area")]) + "</div>") + \
        book(tiles=ALL_TILES)
    person = {"@type": "Person", "@id": SITE + "/about#person", "name": "Serhii Tomilov", "jobTitle": "Owner", "url": SITE + "/about",
              "worksFor": {"@id": BIZ_ID}, "image": SITE + "/img/serhii.jpg", "knowsLanguage": ["en", "ru", "uk"]}
    html = page("/about", "About TrueSquare Remodel | Owner-Led Bathroom Remodeler",
                "TrueSquare Remodel LLC: Seattle bathroom remodeler run by its owner, Serhii Tomilov. He measures every project and writes every price. WA L&I TRUESRL759QK.",
                body, ld_extra=[{"@type": "AboutPage", "@id": SITE + "/about#about", "url": SITE + "/about", "about": {"@id": BIZ_ID}}, person],
                crumbs=trail, page_id="about", og_image="/img/serhii.jpg", preload=preload_img("/img/serhii.jpg", HERO_SIZES))
    return ("about.html", "/about", html)


# ---------------------------------------------------------------- /reviews
# Verbatim excerpts from TrueSquare's Thumbtack profile, checked 2026-12-11; picked by the owner's instruction ("the best ones").
TT_QUOTES = [
    ("From the first visit, they were straightforward about price and schedule, answered questions quickly, and never tried to upsell anything we didn't need.", "Natalie P.", "November 2025"),
    ("They suggested using a shower pan with tiles instead of a standard shower pan, and I'm so glad I agreed. &hellip; Everything was done carefully: straight lines on the tiles, smooth grout, and fixtures that were installed perfectly.", "Lauren M.", "November 2025"),
    ("They showed up when they said they would, kept the rest of the house covered and clean, and walked us through each step before doing it.", "Melissa G.", "November 2025"),
    ("Tile lines are razor straight, the finishes look premium, and they left the space spotless every day. They respected my budget, offered smart design suggestions, and handled the punch list immediately.", "Ethan B.", "November 2025"),
]


def tt_quotes():
    t = RATINGS["thumbtack"]
    cards = "".join(f'<blockquote class="quote"><p>"{q}"</p><cite>{n}, <a href="{t[2]}" target="_blank" rel="noopener">Thumbtack review</a>, {d}</cite></blockquote>' for q, n, d in TT_QUOTES)
    return sec(f"""{head("From Thumbtack", "In their own words.", "Short excerpts, word for word. Tap through to read the full reviews.")}
  <div class="split" style="align-items:stretch">{cards}</div>""")


def reviews():
    trail = [("Home", "/"), ("Reviews", "/reviews")]
    body = phero(trail, "Reviews", 'Rated 5.0 on Google <span class="grad-text">and on Thumbtack.</span>',
                 f"Google {RATINGS['google'][0]} from {RATINGS['google'][1]} reviews and Thumbtack {RATINGS['thumbtack'][0]} from {RATINGS['thumbtack'][1]} reviews, as shown on those sites in {RATINGS_CHECKED}. The reviews live there; tap through to read them.",
                 "/img/p/b18.jpg", "Small bathroom with a floating vanity and a vessel sink") + reviews_section("") + tt_quotes() + \
        sec(f"""<div class="split" style="align-items:start">
  <div class="prose">
    {head("Themes", "What reviewers mention most.")}
    <p>Reading through the reviews on Google, the same things come up: communication and updates during the work, including progress photos; small bathrooms that feel larger after a floating vanity, niches and built-ins; a clean house during the project; and not feeling pushed to sign.</p>
    <p>That matches how we work: one point of contact, daily photos if you want them, and no decision at the visit.</p>
  </div>
  <div class="prose">
    {head("Worked with us?", "A short review helps the next homeowner.")}
    <p>If we remodeled your bathroom, a few honest sentences on Google help other Seattle homeowners find a contractor they can trust. Thank you.</p>
    <p><a class="btn" href="{GOOGLE_REVIEW}" target="_blank" rel="noopener">Leave a Google review ↗</a></p>
  </div>
</div>""", "alt") + book()
    html = page("/reviews", "TrueSquare Remodel Reviews: Google and Thumbtack",
                "TrueSquare Remodel reviews: Google 5.0 (12) and Thumbtack 5.0 (24) as of December 2026. Read them on Google and Thumbtack. Seattle bathroom remodeling.",
                body, crumbs=trail, page_id="reviews", og_image="/img/p/b18.jpg", preload=preload_img("/img/p/b18.jpg", HERO_SIZES))
    return ("reviews.html", "/reviews", html)


# ---------------------------------------------------------------- /portfolio
P = [
    ("ba01.jpg", "Before and after: tub replaced with a tiled walk-in shower", "Tub to walk-in shower", "shower"),
    ("b13.jpg", "Dark wood vanity with a quartz top and lit mirror", "Full bathroom remodel", "bath"),
    ("b17.jpg", "Walk-in shower with marble-look tile and lit niche", "Walk-in shower", "shower"),
    ("b06.jpg", "Wood vanity, round mirror and marble-look floor", "Full bathroom remodel", "bath"),
    ("ba02.jpg", "Before and after: shower rebuilt with blue tile", "Shower rebuilt", "shower"),
    ("g04.jpg", "Walk-in shower with frameless glass, a lit niche and lit open shelves", "Walk-in shower", "shower"),
    ("g07.jpg", "Bathroom with a navy vanity, a glass shower and gray floor tile", "Full bathroom remodel", "bath"),
    ("g09.jpg", "Soaking tub with a tiled deck and step in stone-look tile", "Tub and tile", "bath"),
    ("g10.jpg", "Walk-in shower with green picket wall tile and brushed gold fixtures", "Walk-in shower", "shower"),
    ("g12.jpg", "Corner glass shower with gray plank tile and a mosaic floor", "Walk-in shower", "shower"),
    ("g13.jpg", "Shower bench and niche in marble-look porcelain", "Shower bench", "shower"),
    ("g14.jpg", "Glass shower beside a tiled tub deck", "Shower and tub", "bath"),
    ("g15.jpg", "Glass shower with white subway tile, a pebble floor and a hand shower", "Walk-in shower", "shower"),
    ("g21.jpg", "Walk-in shower with a half wall and a blue hexagon floor", "Walk-in shower", "shower"),
    ("b19.jpg", "Green subway tile tub surround", "Tub and tile", "bath"),
    ("b15.jpg", "Hexagon mosaic laundry room floor", "Tile floor", "tile"),
    ("b23.jpg", "Walk-in shower with sliding glass door", "Walk-in shower", "shower"),
    ("b14.jpg", "Vanity with vessel sink and large-format tile", "Full bathroom remodel", "bath"),
    ("b03.jpg", "Large-format marble-look tile with a lit niche", "Tile work", "tile"),
    ("k05.jpg", "White kitchen with glass-front cabinets", "Kitchen remodel", "kitchen"),
    ("b07.jpg", "Bathroom with skylight and glass shower", "Full bathroom remodel", "bath"),
    ("b20.jpg", "Corner glass shower with a mosaic floor", "Walk-in shower", "shower"),
    ("b12.jpg", "Tub with marble-look tile and mosaic niche", "Tub and tile", "bath"),
    ("b04.jpg", "Shower niche with black hexagon mosaic", "Tile work", "tile"),
    ("b18.jpg", "Floating vanity with vessel sink", "Full bathroom remodel", "bath"),
    ("b09.jpg", "Tub with black-framed sliding glass doors under a skylight", "Tub and glass", "bath"),
    ("k07.jpg", "Galley kitchen with white cabinets", "Kitchen remodel", "kitchen"),
    ("b16.jpg", "Vanity with dark wood-look wall tile", "Full bathroom remodel", "bath"),
    ("o04.jpg", "White tile fireplace surround", "Tile work", "tile"),
    ("b11.jpg", "Marble-look tile and lit mirror", "Full bathroom remodel", "bath"),
    ("b22.jpg", "Tub with marble-look tile surround", "Tub and tile", "bath"),
    ("k02.jpg", "Dark cabinets with white quartz counters", "Kitchen remodel", "kitchen"),
    ("b02.jpg", "Gray large-format shower tile", "Shower remodel", "shower"),
    ("b05.jpg", "Black mosaic shower floor", "Tile work", "tile"),
    ("k06.jpg", "White kitchen with quartz counters", "Kitchen remodel", "kitchen"),
    ("b01.jpg", "Floating white vanity with black mirror", "Full bathroom remodel", "bath"),
    ("k11.jpg", "Butcher block counter with tile backsplash", "Kitchen remodel", "kitchen"),
    ("o02.jpg", "Patterned tile fireplace surround", "Tile work", "tile"),
    ("k13.jpg", "White cabinets with tile backsplash", "Kitchen remodel", "kitchen"),
    ("k14.jpg", "White cabinets with gray tile backsplash", "Kitchen remodel", "kitchen"),
    ("g01.jpg", "Tub deck and step being tiled, before grout", "Tub deck tiling", "bath"),
    ("g02.jpg", "Waterproofing membrane and board on a shower floor and walls before tile", "Waterproofing before tile", "shower"),
    ("g03.jpg", "Low shower curb with a white cap and a hexagon mosaic floor", "Shower curb and floor", "shower"),
    ("g05.jpg", "Black hexagon mosaic shower floor with a low curb, before the glass goes in", "Shower floor", "shower"),
    ("g06.jpg", "Shower niche with hexagon mosaic in a gray plank tile wall", "Shower niche", "tile"),
    ("g11.jpg", "Two-shelf shower niche in large blue-gray tile", "Shower niche", "tile"),
    ("g16.jpg", "Two-shelf niche in white textured wall tile", "Shower niche", "tile"),
    ("g17.jpg", "Long shower niche in gray plank tile", "Shower niche", "tile"),
    ("g22.jpg", "Shower niche with square mosaic in travertine-look tile", "Shower niche", "tile"),
    ("g23.jpg", "Tall niche with patterned tile in a beige shower wall", "Shower niche", "tile"),
]


def portfolio():
    trail = [("Home", "/"), ("Projects", "/portfolio")]
    chips = '<div class="chips" id="pfilter" role="toolbar" aria-label="Filter projects">' + "".join(
        f'<button type="button" data-f="{k}" aria-pressed="{"true" if k == "all" else "false"}">{v}</button>'
        for k, v in [("all", "All"), ("bath", "Bathrooms"), ("shower", "Showers"), ("tile", "Tile"), ("kitchen", "Kitchens")]) + "</div>"
    body = phero(trail, "Projects", 'Bathrooms completed <span class="grad-text">by our crew.</span>',
                 "Real photos of bathroom remodels, walk-in showers, tile work and kitchens by TrueSquare in the Seattle area. No stock photos. Tap a photo to see it larger.",
                 "/img/p/b22.jpg", "Remodeled tub alcove with marble-look tile and chrome fixtures", cta_label="Start your project") + \
        sec(head("Gallery", "Filter by project type.") + chips + gallery(P, cls="pgal four", grid_id="pgrid")) + \
        related(["/seattle-bathroom-remodeling", "/tub-to-walk-in-shower", "/shower-remodeling"], "Like what you see?", cls="alt") + \
        book(tiles=ALL_TILES, title='Like what you see? <span class="grad-text">Get your price.</span>')
    ld = [{"@type": "ImageGallery", "name": "TrueSquare Remodel projects", "url": SITE + "/portfolio",
           "image": [{"@type": "ImageObject", "contentUrl": SITE + "/img/p/" + p[0], "caption": p[2] + ": " + p[1]} for p in P]}]
    html = page("/portfolio", "Bathroom Remodel Photos, Seattle Area | TrueSquare",
                "Real photos of bathroom remodels, walk-in showers, tile work and kitchens completed by the TrueSquare Remodel crew in the Seattle area.",
                body, ld_extra=ld, crumbs=trail, page_id="portfolio", og_image="/img/p/b22.jpg", preload=preload_img("/img/p/b22.jpg", HERO_SIZES))
    return ("portfolio.html", "/portfolio", html)


# ---------------------------------------------------------------- /faq
FAQ_GROUPS = [
    ("Price", [
        ("How much does a bathroom remodel cost?", f"A full bathroom remodel with us usually costs {PRICE_RANGE} + tax. Smaller bathrooms fall at the lower end; larger or more complex projects may exceed the range. Partial updates are priced separately. <a href=\"/bathroom-remodel-cost-seattle\">Cost guide</a>."),
        ("How much does a shower or tub to shower project cost?", f"A shower-only remodel or a tub to shower conversion, with the rest of the bathroom kept, usually costs {SHOWER_RANGE} + tax. Your final price comes after the free visit."),
        ("Is the estimate free?", "Yes. The visit and the itemized written price are free, and you do not have to decide at the visit."),
        ("When do I get the price?", "Within 5 hours after the visit, in writing, with every part of the job on its own line and sales tax shown separately."),
        ("Can the price change?", "Only for two reasons: an upgrade you choose, or hidden damage we find. Each change comes in writing and needs your OK before the work."),
        ("How do I pay?", "A deposit when you sign, the next payment after the rough-in inspection passes, and the final payment after the walk-through together."),
    ]),
    ("Process", [
        ("How long does a bathroom remodel take?", f"{TIMELINE}. You get the start date in writing."),
        ("Who measures and who builds?", "Serhii, the owner, measures every project and writes every price. Our crew of licensed subcontractors does the construction. Serhii stays your one point of contact."),
        ("Will I get updates?", "Yes. Call or text Serhii any time during working hours, and you get progress photos every day if you want them."),
        ("Can I stay in the house?", "Yes. If it is your only bathroom, tell Serhii at the visit so the schedule plans the days it is out of use."),
        ("What happens at the end?", "We walk through the finished bathroom together. Anything that needs attention is fixed, and the final payment comes after the walk-through."),
    ]),
    ("Permits and rules", [
        ("Do you pull permits?", "Yes. Plumbing and electrical work is done with permits and we handle the paperwork and inspections."),
        ("Who issues permits in Seattle?", "The City of Seattle issues building and electrical permits; plumbing permits come from Public Health, Seattle and King County. <a href=\"/blog/seattle-bathroom-permit/\">Seattle bathroom permit guide</a>."),
        ("Why is there a sales tax line?", "Washington taxes remodeling on the full contract price at the job address's rate, and contractors must show it separately. <a href=\"/blog/sales-tax-remodeling-washington/\">Sales tax explained</a>."),
        ("What about asbestos in older homes?", "Washington law asks the owner to have materials that may contain asbestos checked before a remodel disturbs them. We talk about it at the visit. <a href=\"/blog/asbestos-bathroom-remodel-seattle/\">Asbestos guide</a>."),
    ]),
    ("Our company", [
        ("Are you licensed?", f"Yes. TrueSquare Remodel LLC is Licensed &amp; Bonded, WA L&amp;I registration {LNI}. <a href=\"{LNI_URL}\" target=\"_blank\" rel=\"noopener\">Check it on the L&amp;I website</a>."),
        ("Do you carry liability insurance?", f"Yes. TrueSquare Remodel LLC has a $1,000,000 general liability policy, shown on our <a href=\"{LNI_URL}\" target=\"_blank\" rel=\"noopener\">L&amp;I record</a>."),
        ("What warranty do you give?", "A 1-year written workmanship warranty on our work, plus the manufacturer warranties on fixtures and materials."),
        ("Where do you work?", f"Seattle, {', '.join(CITIES[1:-1])} and {CITIES[-1]}. <a href=\"/service-area\">Service area</a>."),
        ("Do you do kitchens?", "Yes, and tile work too. About 95% of our work is bathrooms."),
        ("What work do you not take on?", "Additions, moving load-bearing walls and roofing. We focus on bathrooms, plus kitchens and tile."),
        ("What languages do you speak?", "English, Russian and Ukrainian."),
    ]),
]


def faq():
    trail = [("Home", "/"), ("FAQ", "/faq")]
    allq = [qa for _, g in FAQ_GROUPS for qa in g]
    groups = "".join(
        f'<section class="{"alt" if i % 2 else ""}" id="faq-{i + 1}"><div class="wrap">{head("FAQ", name)}<div class="faq">' +
        "".join(f"<details><summary>{q}</summary><div><p>{a}</p></div></details>" for q, a in g) + "</div></div></section>"
        for i, (name, g) in enumerate(FAQ_GROUPS))
    body = phero(trail, "FAQ", 'Bathroom remodel questions, <span class="grad-text">straight answers.</span>',
                 "Price, timeline, permits, payments and who does the work. If your question is not here, call or text Serhii.",
                 "/img/p/b02.jpg", "Shower with large gray tile and a half wall") + groups + book(tiles=ALL_TILES)
    html = page("/faq", "Bathroom Remodel FAQ: Seattle Homeowners | TrueSquare",
                "Straight answers about bathroom remodeling in Seattle: price, timeline, permits, sales tax, payments, warranty and who does the work.",
                body, ld_extra=[faq_ld(allq)], crumbs=trail, page_id="faq", og_image="/img/p/b02.jpg", preload=preload_img("/img/p/b02.jpg", HERO_SIZES))
    return ("faq.html", "/faq", html)


# ---------------------------------------------------------------- /contact
def contact():
    trail = [("Home", "/"), ("Contact", "/contact")]
    body = phero(trail, "Contact", 'Call, text <span class="grad-text">or send a request.</span>',
                 f"Serhii answers calls and texts {HOURS}. Send the form and he will call to set a time for a free visit. Your itemized written price arrives within 5 hours after the visit.",
                 "/img/p/b11.jpg", "Bathroom with marble-look wall tile and a lit mirror") + \
        sec(f"""<div class="split" style="align-items:start">
  <div class="prose">
    {head("Contact", "TrueSquare Remodel LLC")}
    {checks([("Phone and text", f'<a href="tel:{PHONE_T}">{PHONE}</a> · <a href="sms:{PHONE_T}">send a text</a>'),
             ("Email", f'<a href="mailto:{EMAIL}">{EMAIL}</a>'), ("Hours", HOURS),
             ("Based in", "Seattle, WA. We come to you; there is no showroom."),
             ("Service area", f"{', '.join(CITIES[:-1])} and {CITIES[-1]}"),
             ("License", f'{TRUST_LINE} · <a href="{LNI_URL}" target="_blank" rel="noopener">verify</a>')])}
  </div>
  <div class="prose">
    {head("What to send", "Help us prepare for the visit.")}
    <p>Two or three photos of the bathroom, the rough size of the room and what you want to change. A text with photos is enough. If you know the year the house was built, add it.</p>
    <p><a class="btn" href="/truesquare-remodel.vcf">Save our contact card</a></p>
  </div>
</div>""") + book(tiles=ALL_TILES)
    cp = {"@type": "ContactPage", "@id": SITE + "/contact#contact", "url": SITE + "/contact", "about": {"@id": BIZ_ID}}
    html = page("/contact", "Contact TrueSquare Remodel | (206) 222-2328",
                "Call or text TrueSquare Remodel at (206) 222-2328, Mon to Sat 7 AM to 7 PM, or request a free in-home visit. Seattle bathroom remodeling.",
                body, ld_extra=[cp], full_biz=False, crumbs=trail, page_id="contact", og_image="/img/p/b11.jpg", preload=preload_img("/img/p/b11.jpg", HERO_SIZES))
    return ("contact.html", "/contact", html)


def pages():
    return [process(), area(), about(), reviews(), portfolio(), faq(), contact()]

"""Home page. Main keyword: bathroom remodeling contractor (Seattle); near-me cluster (research/STRATEGY.md §3)."""
from sitekit import (page, sec, head, cards, reasons_section, steps, PROCESS_STEPS, price_card, gallery, owner_section, reviews_section,
                     area_block, faq_html, faq_ld, guides, book, picture, preload_img, rating_chips, cta_pair, tick, incl,
                     PRICE_RANGE, TIMELINE, PHONE_FULL, PHONE_T, CITIES)

HOME_SIZES = "(min-width: 1200px) 540px, (min-width: 960px) 46vw, 92vw"


def hero():
    return f"""<section class="hero">
  <div class="wrap hgrid">
    <div class="htext">
      <p class="kicker">Bathroom remodeling contractor · Seattle &amp; Eastside</p>
      <h1>Seattle bathroom remodeling. <span class="grad-text">The owner writes your price.</span></h1>
      <p class="sub" id="hSub">Serhii, the owner, comes out to measure. Within 5 hours after the free visit you get an itemized written price. It moves for two reasons only: an upgrade you choose, or hidden damage we photograph and price first.</p>
      <div>{cta_pair()}</div>
      <div>{rating_chips()}</div>
    </div>
    <div class="hmedia">
      <figure class="hphoto" style="margin:0">{picture("/img/p/b13.jpg", "Remodeled bathroom with a dark wood double vanity, quartz top, brass faucets and a large lit mirror", HOME_SIZES, eager=True)}<figcaption>Real TrueSquare project</figcaption></figure>
      <div class="estcard" aria-label="What your written price includes">
        <div class="eh"><b>Your written price</b><span>Within 5 hours</span></div>
        <ul>
          <li>{tick()}Scope of work, line by line</li>
          <li>{tick()}Itemized price, sales tax on its own line</li>
          <li>{tick()}Start date and permits in writing</li>
        </ul>
        <p class="ef">Yours to keep. No decision at the visit.</p>
      </div>
    </div>
  </div>
</section>"""


def quick_answer():
    # Owner text 2026-12-21: plain HTML right under the first screen, so search engines and AI answers can quote it.
    return sec("""<div class="prose">
  <h2>How much does a bathroom remodel cost in Seattle?</h2>
  <p>A full bathroom remodel with TrueSquare usually costs $16,000 to $28,500 plus WA sales tax. Larger projects can cost more. Partial updates (vanity, tile, fixtures) are priced separately. Construction usually takes 2 to 4 weeks.</p>
  <p>How you get your price: Serhii, the owner, measures at a free home visit. Within 5 hours you get an itemized written price: scope line by line, sales tax shown separately, start date and permits in writing. The price changes only if you choose an upgrade or we find hidden damage, which we photograph and price before any work. 1-year written warranty. We serve King, Pierce, Snohomish and Thurston counties. WA L&amp;I TRUESRL759QK.</p>
</div>""", "", "quick-answer")


def pains():
    return sec(f"""<div class="split wide-l">
  <div class="prose">
    {head("Sound familiar?", "Your house works. The bathroom does not.")}
    <p>You step over the tub wall every morning, and nobody has taken a bath in years. The grout is dark no matter how you scrub. The fan hums and the mirror still fogs. Maybe there is a stain on the ceiling below, and you are not sure what is behind the tile.</p>
    <p>Then come the quotes. One contractor gives a number over the phone. Another sends a single total with no detail. A friend tells you the price went up after demolition. It is hard to know what you are comparing.</p>
    <p>We built TrueSquare Remodel around that problem. The owner measures, the price is written and itemized, and it changes only for the two reasons on this page, each one in writing first.</p>
  </div>
  <div class="prose">
    {head("What you get", "One visit. One written price.")}
    {incl([("A free visit with the owner", "Serhii measures the room himself and listens. No sales rep."),
           ("An itemized written price within 5 hours", "Every part of the job on its own line, sales tax shown separately."),
           ("No decision at the visit", "Compare it with other quotes, line by line."),
           ("One point of contact", "Serhii answers your calls and texts until the final walk-through."),
           ("Licensed &amp; Bonded", "WA L&amp;I registration TRUESRL759QK, open to check online.")])}
  </div>
</div>""")


def faqs():
    return [
        ("How much does a bathroom remodel cost in Seattle?", f"A full bathroom remodel with us usually costs {PRICE_RANGE} + tax. Smaller bathrooms fall at the lower end; larger or more complex projects may exceed the range. Your exact price comes in writing within 5 hours after the free visit. <a href=\"/bathroom-remodel-cost-seattle\">Read the cost guide</a>."),
        ("How long does a bathroom remodel take?", f"{TIMELINE}. You get the start date in writing, and Serhii tells you which days the bathroom is out of use."),
        ("Who comes to measure?", "Serhii Tomilov, the owner. He measures every project himself and writes every price. There are no sales reps."),
        ("Who does the work?", "Our crew of licensed subcontractors. Serhii stays your one point of contact by phone and text from the first visit to the final walk-through."),
        ("What if you find damage behind the walls?", "We stop, send you photos and a written price for the fix. Nothing moves forward without your written OK. The rest of your price stays the same."),
        ("Do you pull permits?", "Yes. When the project includes plumbing or electrical work, it is done with permits and we handle the paperwork."),
        ("What warranty do I get?", "A 1-year written workmanship warranty on our work, plus the manufacturer warranties on fixtures and materials."),
        ("Where do you work?", f"Seattle, {', '.join(CITIES[1:-1])} and {CITIES[-1]}. Not sure about your address? Call or text {PHONE_FULL}."),
    ]


def pages():
    f = faqs()
    body = hero() + quick_answer() + pains() + \
        sec(head("What we remodel", "Bathrooms are about 95% of our work.", "Full remodels, tub to walk-in shower conversions and shower remodels. Each page shows what is included, real photos and answers.") +
            cards(["/seattle-bathroom-remodeling", "/tub-to-walk-in-shower", "/shower-remodeling", "/bathroom-remodeling", "/walk-in-shower", "/small-bathroom-remodel"]) +
            '<p style="margin-top:20px"><a class="tlink" href="/services">All services, including bathtub replacement, safer bathrooms, kitchens and tile →</a></p>', "alt", "services") + \
        reasons_section() + \
        sec(head("How it works", "Four steps. One person to call.", "From your first call to the final walk-through, you always know what happens next.") + steps(PROCESS_STEPS) +
            '<p style="margin-top:18px"><a class="tlink" href="/our-process">Payments, permits and change orders, explained →</a></p>', "", "process") + \
        sec(f"""<div class="split">
  <div class="prose">
    {head("Price", "We publish our range.")}
    <p>A full bathroom remodel with us usually costs {PRICE_RANGE}, + tax at your address's rate. A small hall bath sits near the lower end. A primary bath with a large tiled shower and a double vanity sits higher, and some projects go beyond the range.</p>
    <p>Partial projects, such as only the shower or only the vanity and floor, are priced separately. The visit and the written price are free.</p>
    <p><a class="tlink" href="/bathroom-remodel-cost-seattle">What moves the price: the Seattle cost guide →</a></p>
  </div>
  {price_card()}
</div>""", "alt", "pricing-range") + \
        sec(f"""{head("Real work", "Bathrooms our crew has built.", "Photos from TrueSquare projects in the Seattle area. Tap a photo to see it larger.")}
  {gallery([("ba01.jpg", "Before and after: tub replaced with a tiled walk-in shower", "Tub to shower"), ("b16.jpg", "Vanity with dark wood-look wall tile", "Full remodel"),
            ("b17.jpg", "Walk-in shower with marble-look tile and a lit niche", "Walk-in shower"), ("b19.jpg", "Green subway tile tub surround", "Tub and tile"),
            ("b14.jpg", "Vanity with a vessel sink and large-format tile", "Full remodel"), ("b20.jpg", "Corner glass shower with a mosaic floor", "Walk-in shower")])}
  <p style="margin-top:18px"><a class="tlink" href="/portfolio">See all project photos →</a></p>""") + \
        owner_section("alt") + reviews_section() + area_block("alt") + faq_html(f, "Questions homeowners ask first.", cls="") + \
        guides(["compare-bathroom-remodel-quotes", "walk-in-shower-vs-tub", "seattle-bathroom-permit", "sales-tax-remodeling-washington"], cls="alt") + book()
    html = page("/", "Bathroom Remodeling Contractor in Seattle | TrueSquare",
                "Seattle and Eastside bathroom remodeling contractor. Free in-home visit, itemized written price within 5 hours. Licensed & Bonded, WA L&I TRUESRL759QK.",
                body, ld_extra=[faq_ld(f)], full_biz=True, page_id="home", og_image="/img/p/b13.jpg",
                preload=preload_img("/img/p/b13.jpg", HOME_SIZES))
    return [("index.html", "/", html)]

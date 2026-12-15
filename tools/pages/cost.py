"""Cost guide. Main keyword: bathroom remodel cost (Seattle). Our range from 05_STRATEGY §7 + public benchmarks with sources.
The frozen ad landing /bathroom-remodel-cost is a different URL (noindex) and is not touched."""
from sitekit import (page, phero, sec, head, incl, checks, faq_html, faq_ld, book, price_card, related, guides, svc_ld,
                     preload_img, HERO_SIZES, PRICE_RANGE, SHOWER_RANGE, TIMELINE, CITIES, PHONE_FULL)

TAX_URL = "https://dor.wa.gov/sites/default/files/2026-08/Q426_LSU-flyer-by-county.pdf"
DOR_CC = "https://dor.wa.gov/education/industry-guides/construction/custom-construction"
CVV = "https://www.jlconline.com/cost-vs-value/2025/pacific/seattle-wa/"
BLUE = "https://bluelakewa.com/blogs/bathroom-remodel-cost-seattle-eastside-2026"
CRD = "https://www.crddesignbuild.com/blog/cost-of-a-bathroom-remodel-2026/"
# Q4 2026 combined sales tax rates, WA DOR flyer (checked 2026-12-08). Expire 2026-12-31: update every quarter.
TAX_2027 = "https://dor.wa.gov/sites/default/files/2026-11/Q127_King_County_CFS_TBD.pdf"
# (city, Q4 2026, from 2027-01-01). King County rates rise 0.11 points on 2027-01-01 (DOR notice, checked 2026-12-08).
TAX = [("Seattle", "10.55%", "10.66%"), ("Bellevue", "10.30%", "10.41%"), ("Kirkland", "10.40%", "10.51%"), ("Redmond", "10.40%", "10.51%"),
       ("Sammamish", "10.30%", "10.41%"), ("Issaquah", "10.50%", "10.61%"), ("Mercer Island", "10.30%", "10.41%"), ("Renton", "10.50%", "10.61%"),
       ("Bothell (King County part)", "10.30%", "10.41%"), ("Bothell (Snohomish County part)", "10.50%", "check DOR"),
       ("Woodinville", "10.40%", "10.51%"), ("Newcastle", "10.30%", "10.41%"), ("Shoreline", "10.50%", "10.61%")]


def pages():
    trail = [("Home", "/"), ("Cost Guide", "/bathroom-remodel-cost-seattle")]
    faqs = [
        ("How much does a bathroom remodel cost in Seattle?", f"With us, a full bathroom remodel usually costs {PRICE_RANGE} + tax. Published Seattle benchmarks run higher: Cost vs Value 2025 lists a midrange bath remodel at $36,146. Your exact price comes in writing after a free visit."),
        ("Is sales tax included in your range?", "No. Washington sales tax applies to the full contract price, labor and materials, at the rate of your address. It is a separate line on your written price. In Seattle the rate is 10.55% through December 31, 2026 and 10.66% from January 1, 2027."),
        ("Why does a small bathroom still cost five figures?", "Demolition, plumbing, waterproofing, permits, inspections and cleanup cost about the same in a small room and a medium one. Tile and labor hours shrink with the room; the rest does not."),
        ("Do you charge for the estimate?", "No. The visit and the itemized written price are free, and there is no decision needed at the visit."),
        ("Can the price change after we sign?", "Only for two reasons: an upgrade you choose, or hidden damage we find. In both cases you get photos where relevant and a written price, and nothing moves forward without your written OK."),
        ("Do you offer partial updates?", f"Yes. A shower-only remodel or a tub to shower conversion usually costs {SHOWER_RANGE} + tax. A new vanity and floor is priced after the visit."),
        ("How do I pay?", "A deposit when you sign the contract, the next payment after the rough-in inspection passes, and the final payment after the walk-through together."),
    ]
    tax_rows = "".join(f"<tr><td>{c}</td><td>{r}</td><td><b>{n}</b></td></tr>" for c, r, n in TAX)
    body = phero(trail, "Bathroom remodel cost · Seattle 2026", 'Bathroom remodel cost in Seattle: <span class="grad-text">our range and the market.</span>',
                 f"Short answer: a full bathroom remodel with TrueSquare usually costs {PRICE_RANGE} + tax. Below is what that buys, what moves the number and how it compares with published Seattle figures.",
                 "/img/p/b16.jpg", "Remodeled bathroom with dark wood-look wall tile and a quartz vanity") + \
        sec(f"""<div class="split wide-l">
  <div class="prose">
    <nav class="toc" aria-label="On this page"><b>On this page</b><ol>
      <li><a href="#range">Our price range</a></li><li><a href="#benchmarks">Seattle benchmarks with sources</a></li>
      <li><a href="#drivers">What moves the price</a></li><li><a href="#tax">Sales tax by city</a></li>
      <li><a href="#quote">How to read a quote</a></li><li><a href="#payments">Payments</a></li><li><a href="#faq">FAQ</a></li></ol></nav>
    {head("Our price range", "What a full remodel costs with us.")}
    <p id="range">A full bathroom remodel with TrueSquare Remodel usually lands between <strong>{PRICE_RANGE}</strong> + tax. Smaller bathrooms fall at the lower end. Larger or more complex projects may exceed the range. The final number comes after Serhii, the owner, measures the room at a free visit.</p>
    <p>"Full" means the room comes down to the studs or subfloor where needed and is rebuilt: demolition and haul-away, repairs we find, plumbing and electrical work with permits, a waterproof membrane in the wet areas, tile, a tub or a tiled shower, a vanity, toilet, fixtures, lighting and a fan.</p>
    <p>A shower-only remodel or a tub to shower conversion that keeps the rest of the room usually costs <strong>{SHOWER_RANGE}</strong> + tax. Other partial projects, such as a new vanity and floor, are priced after the visit; the written price is the number to use.</p>
  </div>
  {price_card()}
</div>""") + sec(f"""{head("Benchmarks", "Seattle bathroom remodel prices, with sources.", "Published numbers vary because the scope behind them varies. Read the scope column before comparing.")}
  <div class="tblwrap"><table class="tbl" id="benchmarks">
    <thead><tr><th>Source</th><th>Scope</th><th>Price</th><th>Checked</th></tr></thead>
    <tbody>
      <tr><td><b>TrueSquare Remodel</b></td><td>Full bathroom remodel, tile shower or tub, fixtures, permits included; WA sales tax added</td><td><b>{PRICE_RANGE}</b></td><td>December 2026</td></tr>
      <tr><td><b>TrueSquare Remodel</b></td><td>Shower-only remodel or tub to shower conversion, rest of the bathroom kept; WA sales tax added</td><td><b>{SHOWER_RANGE}</b></td><td>December 2026</td></tr>
      <tr><td><a href="{CVV}" target="_blank" rel="noopener">Cost vs Value 2025, Seattle</a></td><td>Midrange bathroom remodel, standard national project spec priced for Seattle</td><td>$36,146</td><td>December 2026</td></tr>
      <tr><td><a href="{CVV}" target="_blank" rel="noopener">Cost vs Value 2025, Seattle</a></td><td>Universal design bathroom (accessibility features)</td><td>$58,151</td><td>December 2026</td></tr>
      <tr><td><a href="{CVV}" target="_blank" rel="noopener">Cost vs Value 2025, Seattle</a></td><td>Upscale bathroom remodel</td><td>$107,451</td><td>December 2026</td></tr>
      <tr><td><a href="{BLUE}" target="_blank" rel="noopener">Eastside remodeler cost guide (September 2026)</a></td><td>Hall or guest bath, like-for-like layout</td><td>$25,000–$50,000</td><td>December 2026</td></tr>
      <tr><td><a href="{BLUE}" target="_blank" rel="noopener">Eastside remodeler cost guide (September 2026)</a></td><td>Tub to shower conversion</td><td>$15,000–$35,000</td><td>December 2026</td></tr>
      <tr><td><a href="{CRD}" target="_blank" rel="noopener">Seattle design-build cost guide (June 2026)</a></td><td>Small bathroom, design-build; excludes sales tax, permits and design fees</td><td>from $50,000</td><td>December 2026</td></tr>
    </tbody>
  </table></div>
  <p class="src" style="margin-top:12px">Our range is ours; the other rows are third-party publications, quoted as published. Cost vs Value is published by Zonda's Remodeling magazine and describes standard project specs, not any specific contractor's prices.</p>""", "alt") + \
        sec(f"""{head("What moves the price", "Seven things that change the number.")}
  <div class="split" id="drivers" style="align-items:start">
    {incl([("Room size", "More floor and wall area means more tile, membrane and labor hours."),
           ("Layout changes", "Moving a toilet or a shower drain means cutting the floor, and sometimes moving joists or a vent."),
           ("Tub or shower", "A tiled walk-in shower takes more steps than a tub with a tile surround."),
           ("Tile choice and pattern", "Large-format, mosaic and patterned layouts take longer to set than standard tile.")])}
    {incl([("Hidden damage", "Rot under a tub or a failed shower pan is priced in writing when we find it."),
           ("Electrical", "A heated floor, new lighting or a new circuit adds an electrical permit and labor."),
           ("Fixtures and glass", "A frameless glass panel, a thermostatic valve or a wall-hung toilet cost more than standard pieces.")])}
  </div>""") + \
        sec(f"""<div class="split" style="align-items:start">
  <div class="prose">
    {head("Sales tax", "Why your estimate has a tax line.")}
    <p id="tax">In Washington, a remodeling contractor collects retail sales tax on the full contract price, labor and materials together, and states it separately on the invoice (<a href="{DOR_CC}" target="_blank" rel="noopener">WA Department of Revenue, checked December 2026</a>). The rate is the one for the job address, not the contractor's office.</p>
    <p>Example: on a $20,000 contract in Seattle at the Q4 2026 rate of 10.55%, the tax line is $2,110. From January 1, 2027 every King County rate goes up 0.11 points, so Seattle becomes 10.66% and the same contract carries $2,132 (<a href="{TAX_2027}" target="_blank" rel="noopener">WA DOR notice, checked December 2026</a>). Rates change by quarter; we use the rate in effect for your address when we write the price.</p>
    <p><a class="tlink" href="/blog/sales-tax-remodeling-washington/">Why your Seattle bathroom estimate has a sales tax line →</a></p>
  </div>
  <div>
    <div class="tblwrap"><table class="tbl"><thead><tr><th>City</th><th>Q4 2026</th><th>From Jan 1, 2027</th></tr></thead><tbody>{tax_rows}</tbody></table></div>
    <p class="src" style="margin-top:10px">Sources: <a href="{TAX_URL}" target="_blank" rel="noopener">WA DOR, Quarter 4 2026 rates</a> and the <a href="{TAX_2027}" target="_blank" rel="noopener">King County change from January 1, 2027</a>, both checked December 2026. The Snohomish County part of Bothell was not part of that notice.</p>
  </div>
</div>""", "alt") + \
        sec(f"""<div class="split" style="align-items:start">
  <div class="prose" id="quote">
    {head("How to read a quote", "Compare the lines as well as the totals.")}
    <p>Two bathroom quotes with the same total can buy very different work. Before you compare, check that each one lists the same scope.</p>
    {checks([("Demolition and repairs", "Is subfloor or framing repair included, or priced when found?"),
             ("Waterproofing", "Which system, and does it cover the whole wet area?"),
             ("Plumbing and electrical", "Are permits and inspections included?"),
             ("Allowances", "A number for tile or fixtures to choose later can grow. Ask what it covers."),
             ("Sales tax", "Shown on its own line at your address's rate?"),
             ("Change orders", "How is extra work priced and approved?")])}
    <p><a class="tlink" href="/blog/compare-bathroom-remodel-quotes/">How to compare bathroom remodel quotes line by line →</a></p>
  </div>
  <div class="prose" id="payments">
    {head("Payments", "When you pay, and for what.")}
    <p>You pay a deposit when you sign the contract, the next payment after the rough-in inspection passes, and the final payment after we walk through the finished bathroom together. The visit and the written price are free.</p>
    <p>Before work starts on a residential project of $1,000 or more, you receive the Washington contractor disclosure statement required by law (RCW 18.27.114).</p>
    <p>{TIMELINE}. You get the start date in writing.</p>
    <p><a class="tlink" href="/our-process">The full process, step by step →</a></p>
  </div>
</div>""") + \
        sec(f"""<div class="split" style="align-items:start">
  <div class="prose">
    {head("Spend it well", "Six ways to keep the cost down without cutting corners.")}
    <p><strong>Keep the layout.</strong> The toilet, the drain and the valve wall staying where they are is the single biggest saving. Moving them means cutting the floor and rerouting pipes.</p>
    <p><strong>Keep the tub size.</strong> A new 60 inch tub or a shower in the same 60 inch alcove fits the framing you already have.</p>
    <p><strong>Choose standard tile sizes.</strong> 12x24 inch wall tile in a simple layout sets faster than a small mosaic or a herringbone pattern. Save the special tile for one niche or one wall.</p>
    <p><strong>Pick fixtures before demolition.</strong> A valve, a vanity or glass that arrives late stops the job. Choices made before the start date keep the schedule and the price where they are.</p>
    <p><strong>Decide the scope once.</strong> Adding work halfway through is the most common reason a price grows. Walk through every wall and fixture at the visit, then sign the scope you want.</p>
    <p><strong>Do not cut the hidden layers.</strong> Waterproofing, a sloped shower floor, blocking in the walls and a fan that vents outside are cheap compared with rebuilding a failed shower in five years.</p>
  </div>
  <div class="prose">
    {head("Outside the range", "What a full remodel range does not cover.")}
    <p>The range is for a bathroom remodeled inside its existing walls. Some work sits outside it and is priced on its own after the visit:</p>
    <ul>
      <li>Moving or removing walls, or making the room larger.</li>
      <li>Structural repairs beyond the bathroom floor, such as a sagging joist that runs under other rooms.</li>
      <li>Work that needs a structural building permit or an engineer.</li>
      <li>Asbestos testing or abatement, which licensed specialists do before demolition when older materials may contain it.</li>
      <li>Other rooms: a hallway floor, a laundry or a kitchen.</li>
    </ul>
    <p>If any of these apply, Serhii tells you at the visit and the written price lists them as separate lines, so you can decide on each one.</p>
  </div>
</div>""") + faq_html(faqs, "Cost questions.") + \
        related(["/bathroom-remodeling", "/tub-to-walk-in-shower", "/shower-remodeling"], "Price a specific project.") + \
        guides(["compare-bathroom-remodel-quotes", "sales-tax-remodeling-washington", "seattle-bathroom-permit", "tile-shower-vs-acrylic-liner"], cls="alt") + \
        book(title='Get your own number, <span class="grad-text">in writing.</span>')
    article = {"@type": "Article", "@id": "https://truesquareremodel.com/bathroom-remodel-cost-seattle#article",
               "headline": "Bathroom remodel cost in Seattle: our range and the market", "inLanguage": "en-US",
               "author": {"@id": "https://truesquareremodel.com/#business"}, "publisher": {"@id": "https://truesquareremodel.com/#business"},
               "dateModified": "2026-12-08", "mainEntityOfPage": {"@id": "https://truesquareremodel.com/bathroom-remodel-cost-seattle#webpage"},
               "image": ["https://truesquareremodel.com/img/p/b16.jpg"]}
    html = page("/bathroom-remodel-cost-seattle", "Bathroom Remodel Cost in Seattle (2026) | TrueSquare",
                f"Bathroom remodel cost in Seattle for 2026: our full-remodel range of {PRICE_RANGE} + tax, sourced benchmarks, sales tax by city, price drivers.",
                body, ld_extra=[article, faq_ld(faqs)], crumbs=trail, page_id="cost-guide", og_image="/img/p/b16.jpg",
                preload=preload_img("/img/p/b16.jpg", HERO_SIZES))
    return [("bathroom-remodel-cost-seattle.html", "/bathroom-remodel-cost-seattle", html)]

"""Service money pages. One main keyword per page (research/STRATEGY.md §3)."""
from sitekit import (page, phero, sec, head, checks, incl, steps, PROCESS_STEPS, faq_html, faq_ld, gallery, related, guides,
                     band, book, reasons_section, price_card, owner_section, svc_ld, picture, PHONE, PHONE_T, PHONE_FULL,
                     TIMELINE, PRICE_RANGE, SHOWER_RANGE, CITIES, cards, esc, HERO_SIZES, preload_img)


def svc_page(path, file, title, desc, crumb_name, kicker, h1, sub, img, img_alt, body, faqs, svc, default_tile="",
             book_kw=None, page_id=None):
    trail = [("Home", "/"), ("Services", "/services"), (crumb_name, path)]
    html = page(path, title, desc,
                phero(trail, kicker, h1, sub, img, img_alt) + body + faq_html(faqs) + book(default=default_tile, **(book_kw or {})),
                ld_extra=[svc, faq_ld(faqs)], crumbs=trail, page_id=page_id or path.strip("/"), og_image=img,
                preload=preload_img(img, HERO_SIZES))
    return (file, path, html)


def steps_section(cls="alt", title="Four steps. One person to call.", lead=""):
    return sec(head("How it works", title, lead) + steps(PROCESS_STEPS) +
               '<p style="margin-top:18px"><a class="tlink" href="/our-process">See the full process, payments and permits →</a></p>', cls, "process")


# ---------------------------------------------------------------- /seattle-bathroom-remodeling (main money page)
def seattle():
    faqs = [
        ("How much does a bathroom remodel cost in Seattle?", f"A full bathroom remodel with us usually runs {PRICE_RANGE} + tax. Smaller bathrooms fall at the lower end. Larger or more complex rooms can go above it. Your exact number comes in writing within 5 hours after the free visit. <a href=\"/bathroom-remodel-cost-seattle\">See the full cost guide</a>."),
        ("How long does a bathroom remodel take?", f"{TIMELINE}. Permits and special-order items can add time before work starts. You get the start date in writing, and Serhii tells you which days the bathroom is out of use."),
        ("Do I have to decide at the visit?", "No. Serhii measures, answers questions and leaves. Your itemized written price arrives within 5 hours. Take the time you need to compare it with other quotes."),
        ("Who does the work?", "Our crew of licensed subcontractors does the construction. Serhii, the owner, measures, writes the price and stays your one point of contact by phone and text until the final walk-through."),
        ("Do you handle permits in Seattle?", "Yes. When the remodel includes plumbing or electrical work, it is done with permits and we handle the paperwork. In Seattle, plumbing permits come from Public Health, Seattle and King County; building and electrical permits come from the city."),
        ("Which areas do you cover?", f"Seattle plus {', '.join(CITIES[1:-1])} and {CITIES[-1]}. Not sure about your address? Call or text {PHONE_FULL}."),
    ]
    body = sec(f"""<div class="split wide-l">
  <div class="prose">
    {head("Bathroom remodeler in Seattle", "A bathroom remodel you can plan around.")}
    <p>Most Seattle bathrooms we see were last updated 20 to 40 years ago. The tub nobody uses takes half the room. Grout is dark, the fan is loud and weak, and the vanity has no drawer space. Under the floor there may be a slow leak nobody has found yet.</p>
    <p>TrueSquare Remodel LLC remodels bathrooms in Seattle and on the Eastside. Serhii, the owner, comes to your home, measures the room and listens to what you want to change. Within 5 hours after the visit you get the scope of work and an itemized written price. Then you decide, without anyone waiting in your driveway.</p>
    <p>You can change everything or only part of the room. A full remodel takes the bathroom down to the studs. A partial project can be just the shower, the tub, the floor or the vanity. The written scope shows exactly what is included, so you can compare quotes line by line.</p>
  </div>
  <div>{picture("/img/p/b11.jpg", "Bathroom with marble-look wall tile, a quartz vanity top and a lit mirror", "(min-width: 960px) 460px, 92vw")}</div>
</div>""") + sec(head("What we remodel", "Pick the project that fits your bathroom.", "Each page explains what is included, shows real photos and answers common questions.") +
                 cards(["/bathroom-remodeling", "/tub-to-walk-in-shower", "/shower-remodeling", "/walk-in-shower", "/small-bathroom-remodel", "/bathtub-replacement"]), "alt", "services") + \
        reasons_section() + sec(f"""<div class="split">
  <div class="prose">
    {head("Price", "What a Seattle bathroom remodel costs with us.")}
    <p>We publish our range because a quote should not feel like a guess. A full bathroom remodel usually lands between {PRICE_RANGE}, + tax at your address's rate. A small hall bath sits near the lower end. A larger primary bath with a tiled walk-in shower and a double vanity sits higher, and some projects go beyond the range.</p>
    <p>What moves the number most: the size of the room, moving plumbing, the tile you choose and what we find behind the old walls. Your written price lists each part, so you see where the money goes.</p>
    <p><a class="tlink" href="/bathroom-remodel-cost-seattle">Read the Seattle bathroom remodel cost guide →</a></p>
  </div>
  {price_card()}
</div>""") + sec(f"""{head("Real work", "Bathrooms our crew has remodeled.", "Photos from TrueSquare projects in the Seattle area. Tap a photo to see it larger.")}
  {gallery([("b19.jpg", "Green subway tile tub surround with a niche", "Full remodel"), ("b18.jpg", "Floating vanity with a vessel sink and black mirror", "Full remodel"),
            ("ba02.jpg", "Before and after: a shower rebuilt with blue tile and a niche", "Shower rebuilt"), ("b16.jpg", "Vanity with dark wood-look wall tile", "Full remodel"),
            ("b20.jpg", "Corner glass shower with a hexagon mosaic floor", "Walk-in shower"), ("b12.jpg", "Tub with marble-look tile and a mosaic niche", "Tub and tile")])}
  <p style="margin-top:18px"><a class="tlink" href="/portfolio">See all project photos →</a></p>""", "alt") + \
        sec(f"""<div class="split">
  <div class="prose">
    {head("Before you call", "What happens behind old Seattle tile.")}
    <p>Many homes here were built before 1980. When old tile comes off, we sometimes find soft subfloor, a rotted plate under the tub or a drain that was never sloped right. Older materials such as vinyl sheet flooring and some joint compounds can contain asbestos, and Washington law asks the owner to have them checked before demolition.</p>
    <p>We talk about this at the visit, before you sign anything. If we find damage once the walls are open, we stop, send you photos and give you a written price for the fix. Nothing moves forward without your OK, and the rest of your price stays the same.</p>
    <p>Water damage from a leak? We open the wall or floor, photograph what we find and price the rebuild in writing. We do the remodel, not water extraction. If the area is still wet, call a water mitigation company first.</p>
  </div>
  <div class="prose">
    {head("Permits", "Plumbing and electrical, done with permits.")}
    <p>Moving a drain, adding a shower valve or a new circuit for a heated floor means permits and inspections. We pull them and schedule the inspections, and the cost is in your written price.</p>
    <p>Who issues what depends on your address. In Seattle, plumbing permits come from Public Health, Seattle and King County. Bellevue states plainly that showers and bathtubs require permits.</p>
    <p><a class="tlink" href="/blog/bathroom-permits-seattle-renton-bellevue/">Permits by city: Seattle, Renton, Bellevue and King County →</a></p>
  </div>
</div>""") + steps_section() + owner_section("") + guides(["seattle-bathroom-permit", "compare-bathroom-remodel-quotes", "asbestos-bathroom-remodel-seattle", "sales-tax-remodeling-washington"], cls="alt")
    svc = svc_ld("Bathroom remodeling", "/seattle-bathroom-remodeling",
                 "Full and partial bathroom remodels in Seattle and on the Eastside: tub to walk-in shower conversions, shower remodels, tile, vanities, fixtures and water-damage rebuilds, with plumbing and electrical work done under permit.",
                 "Bathroom remodeling")
    return svc_page("/seattle-bathroom-remodeling", "seattle-bathroom-remodeling.html",
                    "Bathroom Remodel in Seattle | TrueSquare Remodel",
                    "Bathroom remodel in Seattle and the Eastside. Free visit, itemized written price within 5 hours, typically 2–4 weeks of work. WA L&I TRUESRL759QK.",
                    "Bathroom Remodeling in Seattle", "Bathroom remodel · Seattle, WA",
                    'Bathroom remodel in Seattle, <span class="grad-text">priced in writing.</span>',
                    "Full and partial bathroom remodels in Seattle and on the Eastside. Serhii, the owner, measures your bathroom himself. You get an itemized written price within 5 hours after the free visit.",
                    "/img/p/b19.jpg", "Remodeled bathroom with green subway tile, a niche and a new soaking tub", body, faqs, svc,
                    page_id="seattle-bathroom-remodeling")


# ---------------------------------------------------------------- /bathroom-remodeling (full remodel scope)
def full():
    faqs = [
        ("What is included in a full bathroom remodel?", "Demolition to the studs or subfloor where needed, any repairs we find, new plumbing and electrical where the plan needs them, waterproofing, tile, a tub or shower, vanity, toilet, fixtures, lighting, fan, paint and cleanup. Your written scope lists every item."),
        ("Can I keep my layout?", "Yes. Keeping the toilet, tub or shower where they are is usually simpler and costs less. Moving plumbing is possible and is done with a permit. Serhii shows you both options at the visit."),
        ("How long will we be without the bathroom?", f"{TIMELINE}. The bathroom is out of use for most of that time. If it is your only bathroom, tell Serhii at the visit so the schedule accounts for it."),
        ("What if you find damage behind the old tile?", "We stop, send you photos and a written price for the fix. Nothing moves forward without your written OK. The rest of your price stays the same."),
        ("Do I choose the tile and fixtures?", "Yes. You pick the tile, vanity, fixtures and glass. Your written price lists what is included, so there are no blanks to fill in later."),
        ("What warranty do I get?", "A 1-year written workmanship warranty on our work, plus the manufacturer warranties on fixtures and materials."),
    ]
    body = sec(f"""<div class="split wide-l">
  <div class="prose">
    {head("What a full remodel means", "Everything out. A new bathroom in.")}
    <p>A full bathroom remodel takes the room down to the studs or the subfloor where needed. That is the only way to see the condition of the framing, the drain, the supply lines and the old waterproofing. Then the room is rebuilt, layer by layer, the way it should have been the first time.</p>
    <p>You choose what changes. Many homeowners swap the tub for a tiled walk-in shower. Others keep a tub and add a tile surround with a niche. The vanity, toilet, lighting and fan are usually new too.</p>
    <p>Serhii measures and writes one itemized price. Our crew of licensed subcontractors does the work. You have one person to call from the first visit to the final walk-through.</p>
  </div>
  <div>{incl([("Demolition and haul-away", "Old tile, tub or shower, vanity and toilet come out."), ("Repairs behind the walls", "Subfloor, framing and blocking, priced in writing first if needed."),
               ("Plumbing and electrical", "New valve, drain and circuits where the plan needs them, with permits."), ("Waterproofing", "A continuous membrane in the wet areas before any tile."),
               ("Tile, tub or shower", "Floor, walls, niches, a tub or a tiled walk-in shower."), ("Vanity, toilet, fixtures, lighting, fan", "Installed, connected and tested.")])}</div>
</div>""") + sec(f"""{head("Real work", "Full bathroom remodels by our crew.")}
  {gallery([("b14.jpg", "Vanity with a vessel sink and large-format wall tile", "Full remodel"), ("b06.jpg", "Wood vanity, round mirror and marble-look floor tile", "Full remodel"),
            ("b07.jpg", "Bathroom with a skylight, glass shower and patterned tile", "Full remodel"), ("b01.jpg", "Floating white vanity with a black mirror", "Full remodel"),
            ("b18.jpg", "Floating vanity with a vessel sink and black mirror", "Full remodel"), ("b22.jpg", "Tub with a marble-look tile surround and chrome fixtures", "Full remodel")])}""", "alt") + \
        sec(f"""<div class="split">
  <div class="prose">
    {head("Price", "Full remodel price range.")}
    <p>A full bathroom remodel with us usually costs {PRICE_RANGE} + tax. A 5x8 hall bath sits at the lower end. A primary bath with a large tiled shower, a double vanity and new lighting sits higher. Moving the toilet or the drain, or rebuilding a rotted subfloor, adds cost.</p>
    <p>The written price is itemized: demolition, repairs, plumbing, electrical, waterproofing, tile, fixtures, permits and the sales tax line. If you compare quotes, compare the lines as well as the totals.</p>
    <p><a class="tlink" href="/bathroom-remodel-cost-seattle">See what moves the price →</a></p>
  </div>
  {price_card()}
</div>""") + sec(f"""<div class="split">
  <div class="prose">
    {head("Why go down to the studs", "Old walls hide the problems that come back.")}
    <p>New tile over an old wall looks good for a year or two. If the backer board behind it was not waterproofed, water finds the framing. Taking the room down lets us replace what is failing and build a waterproof shower or tub surround from the start.</p>
    <p>It also gives you choices a surface update cannot: a niche between the studs, blocking for grab bars, a vent fan ducted outside, lighting where you need it and a valve placed at the right height.</p>
  </div>
  <div class="prose">
    {head("Layout", "Same layout or a new one.")}
    <p>Keeping the fixtures where they are is the simpler path. Moving a toilet or a shower drain means cutting into the floor, and in some homes moving joists or a vent. It is possible, it takes longer and it is done with permits.</p>
    <p>At the visit Serhii looks at the floor structure and tells you what a layout change would involve. You decide with the price in front of you.</p>
  </div>
</div>""", "alt") + reasons_section() + steps_section("") + \
        related(["/tub-to-walk-in-shower", "/walk-in-shower", "/small-bathroom-remodel"], "Other bathroom projects.") + \
        guides(["compare-bathroom-remodel-quotes", "seattle-bathroom-permit", "unpermitted-bathroom-work-seattle"], cls="alt")
    svc = svc_ld("Full bathroom remodel", "/bathroom-remodeling",
                 "Full bathroom remodels in the Seattle area: demolition to the studs, repairs, plumbing and electrical under permit, waterproofing, tile, tub or shower, vanity, toilet, fixtures and lighting.",
                 "Bathroom remodeling")
    return svc_page("/bathroom-remodeling", "bathroom-remodeling.html", "Full Bathroom Remodel in Seattle | TrueSquare Remodel",
                    "Full bathroom remodel in Seattle: down to the studs, then rebuilt with new tile, shower or tub, vanity and fixtures. Itemized written price in 5 hours.",
                    "Full Bathroom Remodel", "Full bathroom remodel", 'Full bathroom remodel, <span class="grad-text">down to the studs.</span>',
                    f"Everything out, then a new bathroom built the right way: waterproofing, tile, shower or tub, vanity and fixtures. Usually {PRICE_RANGE} + tax.",
                    "/img/p/b14.jpg", "Remodeled bathroom with a vessel sink vanity and large-format wall tile", body, faqs, svc, "Full bathroom remodel",
                    page_id="bathroom-remodeling")


# ---------------------------------------------------------------- /tub-to-walk-in-shower
def tub():
    faqs = [
        ("How much does a tub to shower conversion cost?", f"With us, a tub to shower conversion that keeps the rest of the bathroom usually costs {SHOWER_RANGE} + tax. Tile, glass, a bench or damage under the old tub move it within that range or above it. Your final price comes after the free visit."),
        ("How long does a tub to shower conversion take?", f"{TIMELINE}. A conversion in a room you otherwise keep is usually toward the shorter end. You get the start date in writing."),
        ("Can you keep the rest of my bathroom as it is?", "Yes. We can change only the tub area, or remodel the whole bathroom. The written scope shows exactly what is included."),
        ("What changes in the plumbing?", "The drain usually moves to the center or the end of the new shower floor, and the valve and shower head go to new heights. Plumbing work is done with a permit."),
        ("Is it a tiled shower or a plastic liner?", "A tiled shower. The old tub comes out, the floor and walls get a waterproof membrane, and you choose the tile. We do not install acrylic liners over old tubs."),
        ("Will removing the tub hurt resale?", "It depends on the house. Many buyers want at least one tub in the home. If this is your only bathroom with a tub, talk it through with Serhii at the visit. <a href=\"/blog/walk-in-shower-vs-tub/\">Walk-in shower or bathtub: how to choose</a>."),
        ("What if there is damage under the old tub?", "It is common. We stop, send photos and a written price for the repair. Nothing moves forward without your OK."),
    ]
    body = sec(f"""<div class="split wide-l">
  <div class="prose">
    {head("Why people switch", "No more stepping over the tub wall.")}
    <p>In many Seattle homes the original tub mostly holds shampoo bottles. Every morning you step over a 14 to 15 inch wall to take a shower. A tiled walk-in shower in the same spot is easier to step into, easier to clean and usually makes the room feel bigger.</p>
    <p>We take the tub out, check what is underneath and build a tiled shower in its place. You choose the tile, the niche, the fixtures and the glass. If a parent who is getting older uses the bathroom, we can add backing in the walls for grab bars while they are open.</p>
    <p>A conversion that keeps the rest of the room usually costs {SHOWER_RANGE} + tax. Serhii measures the space and writes your price. Our crew does the work. If we find damage under the old tub, you get photos and a written price before anything extra is done.</p>
  </div>
  <div>{incl([("Old tub out", "Tub and old surround removed and hauled away."), ("Shower floor and waterproofing", "A sloped shower floor and a waterproof membrane on the floor and walls."),
               ("Drain and valve", "Moved and replaced as needed, with a permit."), ("Tile walls and floor", "Your choice of tile, with a niche for bottles."),
               ("Glass door or panel", "Sliding, hinged or a fixed panel."), ("Grab bar backing", "Solid blocking in the walls, if you want it.")])}</div>
</div>""") + sec(f"""{head("Real work", "Tubs we have turned into showers.", "Before and after photos from TrueSquare projects.")}
  {gallery([("ba01.jpg", "Before and after: tub replaced with a tiled walk-in shower", "Tub to shower"), ("ba02.jpg", "Before and after: shower rebuilt with blue tile and a niche", "Before and after"),
            ("b23.jpg", "Walk-in shower with a sliding glass door and a niche", "Walk-in shower"), ("b20.jpg", "Corner glass shower with a hexagon mosaic floor", "Walk-in shower"),
            ("b17.jpg", "Walk-in shower with marble-look tile and a lit niche", "Walk-in shower"), ("b02.jpg", "Walk-in shower with large gray tile and a half wall", "Walk-in shower")])}""", "alt") + \
        sec(f"""<div class="split">
  <div class="prose">
    {head("Your choices", "Decide these before the old tub comes out.")}
    <p><strong>Curb height.</strong> Most conversions get a low curb. We also build curbless entries. Whether one fits depends on the floor structure under the tub, so Serhii checks it at the visit and tells you honestly.</p>
    <p><strong>Glass.</strong> A sliding door fits narrow alcoves. A hinged door needs swing room. A fixed panel with an open end is easy to clean and works in wider rooms.</p>
    <p><strong>Niche and bench.</strong> A niche between the studs keeps bottles off the floor. A small bench helps if someone prefers to sit.</p>
    <p><strong>Tile.</strong> Larger wall tile means fewer grout lines to clean. The floor needs smaller tile or a textured finish for grip and slope.</p>
  </div>
  <div class="prose">
    {head("Real tile, not a liner", "Why we build it in tile.")}
    <p>A one-day conversion slides an acrylic liner over or in place of the old tub. It is fast. It also covers whatever is behind it, and the look is limited to the panels on offer.</p>
    <p>We take the tub out, fix what we find and build a waterproof tiled shower. It takes longer than one day. In return you see the framing and drain before they are covered, and you choose every tile.</p>
    <p><a class="tlink" href="/blog/tile-shower-vs-acrylic-liner/">Tile shower or acrylic liner: what you get →</a></p>
  </div>
</div>""") + reasons_section() + steps_section("alt") + \
        related(["/walk-in-shower", "/aging-in-place-bathroom", "/shower-remodeling"], "Related projects.") + \
        guides(["walk-in-shower-vs-tub", "tile-shower-vs-acrylic-liner", "curbless-shower-older-home", "seattle-bathroom-permit"], cls="alt")
    svc = svc_ld("Tub to walk-in shower conversion", "/tub-to-walk-in-shower",
                 "Bathtub removal and a new tiled walk-in shower in the Seattle area: shower floor and waterproofing, drain and valve under permit, tile, niche and glass.",
                 "Tub to shower conversion")
    return svc_page("/tub-to-walk-in-shower", "tub-to-walk-in-shower.html", "Tub to Shower Conversion in Seattle | TrueSquare Remodel",
                    "Tub to walk-in shower conversion in Seattle and the Eastside. Old tub out, waterproofed tiled shower in. Itemized written price in 5 hours after the visit.",
                    "Tub to Walk-In Shower", "Tub to shower conversion", 'Tub to walk-in shower, <span class="grad-text">built in real tile.</span>',
                    "Still stepping over that tub wall? We take the old tub out and build a waterproofed, tiled walk-in shower in its place. Serhii measures himself. Written price within 5 hours.",
                    "/img/p/ba01.jpg", "Before and after: an old tub replaced with a tiled walk-in shower and glass door", body, faqs, svc, "Tub to walk-in shower",
                    page_id="tub-to-walk-in-shower")


# ---------------------------------------------------------------- /shower-remodeling
def shower():
    faqs = [
        ("How much does a shower remodel cost?", f"A shower-only remodel with us, with the rest of the bathroom kept, usually costs {SHOWER_RANGE} + tax. Tile size, glass, a bench or damage behind the old tile move it within that range or above it. Your final price comes after the free visit."),
        ("Can you remodel just the shower?", "Yes. We can rebuild only the shower, or the whole bathroom. Your written scope shows exactly what is included."),
        ("My shower leaks behind the tile. Can you fix that?", "We open it up, photograph what we find and give you a written price for the fix before we continue. A leak behind tile usually means the waterproofing failed, so the fix is a rebuild, not new grout."),
        ("Do you replace the shower valve?", "Yes, when your project needs it. Plumbing work is done with a permit. A new valve is a good idea when the walls are open anyway."),
        ("How long does a shower remodel take?", f"{TIMELINE}. A shower-only project is usually toward the shorter end. You get the start date in writing."),
        ("Can you make my shower bigger?", "Often, yes. Taking out a half wall, a built-in tub or a closet bump-out can add space. Serhii measures and tells you what the room allows at the visit."),
        ("Do you regrout or reglaze?", "No. We rebuild showers. Regrouting and reglazing change the surface, and if water is already behind the tile they do not fix it."),
    ]
    body = sec(f"""<div class="split wide-l">
  <div class="prose">
    {head("Shower remodel", "A new shower in the spot you already have.")}
    <p>A shower remodel keeps the shower where it is and replaces what wore out: the tile, the grout, the pan, the valve and the door. It is the right project when the rest of the bathroom is fine but the shower is dark, leaking or hard to keep clean.</p>
    <p>We take the old shower down to the framing, check what is behind it and rebuild it with a waterproof membrane, new tile and new fixtures. If we find damage, you get photos and a written price first.</p>
    <p>A shower-only project usually costs {SHOWER_RANGE} + tax. Serhii measures the shower and writes an itemized price within 5 hours after the visit. Our crew does the work, and Serhii stays your one contact.</p>
  </div>
  <div>{incl([("Old tile and pan out", "Down to the framing so we can see what is behind it."), ("Waterproof membrane", "Walls and floor sealed before any tile goes on."),
               ("New tile and niche", "Walls and floor in the tile you choose, with a niche."), ("Valve, head and trim", "Plumbing work done with a permit."),
               ("Glass door or panel", "Sliding, hinged or a fixed panel."), ("Hidden damage handled in writing", "Photos and a written price before any extra work.")])}</div>
</div>""") + sec(f"""{head("Real work", "Showers our crew has rebuilt.")}
  {gallery([("b02.jpg", "Shower with large gray tile and a half wall", "Shower remodel"), ("b03.jpg", "Shower niche with marble-look tile and LED light", "Lit niche"),
            ("b04.jpg", "Shower niche with black hexagon mosaic", "Niche"), ("b05.jpg", "Shower floor with black mosaic tile", "Shower floor"),
            ("b17.jpg", "Walk-in shower with marble-look tile and a lit niche", "Walk-in shower"), ("ba02.jpg", "Before and after: shower rebuilt with blue tile", "Before and after")])}""", "alt") + \
        sec(f"""<div class="split">
  <div class="prose">
    {head("Signs it is time", "When new grout is not enough.")}
    <p>Soft or cracked tile near the floor, grout that turns dark again weeks after cleaning, a musty smell, peeling paint on the wall outside the shower or a stain on the ceiling below. These point to water behind the tile, not on it.</p>
    <p>At that point surface fixes buy a few months. A rebuild with a continuous waterproof membrane stops the water at the source. We show you what we find with photos, so you see the reason for the work.</p>
  </div>
  <div class="prose">
    {head("Choices", "What you pick for the new shower.")}
    <p>Tile size and layout, a niche or two, a bench, the valve and shower head, a hand shower on a bar and the glass. A larger wall tile means fewer grout lines. Smaller floor tile gives grip and lets the floor slope to the drain.</p>
    <p>Want a walk-in style with a low curb? See <a href="/walk-in-shower">walk-in showers</a>. Replacing a tub with a shower? See <a href="/tub-to-walk-in-shower">tub to walk-in shower</a>.</p>
  </div>
</div>""") + reasons_section() + steps_section("alt") + \
        related(["/walk-in-shower", "/tub-to-walk-in-shower", "/bathroom-remodeling"], "Related projects.") + \
        guides(["tile-shower-vs-acrylic-liner", "curbless-shower-older-home", "compare-bathroom-remodel-quotes"], cls="alt")
    svc = svc_ld("Shower remodel", "/shower-remodeling",
                 "Remodeling of an existing shower in the Seattle area: tear-out to the framing, waterproof membrane, new tile and niche, valve and fixtures under permit, and glass.",
                 "Shower remodeling")
    return svc_page("/shower-remodeling", "shower-remodeling.html", "Shower Remodel in Seattle and the Eastside | TrueSquare",
                    "Shower remodel in Seattle and the Eastside: tear-out, waterproofing, new tile, valve and glass. Free visit and an itemized written price within 5 hours.",
                    "Shower Remodel", "Shower remodel", 'Shower remodel, <span class="grad-text">rebuilt from the framing.</span>',
                    "Leaking, dark grout or a cracked pan? We rebuild your shower with a waterproof membrane, new tile, valve and glass. Serhii measures himself. Written price within 5 hours.",
                    "/img/p/b07.jpg", "Remodeled shower with a glass door and patterned tile under a skylight", body, faqs, svc, "Shower remodel",
                    page_id="shower-remodeling")


# ---------------------------------------------------------------- /walk-in-shower (new)
def walkin():
    faqs = [
        ("What is a walk-in shower?", "A shower you step into without climbing over a tub wall. Most have a low curb and a glass door or a fixed panel. Some are curbless, with the floor sloping to a drain."),
        ("Can you build a curbless shower?", "Yes, we build curbless showers. The shower floor has to sit lower than the bathroom floor, which depends on the joists or the slab. Serhii checks this at the visit and tells you what it takes in your home."),
        ("How much does a walk-in shower cost?", f"A walk-in shower that replaces a tub or an old stall, with the rest of the bathroom kept, usually costs {SHOWER_RANGE} + tax. Inside a full bathroom remodel it is part of the {PRICE_RANGE} + tax range. Your final price comes after the free visit."),
        ("Do I need a door?", "Not always. An open walk-in shower needs enough length so water stays inside, usually with a fixed glass panel. In a short alcove a door keeps the floor dry."),
        ("Is a walk-in shower good for aging in place?", "Yes. A low or no curb, a bench, a hand shower and blocking for grab bars make it easier to use later. See <a href=\"/aging-in-place-bathroom\">safer bathroom for aging in place</a>."),
        ("How long does it take?", f"{TIMELINE}. You get the start date in writing."),
    ]
    body = sec(f"""<div class="split wide-l">
  <div class="prose">
    {head("Walk-in showers", "Step in. No tub wall, no climbing.")}
    <p>A walk-in shower is the most requested change in the bathrooms we see. It replaces a tub, a cramped corner stall or a fiberglass unit with a tiled shower you can step into. Larger tile, clear glass and a lit niche make even a small room feel open.</p>
    <p>Every walk-in shower we build starts the same way: the old shower or tub comes out, the framing is checked, the floor is sloped to the drain and the whole wet area gets a waterproof membrane before tile. The parts you see come last.</p>
    <p>Serhii measures and writes an itemized price within 5 hours after the free visit. No decision needed at the visit.</p>
  </div>
  <div>{picture("/img/p/b20.jpg", "Corner walk-in shower with frameless glass, a niche and a hexagon mosaic floor", "(min-width: 960px) 460px, 92vw")}</div>
</div>""") + sec(f"""{head("Entry", "Curb, low curb or curbless.", "The entry decides how the floor is built, so it is the first thing to settle.")}
  <div class="cards three">
    <div class="card flat"><span class="num">01</span><h3>Standard curb</h3><p>A tiled curb keeps water in with any door. It works in every room and is the simplest to build over a wood floor.</p></div>
    <div class="card flat"><span class="num">02</span><h3>Low curb</h3><p>A shorter curb that is easy to step over. A good middle ground for conversions where the floor cannot be lowered.</p></div>
    <div class="card flat"><span class="num">03</span><h3>Curbless</h3><p>The shower floor sits lower than the room so you can walk or roll in. It needs the right floor structure and careful waterproofing. Checked at the visit.</p></div>
  </div>
  <p style="margin-top:18px"><a class="tlink" href="/blog/curbless-shower-older-home/">Curbless shower in an older Seattle home: what it takes →</a></p>""", "alt") + \
        sec(f"""<div class="split" style="align-items:start">
  <div class="prose">
    {head("Glass", "Door, fixed panel or open end.")}
    <p>A sliding door suits a narrow alcove where a swinging door would hit the toilet or the vanity. A hinged door needs clear floor space in front of it. A fixed glass panel with one open end has no hardware to clean and keeps the room open, but the shower needs enough length so water stays inside.</p>
    <p>Clear glass makes a small room look larger and shows off the tile. Frosted or textured glass hides water spots but blocks the view.</p>
  </div>
  <div class="prose">
    {head("Who it suits", "Most homes, with one question to settle.")}
    <p>A walk-in shower suits anyone who showers more than they bathe, anyone tired of stepping over a tub wall and anyone planning to stay in the house for years. The one question to settle is whether the home still needs a tub somewhere. If this is the only one, talk it through at the visit. <a href="/blog/walk-in-shower-vs-tub/">Walk-in shower or bathtub</a>.</p>
  </div>
</div>""") + \
        sec(f"""<div class="split">
  <div class="prose">
    {head("What's included", "Built in layers, the right order.")}
    {incl([("Tear-out and framing check", "Old tub or shower removed down to the studs."), ("Sloped floor and drain", "A center drain or a linear drain along one edge."),
           ("Waterproof membrane", "Floor and walls sealed as one system."), ("Tile, niche, bench", "Your tile; a niche for bottles; a bench if you want one."),
           ("Valve, shower head, hand shower", "Placed at heights that suit you, with a permit."), ("Glass", "A door, a fixed panel or an open end.")])}
  </div>
  <div class="prose">
    {head("Real work", "Walk-in showers by our crew.")}
    {gallery([("b17.jpg", "Walk-in shower with marble-look tile and a lit niche", "Walk-in shower"), ("b23.jpg", "Walk-in shower with a sliding glass door", "Sliding door"),
              ("b02.jpg", "Walk-in shower with large gray tile and a half wall", "Half wall")], cls="pgal")}
  </div>
</div>""") + reasons_section() + steps_section("alt") + \
        related(["/tub-to-walk-in-shower", "/shower-remodeling", "/aging-in-place-bathroom"], "Related projects.") + \
        guides(["curbless-shower-older-home", "walk-in-shower-vs-tub", "tile-shower-vs-acrylic-liner"], cls="alt")
    svc = svc_ld("Walk-in shower installation", "/walk-in-shower",
                 "Tiled walk-in showers in the Seattle area: tear-out, sloped floor and drain, waterproof membrane, tile, niche and bench, valve under permit, and glass. Low-curb or curbless where the floor allows.",
                 "Walk-in shower remodel")
    return svc_page("/walk-in-shower", "walk-in-shower.html", "Walk-In Shower Remodel in Seattle | TrueSquare Remodel",
                    "Tiled walk-in showers in Seattle and the Eastside: low curb or curbless where the floor allows, glass, niche and bench. Written price within 5 hours.",
                    "Walk-In Showers", "Walk-in shower remodel", 'Walk-in shower remodel, <span class="grad-text">tiled and sealed.</span>',
                    "A tiled walk-in shower in place of a tub or an old stall. Low curb, or curbless where the floor allows. Serhii measures himself and you get an itemized written price within 5 hours.",
                    "/img/p/b17.jpg", "Walk-in shower with large marble-look tile and a lit niche", body, faqs, svc, "Shower remodel",
                    page_id="walk-in-shower")


# ---------------------------------------------------------------- /small-bathroom-remodel (new)
def small():
    faqs = [
        ("How much does a small bathroom remodel cost?", f"A full remodel of a small bathroom with us sits at the lower end of our {PRICE_RANGE} range, + tax. A partial update costs less and is priced separately. Your exact number comes in writing after the free visit."),
        ("Can a small bathroom have a walk-in shower?", "Often, yes. Replacing a 60 inch tub with a shower of the same footprint is one of the most common small-bath changes. Clear glass and larger wall tile make the room look bigger."),
        ("Should I use large tile in a small bathroom?", "On walls, larger tile usually looks calmer because there are fewer grout lines. On a shower floor, smaller tile is better because it follows the slope and gives grip."),
        ("Is it only one bathroom in the house?", "Tell Serhii at the visit. With one bathroom, the schedule matters even more, so we plan the days the room is out of use and share them in writing."),
        ("How long does it take?", f"{TIMELINE}. Small rooms are usually toward the shorter end."),
    ]
    body = sec(f"""<div class="split wide-l">
  <div class="prose">
    {head("Small bathrooms", "Hall baths, guest baths and 5x8 rooms.")}
    <p>Most Seattle homes have at least one small bathroom: a 5x8 hall bath with a tub, a toilet and a vanity in a row. There is little room to move things, so every inch has to work. The good news is that a small room costs less to tile and finish, and a few changes make a big difference.</p>
    <p>The changes that help most: a floating or wall-hung vanity that shows more floor, a niche instead of a shelf, clear glass instead of a curtain, larger wall tile, a mirror cabinet and brighter light. If nobody uses the tub, a walk-in shower in the same spot opens the room further.</p>
    <p>Serhii measures and shows you what fits. You get an itemized written price within 5 hours after the visit.</p>
  </div>
  <div>{picture("/img/p/b18.jpg", "Small bathroom with a floating vanity, vessel sink and black mirror", "(min-width: 960px) 460px, 92vw")}</div>
</div>""") + sec(f"""{head("What works in a small room", "Six changes that make it feel bigger.")}
  {incl([("Floating vanity", "More visible floor and space for a basket underneath."), ("Niches in the wall", "Storage that takes no floor space."),
         ("Clear glass", "Light reaches the whole room; the eye sees the back wall."), ("Large wall tile", "Fewer grout lines, calmer walls, easier cleaning."),
         ("Better light and fan", "A bright vanity light and a quiet fan ducted outside."), ("Tub to walk-in shower", "If nobody uses the tub, the same footprint becomes a shower.")], two=True)}""", "alt") + \
        sec(f"""<div class="split">
  <div class="prose">
    {head("Price", "Small bathroom, honest price.")}
    <p>A small bathroom is not automatically cheap. Demolition, plumbing, waterproofing, permits and cleanup cost about the same whether the room is 40 or 60 square feet. What drops is the tile and the hours spent setting it.</p>
    <p>That is why a full remodel of a small bathroom sits at the lower end of our range, not far below it. A partial update, for example only a new vanity and floor, is priced separately and costs less.</p>
    <p><a class="tlink" href="/bathroom-remodel-cost-seattle">See the cost guide →</a></p>
  </div>
  {price_card()}
</div>""") + sec(f"""{head("Real work", "Small bathrooms by our crew.")}
  {gallery([("b01.jpg", "Floating white vanity with a black mirror", "Small bath"), ("b18.jpg", "Floating vanity with a vessel sink", "Small bath"),
            ("b16.jpg", "Vanity with dark wood-look wall tile", "Small bath"), ("b04.jpg", "Shower niche with black hexagon mosaic", "Niche"),
            ("b23.jpg", "Walk-in shower with a sliding glass door", "Walk-in shower"), ("b11.jpg", "Quartz vanity top with a lit mirror", "Vanity")])}""", "alt") + \
        sec(f"""<div class="split" style="align-items:start">
  <div class="prose">
    {head("Partial or full", "Do you need the whole room redone?")}
    <p>If the floor is sound, the tub surround is dry and the plumbing is fine, a partial update can be enough: a new vanity and mirror, a new floor, new lighting and paint. It costs less and takes less time.</p>
    <p>If the grout keeps turning dark, the floor near the tub feels soft or the fan never cleared the steam, the problem is behind the surface. Then a full remodel is the better use of the money, because it fixes the cause.</p>
  </div>
  <div class="prose">
    {head("One bathroom house", "Plan the days without a bathroom.")}
    <p>Many small Seattle houses have one full bathroom. If that is your home, tell Serhii at the visit. The written schedule then names the days the room is out of use, so you can plan around them.</p>
  </div>
</div>""") + \
        steps_section("") + related(["/tub-to-walk-in-shower", "/bathroom-remodeling", "/walk-in-shower"], "Related projects.", cls="alt") + \
        guides(["compare-bathroom-remodel-quotes", "walk-in-shower-vs-tub", "seattle-bathroom-permit"])
    svc = svc_ld("Small bathroom remodel", "/small-bathroom-remodel",
                 "Small bathroom remodels in the Seattle area: hall and guest baths, 5x8 rooms, floating vanities, niches, walk-in showers in a tub footprint, tile, lighting and fans.",
                 "Bathroom remodeling")
    return svc_page("/small-bathroom-remodel", "small-bathroom-remodel.html", "Small Bathroom Remodel in Seattle | TrueSquare Remodel",
                    "Small bathroom remodel in Seattle: 5x8 hall baths, floating vanities, niches and walk-in showers. Free visit, itemized written price within 5 hours.",
                    "Small Bathroom Remodel", "Small bathroom remodel", 'Small bathroom remodel <span class="grad-text">that feels bigger.</span>',
                    "Hall baths, guest baths and 5x8 rooms. Floating vanity, niches, clear glass and a walk-in shower where the tub was. Serhii measures himself. Written price within 5 hours.",
                    "/img/p/b01.jpg", "Small bathroom with a floating white vanity and a black-framed mirror", body, faqs, svc, "Full bathroom remodel",
                    page_id="small-bathroom-remodel")


# ---------------------------------------------------------------- /bathtub-replacement (new)
def bathtub():
    faqs = [
        ("Can you replace only the tub?", "A tub sits under the wall tile, so replacing it means taking out at least the bottom rows of tile or the whole surround. In most cases we replace the tub and the surround together so the waterproofing is continuous."),
        ("What kind of tub can I choose?", "Most alcove tubs are 60 inches long. You can pick a deeper soaking tub, a different material or a tub with a built-in apron. Serhii checks the floor and the space at the visit."),
        ("Do you reglaze or refinish tubs?", "No. We replace tubs and rebuild the surround. Refinishing changes the surface only."),
        ("Should I replace the tub with a shower instead?", "If nobody takes baths, a walk-in shower often makes more sense. If you have kids or this is the only tub in the house, a new tub may be the better choice. <a href=\"/blog/walk-in-shower-vs-tub/\">How to choose</a>."),
        ("How long does it take?", f"{TIMELINE}. A tub and surround on its own is usually toward the shorter end."),
    ]
    body = sec(f"""<div class="split wide-l">
  <div class="prose">
    {head("Bathtub replacement", "A new tub and a surround that stays dry.")}
    <p>An old tub chips, stains and flexes. When it is set in a tiled alcove, the tub, the tile and the waterproofing behind them are one system. Replacing just the tub leaves the weak part in the wall.</p>
    <p>We take out the old tub and surround, check the floor and framing, set a new tub level and supported, add a new valve and build a waterproofed tile surround with a niche. You choose the tub, the tile and the fixtures.</p>
    <p>Serhii measures and writes an itemized price within 5 hours after the free visit. Our crew does the work.</p>
  </div>
  <div>{incl([("Old tub and surround out", "Removed and hauled away."), ("Floor and framing check", "Repairs priced in writing first if needed."),
               ("New tub set level", "Supported so it does not flex."), ("Valve and drain", "Replaced as needed, with a permit."),
               ("Waterproofed tile surround", "Membrane first, then the tile you choose."), ("Niche and trim", "A niche for bottles; new spout, handle and head.")])}</div>
</div>""") + sec(f"""{head("Real work", "Tubs and surrounds by our crew.")}
  {gallery([("b12.jpg", "Tub with marble-look tile and a mosaic niche", "Tub and tile"), ("b22.jpg", "Tub with marble-look tile surround and chrome fixtures", "Tub surround"),
            ("b19.jpg", "Green subway tile tub surround", "Tub surround"), ("b05.jpg", "Shower floor with black mosaic tile", "Detail"),
            ("b03.jpg", "Lit niche in marble-look tile", "Lit niche"), ("b09.jpg", "Tub with black-framed sliding glass doors under a skylight", "Tub and glass")])}""", "alt") + \
        sec(f"""<div class="split">
  <div class="prose">
    {head("Tub or shower", "Keep a tub, or switch to a shower?")}
    <p>Keep a tub if you have young kids, if someone in the house takes baths or if it is the only tub in the home and you plan to sell in a few years. Switch to a walk-in shower if the tub is mostly used for showers and stepping over the wall is getting harder.</p>
    <p>Both projects take the alcove down to the framing, so the price is in a similar range. Serhii can price both options at the same visit.</p>
    <p><a class="tlink" href="/tub-to-walk-in-shower">Tub to walk-in shower →</a></p>
  </div>
  <div class="prose">
    {head("Choices", "What you pick.")}
    <p>Tub size and depth, the material, a niche or two, wall tile and trim, a fixed or hand shower, and a curtain rod or a glass panel. A tub with a tiled apron can look built in. A deeper tub needs a check of the floor and the water heater size.</p>
  </div>
</div>""") + reasons_section() + steps_section("alt") + \
        related(["/tub-to-walk-in-shower", "/bathroom-remodeling", "/shower-remodeling"], "Related projects.") + \
        guides(["walk-in-shower-vs-tub", "compare-bathroom-remodel-quotes", "seattle-bathroom-permit"], cls="alt")
    svc = svc_ld("Bathtub replacement", "/bathtub-replacement",
                 "Bathtub replacement in the Seattle area: old tub and surround removed, floor and framing checked, new tub set level, valve under permit, waterproofed tile surround and niche.",
                 "Bathtub replacement")
    return svc_page("/bathtub-replacement", "bathtub-replacement.html", "Bathtub Replacement in Seattle | TrueSquare Remodel",
                    "Bathtub replacement in Seattle and the Eastside: new tub, valve and a waterproofed tile surround with a niche. Itemized written price within 5 hours.",
                    "Bathtub Replacement", "Bathtub replacement", 'Bathtub replacement <span class="grad-text">with a new tile surround.</span>',
                    "Chipped or flexing tub? We replace the tub, the valve and the surround as one waterproof system, in the tile you choose. Serhii measures himself. Written price within 5 hours.",
                    "/img/p/b12.jpg", "New tub with a marble-look tile surround and a mosaic niche", body, faqs, svc, "Not sure yet",
                    page_id="bathtub-replacement")


# ---------------------------------------------------------------- /aging-in-place-bathroom (new)
def aging():
    faqs = [
        ("What makes a bathroom safer for aging in place?", "An easy shower entry with a low or no curb, a bench, a hand shower, grab bars anchored into solid backing, a slip-resistant floor, good light and a comfort-height toilet."),
        ("Do you install grab bars?", "Yes, as part of a bathroom remodel. We build solid blocking into the walls while they are open and install the bars on it. We do not install grab bars as a separate small job. Backing is the part that matters: a bar is only as strong as what is behind it."),
        ("Is this an ADA bathroom?", "No. ADA rules apply to public buildings, not to private homes. We use ADA measurements as a reference where they help, and we plan around the people who live in the house."),
        ("Can a parent stay in the house while you work?", "If there is a second bathroom, usually yes. If not, tell Serhii at the visit so the schedule plans for it."),
        ("Will it look like a hospital bathroom?", "It should not. Tile, glass and warm light look like any good bathroom. Bars come in finishes that match the fixtures."),
    ]
    body = sec(f"""<div class="split wide-l">
  <div class="prose">
    {head("Aging in place", "A bathroom that works now and in 20 years.")}
    <p>The bathroom is where most falls at home happen. Stepping over a tub wall, a slick floor and a towel bar used as a handhold are the usual causes. A remodel can fix all three without making the room look clinical.</p>
    <p>We replace the tub with a low-curb or curbless walk-in shower where the floor allows, add a bench and a hand shower, and build solid backing for grab bars into the walls while they are open. The floor gets slip-resistant tile, and the lights get brighter.</p>
    <p>Serhii measures and walks through the daily routine with you. Many of these projects are planned by adult children for a parent. You get one itemized written price within 5 hours after the visit.</p>
  </div>
  <div>{picture("/img/p/b23.jpg", "Walk-in shower with a low curb, a sliding glass door and a mosaic niche", "(min-width: 960px) 460px, 92vw")}</div>
</div>""") + sec(f"""{head("What we change", "Small details, built in from the start.")}
  {incl([("Easy shower entry", "Low curb, or curbless where the floor structure allows."), ("Grab bar backing", "Solid blocking in the walls, then bars where they are needed."),
         ("Bench and hand shower", "Sit while showering; the hand shower on a slide bar."), ("Slip-resistant floor", "Smaller tile or a textured finish, sloped to the drain."),
         ("Comfort-height toilet", "Easier to sit and stand."), ("Light and switches", "Brighter light, a night light and switches where you reach them.")], two=True)}""", "alt") + \
        sec(f"""<div class="split">
  <div class="prose">
    {head("Plan ahead", "Build the backing now, add the bars later.")}
    <p>Even if nobody needs grab bars today, adding blocking during a remodel costs little. Later, bars go in anywhere along the shower and toilet walls without opening the tile again.</p>
    <p>The same goes for a valve placed so the handle can be reached from the bench, a niche at a height you can reach without bending, and a shower floor with no curb to trip on.</p>
  </div>
  <div class="prose">
    {head("Help with costs", "Ask about WA Cares.")}
    <p>Washington's <a href="https://wacaresfund.wa.gov/" target="_blank" rel="noopener">WA Cares Fund</a> lists home changes such as grab bars and bathroom remodels among the environmental modifications it can pay for, for people who qualify (checked December 2026). The program sets the rules and the providers. Check eligibility directly with WA Cares before you plan around it.</p>
    <p>We are not a WA Cares provider and do not handle claims.</p>
  </div>
</div>""") + reasons_section() + steps_section("alt") + \
        related(["/walk-in-shower", "/tub-to-walk-in-shower", "/bathroom-remodeling"], "Related projects.") + \
        guides(["curbless-shower-older-home", "walk-in-shower-vs-tub"], cls="alt")
    svc = svc_ld("Bathroom remodel for aging in place", "/aging-in-place-bathroom",
                 "Bathroom remodels that make a home bathroom safer for aging in place in the Seattle area: walk-in showers with low or no curb, benches, hand showers, grab bar backing and bars, slip-resistant floors and lighting.",
                 "Accessible bathroom remodel")
    return svc_page("/aging-in-place-bathroom", "aging-in-place-bathroom.html", "Aging in Place Bathroom Remodel, Seattle | TrueSquare",
                    "Safer bathroom remodel for aging in place in Seattle: walk-in shower, bench, grab bar backing, slip-resistant floor. Free visit, written price in 5 hours.",
                    "Safer Bathroom for Aging in Place", "Aging in place bathroom", 'A safer bathroom <span class="grad-text">that does not look clinical.</span>',
                    "Easy shower entry, a bench, grab bars on solid backing and a slip-resistant floor, built into a bathroom that still looks like home. Serhii measures himself. Written price within 5 hours.",
                    "/img/p/b23.jpg", "Walk-in shower with a low curb, a sliding glass door and a mosaic niche", body, faqs, svc, "Tub to walk-in shower",
                    page_id="aging-in-place-bathroom")


# ---------------------------------------------------------------- /services (hub)
def hub():
    trail = [("Home", "/"), ("Services", "/services")]
    keys = ["/seattle-bathroom-remodeling", "/bathroom-remodeling", "/tub-to-walk-in-shower", "/shower-remodeling", "/walk-in-shower",
            "/small-bathroom-remodel", "/bathtub-replacement", "/aging-in-place-bathroom"]
    body = phero(trail, "Services", 'Bathroom remodeling services, <span class="grad-text">one price in writing.</span>',
                 "Almost all of our work is bathrooms: full remodels, tub to walk-in shower conversions and shower remodels. We also take on kitchens and tile. Every project starts the same way: Serhii measures and you get an itemized written price.",
                 "/img/p/b20.jpg", "Corner walk-in shower with frameless glass and a mosaic floor") + \
        sec(head("Bathrooms", "Pick your bathroom project.", "Each page explains what is included, shows real photos and answers common questions.") + cards(keys)) + \
        sec(head("Also", "Kitchens and tile.", "Most of our work is bathrooms. We also remodel kitchens and install tile, the same way: one visit, one written price, our crew.") +
            cards(["/kitchen-renovations", "/tile-flooring"], three=False), "alt") + reasons_section() + \
        sec(head("How it works", "Four steps. One person to call.") + steps(PROCESS_STEPS)) + \
        book(tiles=["Full bathroom remodel", "Tub to walk-in shower", "Shower remodel", "Kitchen or tile"])
    ld = [{"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "url": "https://truesquareremodel.com" + k}
                                                    for i, k in enumerate(keys + ["/kitchen-renovations", "/tile-flooring"])]}]
    html = page("/services", "Bathroom Remodeling Services, Seattle | TrueSquare",
                "Bathroom remodeling services in Seattle and the Eastside: full remodels, tub to shower, showers, walk-in showers, small baths, tubs, kitchens, tile.",
                body, ld_extra=ld, crumbs=trail, page_id="services", og_image="/img/p/b20.jpg",
                preload=preload_img("/img/p/b20.jpg", HERO_SIZES))
    return ("services.html", "/services", html)


# ---------------------------------------------------------------- kitchen and tile (kept, light refresh)
def kitchen():
    faqs = [
        ("Do you remodel kitchens or only bathrooms?", "Most of our work is bathrooms. We also remodel kitchens: cabinets, countertops, backsplash and fixtures."),
        ("Can you replace only the countertops or backsplash?", "Tell us what you have in mind. Serhii will tell you on the call if it is a fit, and the written price lists exactly what is included."),
        ("Do you handle electrical and plumbing in the kitchen?", "Yes. When your project includes plumbing or electrical work, it is done with a permit."),
        ("What if you find a problem behind the old cabinets?", "We stop, send you photos and a written price for the fix. Nothing moves forward without your OK."),
    ]
    trail = [("Home", "/"), ("Services", "/services"), ("Kitchen Remodeling", "/kitchen-renovations")]
    body = phero(trail, "Kitchen remodeling", 'Kitchen remodeling <span class="grad-text">in Seattle.</span>',
                 "New cabinets, countertops and backsplash. Serhii, the owner, measures your kitchen himself and you get your price in writing after the visit.",
                 "/img/p/k06.jpg", "White shaker kitchen with quartz counters and a marble-look backsplash") + \
        sec(f"""<div class="split wide-l">
  <div class="prose">
    {head("What we do", "A kitchen you know the price of.")}
    <p>Most of our work is bathrooms. We also remodel kitchens the same way: the owner measures, you get a written scope and one price, and our crew does the work.</p>
    <p>You choose what changes. Some kitchens need everything new. Others need new counters and a backsplash. The written price lists exactly what is included, so you can compare quotes.</p>
  </div>
  <div>{incl([("Cabinets", "New cabinets and hardware."), ("Countertops", "Quartz or butcher block."), ("Tile backsplash", "From subway tile to a full-height slab look."),
               ("Sink, faucet and fixtures", "Plumbing work done with a permit."), ("Lighting and outlets", "Electrical work done with a permit."),
               ("Changes only in writing", "Upgrades or hidden damage: photos and a written price first.")])}</div>
</div>""") + sec(f"""{head("Real work", "Kitchens our crew has remodeled.")}
  {gallery([("k05.jpg", "White kitchen with glass-front cabinets and quartz counters", "Kitchen remodel"), ("k07.jpg", "Galley kitchen with white cabinets and wood floors", "Kitchen remodel"),
            ("k02.jpg", "Dark lower cabinets with white quartz and a patterned backsplash", "Kitchen remodel"), ("k11.jpg", "Butcher block counter with a gold faucet and tile backsplash", "Counters and backsplash"),
            ("k13.jpg", "White cabinets with quartz counters and a tile backsplash", "Kitchen remodel"), ("k09.jpg", "Marble-look slab backsplash with white cabinets", "Backsplash")])}""", "alt") + \
        faq_html(faqs, "Kitchen questions.") + related(["/bathroom-remodeling", "/tile-flooring"], "Other projects.") + \
        book(tiles=["Kitchen remodel", "Backsplash or counters", "Bathroom remodel", "Not sure yet"], default="Kitchen remodel",
             lead="Tell us what you're planning. Serhii will call to arrange a free on-site visit and then send your price in writing.")
    html = page("/kitchen-renovations", "Kitchen Remodeling in Seattle, WA | TrueSquare Remodel",
                "Kitchen remodeling in the Seattle area: cabinets, quartz countertops, tile backsplash, sink and fixtures. The owner measures and writes your price.",
                body, ld_extra=[svc_ld("Kitchen remodeling", "/kitchen-renovations", "Kitchen remodeling in the Seattle area: cabinets, countertops, tile backsplash, sink and fixtures, with plumbing and electrical work done under permit.", "Kitchen remodeling"), faq_ld(faqs)],
                crumbs=trail, page_id="kitchen-renovations", og_image="/img/p/k06.jpg", preload=preload_img("/img/p/k06.jpg", HERO_SIZES))
    return ("kitchen-renovations.html", "/kitchen-renovations", html)


def tile():
    faqs = [
        ("What kind of tile work do you do?", "Bathroom floors, shower walls and floors, tub surrounds, niches, kitchen backsplashes and fireplace surrounds."),
        ("Do you work with large-format tile?", "Yes. Our photos show large-format porcelain set with a leveling system."),
        ("Are materials included in the price?", "Your written price lists which materials are included, so you know before work starts."),
        ("What if the floor under the old tile is damaged?", "We stop, send you photos and a written price for the fix. Nothing moves forward without your OK."),
    ]
    trail = [("Home", "/"), ("Services", "/services"), ("Tile Installation", "/tile-flooring")]
    body = phero(trail, "Tile installation", 'Tile floors, showers <span class="grad-text">and backsplashes.</span>',
                 "Flat floors, straight grout and clean edges at niches and corners. Serhii measures the space himself and you get your price in writing after the visit.",
                 "/img/p/b15.jpg", "Hexagon mosaic tile floor in a bright laundry room") + \
        sec(f"""<div class="split wide-l">
  <div class="prose">
    {head("Where we tile", "Tile is most of what you see.")}
    <p>In a bathroom, tile is the first thing you notice and the first thing that shows a mistake. Flat floors, even grout lines and clean edges at niches and corners matter.</p>
    <p>Most of our tile work is part of a bathroom or kitchen remodel. We also take on tile projects on their own: a new bathroom floor, a backsplash or a fireplace surround. Wet areas always get a waterproof backing before tile.</p>
  </div>
  <div>{incl([("Bathroom and laundry floors", "Porcelain, mosaic and hexagon tile."), ("Shower walls and floors", "Including niches and lit niches."), ("Tub surrounds", "Subway, large-format and stone-look tile."),
               ("Kitchen backsplashes", "From subway tile to a slab look."), ("Fireplace surrounds", "Tile and stacked stone."), ("Written price", "You know the price before work starts.")])}</div>
</div>""") + sec(f"""{head("Real work", "Tile work by our crew.")}
  {gallery([("b03.jpg", "Marble-look large-format shower tile with a lit niche", "Shower tile"), ("b04.jpg", "Shower niche with black hexagon mosaic", "Niche"),
            ("b05.jpg", "Black mosaic shower floor and hexagon floor tile", "Shower floor"), ("k12.jpg", "Hexagon marble backsplash behind a gold faucet", "Backsplash"),
            ("o04.jpg", "White tile fireplace surround with a wood mantel", "Fireplace"), ("o02.jpg", "Fireplace with a patterned tile surround", "Fireplace")])}""", "alt") + \
        faq_html(faqs, "Tile questions.") + related(["/shower-remodeling", "/bathroom-remodeling"], "Other projects.") + \
        book(tiles=["Tile floor", "Shower or tub tile", "Backsplash", "Not sure yet"], default="Tile floor",
             lead="Tell us what you're planning. Serhii will call to arrange a free on-site visit and then send your price in writing.")
    html = page("/tile-flooring", "Tile Installation in Seattle: Floors, Showers | TrueSquare",
                "Tile installation in the Seattle area: bathroom floors, shower walls, tub surrounds, backsplashes and fireplace surrounds. Free visit and a written price.",
                body, ld_extra=[svc_ld("Tile installation", "/tile-flooring", "Tile installation in the Seattle area: bathroom and laundry floors, shower walls and floors, tub surrounds, kitchen backsplashes and fireplace surrounds.", "Tile installation"), faq_ld(faqs)],
                crumbs=trail, page_id="tile-flooring", og_image="/img/p/b15.jpg", preload=preload_img("/img/p/b15.jpg", HERO_SIZES))
    return ("tile-flooring.html", "/tile-flooring", html)


def pages():
    return [seattle(), full(), tub(), shower(), walkin(), small(), bathtub(), aging(), hub(), kitchen(), tile()]

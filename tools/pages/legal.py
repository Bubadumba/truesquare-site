"""Privacy, terms, thank-you (noindex) and the 404 page."""
import os
from sitekit import page, sec, head, cards, crumbs_html, book, PHONE, PHONE_T, PHONE_FULL

CONTENT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "content")


def read(name):
    with open(os.path.join(CONTENT, name), encoding="utf-8") as f:
        return f.read()


def simple_hero(trail, kicker, h1, sub):
    return f"""<section class="phero"><div class="wrap phgrid" style="grid-template-columns:1fr">
  <div class="phtext">{crumbs_html(trail)}<p class="kicker">{kicker}</p><h1>{h1}</h1><p class="sub">{sub}</p></div>
</div></section>"""


def legal(slug, name, desc, updated=""):
    trail = [("Home", "/"), (name, "/" + slug)]
    body = simple_hero(trail, "Legal", name, "TrueSquare Remodel LLC · Effective October 21, 2026" + (" · Updated " + updated if updated else "")) + \
        f'<section><div class="wrap legalbody">\n{read(slug + ".body.html")}\n</div></section>'
    return (slug + ".html", "/" + slug, page("/" + slug, f"{name} | TrueSquare Remodel", desc, body, crumbs=trail, page_id=slug))


def thank_you():
    trail = [("Home", "/"), ("Thank you", "/thank-you")]
    body = simple_hero(trail, "Request received", 'Thank you. <span class="grad-text">Serhii will call you.</span>',
                       f"He calls from {PHONE} to set a time for your free visit. Have photos of the bathroom? Text two or three to that number.") + \
        sec(f"""{head("What happens next", "Three things to expect.")}
  <ol class="steps three">
    <li class="step"><span class="n">1</span><h3>A call from Serhii</h3><p>He offers two times for a visit. Save his number so you recognize the call.</p></li>
    <li class="step"><span class="n">2</span><h3>The free visit</h3><p>He measures the bathroom and listens. No decision needed at the visit.</p></li>
    <li class="step"><span class="n">3</span><h3>Your written price</h3><p>Within 5 hours after the visit, an itemized written price that is yours to keep.</p></li>
  </ol>
  <div class="cta-row" style="margin-top:22px"><a class="btn" href="/truesquare-remodel.vcf">Save Serhii's number</a><a class="btn outline" href="tel:{PHONE_T}">Call {PHONE}</a></div>""")
    return ("thank-you.html", "/thank-you", page("/thank-you", "Thank You | TrueSquare Remodel", "Your request was received. Serhii will call to set a time for a free visit.",
                                                  body, crumbs=trail, page_id="thank-you", robots="noindex,follow"))


def not_found():
    body = simple_hero([("Home", "/"), ("Not found", "/404")], "404", 'This page <span class="grad-text">moved.</span>',
                       "The page you were looking for is not here. Start from one of these pages, or call or text " + PHONE_FULL + ".") + \
        sec(head("Popular pages", "Where to go next.") + cards(["/seattle-bathroom-remodeling", "/tub-to-walk-in-shower", "/shower-remodeling"]) +
            '<p style="margin-top:18px"><a class="tlink" href="/bathroom-remodel-cost-seattle">Bathroom remodel cost in Seattle →</a></p>') + book()
    return ("404.html", "/404", page("/404", "Page Not Found | TrueSquare Remodel", "This page does not exist. Find bathroom remodeling services, prices and contact details for TrueSquare Remodel.",
                                      body, page_id="404", robots="noindex"))


def pages():
    return [legal("privacy", "Privacy Policy", "How TrueSquare Remodel LLC collects, uses and protects your information, including SMS consent.", updated="October 26, 2026"),
            legal("terms", "Terms of Service", "Terms of Service for the TrueSquare Remodel website, estimates and text messages."),
            thank_you(), not_found()]

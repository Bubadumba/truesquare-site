"""TrueSquare profiles on other sites (owner 30.10): one list for the footer and the schema sameAs.
FOOTER = shown in the footer of every page; EXTRA = only in sameAs. sameAs lists only profiles the business controls
(checked in a browser 2026-12-08): directory pages we do not manage (BuildZoom, HomeGuide, Foursquare) stay out.
Add BBB / Yellow Pages here when those listings exist."""

FOOTER = [
    ("Google", "https://www.google.com/maps?cid=7556474326958598816"),
    ("Facebook", "https://www.facebook.com/truesquareremodel/"),
    ("Instagram", "https://www.instagram.com/truesquare.remodel/"),
    ("YouTube", "https://www.youtube.com/@truesquareremodel"),
    ("Houzz", "https://www.houzz.com/pro/serhii-tomilov"),
    ("Nextdoor", "https://nextdoor.com/page/truesquare-remodel-llc/"),
    ("Thumbtack", "https://www.thumbtack.com/wa/seattle/bathroom-remodeling/truesquare-remodel-llc/service/562919809761304593"),
]
EXTRA = [
    ("Pinterest", "https://www.pinterest.com/truesquareremodel/"),
    ("Yelp", "https://www.yelp.com/biz/truesquare-remodel-seattle"),
]
SAME_AS = [u for _, u in FOOTER + EXTRA]


def footer_links(sep=""):
    return sep.join(f'<a href="{u}" target="_blank" rel="noopener">{n}</a>' for n, u in FOOTER)

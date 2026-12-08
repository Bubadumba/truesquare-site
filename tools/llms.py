"""Write public/llms.txt (short index) and public/llms-full.txt (plain text of every indexable page and published guide).

Called by tools/build.py. Main pages come from the generated HTML; guides come from the Markdown in content/blog
(published posts only), so the files change when a post is published (CI scope allows public/llms*.txt for that reason).
"""
import html
import os
import re

import blogcore as bc
from sitekit import (PUB, SITE, CITIES, PHONE_FULL, EMAIL, LNI, LNI_URL_RAW, PRICE_RANGE, TIMELINE, RATINGS, RATINGS_CHECKED, HOURS,
                     GOOGLE, THUMBTACK)
import profiles


def _meta(h, name):
    m = re.search(rf'<meta name="{name}" content="([^"]*)"', h) or re.search(rf'<meta property="{name}" content="([^"]*)"', h)
    return html.unescape(m.group(1)) if m else ""


def _title(h):
    m = re.search(r"<title>(.*?)</title>", h, re.S)
    return html.unescape(m.group(1)).strip() if m else ""


def page_text(h):
    m = re.search(r"<main[^>]*>(.*)</main>", h, re.S)
    t = m.group(1) if m else h
    t = re.sub(r'<section class="book".*?</section>', " ", t, flags=re.S)
    t = re.sub(r"<(script|style|svg|picture|form|nav)[^>]*>.*?</\1>", " ", t, flags=re.S)
    t = re.sub(r'<button class="ph".*?</button>', " ", t, flags=re.S)
    t = re.sub(r"<h1[^>]*>", "\n# ", t)
    t = re.sub(r"<h2[^>]*>", "\n## ", t)
    t = re.sub(r"<h3[^>]*>", "\n### ", t)
    t = re.sub(r"<summary[^>]*>", "\nQ: ", t)
    t = re.sub(r"<li[^>]*>", "\n- ", t)
    t = re.sub(r"</(p|h1|h2|h3|li|summary|tr|div|figure|blockquote)>", "\n", t)
    t = re.sub(r"</t[dh]>", " | ", t)
    t = re.sub(r"<[^>]+>", " ", t)
    t = html.unescape(t)
    t = re.sub(r"[ \t]+", " ", t)
    t = re.sub(r" *\n *", "\n", t)
    t = re.sub(r"\n{3,}", "\n\n", t)
    return t.strip()


def _posts():
    out = []
    for path in bc.list_post_files():
        try:
            p = bc.parse_post(path)
        except bc.ContentError:
            continue
        if bc.is_published(p):
            out.append(p)
    out.sort(key=lambda p: (bc.as_date(p["meta"]["pubDate"]) or 0, p["slug"]), reverse=True)
    return out


def _md_plain(body):
    text, blocks = bc.extract_blocks(body)
    text = re.sub(r"TSQBLOCK\d+END", "", text)
    text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r"\1 (\2)", text)
    return re.sub(r"\n{3,}", "\n\n", text).strip()


def facts():
    g, t = RATINGS["google"], RATINGS["thumbtack"]
    return [
        "Company: TrueSquare Remodel LLC, Seattle, WA (service-area business; no showroom; comes to the customer's home)",
        f"Phone and text: {PHONE_FULL} · Email: {EMAIL} · Hours: {HOURS}",
        f"Washington L&I contractor registration: {LNI} (Licensed & Bonded). Verify: {LNI_URL_RAW}",
        "Owner: Serhii Tomilov. He measures every project himself and writes every price; licensed subcontractor crews do the construction; he is the client's one point of contact.",
        "Services: bathroom remodeling (about 95% of the work): full bathroom remodels, tub to walk-in shower conversions, shower remodels, walk-in showers, small bathroom remodels, bathtub replacement, safer bathrooms for aging in place. Also kitchen remodeling and tile installation.",
        f"Price: a full bathroom remodel usually costs {PRICE_RANGE} plus WA sales tax; final price after a free in-home visit; partial updates priced separately.",
        "Estimate: free in-home visit; itemized written price within 5 hours after the visit; no decision needed at the visit.",
        "Price rule: the price changes only for an upgrade the client chooses or hidden damage found, each priced in writing and approved first.",
        f"Timeline: {TIMELINE}.",
        "Warranty: 1-year written workmanship warranty plus manufacturer warranties.",
        "Permits: plumbing and electrical work done with permits; TrueSquare handles the paperwork.",
        f"Service area: {', '.join(CITIES)} (King County, WA).",
        f"Ratings ({RATINGS_CHECKED}): Google {g[0]} from {g[1]} reviews ({GOOGLE}); Thumbtack {t[0]} from {t[1]} reviews ({THUMBTACK}).",
        "Languages: English, Russian, Ukrainian.",
        "Profiles: " + ", ".join(u for _, u in profiles.FOOTER),
    ]


def write(pages, sitemap_urls, page_url):
    by_url = {page_url[f]: h for f, h in pages.items() if f in page_url}
    posts = _posts()
    lines = ["# TrueSquare Remodel LLC", "",
             "> Bathroom remodeling contractor in Seattle and on the Eastside (Bellevue, Kirkland, Redmond and 8 more cities). "
             "The owner measures every project and sends an itemized written price within 5 hours after a free in-home visit.", "",
             "## Key facts"] + [f"- {x}" for x in facts()] + ["", "## Main pages"]
    for u in sitemap_urls:
        h = by_url.get(u)
        if h:
            lines.append(f"- [{_title(h)}]({SITE}{'' if u == '/' else u}{'/' if u == '/' else ''}): {_meta(h, 'description')}")
    if posts:
        lines += ["", "## Guides"]
        for p in posts:
            lines.append(f"- [{p['meta']['title']}]({SITE}/blog/{p['slug']}/): {p['meta']['description']}")
    lines += ["", "## Optional", f"- [Full text of this site]({SITE}/llms-full.txt)", f"- [Sitemap]({SITE}/sitemap.xml)"]
    with open(os.path.join(PUB, "llms.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")

    full = ["# TrueSquare Remodel LLC: full text", "", "## Key facts"] + [f"- {x}" for x in facts()]
    for u in sitemap_urls:
        h = by_url.get(u)
        if not h:
            continue
        full += ["", "---", "", f"URL: {SITE}{'/' if u == '/' else u}", f"Title: {_title(h)}", "", page_text(h)]
    for p in posts:
        full += ["", "---", "", f"URL: {SITE}/blog/{p['slug']}/", f"Title: {p['meta']['title']}",
                 f"Published: {p['meta']['pubDate']}", "", _md_plain(p["body"])]
    with open(os.path.join(PUB, "llms-full.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(full) + "\n")

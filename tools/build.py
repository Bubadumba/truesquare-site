#!/usr/bin/env python3
"""TrueSquare site builder (redesign 2026-12).

    python3 tools/build.py          (or tools/build_all.py for pages + blog + sitemap + redirects)

Page content lives in tools/pages/*.py, the shared shell and components in tools/sitekit.py, styles in public/css/main.css.
It writes the main pages into public/, updates tools/lastmod.json (honest sitemap dates), robots.txt, llms.txt and
llms-full.txt, and runs the content audit (tools/audit_site.py) on the result.

tools/build_blog.py imports this module and uses page(), book(), SITE, PHONE_T, PHONE, BIZ_ID, LASTMOD_FILE,
SITEMAP_URLS and content_hash(): keep those names.
The ad landings (/bathroom-remodel-cost-v3, -v3-q, /bathroom-remodel-cost) are built by tools/build_lp*.py, are frozen
and are NOT written here.
"""
import datetime
import hashlib
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sitekit import *  # noqa: F401,F403  (re-export for tools/build_blog.py)
from sitekit import ROOT, PUB, SITE, CITIES, PHONE_FULL, EMAIL, LNI, PRICE_RANGE, TIMELINE, RATINGS, RATINGS_CHECKED, HOURS
from pages import home, services, cost, company, legal

LASTMOD_FILE = os.path.join(ROOT, "tools", "lastmod.json")

_ALL = home.pages() + services.pages() + cost.pages() + company.pages() + legal.pages()
PAGES = {f: h for f, u, h in _ALL}
PAGE_URL = {f: u for f, u, h in _ALL if f != "404.html"}
NOINDEX = {f for f, u, h in _ALL if 'name="robots" content="noindex' in h}

# Main-page URLs for the sitemap, in order (written by tools/build_blog.py). Noindex pages are left out.
SITEMAP_URLS = [u for f, u, h in _ALL if f not in NOINDEX and f != "404.html"]


def content_hash(html_text):
    """sha256 of a page with the volatile parts masked (footer year, asset version)."""
    masked = re.sub(r"© \d{4} TrueSquare", "© YEAR TrueSquare", html_text)
    masked = re.sub(r"\?v=\d+", "?v=N", masked)
    return hashlib.sha256(masked.encode("utf-8")).hexdigest()


def update_lastmod(pages):
    """Record today's date for every main page whose content hash changed (or is new)."""
    today = datetime.date.today().isoformat()
    try:
        with open(LASTMOD_FILE, encoding="utf-8") as f:
            data = json.load(f)
    except (OSError, ValueError):
        data = {}
    changed = []
    for name, html_text in pages.items():
        url = PAGE_URL.get(name)
        if not url:
            continue
        h = content_hash(html_text)
        entry = data.get(url)
        if not entry or entry.get("sha256") != h:
            data[url] = {"sha256": h, "lastmod": today}
            changed.append(url)
    with open(LASTMOD_FILE, "w", encoding="utf-8") as f:
        json.dump(dict(sorted(data.items())), f, indent=2)
        f.write("\n")
    return changed


ROBOTS = f"""# truesquareremodel.com: every search engine and AI assistant is welcome.
User-agent: *
Allow: /

User-agent: Googlebot
Allow: /

User-agent: Bingbot
Allow: /

User-agent: GPTBot
Allow: /

User-agent: OAI-SearchBot
Allow: /

User-agent: ChatGPT-User
Allow: /

User-agent: ClaudeBot
Allow: /

User-agent: Claude-SearchBot
Allow: /

User-agent: Claude-User
Allow: /

User-agent: PerplexityBot
Allow: /

User-agent: Perplexity-User
Allow: /

User-agent: Google-Extended
Allow: /

User-agent: Applebot
Allow: /

User-agent: Applebot-Extended
Allow: /

User-agent: CCBot
Allow: /

User-agent: DuckAssistBot
Allow: /

User-agent: meta-externalagent
Allow: /

Sitemap: {SITE}/sitemap.xml
"""


def main():
    for name, s in PAGES.items():
        with open(os.path.join(PUB, name), "w", encoding="utf-8") as f:
            f.write(s)
    changed = update_lastmod(PAGES)
    with open(os.path.join(PUB, "robots.txt"), "w", encoding="utf-8") as f:
        f.write(ROBOTS)
    import llms
    llms.write(PAGES, SITEMAP_URLS, PAGE_URL)
    print("built", len(PAGES), "pages;", "lastmod updated for:", ", ".join(changed) if changed else "nothing")


if __name__ == "__main__":
    main()

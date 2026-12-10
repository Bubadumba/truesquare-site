#!/usr/bin/env python3
"""Content audit of the generated site (public/). Run by tools/build_all.py and by CI; exit 1 on any error.

    python3 tools/audit_site.py

Checks the visible text, title, meta description, alt text and JSON-LD of every page except the frozen ad landings:
- placeholders: TODO, lorem, ⬜, ❓, [OWNER INPUT NEEDED], stray {{ }}, XXX;
- em dashes;
- wording the company never uses: "bonded and insured", financing / credit / loan / APR, "guarantee", "24/7",
  "years of experience", "certified" (unless it names an inspector, lab or firm rule), "no surprise", "in-house",
  agency cliches, and every pattern in tools/banned-terms.txt (main pages only; articles are checked by validate_content.py);
- structure: exactly one H1, absolute canonical, unique titles and descriptions; main pages: title <= 60 and
  description <= 155 characters (articles keep the blog limits 70 / 160 and only warn here);
- schema: no AggregateRating or Review, no street address or postal code.
"""
import html
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PUB = os.path.join(ROOT, "public")
FROZEN = {"bathroom-remodel-cost-v3.html", "bathroom-remodel-cost-v3-q.html", "bathroom-remodel-cost.html", "bathroom-remodel-cost-v2.html"}
SITE = "https://truesquareremodel.com"

HARD = [
    (r"\bTODO\b", "placeholder TODO"), (r"\blorem\b", "placeholder lorem"), (r"⬜", "placeholder ⬜"), (r"❓", "placeholder ❓"),
    (r"OWNER INPUT NEEDED", "placeholder OWNER INPUT NEEDED"), (r"\{\{|\}\}", "stray template braces"), (r"\bXXX\b", "placeholder XXX"),
    (r"—", "em dash"),
    (r"bonded\s*(and|&|&amp;)\s*insured", "'bonded and insured' (RCW 18.27.100(4))"), (r"licensed,\s*bonded", "'licensed, bonded' wording"),
    (r"\bfinanc(e|ed|es|ing)\b", "financing wording"), (r"\bcredit\b", "credit wording"), (r"\bloans?\b", "loan wording"), (r"\bAPR\b", "APR"),
    (r"subject to credit approval", "credit approval"), (r"\bguarantee(d|s)?\b", "guarantee"), (r"24/7", "24/7"),
    (r"years of experience", "years of experience"), (r"no surprise", "'no surprise'"), (r"\bin-house\b", "in-house"),
    (r"look no further", "cliche"), (r"we pride ourselves", "cliche"), (r"\bseamless(ly)?\b", "cliche"), (r"top-notch", "cliche"),
    (r"\belevate\b", "cliche"), (r"transform your (space|bathroom|home)", "cliche"), (r"state-of-the-art", "cliche"),
    (r"cutting-edge", "cliche"), (r"hassle-free", "cliche"), (r"peace of mind", "cliche"), (r"one-stop shop", "cliche"),
    (r"unparalleled", "cliche"), (r"rest assured", "cliche"), (r"dream bathroom", "cliche"), (r"owner does the work", "owner-does-the-work wording"),
]
CERT_OK = re.compile(r"(inspector|lab|asbestos|abatement|PSCAA|AHERA|renovator|firm|RRP|lead|course|training|mail)", re.I)


def load_banned():
    pats = []
    with open(os.path.join(ROOT, "tools", "banned-terms.txt"), encoding="utf-8") as f:
        for line in f:
            line = line.rstrip("\n")
            if line.strip() and not line.startswith("#"):
                pats.append(re.compile(line, re.I | re.M))
    return pats


def visible(h):
    m = re.search(r"<body[^>]*>(.*)</body>", h, re.S)
    t = m.group(1) if m else h
    t = re.sub(r"<(script|style|svg)[^>]*>.*?</\1>", " ", t, flags=re.S)
    t = re.sub(r"<br\s*/?>", "\n", t)
    t = re.sub(r"</(p|li|h[1-6]|div|summary|td|th|figcaption|blockquote|a|span|b)>", "\n", t)
    t = re.sub(r"<[^>]+>", " ", t)
    return html.unescape(t)


def attrs(h):
    vals = re.findall(r'\balt="([^"]*)"', h) + re.findall(r'<meta (?:name|property)="(?:description|og:[a-z:]+|twitter:[a-z:]+)" content="([^"]*)"', h)
    t = re.search(r"<title>(.*?)</title>", h, re.S)
    if t:
        vals.append(t.group(1))
    return html.unescape("\n".join(vals))


def jsonld(h):
    out = []
    for raw in re.findall(r'<script type="application/ld\+json">(.*?)</script>', h, re.S):
        try:
            out.append(json.loads(raw))
        except ValueError:
            out.append({"__invalid__": raw[:80]})
    return out


def walk(o, fn):
    if isinstance(o, dict):
        fn(o)
        for v in o.values():
            walk(v, fn)
    elif isinstance(o, list):
        for v in o:
            walk(v, fn)


def main():
    errors, warnings = [], []
    banned = load_banned()
    titles, descs = {}, {}
    files = []
    for dp, dn, fn in os.walk(PUB):
        for n in fn:
            if n.endswith(".html"):
                rel = os.path.relpath(os.path.join(dp, n), PUB)
                if rel not in FROZEN:
                    files.append(rel)
    for rel in sorted(files):
        h = open(os.path.join(PUB, rel), encoding="utf-8").read()
        is_blog = rel.startswith("blog/") or rel.startswith("how-we-write/")
        noindex = 'name="robots" content="noindex' in h
        E = lambda m: errors.append(f"{rel}: {m}")
        W = lambda m: warnings.append(f"{rel}: {m}")
        text = visible(h) + "\n" + attrs(h)
        lds = jsonld(h)
        ldtext = json.dumps(lds, ensure_ascii=False)
        for pat, label in HARD:
            for where, hay in (("text", text), ("schema", ldtext)):
                if where == "schema" and label == "stray template braces":
                    continue
                mm = re.search(pat, hay, re.I)
                if mm:
                    E(f"{label} in {where}: '{hay[max(0, mm.start() - 30):mm.end() + 30].strip()}'")
                    break
        for mm in re.finditer(r"\bcertified\b", text, re.I):
            win = 200 if is_blog else 40
            ctx = text[max(0, mm.start() - win):mm.end() + win]
            if not CERT_OK.search(ctx):
                E(f"'certified' without an inspector/lab/firm context: '{ctx.strip()}'")
        if not is_blog:
            for pat in banned:
                mm = pat.search(visible(h))
                if mm:
                    E(f"banned term '{mm.group(0).strip()}' ({pat.pattern})")
        # structure
        h1 = len(re.findall(r"<h1[\s>]", h))
        if h1 != 1:
            E(f"{h1} H1 elements (need exactly 1)")
        can = re.search(r'<link rel="canonical" href="([^"]+)"', h)
        if not can or not can.group(1).startswith(SITE):
            E("missing or relative canonical")
        t = re.search(r"<title>(.*?)</title>", h, re.S)
        title = html.unescape(t.group(1)).strip() if t else ""
        d = re.search(r'<meta name="description" content="([^"]*)"', h)
        desc = html.unescape(d.group(1)).strip() if d else ""
        if not title or not desc:
            E("missing title or description")
        lim_t, lim_d = (70, 160) if is_blog else (60, 155)
        if len(title) > lim_t:
            E(f"title {len(title)} chars > {lim_t}: '{title}'")
        elif is_blog and len(title) > 60:
            W(f"title {len(title)} chars (> 60 shows truncated in Google)")
        if len(desc) > lim_d:
            E(f"description {len(desc)} chars > {lim_d}")
        if not noindex:
            if title.lower() in titles:
                E(f"title duplicates {titles[title.lower()]}")
            titles.setdefault(title.lower(), rel)
            if desc.lower() in descs:
                E(f"description duplicates {descs[desc.lower()]}")
            descs.setdefault(desc.lower(), rel)
        # schema
        def chk(node):
            ty = node.get("@type")
            tys = ty if isinstance(ty, list) else [ty]
            if any(x in ("AggregateRating", "Review") for x in tys) or "aggregateRating" in node or "review" in node:
                E("AggregateRating/Review in schema")
            if "streetAddress" in node or "postalCode" in node:
                E("street address or postal code in schema (service-area business)")
            if "__invalid__" in node:
                E("invalid JSON-LD")
        for ld in lds:
            walk(ld, chk)
    for w in warnings:
        print("WARNING:", w)
    for e in errors:
        print("AUDIT ERROR:", e)
    print(f"audit: {len(files)} page(s), {len(errors)} error(s), {len(warnings)} warning(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())

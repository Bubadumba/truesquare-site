# truesquareremodel.com

Static site. Cloudflare Pages deploys every push to `main` automatically (output directory `public`, no build command),
so the generated HTML is committed. `main` is protected by the ruleset `protect-main`: every change goes through a
branch and a Pull Request.

## Main pages (redesign 2026-12)
- Page content: `tools/pages/*.py` (home, services, cost guide, company pages, legal). Shared shell and components
  (header, footer, booking form, schema, responsive images): `tools/sitekit.py`. Entry point: `tools/build.py`.
- Styles: `public/css/main.css` (inlined on every main page and the blog). Fonts: `public/fonts/bricolage-800.woff2`,
  `public/fonts/inter-v2.woff2` (subset). Responsive images are written once to `public/img/r/` and committed.
- Shared script and SETTINGS (webhook, Pixel, GTM): `public/js/site.js` (unchanged; the form keeps the same ids and fields).
- `python3 tools/build_all.py` also writes `robots.txt`, `llms.txt`, `llms-full.txt` and runs the content audit
  `tools/audit_site.py` (placeholders, banned wording, titles, descriptions, schema). CI runs the audit too.
- Ad landing pages are built separately by `tools/build_lp.py` / `tools/build_lp_v3.py`, keep `public/css/site.css` and the
  old font files, and are frozen (owner rule 27.11).

## Blog
- Articles: `content/blog/<slug>.md` (Markdown + YAML frontmatter + five blocks, see `CLAUDE.md`).
- `python3 tools/validate_content.py` checks them; `python3 tools/build_all.py` renders `public/blog/`, `/how-we-write/`,
  `public/sitemap.xml` (honest `lastmod` from `tools/lastmod.json`) and `public/_redirects`.
- Running only `tools/build.py` rebuilds the main pages and updates `tools/lastmod.json`; the sitemap is written by
  `tools/build_blog.py`.
- Facts the articles may use: `content/business-facts.md`. Topic queue: `content/topics.yaml`. Photo library:
  `content/photos.json` (`content/photos.schema.md`). Pipeline settings: `content/config.yaml`.
- The content agent runs as a Claude Code cloud scheduled task (skill `.claude/skills/seo-article/SKILL.md`,
  critic `.claude/agents/article-critic.md`) and opens a PR per article; the owner reviews the Cloudflare preview and merges.
  Fallback runner: `.github/workflows/seo-article.yml` (schedule commented out).
- Dependencies: `pip install -r tools/requirements.txt`.

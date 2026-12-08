#!/usr/bin/env python3
"""Build everything: the main pages (tools/build.py), then the blog, sitemap and redirects (tools/build_blog.py), then the
content audit (tools/audit_site.py; exit 1 on any audit error).

    python3 tools/build_all.py
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build  # noqa: E402
import build_blog  # noqa: E402
import blogcore  # noqa: E402

if __name__ == "__main__":
    build.main()
    try:
        build_blog.main()
    except blogcore.ContentError as e:
        print("BUILD ERROR:", e, file=sys.stderr)
        sys.exit(1)
    import audit_site  # noqa: E402  content audit of the generated pages (tools/audit_site.py)
    if audit_site.main():
        print("BUILD ERROR: the content audit failed (see AUDIT ERROR lines above)", file=sys.stderr)
        sys.exit(1)

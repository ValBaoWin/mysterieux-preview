#!/usr/bin/env python3
"""Turn the Mystérieux preview into the live site in one step.

    python3 launch.py --domain https://www.example.com --ga G-ABC123XYZ

What it does:
  * fills in the real domain everywhere (canonical links, share previews,
    structured data, sitemap.xml, robots.txt)
  * removes the "noindex, nofollow" tag so Google can list the site
  * removes the blue "Website preview — not live yet" banner
  * sets the Google Analytics Measurement ID in analytics.js

Run it once, on a copy or a launch branch, then commit and push.
Add --dry-run to see what would change without writing anything.
"""
import argparse
import glob
import re
import sys

TOKEN = "__SITE_URL__"
BANNER = re.compile(r'<div style="position:fixed;left:0;right:0;bottom:0;z-index:80;[^"]*">Website preview — not live yet</div>\n?')
NOINDEX = '<meta name="robots" content="noindex, nofollow">\n'


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--domain", required=True, help="Live address, e.g. https://www.example.com (no trailing slash)")
    ap.add_argument("--ga", help="Google Analytics 4 Measurement ID, e.g. G-ABC123XYZ")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()

    domain = a.domain.rstrip("/")
    if not re.match(r"^https://[a-z0-9.-]+\.[a-z]{2,}$", domain, re.I):
        sys.exit("--domain should look like https://www.example.com")
    if a.ga and not re.match(r"^G-[A-Z0-9]+$", a.ga):
        sys.exit("--ga should look like G-ABC123XYZ")

    files = ["index.html", "shop.html", "sitemap.xml", "robots.txt"] + sorted(glob.glob("product/*.html"))
    for f in files:
        with open(f, encoding="utf-8") as fh:
            s = fh.read()
        new = s.replace(TOKEN, domain).replace(NOINDEX, "")
        new = BANNER.sub("", new)
        if new != s:
            print("updated", f)
            if not a.dry_run:
                with open(f, "w", encoding="utf-8") as fh:
                    fh.write(new)

    if a.ga:
        with open("analytics.js", encoding="utf-8") as fh:
            s = fh.read()
        new = re.sub(r"const GA_ID = '[^']*';", f"const GA_ID = '{a.ga}';", s, count=1)
        print("updated analytics.js")
        if not a.dry_run:
            with open("analytics.js", "w", encoding="utf-8") as fh:
                fh.write(new)

    print("\nNext: commit, push, then submit", domain + "/sitemap.xml", "in Google Search Console.")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Add the Cloudflare Web Analytics beacon to a built web edition, at deploy time only.

    python3 tools/instrument_site.py [dist/site] [--check] [--token TOKEN]

The beacon belongs to the deployed site, not to the book's files. `python3 tools/build.py zip` packs
the same dist/site into the downloadable HTML edition, and the release publishes that zip as an
asset, so the build does not add the tag (build_site.py knows nothing about it) and no PDF or EPUB
carries it. The deploy workflow runs this script on the copy it uploads to Static Web Apps.

It inserts the tag once, just before </head>, in every *.html page of the site; running it twice
changes nothing.

It will not add the tag to a site whose staticwebapp.config.json does not allow the beacon in its
Content-Security-Policy (script-src https://static.cloudflareinsights.com, connect-src
https://cloudflareinsights.com): the browser would block it, so the page would carry a dead tag. For
a deploy of a release whose config predates the beacon, that is a warning and no beacon, not a
failed deploy.

--check writes nothing and exits 1 if a page is missing the beacon.
"""
import argparse
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
BEACON_TOKEN = "4741868c780f4d00bafd04aa8d59165a"
BEACON_SRC_HOST = "https://static.cloudflareinsights.com"
BEACON_REPORT_HOST = "https://cloudflareinsights.com"
MARK = "static.cloudflareinsights.com"


def beacon(token):
    """The Cloudflare snippet, with the token this site reports under."""
    return ("<!-- Cloudflare Web Analytics -->"
            f"<script type='module' src='{BEACON_SRC_HOST}/beacon.min.js' "
            f'data-cf-beacon=\'{{"token": "{token}"}}\'></script>'
            "<!-- End Cloudflare Web Analytics -->")


def csp_sources(csp, directive):
    """The sources of one CSP directive, falling back to default-src as a browser does."""
    parsed = {}
    for part in csp.split(";"):
        bits = part.split()
        if bits:
            parsed[bits[0].lower()] = bits[1:]
    return parsed.get(directive, parsed.get("default-src", []))


def allows(sources, url):
    host = re.sub(r"^https?://", "", url).split("/")[0]
    for s in sources:
        s = s.strip("'")
        if s in ("*", "https:") or s == host or s == url or (s.startswith("https://*.") and host.endswith(s[9:])):
            return True
    return False


def permits_beacon(config_path):
    """(ok, why): whether the site's own CSP lets the beacon load and report."""
    if not config_path.is_file():
        return False, f"{config_path} is missing, so the CSP is unknown"
    try:
        csp = json.loads(config_path.read_text(encoding="utf-8"))["globalHeaders"]["Content-Security-Policy"]
    except (json.JSONDecodeError, KeyError) as e:
        return False, f"{config_path} has no readable Content-Security-Policy ({e})"
    missing = []
    if not allows(csp_sources(csp, "script-src"), BEACON_SRC_HOST):
        missing.append(f"script-src {BEACON_SRC_HOST}")
    if not allows(csp_sources(csp, "connect-src"), BEACON_REPORT_HOST):
        missing.append(f"connect-src {BEACON_REPORT_HOST}")
    return (False, "the CSP does not allow " + " and ".join(missing)) if missing else (True, "")


def instrument(site, token):
    """(pages added, pages that already had it, pages without a </head>)."""
    added, present, skipped = 0, 0, []
    tag = beacon(token)
    for page in sorted(site.rglob("*.html")):
        text = page.read_text(encoding="utf-8")
        if MARK in text:
            present += 1
            continue
        if "</head>" not in text:
            skipped.append(page)
            continue
        page.write_text(text.replace("</head>", f"  {tag}\n</head>", 1), encoding="utf-8")
        added += 1
    return added, present, skipped


def main(argv=None):
    ap = argparse.ArgumentParser(description="Add the Cloudflare Web Analytics beacon to a built site.")
    ap.add_argument("site", nargs="?", default=str(ROOT / "dist" / "site"))
    ap.add_argument("--check", action="store_true", help="verify instead of writing; exit 1 when a page lacks the beacon")
    ap.add_argument("--token", default=BEACON_TOKEN, help="Cloudflare Web Analytics token (default: the book's site token)")
    a = ap.parse_args(argv)
    site = pathlib.Path(a.site)
    if not site.is_dir():
        print(f"ERROR {site} does not exist. Build the site first: python3 tools/build.py site")
        return 1
    pages = sorted(site.rglob("*.html"))
    if a.check:
        missing = [p for p in pages if MARK not in p.read_text(encoding="utf-8")]
        print(f"{site}: {len(pages) - len(missing)} of {len(pages)} HTML pages carry the beacon")
        for p in missing[:5]:
            print(f"MISSING {p.relative_to(site)}")
        return 1 if missing else 0
    ok, why = permits_beacon(site / "staticwebapp.config.json")
    if not ok:
        print(f"::warning title=No analytics beacon::{why}. The beacon was not added to {site}.")
        return 0
    added, present, skipped = instrument(site, a.token)
    print(f"beacon: added to {added} page(s), already on {present}, {len(skipped)} page(s) had no </head>")
    for p in skipped[:5]:
        print(f"SKIPPED {p.relative_to(site)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

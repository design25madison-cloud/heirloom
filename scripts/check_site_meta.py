"""CI check for site metadata.

- Every JSON-LD block in index.html parses.
- sitemap.xml is well-formed and lists only heirloomhealth.com URLs.
- robots.txt points at the sitemap.
- Every absolute https://heirloomhealth.com/... URL in index.html,
  sitemap.xml, robots.txt and llms.txt maps to a file in this repo, so
  links work as soon as the commit is published.
"""
import json
import pathlib
import re
import sys
import xml.dom.minidom

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = "https://heirloomhealth.com/"
errors = []

html = (ROOT / "index.html").read_text()
blocks = re.findall(r'<script type="application/ld\+json">([\s\S]*?)</script>', html)
if not blocks:
    errors.append("index.html has no JSON-LD block")
for i, block in enumerate(blocks, 1):
    try:
        json.loads(block)
    except json.JSONDecodeError as e:
        errors.append(f"JSON-LD block {i} does not parse: {e}")

try:
    doc = xml.dom.minidom.parse(str(ROOT / "sitemap.xml"))
    for loc in doc.getElementsByTagName("loc"):
        url = loc.firstChild.nodeValue.strip()
        if not url.startswith(SITE):
            errors.append(f"sitemap.xml lists a URL outside the site: {url}")
except Exception as e:  # noqa: BLE001
    errors.append(f"sitemap.xml is not well-formed: {e}")

if f"Sitemap: {SITE}sitemap.xml" not in (ROOT / "robots.txt").read_text():
    errors.append("robots.txt does not point at the sitemap")

for name in ("index.html", "sitemap.xml", "robots.txt", "llms.txt"):
    text = (ROOT / name).read_text()
    for url in sorted(set(re.findall(r'https://heirloomhealth\.com/[^\s"\'<>)\]]*', text))):
        path = url[len(SITE):].split("#")[0].split("?")[0]
        target = ROOT / (path or "index.html")
        if target.is_dir():
            target = target / "index.html"
        if not target.is_file():
            errors.append(f"{name}: {url} has no matching file ({target.relative_to(ROOT)})")

for e in errors:
    print(f"::error::{e}")
if errors:
    sys.exit(1)
print(f"Site metadata OK ({len(blocks)} JSON-LD block(s)).")

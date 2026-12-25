# -*- coding: utf-8 -*-
"""Builds every page of the Marwar Trading Company site into ../site.
Run:  python3 build.py
"""
import os, sys, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

import page_home, page_other, page_legal, page_brands
from common import SITE_URL, DOMAIN, UPDATED

pages = {
    "index.html":   page_home.build(),
    "parts.html":   page_other.parts(),
    "about.html":   page_other.about(),
    "contact.html": page_other.contact(),
    "terms.html":   page_legal.terms(),
    "privacy.html": page_legal.privacy(),
    "404.html":     page_other.notfound(),
}
pages.update(page_brands.build_all())

# remove brand pages that no longer exist
for old in glob.glob(os.path.join(SITE, "brand-*.html")):
    if os.path.basename(old) not in pages:
        os.remove(old); print("removed", os.path.basename(old))

def url_for(name):
    return SITE_URL + ("" if name == "index.html" else name)

for name, html in pages.items():
    if name != "404.html":
        u = url_for(name)
        html = html.replace("</head>", '<link rel="canonical" href="%s">\n<meta property="og:url" content="%s">\n</head>' % (u, u), 1)
    with open(os.path.join(SITE, name), "w", encoding="utf-8") as f:
        f.write(html)

# domain, crawler and sitemap files
def write(name, text):
    with open(os.path.join(SITE, name), "w", encoding="utf-8") as f:
        f.write(text)
write("CNAME", DOMAIN)  # no trailing newline, matches the file GitHub writes
write(".nojekyll", "")
write("robots.txt", "User-agent: *\nAllow: /\n\nSitemap: %ssitemap.xml\n" % SITE_URL)
order = ["index.html", "parts.html", "brands.html", "about.html", "contact.html", "terms.html", "privacy.html"]
names = order + sorted(n for n in pages if n.startswith("brand-"))
write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
      + "".join("  <url><loc>%s</loc><lastmod>2026-12-25</lastmod></url>\n" % url_for(n) for n in names) + "</urlset>\n")
print("wrote %d pages" % len(pages))

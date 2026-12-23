# -*- coding: utf-8 -*-
"""Builds every page of the Marwar Trading Company site into ../site.
Run:  python3 build.py
"""
import os, sys, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

import page_home, page_other, page_legal, page_brands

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

for name, html in pages.items():
    with open(os.path.join(SITE, name), "w", encoding="utf-8") as f:
        f.write(html)
print("wrote %d pages" % len(pages))

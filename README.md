# Marwar Trading Company

Website for Marwar Trading Company, a wholesale and retail automobile spare parts business in Jodhpur, Rajasthan. A fast static site with no framework, generated from shared templates by a small Python build script and hosted on GitHub Pages.

**Live:** https://marwartrading.com

## Overview

The site presents the firm's parts range, the 50 brands it stocks, how ordering works, and how to reach it. Every page shares one header, footer and stylesheet, produced by the build script, so a change to the phone number, navigation or footer is made once and applied to all 58 pages.

## Features

- Responsive layout from phone to desktop, with a mobile menu and keyboard support
- Brands directory: a filterable wall of 50 brands, each with its own page
- Parts catalogue by vehicle segment, makes covered, and a four-step ordering guide
- Enquiry form that composes a WhatsApp or email message in the visitor's own app, so no form backend or data storage is needed
- Store map that loads from Google Maps only when the visitor asks for it
- Terms and conditions of sale written for Indian law (GST, e-way bills, Sale of Goods, Consumer Protection Act 2019) and a privacy policy aligned with the Digital Personal Data Protection Act 2023
- Structured data (schema.org `AutoPartsStore`), Open Graph tags and a custom 404 page
- Native page transitions, scroll reveals and hover feedback, all disabled for visitors who prefer reduced motion
- Accessible focus states, skip link and 44px minimum tap targets

## Tech

- HTML5 and CSS3, no framework
- Vanilla JavaScript for the menu, brand filter, enquiry composer and map loader
- Python 3 build script (standard library only) that generates every page
- Saira and Saira Condensed via Google Fonts
- Photography from Unsplash, served from the Unsplash CDN with responsive `srcset`
- Hosted on GitHub Pages

## Structure

```
.
├── build/
│   ├── build.py          Generates every page into the repository root
│   ├── common.py         Shared head, header, footer, icons, photos and contact details
│   ├── page_home.py      Home page
│   ├── page_other.py     Parts, About, Contact and 404
│   ├── page_legal.py     Terms and Privacy
│   ├── page_brands.py    Brands directory and brand pages
│   └── brands_data.py    The 50 brands, their categories and descriptions
├── index.html            Generated pages (do not edit by hand)
├── parts.html
├── brands.html
├── brand-*.html          50 brand pages
├── about.html
├── contact.html
├── terms.html
├── privacy.html
├── 404.html
├── styles.css            Shared stylesheet
├── script.js             Menu, filter, enquiry composer, map loader, motion
├── favicon.svg
└── apple-touch-icon.png
```

## Building

Edit the files in `build/`, then regenerate the site:

```
python3 build/build.py
```

The script rewrites the HTML pages in the repository root. The domain, canonical URLs, `sitemap.xml`, `robots.txt` and `CNAME` all come from `DOMAIN` and `SITE_URL` in `build/common.py`.

To preview locally, serve the folder with any static server:

```
python3 -m http.server
```

Then open `http://localhost:8000`.

## Deployment

The site is served from the `main` branch via GitHub Pages (Settings > Pages > Deploy from a branch, `main` / root). Every push to `main` republishes the live site.

## Credits

Photographs are used under the [Unsplash License](https://unsplash.com/license). The full list of photographers is on the Terms page under "Images and photo credits".

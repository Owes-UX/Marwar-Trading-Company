# Marwar Trading Company

Website for Marwar Trading Company, a wholesale and retail automobile spare parts business in Jodhpur, Rajasthan. Built as a fast static site with no framework and no build step, hosted on GitHub Pages.

**Live:** https://owes-ux.github.io/Marwar-Trading-Company/

## Overview

A static site presenting the firm's parts range, the brands it stocks, and its contact and enquiry options. Styling is a single hand-written stylesheet with no external UI libraries, so the site loads instantly and stays simple to maintain.

## Features

- Responsive layout with a mobile navigation menu, from phone to desktop
- Brands directory: a filterable wall of 49 stocked brands, each with its own detail page
- Parts catalogue organised by vehicle system
- WhatsApp, call and email enquiry actions throughout
- Accessible focus states and 44px minimum tap targets
- Privacy policy and terms pages
- Custom SVG favicon and Apple touch icon

## Tech

- HTML5 and CSS3, hand-written, no framework or build step
- Vanilla JavaScript for the mobile menu and brand filtering
- Saira and Saira Condensed via Google Fonts
- Hosted on GitHub Pages

## Structure

```
.
├── index.html          Home
├── parts.html          Parts catalogue
├── brands.html         Brands directory (filterable)
├── brand-*.html        49 individual brand pages
├── about.html          About the firm
├── contact.html        Contact and enquiry form
├── privacy.html        Privacy policy
├── terms.html          Terms and conditions
├── styles.css          Shared stylesheet
├── script.js           Mobile menu toggle
├── favicon.svg         Browser tab icon
└── apple-touch-icon.png
```

All internal links are relative, so the site runs unchanged on the GitHub Pages URL or on a custom domain.

## Local development

No tooling required. Clone the repository and serve the folder with any static server:

```
python3 -m http.server
```

Then open `http://localhost:8000`.

## Deployment

The site is served from the `main` branch via GitHub Pages (Settings > Pages > Deploy from a branch, `main` / root). Every push to `main` republishes the live site.

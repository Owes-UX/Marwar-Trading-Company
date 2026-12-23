# -*- coding: utf-8 -*-
import re
from common import *
from brands_data import BRANDS

CATS = [("braking", "Braking"), ("clutch", "Clutch"), ("suspension", "Suspension and steering"), ("engine", "Engine and filtration"),
        ("bearings", "Bearings"), ("belts", "Belts and cables"), ("electrical", "Electrical"), ("cooling", "Cooling"), ("other", "Other")]
CATNAME = dict(CATS)
CATSHORT = {"braking": "Braking", "clutch": "Clutch", "suspension": "Suspension", "engine": "Engine", "bearings": "Bearings",
            "belts": "Belts", "electrical": "Electrical", "cooling": "Cooling", "other": "Other"}
CATFALL = {"braking": "braking components including discs, pads, shoes, cylinders, valves and kits",
           "clutch": "clutch plates, pressure plates, release bearings and clutch kits",
           "suspension": "shock absorbers, springs, bushes, and steering and suspension parts",
           "engine": "engine components, filters, gaskets and related parts",
           "bearings": "automotive bearings and related components",
           "belts": "belts, tensioners, cables and power-transmission parts",
           "electrical": "electrical, lighting and ignition components",
           "cooling": "radiators, fan assemblies and cooling components",
           "other": "automobile spare parts"}

def slug(n):
    return re.sub(r"[^a-z0-9]+", "-", n.lower().replace("&", "and")).strip("-")

B = [{"name": n, "cat": c, "auth": a, "desc": d, "slug": slug(n)} for n, c, _dom, a, d in BRANDS]

def wall():
    h = head("Brands we carry", "The %d automobile parts brands stocked by Marwar Trading Company, Jodhpur, including TVS, ZIP and QH Talbros (authorized dealer), Bosch, LUK, Valeo, WABCO, ZF, Gates and Mahle." % len(B), og_key="brake")
    h += header("brands") + '<main id="main">\n'
    h += page_head("Brands we carry", "The %d brands we stock across braking, clutch, suspension, engine, filtration and more. We are an authorized dealer for TVS, ZIP and QH Talbros. Select a brand for details and to send an enquiry." % len(B),
                   "Brands", photo="brake", pos="30% 50%")
    present = [c for c, _ in CATS if any(b["cat"] == c for b in B)]
    chips = '<button class="bchip active" type="button" data-filter="all" aria-pressed="true">All</button>\n'
    chips += "".join('      <button class="bchip" type="button" data-filter="%s" aria-pressed="false">%s</button>\n' % (c, CATNAME[c]) for c in present)
    cards = ""
    for b in B:
        badge = '<span class="authdot">Authorized</span>' if b["auth"] else ''
        cards += ('      <a class="bcard" href="brand-%s.html" data-cat="%s">\n        <span class="blogo"><span class="btile">%s</span></span>\n'
                  '        <span class="bmeta"><span class="bc">%s</span>%s</span>\n      </a>\n') % (b["slug"], b["cat"], b["name"], CATSHORT[b["cat"]], badge)
    h += ('<section>\n  <div class="wrap">\n    <div class="bfilter" role="group" aria-label="Filter brands by category">\n      ' + chips + '    </div>\n'
          '    <p class="bcount" id="bcount" aria-live="polite">Showing %d brands</p>\n' % len(B) +
          '    <div class="bgrid">\n' + cards + '    </div>\n'
          '    <p class="auth-note">' + AUTH_BADGE + ' TVS, ZIP and QH Talbros. Other brands are stocked, not represented. Brand names belong to their owners.</p>\n'
          '  </div>\n</section>\n')
    h += '<section class="tint">\n  <div class="wrap">\n' + strip("Looking for a brand not listed?", "Ask us. Stock changes often, and we can source many parts on order.") + '  </div>\n</section>\n'
    h += '</main>\n' + footer()
    return h

MAKES = "We cover the common Indian truck, bus, car and SUV makes, including Tata, Ashok Leyland, Mahindra, Maruti Suzuki, Hyundai, Toyota and Honda."

def brand_page(b):
    phrase = b["desc"] or CATFALL[b["cat"]]
    status = "Authorized dealer" if b["auth"] else "Stocked brand"
    h = head("%s parts in Jodhpur" % b["name"],
             "%s automobile parts stocked and supplied by Marwar Trading Company, Jodhpur. Wholesale and retail, GST invoice on every order, pan-India dispatch." % b["name"], og_key="brake")
    h += header("brands") + '<main id="main">\n'
    badge = ('<div style="margin-top:16px">' + AUTH_BADGE + '</div>\n') if b["auth"] else ''
    h += ('<div class="page-head plain">\n  <div class="wrap">\n'
          '    <div class="crumb"><a href="index.html">Home</a><span aria-hidden="true">/</span><a href="brands.html">Brands</a><span aria-hidden="true">/</span>' + b["name"] + '</div>\n'
          '    <div class="brandhead">\n      <span class="bmark"><span class="btile">' + b["name"] + '</span></span>\n'
          '      <div>\n        <h1>' + b["name"] + '</h1>\n        <p>' + b["name"] + ' parts, stocked and supplied from Jodhpur.</p>\n      </div>\n    </div>\n'
          '    ' + badge + '  </div>\n</div>\n')
    auth_line = (" We are an authorized " + b["name"] + " dealer.") if b["auth"] else ""
    h += ('<section>\n  <div class="wrap brand-body">\n    <div class="prose">\n'
          '      <h2>' + b["name"] + ' parts at Marwar Trading Company</h2>\n'
          '      <p>We stock ' + b["name"] + ' ' + phrase + '. We supply them wholesale and retail from our office and store in Jodhpur, with a GST invoice on every order and dispatch across India.' + auth_line + '</p>\n'
          '      <h2>Vehicles we cover</h2>\n'
          '      <p>' + MAKES + ' Tell us the make, model and year and we will match the part.</p>\n'
          '      <h2>How to order</h2>\n'
          '      <p>Send the part name or number, or your vehicle details, on WhatsApp or by phone. We will confirm stock and price. New buyers pay in advance; regular dealers order on agreed credit terms. See our <a href="terms.html">terms of sale</a>.</p>\n'
          '      <p><a href="brands.html">Back to all brands</a></p>\n'
          '    </div>\n'
          '    <aside class="plate">\n      <h3>' + b["name"] + '</h3>\n      <p>At Marwar Trading Company</p>\n      <dl>\n'
          '        <div class="row"><dt>Category</dt><dd>' + CATNAME[b["cat"]] + '</dd></div>\n'
          '        <div class="row"><dt>Status</dt><dd>' + status + '</dd></div>\n'
          '        <div class="row"><dt>Invoice</dt><dd>GST invoice on every order</dd></div>\n'
          '        <div class="row"><dt>Dispatch</dt><dd>Pan-India, courier or bus</dd></div>\n'
          '        <div class="row"><dt>Price</dt><dd>On enquiry</dd></div>\n'
          '      </dl>\n    </aside>\n  </div>\n</section>\n')
    h += ('<section class="tint">\n  <div class="wrap">\n'
          + strip("Need " + b["name"] + " parts?", "Send the part name or your vehicle details and we will check stock and price.") .replace(wa(), wa("Hello Marwar Trading Company, I need " + b["name"] + " parts.")) +
          '  </div>\n</section>\n')
    h += '</main>\n' + footer()
    return h

def build_all():
    out = {"brands.html": wall()}
    for b in B:
        out["brand-%s.html" % b["slug"]] = brand_page(b)
    return out

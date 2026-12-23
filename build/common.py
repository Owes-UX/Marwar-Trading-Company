# -*- coding: utf-8 -*-
"""Shared pieces for the Marwar Trading Company site build."""
import json, urllib.parse

# When the custom domain is live, change SITE_URL to it and BASE_PATH to "/".
SITE_URL = "https://owes-ux.github.io/Marwar-Trading-Company/"
BASE_PATH = "/Marwar-Trading-Company/"
PHONE = "+91 99289 46786"
TEL = "tel:+919928946786"
WA = "https://wa.me/919928946786"
EMAIL = "marwartradingcompany@aol.com"
GSTIN = "08AAWPH6651E1ZD"
HINDI = "\u092e\u093e\u0930\u0935\u093e\u0921\u093c \u091f\u094d\u0930\u0947\u0921\u093f\u0902\u0917 \u0915\u092e\u094d\u092a\u0928\u0940"
STORE_MAP = "https://maps.app.goo.gl/JrNqwB4m3ntbDbzn7"
STORE_EMBED = ("https://maps.google.com/maps?q=" + urllib.parse.quote("MARWAR TRADING COMPANY, Near Tempo Stand, Kabir Nagar, Jodhpur")
               + "&ll=26.298762,72.994828&z=16&output=embed")
UPDATED = "23 December 2026"

def wa(text="Hello Marwar Trading Company, I have a parts enquiry."):
    return WA + "?text=" + urllib.parse.quote(text)

# ---------------- photography (all free under the Unsplash License) ----------------
PH = {
  "parts_wall":   ("photo-1759419281480-bacc913c9606", "engin akyurt",      "-ShTRctVXlk",  "Used exhaust and catalytic converter parts on a garage wall"),
  "goods_truck":  ("photo-1653106587625-e27944832833", "Ronald Ezekiel",    "nweJJ3DKwnw",  "Painted goods truck on a highway"),
  "truck_road":   ("photo-1485575301924-6891ef935dcd", "Seb Creativo",      "3jG-UM8IZ40",  "Truck with headlights on, on a mountain road at dusk"),
  "suspension":   ("photo-1769218403508-90c67335aab5", "Zoshua Colah",      "02f--k314tE",  "Suspension, CV axle and steering parts, Powai, Mumbai"),
  "mechanic":     ("photo-1767339736147-676bd47eddb6", "Zoshua Colah",      "AB9JRtEqSQQ",  "Mechanic stripping engine parts, Chor Bazaar, Mumbai"),
  "engine_shelf": ("photo-1702146713882-2579afb0bfba", "Tahamie Farooqui",  "wbTSsGuz2Q8",  "Engine and car parts on a workshop shelf"),
  "brake":        ("photo-1613214150384-14921ff659b2", "Benjamin Brunner",  "al01Ad0f_KI",  "Brake disc and caliper"),
  "blue_city":    ("photo-1686825780583-8be7c349a4b4", "Abhinav Tripathi",  "3FeeAbwIO2o",  "The blue city, Jodhpur"),
  "fort_gold":    ("photo-1569096610945-1a094be04c74", "Yash Raut",         "gaBGuYY0xKg",  "Mehrangarh Fort at golden hour, Jodhpur"),
  "fort_day":     ("photo-1787073898357-8f01e4264d29", "Gautam Prajapat",   "hGleptIaomk",  "Mehrangarh Fort above Jodhpur"),
}
def _u(pid, w, q=68):
    return "https://images.unsplash.com/%s?auto=format&fit=crop&w=%d&q=%d" % (pid, w, q)

def img(key, alt, sizes="100vw", widths=(640, 960, 1400, 2000), eager=False, style=""):
    pid = PH[key][0]
    srcset = ", ".join("%s %dw" % (_u(pid, w), w) for w in widths)
    mid = widths[len(widths)//2]
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    st = (' style="%s"' % style) if style else ""
    return ('<img src="%s" srcset="%s" sizes="%s" alt="%s" %s decoding="async"%s>'
            % (_u(pid, mid).replace("&", "&amp;"), srcset.replace("&", "&amp;"), sizes, alt, load, st))

def og_image(key):
    return _u(PH[key][0], 1200, 70)

# ---------------- icons (hand-drawn line icons, not emoji) ----------------
_P = {
 "wa":      '<path d="M4 17.5V7a2 2 0 0 1 2-2h12a2 2 0 0 1 2 2v7a2 2 0 0 1-2 2H8l-4 3z"/>',
 "menu":    '<path d="M4 7h16M4 12h16M4 17h16"/>',
 "phone":   '<path d="M5 4h3.2l1.6 4-2 1.3a11 11 0 0 0 5 5l1.3-2 4 1.6V17a2 2 0 0 1-2 2A15 15 0 0 1 3 6a2 2 0 0 1 2-2z"/>',
 "clock":   '<circle cx="12" cy="12" r="8.5"/><path d="M12 7.3V12l3.3 2"/>',
 "pin":     '<path d="M12 21s7-5.5 7-11a7 7 0 1 0-14 0c0 5.5 7 11 7 11z"/><circle cx="12" cy="10" r="2.5"/>',
 "mail":    '<rect x="3" y="5" width="18" height="14" rx="1.5"/><path d="M3.5 6l8.5 7 8.5-7"/>',
 "card":    '<rect x="3" y="6" width="18" height="12" rx="1.5"/><path d="M3 10h18M6.5 14.5h4"/>',
 "lang":    '<path d="M4 5h9M8.5 3v2M6 5c.8 3.6 3 6.4 6 8M11 5c-.8 3.6-3 6.4-6 8"/><path d="M13 21l4-9 4 9M14.5 18h5"/>',
 "doc":     '<path d="M7 3h7l4 4v14H7z"/><path d="M14 3v4h4"/><path d="M9.5 12h6M9.5 15h6M9.5 18h4"/>',
 "shield":  '<path d="M12 3l7 2.5v5c0 4.4-3 7.4-7 8.9-4-1.5-7-4.5-7-8.9v-5z"/><path d="M9 12l2 2 4-4"/>',
 "truck":   '<path d="M2.5 15.5V7h10v8.5"/><path d="M12.5 10h4l3 3v2.5h-7z"/><circle cx="6" cy="17.5" r="1.8"/><circle cx="16.5" cy="17.5" r="1.8"/>',
 "car":     '<path d="M3 14l1.6-4A2 2 0 0 1 6.5 8.7h7.9a2 2 0 0 1 1.7 1l2 3.3"/><path d="M3 14h16v2.6H3z"/><circle cx="7" cy="17" r="1.8"/><circle cx="15" cy="17" r="1.8"/>',
 "layers":  '<path d="M12 3l8 4-8 4-8-4z"/><path d="M4 11l8 4 8-4M4 15l8 4 8-4"/>',
 "mech":    '<circle cx="12" cy="12" r="3.2"/><path d="M12 2.6v2.3M12 19.1v2.3M4.4 7.2l2 1.1M17.6 15.7l2 1.1M4.4 16.8l2-1.1M17.6 8.3l2-1.1"/>',
 "brake":   '<circle cx="12" cy="12" r="8.4"/><circle cx="12" cy="12" r="3"/><circle cx="12" cy="5.4" r=".7" fill="currentColor"/><circle cx="12" cy="18.6" r=".7" fill="currentColor"/><circle cx="5.4" cy="12" r=".7" fill="currentColor"/><circle cx="18.6" cy="12" r=".7" fill="currentColor"/>',
 "engine":  '<rect x="8.5" y="3.5" width="7" height="8" rx="1"/><path d="M12 11.5v3"/><rect x="7" y="14.5" width="10" height="6" rx="1"/>',
 "spring":  '<path d="M9 3.5h6M9 20.5h6M10 4c6 1.3 6 3 0 4.3s-6 3 0 4.3 6 3 0 4.3"/>',
 "clutch":  '<circle cx="12" cy="12" r="8.4"/><circle cx="12" cy="12" r="2.1"/><path d="M12 3.6v4M12 16.4v4M3.6 12h4M16.4 12h4"/>',
 "air":     '<path d="M8 5h8M8 19h8M8 5v14M16 5v14M8 8.5h8M8 12h8M8 15.5h8"/>',
}
def icon(name, sw="1.6", cls=""):
    c = (' class="%s"' % cls) if cls else ""
    return ('<svg%s viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="%s" '
            'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">%s</svg>' % (c, sw, _P[name]))

CAR = ('<svg class="car" width="20" height="9" viewBox="0 0 120 56" aria-hidden="true">'
 '<path d="M12 44 L12 34 Q12 28 20 27 L40 27 L49 15 Q51 13 55 13 L74 13 Q79 13 82 17 L90 27 L104 29 Q110 30 110 36 L110 44 Z" fill="#143257"/>'
 '<circle cx="36" cy="45" r="9" fill="#143257"/><circle cx="86" cy="45" r="9" fill="#143257"/>'
 '<circle cx="36" cy="45" r="3.4" fill="#fff"/><circle cx="86" cy="45" r="3.4" fill="#fff"/></svg>')

AUTH_BADGE = '<span class="auth-badge">' + icon("shield", "1.8").replace("<svg", '<svg width="14" height="14"', 1) + 'Authorized dealer</span>'

# ---------------- head / header / footer ----------------
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">\n'
 '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
 '<link rel="preconnect" href="https://images.unsplash.com">\n'
 '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Saira+Condensed:wght@500;600;700&amp;family=Saira:wght@400;500;600;700&amp;display=swap">\n')

def head(title, desc, og_key="parts_wall", extra=""):
    t = title if "Marwar Trading Company" in title else title + " | Marwar Trading Company"
    return ('<!doctype html>\n<html lang="en-IN">\n<head>\n<meta charset="utf-8">\n'
     '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
     '<meta name="robots" content="noindex">\n'
     '<title>' + t + '</title>\n'
     '<meta name="description" content="' + desc + '">\n'
     '<meta name="theme-color" content="#0F2742">\n'
     '<meta property="og:type" content="website">\n'
     '<meta property="og:site_name" content="Marwar Trading Company">\n'
     '<meta property="og:locale" content="en_IN">\n'
     '<meta property="og:title" content="' + t + '">\n'
     '<meta property="og:description" content="' + desc + '">\n'
     '<meta property="og:image" content="' + og_image(og_key).replace("&", "&amp;") + '">\n'
     '<meta name="twitter:card" content="summary_large_image">\n'
     '<link rel="icon" href="favicon.svg" type="image/svg+xml">\n'
     '<link rel="apple-touch-icon" href="apple-touch-icon.png">\n'
     + FONTS +
     '<link rel="stylesheet" href="styles.css">\n' + extra + '</head>\n<body>\n')

NAV = [("index.html", "Home", "home"), ("parts.html", "Parts", "parts"), ("brands.html", "Brands", "brands"),
       ("about.html", "About", "about"), ("contact.html", "Contact", "contact")]

def header(active=""):
    links = "\n".join('      <a class="navlink%s" href="%s"%s>%s</a>' % (" active" if k == active else "", h,
                      ' aria-current="page"' if k == active else "", n) for h, n, k in NAV)
    mlinks = "\n".join('    <a href="%s"%s>%s</a>' % (h, ' class="active" aria-current="page"' if k == active else "", n) for h, n, k in NAV)
    return ('<a class="skip" href="#main">Skip to content</a>\n'
     '<div class="topbar">\n  <div class="wrap">\n    <div class="group">\n'
     '      <span class="item">' + icon("clock", "1.6") + 'Mon to Sat, 10am to 7pm</span>\n'
     '      <span class="item hide-sm">' + icon("pin", "1.6") + 'Pal Link Road and Kabir Nagar, Jodhpur</span>\n'
     '    </div>\n    <div class="group">\n'
     '      <a class="item" href="' + TEL + '">' + icon("phone", "1.6") + PHONE + '</a>\n'
     '      <span class="gst hide-sm">GSTIN ' + GSTIN + '</span>\n'
     '    </div>\n  </div>\n</div>\n'
     '<header class="site-header" id="siteHeader">\n  <div class="wrap">\n'
     '    <a class="brand" href="index.html" aria-label="Marwar Trading Company, home">\n'
     '      <span class="mark">\n        <span class="name">MARWAR</span>\n'
     '        <span class="rule"><span class="redseg"></span>' + CAR + '</span>\n'
     '        <span class="sub">TRADING COMPANY</span>\n      </span>\n    </a>\n'
     '    <nav class="nav" aria-label="Primary">\n' + links + '\n'
     '      <a class="nav-cta" href="' + wa() + '" target="_blank" rel="noopener">' + icon("wa", "1.7") + 'WhatsApp</a>\n'
     '    </nav>\n'
     '    <button class="nav-toggle" id="navToggle" aria-label="Open menu" aria-expanded="false" aria-controls="mnav">' + icon("menu", "1.8") + '</button>\n'
     '  </div>\n  <nav class="mnav" id="mnav" aria-label="Mobile">\n' + mlinks + '\n'
     '    <a class="nav-cta" href="' + wa() + '" target="_blank" rel="noopener">' + icon("wa", "1.7") + 'WhatsApp enquiry</a>\n'
     '  </nav>\n</header>\n')

def footer():
    return ('<footer class="site-footer">\n  <div class="wrap">\n    <div class="foot-grid">\n'
     '      <div>\n        <div class="fname">MARWAR TRADING COMPANY</div>\n'
     '        <div class="fhindi" lang="hi">' + HINDI + '</div>\n'
     '        <p>Wholesale and retail automobile spare parts in Jodhpur since 2014. Brake, engine, suspension, clutch and mechanical parts for trucks, buses, cars and SUVs.</p>\n'
     '        <div class="reg">Proprietor: Mehboob Husain<br>GSTIN <b>' + GSTIN + '</b></div>\n      </div>\n'
     '      <div>\n        <h4>Pages</h4>\n        <ul>\n'
     + "".join('          <li><a href="%s">%s</a></li>\n' % (h, n) for h, n, k in NAV) +
     '        </ul>\n      </div>\n'
     '      <div>\n        <h4>Contact</h4>\n        <ul>\n'
     '          <li><a href="' + TEL + '">' + PHONE + '</a></li>\n'
     '          <li><a href="' + wa() + '" target="_blank" rel="noopener">WhatsApp enquiry</a></li>\n'
     '          <li><a href="mailto:' + EMAIL + '">' + EMAIL + '</a></li>\n'
     '          <li>Mon to Sat, 10am to 7pm<br>Closed on Sunday</li>\n'
     '        </ul>\n      </div>\n'
     '      <div>\n        <h4>Visit</h4>\n'
     '        <address><b>Main office</b>219 Pal Link Road, Behind Juna Khedapati Mandir, Jodhpur, Rajasthan 342008</address>\n'
     '        <address><b>Store</b>Near Tempo Stand, Kabir Nagar, Jodhpur, Rajasthan 342003</address>\n'
     '      </div>\n    </div>\n'
     '    <div class="foot-bottom">\n'
     '      <span>&copy; 2026 Marwar Trading Company. All rights reserved.</span>\n'
     '      <nav aria-label="Legal"><a href="terms.html">Terms and conditions</a><a href="privacy.html">Privacy policy</a><a href="terms.html#images">Photo credits</a></nav>\n'
     '    </div>\n  </div>\n</footer>\n'
     '<script src="script.js"></script>\n</body>\n</html>\n')

def page_head(title, lede, crumb_name, photo=None, alt="", pos="50% 50%", extra=""):
    bg = ""
    cls = "page-head plain"
    if photo:
        cls = "page-head"
        bg = '  <div class="duo">' + img(photo, "", widths=(960, 1400, 2000, 2600), eager=True, style="object-position:" + pos) + '</div>\n'
    crumb = ('<div class="crumb"><a href="index.html">Home</a><span aria-hidden="true">/</span>' + crumb_name + '</div>') if crumb_name else ""
    return ('<div class="' + cls + '">\n' + bg +
            '  <div class="wrap">\n    ' + crumb + '\n    <h1>' + title + '</h1>\n'
            '    <p>' + lede + '</p>\n' + extra + '  </div>\n</div>\n')

def strip(h, p, primary_text="WhatsApp", secondary=("Call " + PHONE.replace("+91 ", ""), TEL)):
    return ('<div class="strip">\n  <div>\n    <h3>' + h + '</h3>\n    <p>' + p + '</p>\n  </div>\n'
            '  <div class="actions">\n'
            '    <a class="btn btn-red" href="' + wa() + '" target="_blank" rel="noopener">' + icon("wa", "1.7") + primary_text + '</a>\n'
            '    <a class="btn btn-ghost-light" href="' + secondary[1] + '">' + secondary[0] + '</a>\n'
            '  </div>\n</div>\n')

def sec_head(title, p="", side=""):
    pp = ('<p>' + p + '</p>') if p else ""
    sd = ('<div class="side">' + side + '</div>') if side else ""
    return '<div class="sec-head">\n  <div class="t">\n    <h2>' + title + '</h2>\n    ' + pp + '\n  </div>\n  ' + sd + '\n</div>\n'

def jsonld(obj):
    return '<script type="application/ld+json">\n' + json.dumps(obj, ensure_ascii=False, indent=1) + '\n</script>\n'

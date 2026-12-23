# -*- coding: utf-8 -*-
from common import *

def supply_item(ic, title, desc):
    return ('        <li><span class="ico">' + icon(ic) + '</span><div><b>' + title + '</b><span>' + desc + '</span></div></li>\n')

def build():
    ld = {
      "@context": "https://schema.org",
      "@type": "AutoPartsStore",
      "name": "Marwar Trading Company",
      "alternateName": HINDI,
      "description": "Wholesale and retail automobile spare parts in Jodhpur since 2014 for trucks, buses, cars and SUVs.",
      "url": SITE_URL,
      "foundingDate": "2014",
      "telephone": "+91-99289-46786",
      "email": EMAIL,
      "taxID": GSTIN,
      "currenciesAccepted": "INR",
      "paymentAccepted": "UPI, Bank transfer, Cash, Cheque",
      "areaServed": "IN",
      "address": {"@type": "PostalAddress", "streetAddress": "219 Pal Link Road, Behind Juna Khedapati Mandir",
                  "addressLocality": "Jodhpur", "addressRegion": "Rajasthan", "postalCode": "342008", "addressCountry": "IN"},
      "openingHoursSpecification": [{"@type": "OpeningHoursSpecification",
          "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"], "opens": "10:00", "closes": "19:00"}],
      "department": {"@type": "AutoPartsStore", "name": "Marwar Trading Company, Kabir Nagar store",
          "address": {"@type": "PostalAddress", "streetAddress": "Near Tempo Stand, Kabir Nagar", "addressLocality": "Jodhpur",
                      "addressRegion": "Rajasthan", "postalCode": "342003", "addressCountry": "IN"},
          "geo": {"@type": "GeoCoordinates", "latitude": 26.298762, "longitude": 72.994828}, "hasMap": STORE_MAP}
    }
    h = head("Marwar Trading Company | Automobile spare parts in Jodhpur",
             "Wholesale and retail automobile spare parts in Jodhpur since 2014. Brake, engine, suspension, clutch and mechanical parts for trucks, buses, cars and SUVs. GST invoice on every order, pan-India dispatch.",
             og_key="parts_wall", extra=jsonld(ld))
    h += header("home")
    h += '<main id="main">\n'

    # ---- hero ----
    h += ('<section class="hero" aria-labelledby="hero-title">\n'
          '  <div class="duo">' + img("parts_wall", "", widths=(960, 1400, 2000, 2600), eager=True) + '</div>\n'
          '  <div class="wrap hero-grid">\n    <div>\n'
          '      <h1 id="hero-title">Genuine spare parts for trucks, buses, cars and SUVs.</h1>\n'
          '      <p class="lede">Wholesale and retail supply from Jodhpur since 2014. Brake, engine, suspension, clutch and mechanical parts, in original-equipment (OEM) and aftermarket grades, for dealers, workshops, fleet owners and drivers.</p>\n'
          '      <div class="actions">\n'
          '        <a class="btn btn-red" href="' + wa() + '" target="_blank" rel="noopener">' + icon("wa", "1.7") + 'Enquire on WhatsApp</a>\n'
          '        <a class="btn btn-ghost-light" href="parts.html">Browse parts</a>\n'
          '      </div>\n'
          '      <p class="hero-note">Prices on enquiry. We reply within one working hour, Monday to Saturday.</p>\n'
          '    </div>\n'
          '    <figure class="hero-figure">\n      <div class="frame">' + img("goods_truck", "A painted goods truck carrying a full load on a highway", sizes="(max-width:960px) 90vw, 400px", widths=(480, 800, 1200), eager=True) + '</div>\n'
          '      <figcaption>Parts for the commercial and passenger vehicles on Indian roads.</figcaption>\n    </figure>\n'
          '  </div>\n</section>\n')

    # ---- trust bar ----
    h += ('<div class="trustbar" aria-label="Business facts">\n  <div class="wrap">\n    <ul>\n'
          '      <li><span class="k">Established</span><span class="v">2014, Jodhpur</span></li>\n'
          '      <li><span class="k">GST registered</span><span class="v">' + GSTIN + '</span></li>\n'
          '      <li><span class="k">Authorized dealer</span><span class="v">TVS, ZIP, QH Talbros</span></li>\n'
          '      <li><span class="k">Dispatch</span><span class="v">Pan-India, by courier or bus</span></li>\n'
          '    </ul>\n  </div>\n</div>\n')

    # ---- what we supply ----
    h += '<section>\n  <div class="wrap">\n'
    h += sec_head("What we supply", "Parts for commercial and passenger vehicles, kept in stock and dispatched with a GST invoice. Prices are shared on enquiry.",
                  '<a class="textlink" href="parts.html">See the full parts list</a>')
    h += ('    <div class="supply">\n'
          '      <article class="supply-card">\n'
          '        <div class="photo">' + img("suspension", "Underside of a car showing suspension arms, CV axle and steering parts in a workshop", sizes="(max-width:960px) 92vw, 580px", widths=(480, 800, 1200), style="object-position:50% 45%") + '</div>\n'
          '        <div class="head">' + icon("car") + '<h3>Cars and SUVs</h3></div>\n        <ul>\n'
          + supply_item("mech", "Mechanical parts", "Steering, transmission and running-gear components")
          + supply_item("brake", "Brake parts", "Discs, pads, shoes, cylinders and kits")
          + supply_item("engine", "Engine parts", "Pistons, bearings, gaskets and timing components")
          + supply_item("spring", "Suspension parts", "Shock absorbers, springs, bushes and links")
          + supply_item("clutch", "Clutch parts", "Plates, covers, release bearings and kits") +
          '        </ul>\n        <div class="foot">OEM and aftermarket stocked. Tell us the make, model and year.</div>\n'
          '      </article>\n'
          '      <article class="supply-card">\n'
          '        <div class="photo">' + img("truck_road", "A truck with its headlights on, driving along a mountain road at dusk", sizes="(max-width:960px) 92vw, 580px", widths=(480, 800, 1200), style="object-position:50% 60%") + '</div>\n'
          '        <div class="head">' + icon("truck") + '<h3>Trucks and buses</h3></div>\n        <ul>\n'
          + supply_item("brake", "Brake parts", "Air and hydraulic brake components, valves, chambers and kits")
          + supply_item("air", "Air suspension", "Air springs, bellows, levelling valves and mounting parts")
          + supply_item("spring", "Suspension parts", "Leaf and coil springs, shackles, bushes and shock absorbers") +
          '        </ul>\n        <div class="foot">For fleets, transport operators and heavy-vehicle workshops.</div>\n'
          '      </article>\n    </div>\n  </div>\n</section>\n')

    # ---- who we supply (photo band) ----
    aud = [("Parts retailers and dealers", "Wholesale quantities, a GST invoice for your input credit, and credit terms once you are a regular dealer."),
           ("Workshops and mechanics", "The right part for the vehicle on your ramp, matched from its make, model and year."),
           ("Fleet owners and transporters", "Brake, air suspension and suspension parts for trucks and buses, sent anywhere in India."),
           ("Drivers and walk-in buyers", "Retail sales at our Kabir Nagar store, from staff who speak English, Hindi, Urdu and Marwari.")]
    h += ('<section class="band" aria-labelledby="who-title">\n'
          '  <div class="duo">' + img("mechanic", "", widths=(960, 1400, 2000)) + '</div>\n'
          '  <div class="wrap band-grid">\n    <div>\n      <h2 id="who-title">Who we supply</h2>\n'
          '      <p class="intro">Most of our business is wholesale to the trade. Walk-in buyers are just as welcome at the store.</p>\n    </div>\n'
          '    <ul class="audience">\n'
          + "".join('      <li><b>%s</b><span>%s</span></li>\n' % a for a in aud) +
          '    </ul>\n  </div>\n</section>\n')

    # ---- brands preview ----
    mini = [("TVS", "tvs", 1), ("ZIP", "zip", 1), ("QH Talbros", "qh-talbros", 1), ("Bosch", "bosch", 0), ("LUK", "luk", 0), ("Valeo", "valeo", 0),
            ("WABCO", "wabco", 0), ("Knorr-Bremse", "knorr-bremse", 0), ("ZF", "zf", 0), ("Mahle", "mahle", 0), ("Gabriel", "gabriel", 0), ("Lucas TVS", "lucas-tvs", 0)]
    h += '<section class="tint">\n  <div class="wrap">\n'
    h += sec_head("Brands we carry", "50 brands across braking, clutch, suspension, filtration, engine and electrical parts. We are an authorized dealer for TVS, ZIP and QH Talbros.",
                  '<a class="textlink" href="brands.html">See all 50 brands</a>')
    h += ('    <div class="brand-mini">\n'
          + "".join('      <a%s href="brand-%s.html">%s</a>\n' % (' class="auth"' if a else "", s, n) for n, s, a in mini) +
          '    </div>\n'
          '    <p class="auth-note">' + AUTH_BADGE + ' TVS, ZIP and QH Talbros. Other brands are stocked, not represented.</p>\n'
          '  </div>\n</section>\n')

    # ---- why us ----
    feats = [("shield", "Genuine parts", "Branded parts bought through proper distribution channels, not loose copies."),
             ("doc", "GST invoice on every sale", "A proper tax invoice for your records and input tax credit, with your GSTIN on it."),
             ("clock", "In stock, on time", "A wide range kept on the shelf, so the part you need is ready when you ask."),
             ("truck", "Pan-India dispatch", "Sent by courier or bus to any town in India. Delivery charges are extra."),
             ("card", "Credit for regular dealers", "Advance payment for new buyers, and agreed credit terms for regular dealers."),
             ("layers", "Range across makes", "Parts for the Tata, Ashok Leyland, Mahindra, Maruti Suzuki and other makes on the road.")]
    h += '<section>\n  <div class="wrap">\n'
    h += sec_head("Why buyers come to us", "What a dealer, workshop or driver can count on when they order from Marwar Trading Company.")
    h += ('    <div class="features">\n'
          + "".join('      <div class="feature"><span class="ico">%s</span><h3>%s</h3><p>%s</p></div>\n' % (icon(i, "1.5"), t, d) for i, t, d in feats) +
          '    </div>\n  </div>\n</section>\n')

    # ---- how ordering works ----
    h += '<section class="tint">\n  <div class="wrap">\n'
    h += sec_head("How ordering works", "From your first message to dispatch, in four steps.", '<a class="textlink" href="terms.html">Read our terms of sale</a>')
    h += steps_html()
    h += '  </div>\n</section>\n'

    # ---- beyond auto parts ----
    h += ('<section>\n  <div class="wrap split">\n    <div>\n'
          + sec_head("Beyond auto parts", "Automobile spares are our main line. Through the same firm and our associate in the UAE, we also trade bulk commodities for bulk buyers.") +
          '      <ul class="commodity-list">' + "".join("<li>%s</li>" % c for c in ["Scrap", "Bitumen", "Sulfur", "Sugar", "Wheat", "Rice", "Petcoke", "Handicrafts"]) + '</ul>\n'
          '      <p style="margin:22px 0 0;color:var(--steel)">For a commodity enquiry, contact us on the same number.</p>\n'
          '    </div>\n'
          '    <div class="plate">\n      <h3>Marwar Trading FZ LLC</h3>\n      <p>Associate firm in the United Arab Emirates</p>\n      <dl>\n'
          '        <div class="row"><dt>Location</dt><dd>Ras Al Khaimah, UAE</dd></div>\n'
          '        <div class="row"><dt>Address</dt><dd>VUET1084, Compass Building, Al Hulaila Industrial Zone-FZ</dd></div>\n'
          '        <div class="row"><dt>Phone</dt><dd><a href="tel:+97154559225" style="color:#fff">+971 54559225</a></dd></div>\n'
          '      </dl>\n    </div>\n  </div>\n</section>\n')

    # ---- find us ----
    h += '<section class="tint">\n  <div class="wrap">\n'
    h += sec_head("Where to find us", "Our office and store are in Jodhpur. Walk in during business hours to see the stock, or send an enquiry and we will reply within one working hour.")
    h += ('    <div class="find">\n      <div class="stack">\n'
          '        <div class="place">\n          <span class="label">Main office</span>\n          <h3>219 Pal Link Road</h3>\n'
          '          <address>Behind Juna Khedapati Mandir, Pal Link Road,<br>Jodhpur, Rajasthan 342008</address>\n'
          '          <p class="meta">Monday to Saturday, 10am to 7pm</p>\n        </div>\n'
          '        <div class="place">\n          <span class="label">Store</span>\n          <h3>Kabir Nagar</h3>\n'
          '          <address>Near Tempo Stand, Kabir Nagar,<br>Jodhpur, Rajasthan 342003</address>\n'
          '          <a class="maplink" href="' + STORE_MAP + '" target="_blank" rel="noopener">' + icon("pin", "1.7") + 'Open the store in Google Maps</a>\n        </div>\n'
          '      </div>\n'
          '      <figure class="photo" style="margin:0">' + img("blue_city", "Rooftops of the blue city, Jodhpur", sizes="(max-width:960px) 92vw, 580px", widths=(640, 960, 1400)) + '</figure>\n'
          '    </div>\n    <div style="margin-top:28px">\n'
          + strip("Need a part or a quote?", "Send the part name or your vehicle details and we will check stock and price.") +
          '    </div>\n  </div>\n</section>\n')

    h += '</main>\n' + footer()
    return h

def steps_html():
    st = [("Send the details", "Message the part name or number, or the vehicle make, model and year, on WhatsApp or by phone."),
          ("Stock and price", "We check availability and send you the price, with GST shown separately."),
          ("Confirm and pay", "New buyers pay in advance by UPI or bank transfer. Regular dealers order on agreed credit terms."),
          ("Dispatch", "We pack the parts and send them by courier or bus with a GST invoice. Delivery charges are extra.")]
    return ('    <ol class="steps">\n' + "".join('      <li><h3>%s</h3><p>%s</p></li>\n' % s for s in st) + '    </ol>\n')

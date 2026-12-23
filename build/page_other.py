# -*- coding: utf-8 -*-
from common import *
from page_home import steps_html

def table(rows):
    return ('<table class="ptable">\n  <thead><tr><th scope="col">Category</th><th scope="col">What it covers</th></tr></thead>\n  <tbody>\n'
            + "".join('    <tr><td>%s</td><td>%s</td></tr>\n' % r for r in rows) + '  </tbody>\n</table>\n')

# ------------------------------------------------------------------ PARTS
def parts():
    h = head("Parts we supply", "Brake, engine, suspension, clutch and mechanical parts for trucks, buses, cars and SUVs, in OEM and aftermarket grades. Wholesale and retail from Jodhpur with a GST invoice.", og_key="engine_shelf")
    h += header("parts") + '<main id="main">\n'
    h += page_head("Parts we supply", "Brake, engine, suspension, clutch and mechanical parts for trucks, buses, cars and SUVs, in OEM and aftermarket grades. Prices are shared on enquiry.",
                   "Parts", photo="engine_shelf", pos="50% 50%")

    cars = [("Mechanical", "Steering, transmission and running-gear components"),
            ("Brake", "Discs, pads, shoes, wheel cylinders, master cylinders and repair kits"),
            ("Engine", "Pistons, bearings, gaskets, seals and timing components"),
            ("Suspension", "Shock absorbers, coil springs, bushes, ball joints and links"),
            ("Clutch", "Clutch plates, pressure plates, release bearings and kits")]
    trucks = [("Brake", "Air and hydraulic brake components, valves, chambers and kits"),
              ("Air suspension", "Air springs, bellows, levelling valves and mounting parts"),
              ("Suspension", "Leaf springs, coil springs, shackles, bushes and shock absorbers")]

    h += ('<section>\n  <div class="wrap cat-grid">\n'
          '    <figure class="photo" style="margin:0">' + img("brake", "A brake disc and caliper fitted to a car hub", sizes="(max-width:960px) 92vw, 460px", widths=(480, 800, 1200)) + '</figure>\n'
          '    <div>\n' + sec_head("Cars and SUVs", "Parts for the common passenger makes on Indian roads. Share the make, model and year and we will match the part.") + table(cars) + '    </div>\n'
          '  </div>\n</section>\n')
    h += ('<section class="tint">\n  <div class="wrap cat-grid">\n'
          '    <figure class="photo" style="margin:0">' + img("truck_road", "A truck with its headlights on, on a mountain road at dusk", sizes="(max-width:960px) 92vw, 460px", widths=(480, 800, 1200)) + '</figure>\n'
          '    <div>\n' + sec_head("Trucks and buses", "Heavy-vehicle parts for fleets, transport operators and workshops, including air brake and air suspension systems.") + table(trucks) + '    </div>\n'
          '  </div>\n</section>\n')

    makes = [("Tata", "Trucks, buses, cars"), ("Ashok Leyland", "Trucks, buses"), ("Eicher", "Trucks, buses"), ("SML Isuzu", "Trucks, buses"),
             ("Force", "Vans, buses"), ("Mahindra", "SUVs, pickups"), ("Maruti Suzuki", "Cars"), ("Hyundai", "Cars, SUVs"),
             ("Toyota", "Cars, SUVs"), ("Honda", "Cars"), ("Kia", "Cars, SUVs"), ("MG", "Cars, SUVs"), ("Renault", "Cars"),
             ("Nissan", "Cars"), ("Datsun", "Cars"), ("Skoda", "Cars"), ("Volkswagen", "Cars"), ("Ford", "Cars, SUVs"),
             ("Chevrolet", "Cars"), ("Massey Ferguson", "Tractors")]
    h += '<section>\n  <div class="wrap">\n'
    h += sec_head("Makes we cover", "Makes covered by the parts in our current stock. If yours is not listed, ask anyway.")
    h += '    <ul class="makes">\n' + "".join('      <li>%s<span>%s</span></li>\n' % m for m in makes) + '    </ul>\n'
    h += ('    <div class="split" style="margin-top:clamp(48px,6vw,80px)">\n      <div class="prose">\n'
          '        <h2>OEM and aftermarket, explained</h2>\n'
          '        <p><b>OEM</b> (original equipment manufacturer) parts are made by, or for, the company that built your vehicle, to the same specification as the part it left the factory with. <b>Aftermarket</b> parts are made by other established brands to fit the same vehicles, usually at a lower price.</p>\n'
          '        <p>We stock both. Tell us which you prefer, or ask us what makes sense for the vehicle and the budget.</p>\n'
          '      </div>\n'
          '      <div class="plate">\n        <h3>Before you order</h3>\n        <p>The details that help us send the right part the first time.</p>\n        <dl>\n'
          '          <div class="row"><dt>Vehicle</dt><dd>Make, model, year and variant</dd></div>\n'
          '          <div class="row"><dt>Part</dt><dd>Part name or number, or a photo of the old part</dd></div>\n'
          '          <div class="row"><dt>Invoice</dt><dd>Your GSTIN and billing address</dd></div>\n'
          '          <div class="row"><dt>Delivery</dt><dd>Town, pin code and preferred transport</dd></div>\n'
          '        </dl>\n      </div>\n    </div>\n'
          '  </div>\n</section>\n')

    h += '<section class="tint">\n  <div class="wrap">\n'
    h += sec_head("How ordering works", "From your first message to dispatch, in four steps.", '<a class="textlink" href="terms.html">Read our terms of sale</a>')
    h += steps_html()
    h += ('    <p class="note-box">Brake, steering and suspension parts are safety parts. Have them fitted by a qualified mechanic. Parts carry the manufacturer\'s warranty against manufacturing defects only. '
          'See <a href="terms.html#warranty">warranty</a> and <a href="terms.html#returns">returns</a> in our terms.</p>\n')
    h += '  </div>\n</section>\n'

    h += '<section>\n  <div class="wrap">\n' + strip("Looking for a specific part?", "Send the part number, a photo of the old part, or your vehicle details. We will check stock and price.") + '  </div>\n</section>\n'
    h += '</main>\n' + footer()
    return h

# ------------------------------------------------------------------ ABOUT
def about():
    h = head("About us", "Marwar Trading Company is an automobile spare parts business in Jodhpur, Rajasthan, run by proprietor Mehboob Husain since 2014. Wholesale and retail, GST registered.", og_key="blue_city")
    h += header("about") + '<main id="main">\n'
    h += page_head("About Marwar Trading Company", "An automobile spare parts business in Jodhpur, Rajasthan, supplying the trade and retail buyers since 2014.",
                   "About", photo="blue_city", pos="50% 40%")
    h += ('<section>\n  <div class="wrap about-grid">\n    <div class="prose">\n'
          '      <p class="lead-p">Marwar Trading Company is an automobile spare parts business based in Jodhpur, Rajasthan, run by its proprietor, Mr. Mehboob Husain, since 2014. We supply parts wholesale and retail from our office on Pal Link Road and our store at Kabir Nagar.</p>\n'
          '      <h2>What we do</h2>\n'
          '      <p>We stock brake, engine, suspension, clutch and mechanical parts for trucks, buses, cars and SUVs, in both OEM and aftermarket grades. We are an authorized dealer for TVS, ZIP and QH Talbros, and stock around 50 brands in all, including Bosch, LUK, Valeo, Rane, WABCO, Knorr-Bremse, ZF, Mahle and Monroe.</p>\n'
          '      <h2>Who we serve</h2>\n'
          '      <p>Most of our business is wholesale supply to parts retailers and dealers. We also supply workshops, mechanics and fleet operators, and sell to walk-in customers at the store. Buyers are welcome to visit and see the stock in person.</p>\n'
          '      <h2>How we work</h2>\n'
          '      <p>We keep a wide range in stock so parts are available when they are needed, and we give a proper GST invoice on every sale. New buyers order on advance payment; regular dealers can order on agreed credit terms. We dispatch across India by courier or bus, with delivery charges billed separately.</p>\n'
          '      <h2>Languages</h2>\n'
          '      <p>Deal with us in the language you are comfortable with.</p>\n'
          '      <ul class="langs"><li>English</li><li>Hindi</li><li>Urdu</li><li>Marwari</li></ul>\n'
          '      <h2>Beyond auto parts</h2>\n'
          '      <p>Automobile spares are our main line. Through the same firm we also trade bulk commodities, including scrap, bitumen, sulfur, sugar, wheat, rice, petcoke and handicrafts. Our associate firm, Marwar Trading FZ LLC, is based in Ras Al Khaimah in the United Arab Emirates.</p>\n'
          '    </div>\n'
          '    <aside>\n      <div class="plate">\n        <h3>At a glance</h3>\n        <p>The firm, in brief.</p>\n        <dl>\n'
          '          <div class="row"><dt>Established</dt><dd>2014</dd></div>\n'
          '          <div class="row"><dt>Based in</dt><dd>Jodhpur, Rajasthan</dd></div>\n'
          '          <div class="row"><dt>Proprietor</dt><dd>Mehboob Husain</dd></div>\n'
          '          <div class="row"><dt>Firm type</dt><dd>Sole proprietorship</dd></div>\n'
          '          <div class="row"><dt>GSTIN</dt><dd>' + GSTIN + '</dd></div>\n'
          '          <div class="row"><dt>Main line</dt><dd>Automobile spare parts</dd></div>\n'
          '          <div class="row"><dt>Authorized dealer</dt><dd>TVS, ZIP, QH Talbros</dd></div>\n'
          '          <div class="row"><dt>Associate firm</dt><dd>Marwar Trading FZ LLC, UAE</dd></div>\n'
          '        </dl>\n      </div>\n'
          '      <a class="btn btn-red" href="contact.html" style="margin-top:16px;width:100%">Get in touch</a>\n'
          '    </aside>\n  </div>\n</section>\n')
    h += ('<section style="padding-top:0">\n  <div class="wrap">\n'
          '    <figure class="wide-photo" style="margin:0">' + img("fort_gold", "Mehrangarh Fort above Jodhpur at golden hour", widths=(960, 1400, 2000, 2400)) + '<figcaption>Based in Jodhpur since 2014</figcaption></figure>\n'
          '    <div style="margin-top:28px">' + strip("Visit us or send an enquiry", "Office on Pal Link Road, store at Kabir Nagar. Monday to Saturday, 10am to 7pm.") + '</div>\n'
          '  </div>\n</section>\n')
    h += '</main>\n' + footer()
    return h

# ------------------------------------------------------------------ CONTACT
def contact():
    h = head("Contact", "Call or WhatsApp +91 99289 46786, email, or visit Marwar Trading Company at Pal Link Road and Kabir Nagar, Jodhpur. Monday to Saturday, 10am to 7pm.", og_key="fort_day")
    h += header("contact") + '<main id="main">\n'
    h += page_head("Contact us", "Call, message us on WhatsApp, or visit us in Jodhpur. We reply within one working hour, Monday to Saturday.",
                   "Contact", photo="fort_day", pos="50% 60%")

    def li(ic, k, v):
        return '        <li><span class="ico">' + icon(ic, "1.6") + '</span><div><div class="k">' + k + '</div><div class="v">' + v + '</div></div></li>\n'
    h += ('<section>\n  <div class="wrap contact-grid">\n    <div>\n      <ul class="info-list">\n'
          + li("phone", "Phone and WhatsApp", '<a href="' + TEL + '">' + PHONE + '</a><small>Mehboob Husain, Proprietor</small>')
          + li("mail", "Email", '<a href="mailto:' + EMAIL + '">' + EMAIL + '</a>')
          + li("clock", "Business hours", 'Monday to Saturday, 10am to 7pm<small>Closed on Sunday</small>')
          + li("card", "Payment accepted", 'UPI, bank transfer, cash and cheque<small>Bank details are shared only from our official number or email</small>')
          + li("lang", "Languages", 'English, Hindi, Urdu and Marwari')
          + li("doc", "GST registration", 'GSTIN ' + GSTIN + '<small>Registered in Rajasthan</small>') +
          '      </ul>\n'
          '      <div style="margin-top:28px">' + strip("Fastest reply", "Send a WhatsApp message with the part or vehicle details.", "WhatsApp us", ("Call now", TEL)) + '</div>\n'
          '    </div>\n')
    h += ('    <form class="form" id="enquiryForm" novalidate>\n'
          '      <h2>Send an enquiry</h2>\n'
          '      <p class="sub">This opens WhatsApp or your email app with your message ready. Nothing is sent until you press send there.</p>\n'
          '      <div class="row2">\n'
          '        <div class="field"><label for="f-name">Your name</label><input id="f-name" name="name" type="text" autocomplete="name" required></div>\n'
          '        <div class="field"><label for="f-phone">Phone <span class="opt">(optional)</span></label><input id="f-phone" name="phone" type="tel" autocomplete="tel" inputmode="tel"></div>\n'
          '      </div>\n      <div class="row2">\n'
          '        <div class="field"><label for="f-type">I am a</label><select id="f-type" name="type">'
          '<option>Parts dealer or retailer</option><option>Workshop or mechanic</option><option>Fleet owner or transporter</option><option>Vehicle owner</option><option>Other</option></select></div>\n'
          '        <div class="field"><label for="f-city">Town or city <span class="opt">(optional)</span></label><input id="f-city" name="city" type="text" autocomplete="address-level2"></div>\n'
          '      </div>\n'
          '      <div class="field"><label for="f-vehicle">Vehicle or part needed</label><input id="f-vehicle" name="vehicle" type="text" placeholder="For example: Tata 407 brake shoes, or a part number"></div>\n'
          '      <div class="field"><label for="f-msg">Your enquiry</label><textarea id="f-msg" name="message" required placeholder="Quantity, preferred brand, delivery town"></textarea></div>\n'
          '      <p class="error" id="f-error" role="alert">Please add your name and your enquiry.</p>\n'
          '      <div class="btns">\n'
          '        <button type="submit" class="btn btn-red" data-via="wa">' + icon("wa", "1.7") + 'Send on WhatsApp</button>\n'
          '        <button type="submit" class="btn btn-ghost" data-via="mail">' + icon("mail", "1.7") + 'Send by email</button>\n'
          '      </div>\n'
          '      <p class="note">We use these details only to reply to you. See our <a href="privacy.html">privacy policy</a>.</p>\n'
          '    </form>\n  </div>\n</section>\n')

    h += '<section class="tint">\n  <div class="wrap">\n'
    h += sec_head("Visit us", "Walk in during business hours to see the stock. Our associate firm is based in the UAE.")
    h += ('    <div class="visit three">\n'
          '      <div class="place">\n        <span class="label">Main office</span>\n        <h3>219 Pal Link Road</h3>\n'
          '        <address>Behind Juna Khedapati Mandir,<br>Pal Link Road, Jodhpur,<br>Rajasthan 342008, India</address>\n'
          '        <p class="meta">Monday to Saturday, 10am to 7pm</p>\n      </div>\n'
          '      <div class="place">\n        <span class="label">Store</span>\n        <h3>Kabir Nagar</h3>\n'
          '        <address>Near Tempo Stand, Kabir Nagar,<br>Jodhpur, Rajasthan 342003, India</address>\n'
          '        <a class="maplink" href="' + STORE_MAP + '" target="_blank" rel="noopener">' + icon("pin", "1.7") + 'Open the store in Google Maps</a>\n      </div>\n'
          '      <div class="place">\n        <span class="label">UAE associate</span>\n        <h3>Marwar Trading FZ LLC</h3>\n'
          '        <address>VUET1084, Compass Building,<br>Al Hulaila Industrial Zone-FZ,<br>Ras Al Khaimah, United Arab Emirates</address>\n'
          '        <a class="maplink" href="tel:+97154559225">' + icon("phone", "1.7") + '+971 54559225</a>\n      </div>\n'
          '    </div>\n')
    h += ('    <div class="mapbox" id="mapbox" data-src="' + STORE_EMBED.replace("&", "&amp;") + '" style="margin-top:24px">\n'
          '      <div class="facade">\n        ' + icon("pin", "1.5", "pin") + '\n'
          '        <b>Our store at Kabir Nagar</b>\n'
          '        <p>The map loads from Google Maps only when you choose to show it. Google\'s privacy policy applies to the map.</p>\n'
          '        <div class="actions" style="justify-content:center">\n'
          '          <button class="btn btn-primary" type="button" id="mapload">Show the map</button>\n'
          '          <a class="btn btn-ghost" href="' + STORE_MAP + '" target="_blank" rel="noopener">Open in Google Maps</a>\n'
          '        </div>\n      </div>\n    </div>\n')
    h += '  </div>\n</section>\n'
    h += '</main>\n' + footer()
    return h

# ------------------------------------------------------------------ 404
def notfound():
    h = head("Page not found", "This page does not exist on the Marwar Trading Company website.")
    h = h.replace('<link rel="stylesheet" href="styles.css">', '<base href="' + BASE_PATH + '">\n<link rel="stylesheet" href="styles.css">')
    h += header() + '<main id="main">\n'
    h += ('<section class="nf">\n  <div class="wrap">\n    <div class="code">404</div>\n'
          '    <h1 style="font-family:var(--font-display);font-size:var(--fs-h2);color:var(--navy);margin:10px 0 12px">This page is not here.</h1>\n'
          '    <p style="color:var(--steel);max-width:52ch;margin:0 0 26px">The link may be old or mistyped. Go to the home page, browse the parts we supply, or send us a WhatsApp message and we will help.</p>\n'
          '    <div class="actions"><a class="btn btn-primary" href="index.html">Go to the home page</a><a class="btn btn-ghost" href="parts.html">Browse parts</a>'
          '<a class="btn btn-red" href="' + wa() + '" target="_blank" rel="noopener">' + icon("wa", "1.7") + 'WhatsApp us</a></div>\n'
          '  </div>\n</section>\n')
    h += '</main>\n' + footer()
    return h

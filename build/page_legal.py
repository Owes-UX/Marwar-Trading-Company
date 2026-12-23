# -*- coding: utf-8 -*-
from common import *

FIRM = ("Marwar Trading Company, a sole proprietorship of Mr. Mehboob Husain, registered under the Goods and Services Tax "
        "laws with GSTIN " + GSTIN + ", with its office at 219 Pal Link Road, Behind Juna Khedapati Mandir, Jodhpur, Rajasthan 342008")

def legal_page(fname, title, desc, lede, intro, clauses, active=""):
    h = head(title, desc)
    h += header(active) + '<main id="main">\n'
    h += page_head(title, lede, title, extra='    <p class="updated">Last updated: ' + UPDATED + '</p>\n')
    toc = "".join('<li><a href="#%s">%s</a></li>' % (cid, ct) for cid, ct, _ in clauses)
    body = "".join('<article class="clause" id="%s">\n<h2>%s</h2>\n%s</article>\n' % (cid, ct, cb) for cid, ct, cb in clauses)
    h += ('<section>\n  <div class="wrap legal">\n'
          '    <nav class="toc" aria-label="On this page"><b>On this page</b><ol>' + toc + '</ol></nav>\n'
          '    <div class="clauses">\n      <p class="legal-intro">' + intro + '</p>\n' + body + '    </div>\n'
          '  </div>\n</section>\n')
    h += '</main>\n' + footer()
    return h

def ol(*items):
    return "<ol>\n" + "".join("<li>%s</li>\n" % i for i in items) + "</ol>\n"

CONTACT_BLOCK = ('<p><b>Marwar Trading Company</b><br>Attention: Mehboob Husain, Proprietor<br>219 Pal Link Road, Behind Juna Khedapati Mandir, Jodhpur, Rajasthan 342008<br>'
                 'Phone and WhatsApp: <a href="' + TEL + '">' + PHONE + '</a><br>Email: <a href="mailto:' + EMAIL + '">' + EMAIL + '</a><br>'
                 'Hours: Monday to Saturday, 10am to 7pm</p>\n')

# ============================================================ TERMS
def terms():
    c = []
    c.append(("scope", "About these terms", ol(
        "These Terms and Conditions of Sale (the &ldquo;Terms&rdquo;) are issued by " + FIRM + " (&ldquo;we&rdquo;, &ldquo;us&rdquo; or &ldquo;the Firm&rdquo;).",
        "They apply to every enquiry, quotation, order and sale of automobile spare parts and other goods by us, whether made at our premises, by phone, on WhatsApp, by email or through this website.",
        "By placing an order or accepting goods from us, you accept these Terms. If you are buying for a business, you confirm that you are authorised to accept them on its behalf.",
        "If we have a separate written agreement with a dealer, that agreement applies where it differs from these Terms.")
        + '<dl class="defs">'
        '<div><dt>Buyer</dt><dd>Any person or business that places an order with us.</dd></div>'
        '<div><dt>Dealer</dt><dd>A buyer who buys goods for resale or for use in a business, such as a parts retailer, workshop, mechanic or fleet operator.</dd></div>'
        '<div><dt>Consumer</dt><dd>A buyer who is a &ldquo;consumer&rdquo; as defined in the Consumer Protection Act, 2019. A person who buys goods for resale or for a commercial purpose is not a consumer under that Act.</dd></div>'
        '</dl>\n'))
    c.append(("website", "Information on this website", ol(
        "This website gives general information about the parts and brands we deal in. It is not an offer to sell any particular item, and stock changes daily.",
        "Brand names, categories and the list of vehicle makes describe the range we usually stock. Availability of a specific part is confirmed only when you enquire.",
        "Photographs on this website are illustrative. They are stock photographs, as listed under <a href=\"#images\">Images and photo credits</a>, and do not show the exact part, packaging or premises you will deal with.",
        "We try to keep this website accurate and up to date, but we do not guarantee that every detail is complete or current.")))
    c.append(("orders", "Enquiries, quotations and orders", ol(
        "Prices are given on enquiry. A quotation is an invitation to order, not a binding offer. It remains open until the order is confirmed by us or until the date stated on it.",
        "An order becomes binding only when we confirm it, whether in person, by phone, WhatsApp or email, or when we dispatch the goods.",
        "You are responsible for giving us the correct part number, or the vehicle make, model, year and variant, and where needed the chassis or engine number or a photo of the old part. A part supplied exactly as ordered is not defective only because it does not fit the vehicle.",
        "We may decline an order, or cancel all or part of a confirmed order, if the goods are unavailable, a price was quoted in error, or payment is not received as agreed. Any amount paid for goods we do not supply will be refunded in full.")))
    c.append(("prices", "Prices and taxes", ol(
        "All prices are in Indian Rupees (INR).",
        "Goods and Services Tax (GST) is charged at the applicable rate and shown separately on the tax invoice, under the Central Goods and Services Tax Act, 2017 and the Rajasthan Goods and Services Tax Act, 2017 for sales within Rajasthan, or the Integrated Goods and Services Tax Act, 2017 for sales to other states.",
        "Freight, packing, loading and transit insurance are charged extra unless the quotation says otherwise.",
        "Until an order is confirmed, prices may change, for example when a manufacturer revises its price list or a tax rate changes.")))
    c.append(("gst", "GST invoices and input tax credit", ol(
        "We issue a GST tax invoice for every sale.",
        "Registered buyers must give their correct GSTIN, legal name, billing address and state before the invoice is raised. Input tax credit depends on these details, and we are not responsible for credit lost because of incorrect details given to us.",
        "If an invoice needs correcting, tell us promptly so that it can be amended or a credit note issued within the time allowed under GST law.",
        "Where an e-way bill is required for a consignment under the GST rules (generally where the consignment value exceeds &#8377;50,000), we will generate it using the details you provide, and you must give us correct delivery and transporter details.")))
    c.append(("payment", "Payment", ol(
        "New buyers pay the full invoice value in advance, before goods are dispatched.",
        "Dealers approved by us may buy on credit within the limit and period we agree in writing or show on the invoice. We may review, reduce or withdraw credit at any time for orders not yet dispatched.",
        "We accept UPI, bank transfer (NEFT, RTGS or IMPS), cheque, and cash at our premises within the limits allowed under income-tax law. Where a new buyer pays by cheque, goods are dispatched after the cheque is cleared.",
        "If a cheque is dishonoured, you must pay the amount due together with any bank charges, and we may take action under Section 138 of the Negotiable Instruments Act, 1881.",
        "Overdue amounts may carry interest at the rate stated on the invoice or agreed in writing, and we may hold further dispatches until they are paid.",
        "<b>Protect yourself from payment fraud.</b> We share our bank and UPI details only from our official number " + PHONE + " or our official email. Before paying into any new or changed account, call us on that number to confirm it. We are not responsible for payments made to accounts we have not confirmed.")))
    c.append(("delivery", "Delivery and dispatch", ol(
        "We dispatch within India by courier, transport company or bus, as agreed with you. Buyers may also collect from our store.",
        "Dispatch and delivery times are estimates. We are not responsible for delays caused by the transporter or by events outside our control.",
        "Risk in the goods passes to you when they are handed to the transporter for delivery to you, or when you or your representative collect them. Ownership passes to you once we have received full payment.",
        "Transit insurance is arranged only at your request and cost.",
        "We will share the transporter&rsquo;s receipt, known as the lorry receipt (LR) or bilty, or the courier docket number, so that you can track the consignment.")))
    c.append(("inspection", "Checking goods on arrival", ol(
        "Please check the consignment when it arrives. If a package is visibly damaged or short, note this on the transporter&rsquo;s delivery receipt before signing.",
        "Report any shortage, wrong item or damage to us within 48 hours of delivery, with photographs, the invoice number and the LR or docket number.",
        "If a consignment is damaged in transit and was accepted without remarks, the claim lies with the transporter. We will give you the documents you need to make that claim.")))
    c.append(("returns", "Returns and exchanges", ol(
        "Parts are supplied against the details you give us. We accept returns of correctly supplied parts only by our prior agreement, so please contact us before sending anything back.",
        "Where we agree to a return, the part must be unused and unfitted, in its original undamaged packaging with labels intact, and accompanied by the original invoice.",
        "The following cannot be returned: parts that have been fitted, used or tampered with; electrical and electronic parts once fitted or tested; parts cut, modified or specially ordered for you; and consumables once the seal is broken.",
        "If we supplied the wrong part or a part damaged before dispatch, and you report it within the time in clause 8, we will exchange it or refund it at our cost.",
        "Return freight is paid by you, except where the error was ours.",
        "Refunds are made by a GST credit note, and paid back to the original payment method or, for dealers, adjusted against future purchases if you prefer.")))
    c.append(("warranty", "Warranty", ol(
        "We are a trader, not the manufacturer. Parts carry only the warranty given by their manufacturer, if any, on the manufacturer&rsquo;s own terms, and cover manufacturing defects only.",
        "To make a warranty claim, return the part with the original GST invoice and details of the vehicle and of when and how the part was fitted. We will pass the claim to the manufacturer or its distributor and give you their decision.",
        "Warranty does not cover normal wear and tear (for example of brake pads, brake shoes, clutch plates and filters), incorrect fitment, use on a vehicle or application the part is not meant for, accident, overloading, misuse, modification, or damage after delivery.",
        "If a claim is accepted, our responsibility is limited to the replacement, repair or credit approved by the manufacturer.")))
    c.append(("fitment", "Fitment and safety", ol(
        "Brake, steering and suspension parts are safety parts. They must be fitted by a qualified mechanic, following the manufacturer&rsquo;s instructions and the vehicle maker&rsquo;s specifications.",
        "Unless we agree otherwise in writing, we supply parts only and do not fit them. You are responsible for checking that a part suits your vehicle before it is fitted.")))
    c.append(("brands", "Authorized dealership and trademarks", ol(
        "We are an authorized dealer for TVS, ZIP and QH Talbros.",
        "We also stock parts made by other brands. Those brand names are used only to describe the goods we sell and do not mean that we are appointed by, affiliated with or endorsed by those brands.",
        "All brand names and trademarks belong to their respective owners.")))
    c.append(("liability", "Limitation of liability", ol(
        "To the extent the law allows, our total liability for any claim relating to goods we supply is limited to the invoice value of those goods.",
        "We are not liable for indirect or consequential losses, such as loss of profit or business, vehicle downtime, towing, labour, hire of another vehicle, or damage to other parts.",
        "Nothing in these Terms limits any liability that cannot be limited under Indian law, or affects the rights of a consumer under the Consumer Protection Act, 2019.")))
    c.append(("force", "Events outside our control", ol(
        "We are not responsible for delay or failure in performing these Terms caused by events outside our reasonable control, such as natural calamities, epidemics, strikes, transport disruption, shortages at manufacturers, or government action.")))
    c.append(("privacy", "Your personal data", ol(
        "We handle personal data as described in our <a href=\"privacy.html\">Privacy Policy</a>.")))
    c.append(("law", "Governing law and disputes", ol(
        "These Terms are governed by the laws of India.",
        "Please contact us first if you have a complaint. Most issues are resolved quickly by talking.",
        "Subject to clause 16.4, the courts at Jodhpur, Rajasthan have exclusive jurisdiction over any dispute arising from these Terms or a sale by us.",
        "This does not affect a consumer&rsquo;s right to file a complaint before the appropriate Consumer Commission under the Consumer Protection Act, 2019.")))
    c.append(("changes", "Changes to these terms", ol(
        "We may update these Terms from time to time. The version shown on this website when you place an order applies to that order. The date at the top of this page shows when they were last changed.")))
    c.append(("contact", "Contact and complaints", "<p>For questions about these Terms, an order or a complaint, contact:</p>\n" + CONTACT_BLOCK +
        "<p>We aim to acknowledge complaints within two working days and to resolve them as quickly as possible.</p>\n"))
    cred = "".join('<li><a href="https://unsplash.com/photos/%s" target="_blank" rel="noopener">%s</a><span>%s</span></li>' % (v[2], v[3], v[1]) for v in PH.values())
    c.append(("images", "Images and photo credits", ol(
        "Photographs on this website are stock photographs used under the <a href=\"https://unsplash.com/license\" target=\"_blank\" rel=\"noopener\">Unsplash License</a>. They are illustrative and are not photographs of our premises, staff or stock.")
        + '<ul class="credits">' + cred + '</ul>\n'))
    intro = ("These are the terms on which Marwar Trading Company sells automobile spare parts. "
             "They explain how orders, prices, GST invoices, payment, dispatch, returns and warranty work. Please read them before you order.")
    return legal_page("terms.html", "Terms and conditions of sale",
                      "Terms and conditions of sale of Marwar Trading Company, Jodhpur: orders, GST invoices, payment, dispatch, returns, warranty and jurisdiction.",
                      "The terms on which we sell automobile spare parts, under Indian law.", intro, c)

# ============================================================ PRIVACY
def privacy():
    c = []
    c.append(("who", "Who we are", "<p>This policy is issued by " + FIRM + " (&ldquo;we&rdquo; or &ldquo;us&rdquo;). For the personal data described here, we are the Data Fiduciary under the Digital Personal Data Protection Act, 2023 (the &ldquo;DPDP Act&rdquo;).</p>\n"))
    c.append(("scope", "What this policy covers", ol(
        "It covers personal data we receive when you visit this website, call us, message us on WhatsApp, email us, visit our premises, or buy from us.",
        "It does not cover other websites or apps that we link to, such as WhatsApp or Google Maps. Their own privacy policies apply.")))
    c.append(("collect", "Personal data we collect", "<p>We collect only what we need to deal with you, and mostly what you choose to give us:</p>\n<ul>"
        "<li><b>Contact details:</b> your name, phone or WhatsApp number and email address.</li>"
        "<li><b>Business details:</b> business name, GSTIN, billing and delivery address, for invoices and dispatch.</li>"
        "<li><b>Enquiry details:</b> the vehicle, part, quantity and anything else you write to us, including photos you send.</li>"
        "<li><b>Order and payment records:</b> what you bought, invoices, and payment references such as a UPI or bank transaction ID. We do not collect or store card numbers.</li>"
        "</ul>\n<p>We do not knowingly collect personal data of children under 18. This website does not ask you to create an account.</p>\n"))
    c.append(("use", "Why we use it", "<p>We use personal data only for these purposes:</p>\n<ul>"
        "<li>to reply to your enquiry, check stock and give you a price;</li>"
        "<li>to process, invoice and dispatch your order, including e-way bills where required;</li>"
        "<li>to keep accounts and meet our duties under GST and income-tax law;</li>"
        "<li>to manage credit for regular dealers and collect payments due;</li>"
        "<li>to handle returns and warranty claims with manufacturers;</li>"
        "<li>to prevent fraud and to establish or defend legal claims.</li></ul>\n"
        "<p>We do not use your data for unrelated marketing, and we do not sell it.</p>\n"))
    c.append(("basis", "Our legal basis", ol(
        "When you contact us or place an order, you give us your details voluntarily for that purpose. Under Section 7 of the DPDP Act, we may use them for that purpose unless you tell us you do not want us to.",
        "Where the law requires us to keep or share records, for example under GST law, we process the data to comply with that law.",
        "Where we ask for your consent for anything else, we will say so clearly, and you can withdraw consent at any time, as easily as you gave it.")))
    c.append(("share", "Who we share it with", "<p>We share personal data only where needed for the purposes above:</p>\n<ul>"
        "<li>transporters and courier companies, to deliver your order;</li>"
        "<li>manufacturers and their distributors, to process a warranty claim;</li>"
        "<li>banks and payment providers, to receive and verify payments;</li>"
        "<li>our chartered accountant, and tax authorities through the GST and e-way bill portals;</li>"
        "<li>WhatsApp (Meta) and email providers, which carry the messages you send us;</li>"
        "<li>courts, police or regulators, where the law requires it.</li></ul>\n"))
    c.append(("website", "This website, cookies and third-party content", ol(
        "We do not set cookies on this website and do not use analytics, advertising or tracking tools.",
        "The website loads fonts from Google Fonts and photographs from Unsplash. Like any web request, this sends your IP address and browser details to those services.",
        "The enquiry form does not send your details to us or store them. It opens WhatsApp or your email app with the message filled in, and nothing is sent until you press send there.",
        "The map on our contact page loads from Google Maps only when you choose to show it. After that, Google&rsquo;s privacy policy applies to the map.")))
    c.append(("security", "Storage and security", ol(
        "We keep records in our accounting software and on office devices, with access limited to the proprietor and authorised staff.",
        "We take reasonable security safeguards to protect personal data against unauthorised access, loss or misuse.",
        "If a personal data breach occurs, we will inform the affected persons and the Data Protection Board of India as the law requires.")))
    c.append(("retention", "How long we keep it", ol(
        "We keep invoices, accounts and related order records for as long as tax and accounting laws require. Under GST law, this is generally at least 72 months from the due date of the annual return for that year.",
        "Enquiries that did not lead to an order are deleted when they are no longer needed for the purpose they were sent.")))
    c.append(("rights", "Your rights", "<p>Under the DPDP Act, you have the right to:</p>\n<ul>"
        "<li>get a summary of the personal data we hold about you and how we use it;</li>"
        "<li>have inaccurate or incomplete data corrected, completed or updated;</li>"
        "<li>have your data erased when it is no longer needed, unless the law requires us to keep it;</li>"
        "<li>withdraw consent you have given;</li>"
        "<li>have a grievance about our handling of your data redressed;</li>"
        "<li>nominate another person to exercise these rights if you die or become unable to.</li></ul>\n"
        "<p>To use any of these rights, contact us as shown in the next section. We may need to confirm your identity first.</p>\n"))
    c.append(("grievance", "Grievances", "<p>For any question or complaint about your personal data, contact:</p>\n" + CONTACT_BLOCK +
        "<p>We will respond within the time required under the DPDP Act and its rules. If you are not satisfied after using our grievance process, you may complain to the Data Protection Board of India.</p>\n"))
    c.append(("transfer", "Data outside India", ol(
        "Some service providers, such as WhatsApp and email providers, may store data outside India. The DPDP Act permits this, except to countries the Government of India restricts.")))
    c.append(("changes", "Changes to this policy", ol(
        "We may update this policy. The date at the top of this page shows when it was last changed.")))
    intro = ("This policy explains what personal data Marwar Trading Company collects, why we use it, who we share it with and the rights you have, "
             "in line with the Digital Personal Data Protection Act, 2023 and the Information Technology Act, 2000.")
    return legal_page("privacy.html", "Privacy policy",
                      "How Marwar Trading Company, Jodhpur, collects and uses personal data, in line with the Digital Personal Data Protection Act, 2023.",
                      "How we collect, use and protect your personal data.", intro, c)

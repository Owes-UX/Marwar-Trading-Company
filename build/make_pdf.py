import os
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_RIGHT
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
pdfmetrics.registerFont(TTFont("DV", os.path.join(FONT_DIR, "DejaVuSans.ttf")))
pdfmetrics.registerFont(TTFont("DV-B", os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")))
pdfmetrics.registerFont(TTFont("DV-I", os.path.join(FONT_DIR, "DejaVuSans-Oblique.ttf")))
pdfmetrics.registerFontFamily("DV", normal="DV", bold="DV-B", italic="DV-I", boldItalic="DV-B")

INK = colors.HexColor("#1F2933")
MUTED = colors.HexColor("#5F6B76")
RULE = colors.HexColor("#D5DAE0")
ACCENT = colors.HexColor("#1F5C4D")
BAND = colors.HexColor("#F2F5F4")

OUT_DIR = "/home/claude/out"
os.makedirs(OUT_DIR, exist_ok=True)
OUT = os.path.join(OUT_DIR, "Marwar Trading Company Website Checklist.pdf")

PAGE_W, PAGE_H = A4
MARGIN_X = 18 * mm
CONTENT_W = PAGE_W - 2 * MARGIN_X

# ---------- styles ----------
eyebrow = ParagraphStyle("eyebrow", fontName="DV-B", fontSize=8.5, leading=11, textColor=ACCENT)
title = ParagraphStyle("title", fontName="DV-B", fontSize=22, leading=27, textColor=INK, spaceBefore=3)
sub = ParagraphStyle("sub", fontName="DV", fontSize=9.5, leading=14, textColor=MUTED, spaceBefore=4)
note = ParagraphStyle("note", fontName="DV", fontSize=9, leading=13.5, textColor=INK)
sec_title = ParagraphStyle("sec_title", fontName="DV-B", fontSize=11.5, leading=15, textColor=colors.white)
sec_tag = ParagraphStyle("sec_tag", fontName="DV", fontSize=8, leading=11, textColor=colors.white, alignment=TA_RIGHT)
item = ParagraphStyle("item", fontName="DV", fontSize=9.3, leading=12.6, textColor=INK)
box = ParagraphStyle("box", fontName="DV", fontSize=12, leading=14, textColor=ACCENT)

# ---------- content ----------
SECTIONS = [
    ("1", "Legal identity", "Required before launch", [
        ("Exact registered name", "As written on the GST (Goods and Services Tax) certificate"),
        ("Type of firm", "One-owner proprietorship, partnership or private limited company"),
        ("Owner's name", "And how he wants it shown on the site"),
        ("GSTIN", "GST Identification Number, the 15-character tax ID. Is he happy to show it publicly?"),
        ("Year the firm started", "And any earlier names the firm has used"),
        ("Other registrations", "Only ones he has a document for, such as a trade licence or a Udyam certificate (the government's small-business registration)"),
        ("Scrap metal", "Does the firm still buy and sell scrap? Should it appear on the site?"),
        ("Other firms he owns", "Should any be mentioned, or kept separate?"),
    ]),
    ("2", "Contact details", "Required before launch", [
        ("Phone number(s) to show publicly", ""),
        ("WhatsApp number for enquiries", ""),
        ("Business email to show publicly", ""),
        ("Who answers calls and WhatsApp", "And which languages they speak"),
        ("Full address in English and Hindi", "With the nearest landmark"),
        ("Google Maps pin of the shop", "He can send his location from his phone"),
        ("Google Business Profile", "The Google Maps listing. Does the firm have one, and who has the login?"),
        ("Opening hours", "Weekly off day and holiday closures"),
        ("Visiting", "Can customers visit the shop or godown (warehouse), or is it phone orders only?"),
    ]),
    ("3", "Parts range", "Required before launch", [
        ("Categories for cars and SUVs", "For example brakes, filters, suspension, electrical, clutch, lubricants, body parts"),
        ("Categories for trucks and buses", "Brake fittings are already listed online. What else?"),
        ("Makes and models the parts fit", ""),
        ("Brands he carries", ""),
        ("Type of parts", "Original-manufacturer (OEM) parts, aftermarket parts, or both?"),
        ("Authorized dealer or distributor letters", "The site only says \u201cauthorized\u201d if he has the paper"),
        ("Who he sells to", "Retail, wholesale, workshops? Minimum order size for wholesale?"),
        ("Prices and special orders", "Show prices, or \u201ccontact for price\u201d? Does he take special orders?"),
    ]),
    ("4", "Terms of business", "Needed for the terms page", [
        ("Delivery area", "Jodhpur only, Rajasthan, or all India"),
        ("Delivery charges", "And how goods are sent"),
        ("Payment methods accepted", "And credit terms for regular dealers"),
        ("GST invoices", "Does he issue one on every sale?"),
        ("Returns, exchange and warranty", "The rules he actually follows"),
    ]),
    ("5", "Enquiry form", "Needed for the privacy policy", [
        ("Where enquiries go", "Email or number that receives website enquiries"),
        ("Who answers them, and how fast", ""),
        ("Customer details", "Does he keep them, and for how long?"),
    ]),
    ("6", "Proof the firm is real", "Nice to have", [
        ("Customers he is happy to name", "Only with their permission"),
        ("Memberships, certifications or awards", "Trade associations count"),
        ("Testimonials", "Only with written permission. Nothing will be invented"),
        ("Registration certificate photo", "Only if he is happy to show it"),
    ]),
    ("7", "Look and brand", "Nice to have", [
        ("Logo", "The original file, not a screenshot. Does one exist?"),
        ("Colours on signboard, card and bills", ""),
        ("Sample documents", "Photos of the signboard, a visiting card and a bill or letterhead"),
    ]),
    ("8", "Photos", "Real photos only, daylight, phone is fine", [
        ("Shopfront with the signboard", ""),
        ("Inside the shop", ""),
        ("Stock on shelves and parts being packed", ""),
        ("A delivery vehicle", ""),
        ("Staff", "Only with their consent"),
    ]),
    ("9", "Existing online presence", "Nice to have", [
        ("Online directory listings", "IndiaMART, ExportersIndia, Recycleinme. Who holds the logins?"),
        ("Social media pages", "Names, and who holds the logins"),
        ("Existing website", "Does the firm already have one?"),
    ]),
    ("10", "Decisions and approvals", "Required before launch", [
        ("Who approves the final text", ""),
        ("Who checks the Hindi text", ""),
        ("What the firm wants to be known for", "In his own words, for example honest pricing, wide stock, fast delivery"),
    ]),
    ("11", "Confirmation for the CV", "From the owner", [
        ("A short written note", "Saying what Owes built for the firm and the dates he worked on it"),
    ]),
]

# column widths
W_BOX = 8 * mm
W_ITEM = 84 * mm
W_ANS = CONTENT_W - W_BOX - W_ITEM


def item_par(main, hint):
    html = f"<b>{main}</b>"
    if hint:
        html += f'<br/><font size="8" color="#5F6B76">{hint}</font>'
    return Paragraph(html, item)


def section_table(num, name, tag):
    pass


def build_section(num, name, tag, rows):
    data = [[Paragraph(f"{num}&nbsp;&nbsp;&nbsp;{name}", sec_title), "", Paragraph(tag, sec_tag)]]
    for main, hint in rows:
        data.append([
            Paragraph("\u2610", box),
            item_par(main, hint),
            [Spacer(1, 8.3 * mm)],
        ])
    t = Table(data, colWidths=[W_BOX, W_ITEM, W_ANS], repeatRows=1)
    last = len(data) - 1
    t.setStyle(TableStyle([
        ("SPAN", (0, 0), (1, 0)),
        ("BACKGROUND", (0, 0), (-1, 0), ACCENT),
        ("VALIGN", (0, 0), (-1, 0), "MIDDLE"),
        ("TOPPADDING", (0, 0), (-1, 0), 6),
        ("BOTTOMPADDING", (0, 0), (-1, 0), 6),
        ("LEFTPADDING", (0, 0), (-1, 0), 8),
        ("RIGHTPADDING", (0, 0), (-1, 0), 8),
        ("VALIGN", (0, 1), (-1, -1), "TOP"),
        ("TOPPADDING", (0, 1), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 1), (-1, -1), 5),
        ("LEFTPADDING", (0, 1), (0, -1), 7),
        ("RIGHTPADDING", (0, 1), (0, -1), 0),
        ("LEFTPADDING", (1, 1), (1, -1), 4),
        ("RIGHTPADDING", (1, 1), (1, -1), 8),
        ("LEFTPADDING", (2, 1), (2, -1), 8),
        ("LINEBELOW", (0, 1), (-1, last), 0.5, RULE),
        ("LINEBEFORE", (2, 1), (2, last), 0.5, RULE),
        ("LINEAFTER", (2, 1), (2, last), 0.5, RULE),
        ("LINEBEFORE", (0, 1), (0, last), 0.5, RULE),
    ]))
    return t


class NumberedCanvas(canvas.Canvas):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._saved = []

    def showPage(self):
        self._saved.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        total = len(self._saved)
        for state in self._saved:
            self.__dict__.update(state)
            self._footer(total)
            super().showPage()
        super().save()

    def _footer(self, total):
        self.setFont("DV", 7.5)
        self.setFillColor(MUTED)
        y = 11 * mm
        self.setStrokeColor(RULE)
        self.setLineWidth(0.5)
        self.line(MARGIN_X, y + 4 * mm, PAGE_W - MARGIN_X, y + 4 * mm)
        self.drawString(MARGIN_X, y, "Marwar Trading Company  |  Website information checklist")
        self.drawRightString(PAGE_W - MARGIN_X, y, f"Page {self._pageNumber} of {total}")


def main():
    doc = SimpleDocTemplate(
        OUT, pagesize=A4,
        leftMargin=MARGIN_X, rightMargin=MARGIN_X,
        topMargin=16 * mm, bottomMargin=22 * mm,
        title="Marwar Trading Company: website information checklist",
        author="Owes Mehboob",
        subject="Information to collect from the firm's owner for the website",
    )
    story = []
    story.append(Paragraph("MARWAR TRADING COMPANY", eyebrow))
    story.append(Paragraph("Website information checklist", title))
    story.append(Paragraph("219 Pal Link Road, Jodhpur 342008, Rajasthan  |  21 December 2026", sub))
    story.append(Spacer(1, 5.5 * mm))

    how = Table([[Paragraph(
        "<b>How to use this sheet.</b> Go through it one row at a time, on paper or by voice note, and write the "
        "answer in the right-hand column. If he does not want something shown publicly, write <b>private</b> and "
        "it stays off the site. Sections marked <b>Required before launch</b> must be complete before the site goes live. "
        "Nothing will be written on the site that he has not confirmed.", note)]],
        colWidths=[CONTENT_W])
    how.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), BAND),
        ("LINEBEFORE", (0, 0), (0, -1), 2.5, ACCENT),
        ("LEFTPADDING", (0, 0), (-1, -1), 10),
        ("RIGHTPADDING", (0, 0), (-1, -1), 10),
        ("TOPPADDING", (0, 0), (-1, -1), 8),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
    ]))
    story.append(how)
    story.append(Spacer(1, 8 * mm))

    for num, name, tag, rows in SECTIONS:
        story.append(build_section(num, name, tag, rows))
        story.append(Spacer(1, 5.5 * mm))

    doc.build(story, canvasmaker=NumberedCanvas)
    print("wrote", OUT)


if __name__ == "__main__":
    main()

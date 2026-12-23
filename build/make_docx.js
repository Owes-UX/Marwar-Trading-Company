const fs = require("fs");
const {
  Document, Packer, Paragraph, TextRun, Table, TableRow, TableCell, Footer,
  AlignmentType, BorderStyle, WidthType, ShadingType, HeightRule, HeadingLevel,
  PageNumber, VerticalAlign,
} = require("docx");

const ACCENT = "1F5C4D";
const INK = "1F2933";
const MUTED = "5F6B76";
const RULE = "C9D0D7";
const BAND = "F2F5F4";

// A4 with 2 cm margins
const PAGE_W = 11906;
const MARGIN = 1134;
const CONTENT_W = PAGE_W - 2 * MARGIN; // 9638
const COLS = [700, 4700, CONTENT_W - 700 - 4700]; // 700 / 4700 / 4238

const SECTIONS = [
  ["Business details", [
    "Exact name of the firm, as written on the GST certificate?",
    "Is the firm owned by one person, a partnership, or a private limited company?",
    "Owner's name, as it should appear on the website?",
    "GST number? Is it okay to show it on the website (yes or no)?",
    "Year the firm started? Any earlier names?",
    "Any other registration or licence we have papers for (trade licence, Udyam, etc.)?",
    "Do we still buy and sell scrap metal? Should it be on the website?",
    "Should any other firm of yours be mentioned, or kept separate?",
  ]],
  ["Contact", [
    "Phone number(s) to show publicly?",
    "WhatsApp number for enquiries?",
    "Email to show publicly?",
    "Who answers calls and WhatsApp, and which languages do they speak?",
    "Full address in English and Hindi, with the nearest landmark?",
    "Please send the shop location pin from Google Maps.",
    "Is the shop already on Google Maps? Who has the login?",
    "Opening hours, weekly off day, and holiday closures?",
    "Can customers come to the shop or godown, or is it phone orders only?",
  ]],
  ["Parts", [
    "Which parts do we sell for cars and SUVs? (brakes, filters, suspension, electrical, clutch, oil, body parts, etc.)",
    "Which parts do we sell for trucks and buses?",
    "Which makes and models do the parts fit?",
    "Which brands do we stock?",
    "Original-company parts, aftermarket parts, or both?",
    "Do we have any authorized dealer or distributor letters? (We will only write \u201cauthorized\u201d if we have the paper.)",
    "Who do we sell to: retail customers, wholesale, workshops? Minimum order for wholesale?",
    "Should prices be on the website, or \u201ccontact for price\u201d? Do we take special orders?",
  ]],
  ["Terms of business", [
    "Where do we deliver: Jodhpur only, Rajasthan, or all India?",
    "Delivery charges, and how are goods sent?",
    "Which payment methods do we accept? Do we give credit to regular dealers?",
    "Do we give a GST invoice on every sale?",
    "What are our rules for returns, exchange and warranty?",
  ]],
  ["Website enquiries", [
    "Which email or number should receive enquiries from the website?",
    "Who will answer them, and how fast?",
    "Do we keep customers' details? If yes, for how long?",
  ]],
  ["Approvals", [
    "Who approves the final text before the website goes live?",
    "Who can check the Hindi text?",
    "What do you want the firm to be known for, in your own words? (for example honest prices, wide stock, fast delivery)",
  ]],
  ["Photos and brand", [
    "Photos of: the shopfront with the signboard, inside the shop, stock on shelves, parts being packed, and a delivery vehicle. Staff photos only if they agree. Please send on WhatsApp, taken in daylight.",
    "The logo, if there is one. Please send the original file, not a screenshot.",
    "Photos of the signboard, a visiting card, and a bill or letterhead, so the colours and details match.",
  ]],
  ["Proof the firm is real", [
    "Which customers can we name on the website? Only with their permission.",
    "Any trade association memberships, certificates or awards?",
    "Any real customer reviews we can use? Only with their written permission.",
    "A photo of any certificate you are happy to show?",
  ]],
  ["Online", [
    "Which online listings do we have (IndiaMART, ExportersIndia, Recycleinme) and which social pages? Who has the logins?",
    "Does the firm already have a website?",
  ]],
  ["For my records", [
    "Please write a short note saying Owes built the website for the firm, with the dates he worked on it.",
  ]],
];

const thin = { style: BorderStyle.SINGLE, size: 4, color: RULE };
const borders = { top: thin, bottom: thin, left: thin, right: thin };

function cell(children, width, opts = {}) {
  return new TableCell({
    width: { size: width, type: WidthType.DXA },
    borders,
    margins: { top: 90, bottom: 90, left: 120, right: 120 },
    verticalAlign: opts.valign || VerticalAlign.TOP,
    shading: opts.shade ? { fill: opts.shade, type: ShadingType.CLEAR, color: "auto" } : undefined,
    children,
  });
}

function textPara(text, o = {}) {
  return new Paragraph({
    spacing: { before: 0, after: 0, line: 276 },
    alignment: o.align,
    children: [new TextRun({ text, font: "Arial", size: o.size || 21, bold: o.bold, color: o.color || INK })],
  });
}

let counter = 0;

function sectionTable(rows) {
  const header = new TableRow({
    tableHeader: true,
    cantSplit: true,
    children: [
      cell([textPara("No.", { bold: true, size: 19, color: ACCENT })], COLS[0], { shade: BAND }),
      cell([textPara("Question", { bold: true, size: 19, color: ACCENT })], COLS[1], { shade: BAND }),
      cell([textPara("Your answer", { bold: true, size: 19, color: ACCENT })], COLS[2], { shade: BAND }),
    ],
  });
  const body = rows.map((q) => {
    counter += 1;
    return new TableRow({
      cantSplit: true,
      height: { value: 800, rule: HeightRule.ATLEAST },
      children: [
        cell([textPara(String(counter), { bold: true, color: ACCENT })], COLS[0]),
        cell([textPara(q)], COLS[1]),
        cell([textPara("")], COLS[2]),
      ],
    });
  });
  return new Table({
    width: { size: CONTENT_W, type: WidthType.DXA },
    columnWidths: COLS,
    rows: [header, ...body],
  });
}

const children = [];

children.push(new Paragraph({
  spacing: { before: 0, after: 60 },
  children: [new TextRun({ text: "MARWAR TRADING COMPANY", font: "Arial", size: 18, bold: true, color: ACCENT })],
}));
children.push(new Paragraph({
  heading: HeadingLevel.TITLE,
  children: [new TextRun({ text: "Website information questions" })],
}));
children.push(new Paragraph({
  spacing: { before: 60, after: 200 },
  children: [new TextRun({ text: "219 Pal Link Road, Jodhpur 342008, Rajasthan  |  21 December 2026", font: "Arial", size: 19, color: MUTED })],
}));
children.push(new Paragraph({
  spacing: { before: 0, after: 80 },
  border: { left: { style: BorderStyle.SINGLE, size: 18, color: ACCENT, space: 8 } },
  indent: { left: 160 },
  shading: { fill: BAND, type: ShadingType.CLEAR, color: "auto" },
  children: [
    new TextRun({ text: "How to fill this in. ", font: "Arial", size: 20, bold: true, color: INK }),
    new TextRun({
      text: "Type your answer in the right-hand column. If you do not want something shown publicly, write \u201cprivate\u201d. If you are not sure, write \u201clater\u201d. Photos and the logo can be sent separately on WhatsApp. Nothing will be put on the website that you have not confirmed.",
      font: "Arial", size: 20, color: INK,
    }),
  ],
}));

SECTIONS.forEach(([name, rows], i) => {
  children.push(new Paragraph({
    heading: HeadingLevel.HEADING_2,
    keepNext: true,
    children: [new TextRun({ text: name })],
  }));
  children.push(sectionTable(rows));
});

const doc = new Document({
  creator: "Owes Mehboob",
  title: "Marwar Trading Company: website information questions",
  styles: {
    default: { document: { run: { font: "Arial", size: 21, color: INK } } },
    paragraphStyles: [
      {
        id: "Title", name: "Title", basedOn: "Normal", next: "Normal", quickFormat: true,
        run: { font: "Arial", size: 44, bold: true, color: INK },
        paragraph: { spacing: { before: 0, after: 0 }, keepNext: true },
      },
      {
        id: "Footer", name: "Footer", basedOn: "Normal", quickFormat: true,
        run: { font: "Arial", size: 15, color: MUTED },
      },
      {
        id: "Heading2", name: "Heading 2", basedOn: "Normal", next: "Normal", quickFormat: true,
        run: { font: "Arial", size: 26, bold: true, color: ACCENT },
        paragraph: { spacing: { before: 320, after: 110 }, keepNext: true, outlineLevel: 1 },
      },
    ],
  },
  sections: [{
    properties: {
      page: {
        size: { width: PAGE_W, height: 16838 },
        margin: { top: 1000, right: MARGIN, bottom: 1100, left: MARGIN },
      },
    },
    footers: {
      default: new Footer({
        children: [new Paragraph({
          style: "Footer",
          alignment: AlignmentType.LEFT,
          border: { top: { style: BorderStyle.SINGLE, size: 4, color: RULE, space: 6 } },
          tabStops: [{ type: "right", position: CONTENT_W }],
          children: [
            new TextRun({ text: "Marwar Trading Company  |  Website information questions", font: "Arial", size: 15, color: MUTED }),
            new TextRun({ text: "\tPage ", font: "Arial", size: 15, color: MUTED }),
            new TextRun({ children: [PageNumber.CURRENT], font: "Arial", size: 15, color: MUTED }),
            new TextRun({ text: " of ", font: "Arial", size: 15, color: MUTED }),
            new TextRun({ children: [PageNumber.TOTAL_PAGES], font: "Arial", size: 15, color: MUTED }),
          ],
        })],
      }),
    },
    children,
  }],
});

fs.mkdirSync("/home/claude/out", { recursive: true });
Packer.toBuffer(doc).then((buf) => {
  const out = "/home/claude/out/Marwar Trading Company Website Questions.docx";
  fs.writeFileSync(out, buf);
  console.log("wrote", out, "questions:", counter);
});

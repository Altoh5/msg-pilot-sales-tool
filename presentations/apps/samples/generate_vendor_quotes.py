#!/usr/bin/env python3
"""Generate 3 vendor quote PDFs for the Quote Comparison demo.
   1. TechPro Solutions — clean formal PDF quote
   2. Digital Systems SG — email-style (forwarded email with quote)
   3. CompuMart Enterprise — scan-style (basic typed document, slightly rough)
"""

from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm, cm
from reportlab.lib.colors import HexColor, Color
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_RIGHT, TA_JUSTIFY
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    HRFlowable, KeepTogether, Frame, PageTemplate
)
from reportlab.pdfgen import canvas
from reportlab.lib import colors
import os

OUTPUT_DIR = os.path.dirname(os.path.abspath(__file__))

W, H = A4

# ═══════════════════════════════════════════════════════════════════════════
# QUOTE 1: TechPro Solutions — Clean formal PDF
# ═══════════════════════════════════════════════════════════════════════════

def build_techpro():
    path = os.path.join(OUTPUT_DIR, "vendor-quote-techpro-solutions.pdf")
    doc = SimpleDocTemplate(path, pagesize=A4,
                            topMargin=2*cm, bottomMargin=1.5*cm,
                            leftMargin=2*cm, rightMargin=2*cm)

    NAVY = HexColor("#0f2b46")
    BLUE = HexColor("#1a6bb5")
    DARK = HexColor("#222222")
    MID = HexColor("#555555")
    LIGHT = HexColor("#888888")
    GREEN = HexColor("#0d7c3e")

    styles = {
        "company": ParagraphStyle("co", fontName="Helvetica-Bold", fontSize=20, textColor=NAVY, alignment=TA_LEFT),
        "tagline": ParagraphStyle("tag", fontName="Helvetica-Oblique", fontSize=9, textColor=LIGHT, spaceAfter=8),
        "title": ParagraphStyle("t", fontName="Helvetica-Bold", fontSize=14, textColor=BLUE, spaceBefore=12, spaceAfter=6),
        "heading": ParagraphStyle("h", fontName="Helvetica-Bold", fontSize=11, textColor=NAVY, spaceBefore=12, spaceAfter=4),
        "body": ParagraphStyle("b", fontName="Helvetica", fontSize=9.5, textColor=DARK, leading=13),
        "small": ParagraphStyle("s", fontName="Helvetica", fontSize=8.5, textColor=MID, leading=11),
        "label": ParagraphStyle("l", fontName="Helvetica-Bold", fontSize=9, textColor=NAVY),
        "value": ParagraphStyle("v", fontName="Helvetica", fontSize=9, textColor=DARK),
        "total_label": ParagraphStyle("tl", fontName="Helvetica-Bold", fontSize=10, textColor=NAVY),
        "total_value": ParagraphStyle("tv", fontName="Helvetica-Bold", fontSize=12, textColor=GREEN),
        "footer": ParagraphStyle("f", fontName="Helvetica-Oblique", fontSize=7.5, textColor=LIGHT, alignment=TA_CENTER),
    }

    story = []

    # Header
    story.append(Paragraph("TechPro Solutions Pte Ltd", styles["company"]))
    story.append(Paragraph("Enterprise IT Solutions &amp; Managed Services", styles["tagline"]))
    story.append(Paragraph("10 Anson Road, #12-08 International Plaza, Singapore 079903", styles["small"]))
    story.append(Paragraph("Tel: +65 6321 8800 | sales@techprosolutions.sg | www.techprosolutions.sg", styles["small"]))
    story.append(Paragraph("UEN: 201812345K | GST Reg: M2-0012345-6", styles["small"]))
    story.append(Spacer(1, 4))
    story.append(HRFlowable(width="100%", thickness=2, color=BLUE, spaceAfter=10))

    # Quote header
    story.append(Paragraph("QUOTATION", styles["title"]))

    meta = [
        ["Quote No:", "QT-2026-0389", "Date:", "15 March 2026"],
        ["Valid Until:", "14 April 2026", "Prepared By:", "David Tan, Account Manager"],
        ["Client:", "Bright Analytics Pte Ltd", "Attn:", "Mr. Alvin Toh, Operations Director"],
        ["Client Ref:", "RFQ-BA-2026-IT-001", "Delivery To:", "12 Marina Boulevard, #08-15"],
    ]
    t = Table(meta, colWidths=[65, 170, 65, 170])
    t.setStyle(TableStyle([
        ("FONTNAME", (0, 0), (0, -1), "Helvetica-Bold"),
        ("FONTNAME", (2, 0), (2, -1), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, -1), 9),
        ("TEXTCOLOR", (0, 0), (0, -1), NAVY),
        ("TEXTCOLOR", (2, 0), (2, -1), NAVY),
        ("TEXTCOLOR", (1, 0), (1, -1), DARK),
        ("TEXTCOLOR", (3, 0), (3, -1), DARK),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ]))
    story.append(t)

    story.append(Paragraph("PROJECT SCOPE", styles["heading"]))
    story.append(Paragraph(
        "Office IT Infrastructure Refresh - Supply, delivery, installation, and configuration of 50 business "
        "workstations and 1 rack-mounted server with 3-year comprehensive warranty and on-site support.",
        styles["body"]
    ))

    # Line items
    story.append(Paragraph("PRICING SCHEDULE", styles["heading"]))

    header = ["No.", "Description", "Qty", "Unit Price (SGD)", "Total (SGD)"]
    items = [
        ["1", "Dell OptiPlex 7420 Desktop\nIntel i7-14700, 32GB DDR5, 512GB NVMe SSD\nWindows 11 Pro, 24\" FHD Monitor, KB+Mouse", "50", "$2,450.00", "$122,500.00"],
        ["2", "Dell PowerEdge R760 Rack Server\n2x Xeon Gold 6430, 256GB ECC, 4x 1.92TB SSD\nWindows Server 2022 Datacenter", "1", "$12,500.00", "$12,500.00"],
        ["3", "Network Setup & Cabling\nCat6A cabling, patch panel, 48-port managed switch", "1", "$3,500.00", "$3,500.00"],
        ["4", "Installation & Configuration\nOS imaging, domain join, software deployment (50 units)\nServer setup, AD, DHCP, DNS, backup config", "1", "$4,000.00", "$4,000.00"],
    ]

    table_data = [header] + items
    t = Table(table_data, colWidths=[28, 230, 30, 85, 85])
    t.setStyle(TableStyle([
        # Header
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, 0), 8.5),
        ("ALIGNMENT", (0, 0), (-1, 0), "CENTER"),
        # Body
        ("FONTNAME", (0, 1), (-1, -1), "Helvetica"),
        ("FONTSIZE", (0, 1), (-1, -1), 8.5),
        ("TEXTCOLOR", (0, 1), (-1, -1), DARK),
        ("ALIGNMENT", (0, 1), (0, -1), "CENTER"),
        ("ALIGNMENT", (2, 1), (2, -1), "CENTER"),
        ("ALIGNMENT", (3, 1), (-1, -1), "RIGHT"),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        # Grid
        ("GRID", (0, 0), (-1, -1), 0.5, HexColor("#d1d5db")),
        ("BACKGROUND", (0, 1), (-1, 1), HexColor("#f8fafc")),
        ("BACKGROUND", (0, 3), (-1, 3), HexColor("#f8fafc")),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
    ]))
    story.append(t)

    # Totals
    totals = [
        ["", "", "", "Subtotal:", "$142,500.00"],
        ["", "", "", "GST (9%):", "$12,825.00"],
        ["", "", "", "TOTAL:", "$155,325.00"],
    ]
    t = Table(totals, colWidths=[28, 230, 30, 85, 85])
    t.setStyle(TableStyle([
        ("FONTNAME", (3, 0), (3, -1), "Helvetica-Bold"),
        ("FONTNAME", (4, 0), (4, 1), "Helvetica"),
        ("FONTNAME", (3, 2), (4, 2), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, -1), 9),
        ("FONTSIZE", (3, 2), (4, 2), 11),
        ("TEXTCOLOR", (3, 0), (3, -1), NAVY),
        ("TEXTCOLOR", (4, 2), (4, 2), GREEN),
        ("ALIGNMENT", (3, 0), (-1, -1), "RIGHT"),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
        ("LINEABOVE", (3, 2), (4, 2), 1, NAVY),
    ]))
    story.append(t)

    # Terms
    story.append(Paragraph("TERMS &amp; CONDITIONS", styles["heading"]))
    terms = [
        ["Payment Terms:", "Net 30 days from date of invoice"],
        ["Delivery:", "2 weeks from order confirmation"],
        ["Warranty:", "3 years comprehensive on-site warranty (parts + labour)"],
        ["SLA:", "4-hour on-site response time during business hours (Mon-Fri 8am-6pm)"],
        ["Extended Support:", "24/7 remote support hotline included"],
        ["Installation:", "Included in quoted price - phased rollout over 5 business days"],
        ["Data Migration:", "Basic data migration from existing workstations included"],
    ]
    for label, value in terms:
        t = Table(
            [[Paragraph(label, styles["label"]), Paragraph(value, styles["value"])]],
            colWidths=[100, None], hAlign="LEFT"
        )
        t.setStyle(TableStyle([
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("TOPPADDING", (0, 0), (-1, -1), 2),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 2),
            ("LEFTPADDING", (0, 0), (0, 0), 0),
        ]))
        story.append(t)

    story.append(Spacer(1, 16))
    story.append(Paragraph(
        "We appreciate the opportunity to quote on this project. Please do not hesitate to contact me "
        "at david.tan@techprosolutions.sg or +65 9123 4567 for any clarifications.",
        styles["body"]
    ))
    story.append(Spacer(1, 8))
    story.append(Paragraph("David Tan", ParagraphStyle("sig", fontName="Helvetica-Bold", fontSize=10, textColor=NAVY)))
    story.append(Paragraph("Senior Account Manager | TechPro Solutions Pte Ltd", styles["small"]))

    story.append(Spacer(1, 20))
    story.append(HRFlowable(width="100%", thickness=0.5, color=HexColor("#d1d5db"), spaceAfter=4))
    story.append(Paragraph(
        "This quotation is valid for 30 days from the date of issue. Prices are in Singapore Dollars (SGD). "
        "E&amp;OE. Subject to TechPro Solutions standard terms and conditions available at www.techprosolutions.sg/terms",
        styles["footer"]
    ))

    doc.build(story)
    print(f"TechPro Solutions quote: {path}")


# ═══════════════════════════════════════════════════════════════════════════
# QUOTE 2: Digital Systems SG — Email-style
# ═══════════════════════════════════════════════════════════════════════════

def build_digital_systems():
    path = os.path.join(OUTPUT_DIR, "vendor-quote-digital-systems-email.pdf")
    doc = SimpleDocTemplate(path, pagesize=A4,
                            topMargin=1.5*cm, bottomMargin=1.5*cm,
                            leftMargin=2*cm, rightMargin=2*cm)

    DARK = HexColor("#1a1a1a")
    MID = HexColor("#444444")
    LIGHT = HexColor("#777777")
    EMAIL_BG = HexColor("#f3f4f6")
    EMAIL_BORDER = HexColor("#d1d5db")
    LINK = HexColor("#2563eb")

    styles = {
        "email_header_label": ParagraphStyle("ehl", fontName="Helvetica-Bold", fontSize=9, textColor=LIGHT),
        "email_header_value": ParagraphStyle("ehv", fontName="Helvetica", fontSize=9, textColor=DARK),
        "subject": ParagraphStyle("subj", fontName="Helvetica-Bold", fontSize=13, textColor=DARK, spaceBefore=6, spaceAfter=8),
        "body": ParagraphStyle("b", fontName="Helvetica", fontSize=9.5, textColor=MID, leading=14),
        "body_bold": ParagraphStyle("bb", fontName="Helvetica-Bold", fontSize=9.5, textColor=DARK, leading=14),
        "table_head": ParagraphStyle("th", fontName="Helvetica-Bold", fontSize=8.5, textColor=colors.white),
        "table_cell": ParagraphStyle("tc", fontName="Helvetica", fontSize=8.5, textColor=DARK),
        "table_cell_r": ParagraphStyle("tcr", fontName="Helvetica", fontSize=8.5, textColor=DARK, alignment=TA_RIGHT),
        "signature": ParagraphStyle("sig", fontName="Helvetica", fontSize=8.5, textColor=LIGHT, leading=12),
        "fwd_note": ParagraphStyle("fwd", fontName="Helvetica-Oblique", fontSize=8, textColor=LIGHT, spaceBefore=4, spaceAfter=4),
    }

    story = []

    # Forwarded email header
    story.append(Paragraph("---------- Forwarded message ----------", styles["fwd_note"]))

    # Email header block
    email_meta = [
        ["From:", "Jenny Koh &lt;jenny.koh@digitalsystems.sg&gt;"],
        ["To:", "alvin.toh@brightanalytics.sg"],
        ["CC:", "procurement@digitalsystems.sg"],
        ["Date:", "Tue, 12 Mar 2026, 3:47 PM"],
        ["Subject:", "RE: RFQ - IT Infrastructure Refresh (50 Workstations + Server)"],
    ]

    rows = []
    for label, value in email_meta:
        rows.append([Paragraph(label, styles["email_header_label"]),
                      Paragraph(value, styles["email_header_value"])])

    t = Table(rows, colWidths=[55, None])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), EMAIL_BG),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
        ("BOX", (0, 0), (-1, -1), 0.5, EMAIL_BORDER),
    ]))
    story.append(t)
    story.append(Spacer(1, 12))

    # Email body
    story.append(Paragraph("Hi Alvin,", styles["body"]))
    story.append(Spacer(1, 6))
    story.append(Paragraph(
        "Thank you for reaching out regarding your IT infrastructure refresh. We are pleased to submit "
        "our quotation for the supply and setup of 50 workstations and 1 server as per your requirements.",
        styles["body"]
    ))
    story.append(Spacer(1, 6))
    story.append(Paragraph(
        "Please find our pricing below. Note that we can offer a <b>5% early payment discount</b> if payment "
        "is made within 7 days of invoice.",
        styles["body"]
    ))
    story.append(Spacer(1, 10))

    # Quote table
    story.append(Paragraph("<b>Quote Ref: DSS-Q-2026-0214</b>", styles["body_bold"]))
    story.append(Spacer(1, 4))

    TEAL = HexColor("#0d7377")
    header = [
        Paragraph("Item", styles["table_head"]),
        Paragraph("Description", styles["table_head"]),
        Paragraph("Qty", styles["table_head"]),
        Paragraph("Unit (SGD)", styles["table_head"]),
        Paragraph("Total (SGD)", styles["table_head"]),
    ]
    data = [header]
    items = [
        ["1", "HP ProDesk 400 G9 SFF Desktop\nIntel i7-13700, 16GB DDR4, 512GB SSD\nWin 11 Pro, 23.8\" Monitor, KB+Mouse", "50", "$2,300.00", "$115,000.00"],
        ["2", "HP ProLiant DL380 Gen11 Server\n2x Xeon Silver 4416+, 128GB ECC, 4x 960GB SSD\nWindows Server 2022 Standard", "1", "$9,800.00", "$9,800.00"],
        ["3", "Network Infrastructure\nCat6 cabling (50 drops), 48-port switch, patch panel", "1", "$2,800.00", "$2,800.00"],
        ["4", "Deployment & Setup\nImaging, domain config, software install\nServer OS, AD, basic networking", "1", "$3,400.00", "$3,400.00"],
        ["5", "Project Management\nSite survey, scheduling, handover documentation", "1", "$4,000.00", "$4,000.00"],
    ]
    for item in items:
        row = []
        for i, cell in enumerate(item):
            s = styles["table_cell_r"] if i >= 3 else styles["table_cell"]
            row.append(Paragraph(cell.replace("\n", "<br/>"), s))
        data.append(row)

    # Totals rows
    data.append([
        "", "", "", Paragraph("<b>Subtotal:</b>", styles["table_cell_r"]),
        Paragraph("<b>$135,000.00</b>", styles["table_cell_r"])
    ])
    data.append([
        "", "", "", Paragraph("GST (9%):", styles["table_cell_r"]),
        Paragraph("$12,150.00", styles["table_cell_r"])
    ])
    data.append([
        "", "", "", Paragraph("<b>TOTAL:</b>", styles["table_cell_r"]),
        Paragraph("<b>$147,150.00</b>", styles["table_cell_r"])
    ])

    t = Table(data, colWidths=[25, 215, 28, 75, 80])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), TEAL),
        ("FONTSIZE", (0, 0), (-1, -1), 8.5),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("GRID", (0, 0), (-1, 5), 0.5, EMAIL_BORDER),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
        ("LEFTPADDING", (0, 0), (-1, -1), 4),
        ("LINEABOVE", (3, -1), (4, -1), 1, TEAL),
    ]))
    story.append(t)
    story.append(Spacer(1, 12))

    # Terms in email body
    story.append(Paragraph("<b>Key Terms:</b>", styles["body_bold"]))
    terms_text = [
        "Payment: Net 15 days from invoice date",
        "Early payment discount: 5% if paid within 7 days",
        "Delivery: 3 weeks from PO confirmation",
        "Warranty: 2 years on-site warranty (parts + labour)",
        "SLA: Next business day on-site response",
        "Quote valid for: 21 days",
    ]
    for t_item in terms_text:
        story.append(Paragraph(f"&bull; {t_item}", styles["body"]))

    story.append(Spacer(1, 10))
    story.append(Paragraph(
        "A few notes: the HP ProDesk comes with 16GB RAM standard (vs 32GB in your spec). We can upgrade "
        "to 32GB for an additional $75/unit ($3,750 total) if required. The server spec is slightly different "
        "from the Dell you mentioned - happy to discuss alternatives.",
        styles["body"]
    ))
    story.append(Spacer(1, 6))
    story.append(Paragraph(
        "Let me know if you have any questions. Happy to arrange a call or site visit to discuss further.",
        styles["body"]
    ))
    story.append(Spacer(1, 10))
    story.append(Paragraph("Best regards,", styles["body"]))
    story.append(Spacer(1, 4))

    sig_text = """<b>Jenny Koh</b> | Senior Sales Executive
Digital Systems SG Pte Ltd
Tel: +65 6789 0123 | Mobile: +65 8765 4321
jenny.koh@digitalsystems.sg | www.digitalsystems.sg
1 Harbourfront Avenue, #04-12, Singapore 098632
UEN: 201923456K"""
    story.append(Paragraph(sig_text, styles["signature"]))

    doc.build(story)
    print(f"Digital Systems email quote: {path}")


# ═══════════════════════════════════════════════════════════════════════════
# QUOTE 3: CompuMart Enterprise — Scan-style (basic, typed document)
# ═══════════════════════════════════════════════════════════════════════════

def build_compumart():
    path = os.path.join(OUTPUT_DIR, "vendor-quote-compumart-scan.pdf")

    c = canvas.Canvas(path, pagesize=A4)
    w, h = A4

    # Simulate slightly off-white / scanned look with a light bg
    c.setFillColor(HexColor("#faf9f6"))
    c.rect(0, 0, w, h, fill=1, stroke=0)

    # Use Courier to simulate a typed/scanned document
    y = h - 2*cm

    def draw_text(text, x, yy, font="Courier", size=10, color=HexColor("#1a1a1a")):
        c.setFont(font, size)
        c.setFillColor(color)
        c.drawString(x, yy, text)
        return yy - size - 4

    def draw_line(yy):
        c.setStrokeColor(HexColor("#999999"))
        c.setLineWidth(0.5)
        c.line(2*cm, yy, w - 2*cm, yy)
        return yy - 8

    x = 2*cm

    # Header - company name, slightly rough style
    y = draw_text("COMPUMART ENTERPRISE PTE LTD", x, y, "Courier-Bold", 14)
    y = draw_text("Blk 5002 Ang Mo Kio Industrial Park 2, #01-15", x, y, "Courier", 9, HexColor("#555555"))
    y = draw_text("Singapore 569542  |  Tel: 6555 1234  |  Fax: 6555 1235", x, y, "Courier", 9, HexColor("#555555"))
    y = draw_text("UEN: 200512345K  |  GST Reg: M9-0098765-4", x, y, "Courier", 8, HexColor("#777777"))
    y -= 6
    y = draw_line(y)
    y -= 4

    # QUOTATION title
    y = draw_text("Q U O T A T I O N", x + 5*cm, y, "Courier-Bold", 16)
    y -= 8

    # Meta
    meta_items = [
        ("Quote No.", "CM/QT/2026/0087"),
        ("Date", "10 March 2026"),
        ("Valid Until", "10 April 2026"),
        ("Attention", "Mr. Alvin Toh"),
        ("Company", "Bright Analytics Pte Ltd"),
        ("Project", "IT Refresh - 50 Workstations + Server"),
    ]
    for label, value in meta_items:
        c.setFont("Courier-Bold", 9)
        c.setFillColor(HexColor("#333333"))
        c.drawString(x, y, f"{label}:")
        c.setFont("Courier", 9)
        c.drawString(x + 4.5*cm, y, value)
        y -= 14

    y -= 4
    y = draw_line(y)
    y -= 4

    # Table header
    cols = [x, x+1*cm, x+9.5*cm, x+11*cm, x+13*cm]
    c.setFont("Courier-Bold", 9)
    c.setFillColor(HexColor("#333333"))
    c.drawString(cols[0], y, "No.")
    c.drawString(cols[1], y, "Description")
    c.drawString(cols[2], y, "Qty")
    c.drawString(cols[3], y, "Unit($)")
    c.drawString(cols[4], y, "Amt($)")
    y -= 4
    y = draw_line(y)
    y -= 2

    # Items
    items = [
        ("1", "Lenovo ThinkCentre M90q Gen 4 Tiny", "50", "2,180", "109,000"),
        ("",  "  i5-13500T, 16GB, 256GB SSD, Win11Pro", "", "", ""),
        ("",  "  22\" ThinkVision Monitor, KB+Mouse", "", "", ""),
        ("2", "Lenovo ThinkSystem SR650 V3 Server", "1", "8,500", "8,500"),
        ("",  "  Xeon Silver 4410Y, 64GB ECC, 2x1.2TB", "", "", ""),
        ("",  "  Windows Server 2022 Standard", "", "", ""),
        ("3", "Basic Network Cabling (Cat5e)", "1", "2,000", "2,000"),
        ("",  "  50 drops, patch panel, 48-port switch", "", "", ""),
        ("4", "Setup & Installation Labour", "1", "3,500", "3,500"),
        ("",  "  OS deploy, domain join, basic config", "", "", ""),
        ("5", "Disposal of Old Equipment", "1", "5,000", "5,000"),
        ("",  "  Collection + certified e-waste disposal", "", "", ""),
    ]

    c.setFont("Courier", 9)
    c.setFillColor(HexColor("#222222"))
    for item in items:
        c.drawString(cols[0], y, item[0])
        c.drawString(cols[1], y, item[1])
        c.drawRightString(cols[2] + 1*cm, y, item[2])
        c.drawRightString(cols[3] + 1.5*cm, y, item[3])
        c.drawRightString(cols[4] + 1.5*cm, y, item[4])
        y -= 13

    y -= 2
    y = draw_line(y)
    y -= 6

    # Totals — use fixed positions with clear gap between label and amount
    amount_x = w - 2*cm  # right margin
    label_x = amount_x - 8*cm  # label well to the left

    c.setFont("Courier", 10)
    c.drawRightString(label_x, y, "Subtotal:")
    c.drawRightString(amount_x, y, "$128,000.00")
    y -= 16
    c.drawRightString(label_x, y, "GST (9%):")
    c.drawRightString(amount_x, y, "$11,520.00")
    y -= 16
    c.setFont("Courier-Bold", 11)
    c.drawRightString(label_x, y, "TOTAL:")
    c.drawRightString(amount_x, y, "$139,520.00")
    y -= 8
    y = draw_line(y)
    y -= 8

    # Terms
    c.setFont("Courier-Bold", 10)
    c.setFillColor(HexColor("#333333"))
    c.drawString(x, y, "TERMS & CONDITIONS:")
    y -= 16

    terms = [
        "1. Payment: 50% upon order confirmation, 50% upon delivery",
        "2. Delivery: 4 weeks from receipt of deposit",
        "3. Warranty: 1 year carry-in warranty (manufacturer standard)",
        "   - Extended warranty available at $120/unit/year",
        "4. Support: 48-hour response time (business days only)",
        "5. Installation: Mon-Fri, 9am-6pm only",
        "6. Prices subject to stock availability",
        "7. Old equipment disposal optional (included in quote)",
    ]
    c.setFont("Courier", 9)
    c.setFillColor(HexColor("#444444"))
    for term in terms:
        c.drawString(x, y, term)
        y -= 13

    y -= 8

    # Note about specs
    c.setFont("Courier-Bold", 9)
    c.setFillColor(HexColor("#8b0000"))
    c.drawString(x, y, "NOTE: Specs are i5/16GB/256GB (not i7/32GB/512GB as requested).")
    y -= 13
    c.drawString(x, y, "Upgrade to i7/32GB/512GB available at +$380/unit ($19,000 total).")
    y -= 20

    # Signature area
    c.setFont("Courier", 9)
    c.setFillColor(HexColor("#444444"))
    c.drawString(x, y, "Prepared by: Raymond Chua, Sales Department")
    y -= 13
    c.drawString(x, y, "Email: sales@compumart.com.sg | Tel: 6555 1234 ext 201")
    y -= 20

    # Stamp area (simulated)
    c.setFont("Courier-Bold", 8)
    c.setFillColor(HexColor("#999999"))
    c.drawString(x, y, "[Company stamp]")

    # Add a light diagonal "COPY" watermark — very faint so it doesn't obscure text
    c.saveState()
    c.setFillColor(Color(0.9, 0.9, 0.9, alpha=0.15))
    c.setFont("Helvetica-Bold", 48)
    c.translate(w/2, h * 0.82)
    c.rotate(35)
    c.drawCentredString(0, 0, "SCANNED COPY")
    c.restoreState()

    c.save()
    print(f"CompuMart scan-style quote: {path}")


# ═══════════════════════════════════════════════════════════════════════════

if __name__ == "__main__":
    build_techpro()
    build_digital_systems()
    build_compumart()
    print("\nDone! 3 vendor quotes ready for the Quote Comparison demo.")

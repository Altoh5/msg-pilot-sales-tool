#!/usr/bin/env python3
"""Generate sample Invoice and Purchase Order PDFs for Invoice Analyzer + PO Matcher demo."""

from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, HRFlowable
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_RIGHT, TA_LEFT
import os

OUT = os.path.dirname(os.path.abspath(__file__))
styles = getSampleStyleSheet()

# Custom styles
small = ParagraphStyle('Small', parent=styles['Normal'], fontSize=8, leading=10, textColor=colors.grey)
body = ParagraphStyle('Body', parent=styles['Normal'], fontSize=9, leading=12)


# ═══════════════════════════════════════════
# 1. INVOICE PDF
# ═══════════════════════════════════════════
def build_invoice():
    path = os.path.join(OUT, 'sample-invoice-ace-building-materials.pdf')
    doc = SimpleDocTemplate(path, pagesize=A4, topMargin=1.5*cm, bottomMargin=1.5*cm, leftMargin=2*cm, rightMargin=2*cm)
    story = []

    # Company header
    story.append(Paragraph('<b>ACE Building Materials Pte Ltd</b>', ParagraphStyle('CompanyName', parent=styles['Title'], fontSize=20, textColor=colors.HexColor('#1a5276'))))
    story.append(Paragraph('15 Tuas Avenue 4, #03-01, Singapore 639380', body))
    story.append(Paragraph('Tel: +65 6861 2200 | Fax: +65 6861 2201 | accounts@acebm.com.sg', body))
    story.append(Paragraph('GST Reg No: M2-0012345-6 | UEN: 200401234K', small))
    story.append(Spacer(1, 8))
    story.append(HRFlowable(width="100%", thickness=2, color=colors.HexColor('#1a5276')))
    story.append(Spacer(1, 12))

    # INVOICE title
    story.append(Paragraph('<b>TAX INVOICE</b>', ParagraphStyle('InvTitle', parent=styles['Title'], fontSize=24, textColor=colors.HexColor('#c0392b'), alignment=TA_RIGHT)))
    story.append(Spacer(1, 8))

    # Invoice details + Bill To side by side
    inv_info = [
        ['', '', 'Invoice No:', 'INV-2026-0847'],
        ['Bill To:', '', 'Date:', '15 March 2026'],
        ['Keppel Construction Pte Ltd', '', 'Payment Terms:', 'Net 30'],
        ['1 HarbourFront Avenue', '', 'Due Date:', '14 April 2026'],
        ['#18-01 Keppel Bay Tower', '', 'PO Reference:', 'PO-2026-0312'],
        ['Singapore 098632', '', 'Project:', 'Marina One Phase 3B'],
    ]
    info_table = Table(inv_info, colWidths=[7*cm, 1*cm, 3.5*cm, 5*cm])
    info_table.setStyle(TableStyle([
        ('FONTSIZE', (0, 0), (-1, -1), 9),
        ('FONTNAME', (0, 1), (0, 1), 'Helvetica-Bold'),
        ('FONTNAME', (2, 0), (2, -1), 'Helvetica-Bold'),
        ('TEXTCOLOR', (2, 0), (2, -1), colors.HexColor('#1a5276')),
        ('ALIGN', (2, 0), (2, -1), 'RIGHT'),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 3),
        ('TOPPADDING', (0, 0), (-1, -1), 2),
    ]))
    story.append(info_table)
    story.append(Spacer(1, 16))

    # Line items
    items = [
        ['No.', 'Description', 'Qty', 'Unit', 'Unit Price\n(SGD)', 'Amount\n(SGD)'],
        ['1', 'Portland Cement 50kg Bags\nBrand: Eagle | Grade: OPC 42.5N', '200', 'Bags', '12.50', '2,500.00'],
        ['2', 'Steel Rebar 12mm (Y12)\nLength: 12m | Grade: B500B', '150', 'Pcs', '8.75', '1,312.50'],
        ['3', 'Sand Fine Grade (Washed)\nGrain: 0.15-2mm | Source: Johor', '50', 'Tonnes', '45.00', '2,250.00'],
        ['4', 'Waterproofing Membrane Roll\nBrand: Sika | Type: 315, 1.5mm', '30', 'Rolls', '28.00', '840.00'],
    ]
    items_table = Table(items, colWidths=[1.2*cm, 7.5*cm, 1.5*cm, 1.5*cm, 2.2*cm, 2.5*cm])
    items_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1a5276')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 8),
        ('FONTSIZE', (0, 1), (-1, -1), 8),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.lightgrey),
        ('ALIGN', (0, 0), (0, -1), 'CENTER'),
        ('ALIGN', (2, 0), (-1, -1), 'CENTER'),
        ('ALIGN', (4, 1), (-1, -1), 'RIGHT'),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f0f6fb')]),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
    ]))
    story.append(items_table)
    story.append(Spacer(1, 6))

    # Totals
    totals = [
        ['', '', '', '', 'Subtotal:', '6,902.50'],
        ['', '', '', '', 'GST (9%):', '621.23'],
        ['', '', '', '', 'TOTAL (SGD):', '7,523.73'],
    ]
    totals_table = Table(totals, colWidths=[1.2*cm, 7.5*cm, 1.5*cm, 1.5*cm, 2.2*cm, 2.5*cm])
    totals_table.setStyle(TableStyle([
        ('FONTSIZE', (0, 0), (-1, -1), 9),
        ('FONTNAME', (4, 0), (4, -1), 'Helvetica-Bold'),
        ('ALIGN', (4, 0), (-1, -1), 'RIGHT'),
        ('FONTNAME', (4, 2), (-1, 2), 'Helvetica-Bold'),
        ('FONTSIZE', (4, 2), (-1, 2), 11),
        ('TEXTCOLOR', (4, 2), (-1, 2), colors.HexColor('#c0392b')),
        ('LINEABOVE', (4, 2), (-1, 2), 1.5, colors.HexColor('#1a5276')),
        ('TOPPADDING', (0, 0), (-1, -1), 3),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 3),
    ]))
    story.append(totals_table)
    story.append(Spacer(1, 20))

    # Payment info
    story.append(HRFlowable(width="100%", thickness=0.5, color=colors.lightgrey))
    story.append(Spacer(1, 8))
    story.append(Paragraph('<b>Payment Details:</b>', ParagraphStyle('PayHead', parent=body, fontSize=9, textColor=colors.HexColor('#1a5276'))))
    pay_info = [
        ['Bank:', 'DBS Bank Ltd'],
        ['Account Name:', 'ACE Building Materials Pte Ltd'],
        ['Account No:', '003-123456-7'],
        ['Swift Code:', 'DBSSSGSG'],
    ]
    pay_table = Table(pay_info, colWidths=[3*cm, 10*cm])
    pay_table.setStyle(TableStyle([
        ('FONTSIZE', (0, 0), (-1, -1), 8),
        ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 2),
    ]))
    story.append(pay_table)
    story.append(Spacer(1, 16))

    story.append(Paragraph('<b>Delivery Note:</b> Goods delivered to Site Office, Marina One Phase 3B, 5 Straits View, on 14 March 2026. Received by: Mr Ahmad bin Ibrahim (Site Supervisor). Delivery Order No: DO-2026-1847.', small))
    story.append(Spacer(1, 8))
    story.append(Paragraph('<b>Terms & Conditions:</b> Late payment subject to 1.5% monthly interest. All goods remain property of ACE Building Materials Pte Ltd until full payment is received. E&OE.', small))
    story.append(Spacer(1, 16))
    story.append(Paragraph('This is a computer-generated invoice. No signature required.', ParagraphStyle('Footer', parent=small, alignment=TA_CENTER)))

    doc.build(story)
    print(f"  ✅ Invoice: {path}")


# ═══════════════════════════════════════════
# 2. PURCHASE ORDER PDF
# ═══════════════════════════════════════════
def build_po():
    path = os.path.join(OUT, 'sample-purchase-order-keppel-construction.pdf')
    doc = SimpleDocTemplate(path, pagesize=A4, topMargin=1.5*cm, bottomMargin=1.5*cm, leftMargin=2*cm, rightMargin=2*cm)
    story = []

    # Company header
    story.append(Paragraph('<b>Keppel Construction Pte Ltd</b>', ParagraphStyle('CompanyName', parent=styles['Title'], fontSize=20, textColor=colors.HexColor('#2c3e50'))))
    story.append(Paragraph('1 HarbourFront Avenue, #18-01 Keppel Bay Tower, Singapore 098632', body))
    story.append(Paragraph('Tel: +65 6270 6666 | procurement@keppelconstruction.com', body))
    story.append(Paragraph('UEN: 197800162H', small))
    story.append(Spacer(1, 8))
    story.append(HRFlowable(width="100%", thickness=2, color=colors.HexColor('#2c3e50')))
    story.append(Spacer(1, 12))

    # PO title
    story.append(Paragraph('<b>PURCHASE ORDER</b>', ParagraphStyle('POTitle', parent=styles['Title'], fontSize=24, textColor=colors.HexColor('#27ae60'), alignment=TA_RIGHT)))
    story.append(Spacer(1, 8))

    # PO details
    po_info = [
        ['', '', 'PO Number:', 'PO-2026-0312'],
        ['Deliver To:', '', 'Date Issued:', '01 March 2026'],
        ['Marina One Phase 3B Site Office', '', 'Required By:', '14 March 2026'],
        ['5 Straits View', '', 'Payment Terms:', 'Net 30'],
        ['Singapore 018725', '', 'Project Code:', 'MO3B-2026'],
        ['Attn: Mr Ahmad bin Ibrahim', '', 'Cost Centre:', 'CC-4521'],
    ]
    po_info_table = Table(po_info, colWidths=[7*cm, 1*cm, 3.5*cm, 5*cm])
    po_info_table.setStyle(TableStyle([
        ('FONTSIZE', (0, 0), (-1, -1), 9),
        ('FONTNAME', (0, 1), (0, 1), 'Helvetica-Bold'),
        ('FONTNAME', (2, 0), (2, -1), 'Helvetica-Bold'),
        ('TEXTCOLOR', (2, 0), (2, -1), colors.HexColor('#2c3e50')),
        ('ALIGN', (2, 0), (2, -1), 'RIGHT'),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 3),
        ('TOPPADDING', (0, 0), (-1, -1), 2),
    ]))
    story.append(po_info_table)
    story.append(Spacer(1, 6))

    # Vendor info
    story.append(Paragraph('<b>Vendor:</b>', ParagraphStyle('VendorLabel', parent=body, textColor=colors.HexColor('#2c3e50'))))
    vendor_info = [
        ['Company:', 'ACE Building Materials Pte Ltd'],
        ['Address:', '15 Tuas Avenue 4, #03-01, Singapore 639380'],
        ['Contact:', 'Ms Linda Ong | +65 6861 2200 | sales@acebm.com.sg'],
        ['Vendor Code:', 'VND-ACE-0045'],
    ]
    vendor_table = Table(vendor_info, colWidths=[2.5*cm, 14*cm])
    vendor_table.setStyle(TableStyle([
        ('FONTSIZE', (0, 0), (-1, -1), 8),
        ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 2),
    ]))
    story.append(vendor_table)
    story.append(Spacer(1, 12))

    # Line items — NOTE: quantities and prices differ from invoice to create discrepancies
    # Steel Rebar: PO says $8.50/unit (invoice charges $8.75 — price discrepancy)
    # Sand: PO says 40 tonnes (invoice says 50 — quantity discrepancy)
    items = [
        ['No.', 'Description', 'Qty', 'Unit', 'Unit Price\n(SGD)', 'Amount\n(SGD)'],
        ['1', 'Portland Cement 50kg Bags\nBrand: Eagle | Grade: OPC 42.5N', '200', 'Bags', '12.50', '2,500.00'],
        ['2', 'Steel Rebar 12mm (Y12)\nLength: 12m | Grade: B500B', '150', 'Pcs', '8.50', '1,275.00'],
        ['3', 'Sand Fine Grade (Washed)\nGrain: 0.15-2mm | Source: Johor', '40', 'Tonnes', '45.00', '1,800.00'],
        ['4', 'Waterproofing Membrane Roll\nBrand: Sika | Type: 315, 1.5mm', '30', 'Rolls', '28.00', '840.00'],
    ]
    items_table = Table(items, colWidths=[1.2*cm, 7.5*cm, 1.5*cm, 1.5*cm, 2.2*cm, 2.5*cm])
    items_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#2c3e50')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 8),
        ('FONTSIZE', (0, 1), (-1, -1), 8),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.lightgrey),
        ('ALIGN', (0, 0), (0, -1), 'CENTER'),
        ('ALIGN', (2, 0), (-1, -1), 'CENTER'),
        ('ALIGN', (4, 1), (-1, -1), 'RIGHT'),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f0f9f0')]),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
    ]))
    story.append(items_table)
    story.append(Spacer(1, 6))

    # Totals
    totals = [
        ['', '', '', '', 'Subtotal:', '6,415.00'],
        ['', '', '', '', 'GST (9%):', '577.35'],
        ['', '', '', '', 'TOTAL (SGD):', '6,992.35'],
    ]
    totals_table = Table(totals, colWidths=[1.2*cm, 7.5*cm, 1.5*cm, 1.5*cm, 2.2*cm, 2.5*cm])
    totals_table.setStyle(TableStyle([
        ('FONTSIZE', (0, 0), (-1, -1), 9),
        ('FONTNAME', (4, 0), (4, -1), 'Helvetica-Bold'),
        ('ALIGN', (4, 0), (-1, -1), 'RIGHT'),
        ('FONTNAME', (4, 2), (-1, 2), 'Helvetica-Bold'),
        ('FONTSIZE', (4, 2), (-1, 2), 11),
        ('TEXTCOLOR', (4, 2), (-1, 2), colors.HexColor('#27ae60')),
        ('LINEABOVE', (4, 2), (-1, 2), 1.5, colors.HexColor('#2c3e50')),
        ('TOPPADDING', (0, 0), (-1, -1), 3),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 3),
    ]))
    story.append(totals_table)
    story.append(Spacer(1, 20))

    # Delivery instructions
    story.append(HRFlowable(width="100%", thickness=0.5, color=colors.lightgrey))
    story.append(Spacer(1, 8))
    story.append(Paragraph('<b>Delivery Instructions:</b>', ParagraphStyle('DelHead', parent=body, fontSize=9, textColor=colors.HexColor('#2c3e50'))))
    story.append(Paragraph('1. Deliver to Marina One Phase 3B site office between 7:00 AM and 5:00 PM, Monday to Saturday.', body))
    story.append(Paragraph('2. All deliveries must be accompanied by a Delivery Order referencing this PO number.', body))
    story.append(Paragraph('3. Cement and sand to be delivered in separate trucks. Rebar to be bundled and tagged by size.', body))
    story.append(Paragraph('4. Site contact: Mr Ahmad bin Ibrahim, +65 9123 4567.', body))
    story.append(Spacer(1, 14))

    # Authorisation
    story.append(HRFlowable(width="100%", thickness=0.5, color=colors.lightgrey))
    story.append(Spacer(1, 8))
    auth_info = [
        ['Prepared By:', 'Approved By:', 'Budget Holder:'],
        ['', '', ''],
        ['___________________', '___________________', '___________________'],
        ['Sarah Tan', 'James Wong', 'David Lim'],
        ['Procurement Officer', 'Procurement Manager', 'Project Director'],
        ['Date: 01 Mar 2026', 'Date: 01 Mar 2026', 'Date: 01 Mar 2026'],
    ]
    auth_table = Table(auth_info, colWidths=[5.5*cm, 5.5*cm, 5.5*cm])
    auth_table.setStyle(TableStyle([
        ('FONTSIZE', (0, 0), (-1, -1), 8),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 3),
        ('TOPPADDING', (0, 0), (-1, -1), 2),
    ]))
    story.append(auth_table)
    story.append(Spacer(1, 12))

    story.append(Paragraph('<b>Terms:</b> This PO is governed by Keppel Construction standard purchase terms. Any variation in quantity, price, or specification requires written approval from the Procurement Manager.', small))
    story.append(Spacer(1, 4))
    story.append(Paragraph('Document Ref: PO-2026-0312 | Printed: 01 March 2026 | Page 1 of 1', ParagraphStyle('Footer', parent=small, alignment=TA_CENTER)))

    doc.build(story)
    print(f"  ✅ Purchase Order: {path}")


if __name__ == '__main__':
    print("Generating Invoice + Purchase Order sample documents...")
    build_invoice()
    build_po()
    print("\nDiscrepancies built into the documents:")
    print("  ⚠️  Steel Rebar: PO says $8.50/unit, Invoice says $8.75/unit (+$0.25 × 150 = $37.50)")
    print("  ❌  Sand Fine Grade: PO says 40 tonnes, Invoice says 50 tonnes (+10 × $45 = $450.00)")
    print("  Total variance: $487.50 (subtotal) / $262.50 excluding GST line items")
    print("Done!")

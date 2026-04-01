#!/usr/bin/env python3
"""Generate a handwritten-style vendor quote PDF for AsiaPC Direct.
   Uses Caveat handwriting font on lined paper.
"""

from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm, cm
from reportlab.lib.colors import HexColor, Color
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import math
import random
import os

OUTPUT_DIR = os.path.dirname(os.path.abspath(__file__))
FONT_DIR = os.path.join(OUTPUT_DIR, "fonts")

W, H = A4
random.seed(42)

# Register handwriting font
pdfmetrics.registerFont(TTFont("Caveat", os.path.join(FONT_DIR, "Caveat.ttf")))


def jitter(val, amount=1.2):
    return val + random.uniform(-amount, amount)


def build_handwritten():
    path = os.path.join(OUTPUT_DIR, "vendor-quote-asiapc-handwritten.pdf")
    c = canvas.Canvas(path, pagesize=A4)

    # ── Background: yellowed paper ──
    c.setFillColor(HexColor("#fdf5e6"))
    c.rect(0, 0, W, H, fill=1, stroke=0)

    # ── Lined paper ──
    line_spacing = 21
    margin_left = 2.5 * cm
    margin_right = W - 1.8 * cm
    top_start = H - 2.8 * cm

    c.setStrokeColor(HexColor("#c0d4e8"))
    c.setLineWidth(0.3)
    yl = top_start
    while yl > 1.5 * cm:
        c.line(margin_left - 0.8 * cm, yl, margin_right + 0.5 * cm, yl)
        yl -= line_spacing

    # Red margin line
    c.setStrokeColor(HexColor("#dba0a0"))
    c.setLineWidth(0.6)
    c.line(margin_left - 0.5 * cm, H - 1.2 * cm, margin_left - 0.5 * cm, 1.2 * cm)

    # ── Ink colors ──
    BLUE = HexColor("#1a3a6b")
    BLACK = HexColor("#1a1a2e")
    RED = HexColor("#9b1c1c")

    x = margin_left
    y = top_start + 5

    def hw(text, size=16, color=BLUE, indent=0, bold=False):
        """Write one line in handwriting font with jitter."""
        nonlocal y
        c.saveState()
        c.setFont("Caveat", size + random.uniform(-0.5, 0.5))
        c.setFillColor(color)
        angle = random.uniform(-0.5, 0.5)
        wx = x + indent
        wy = jitter(y, 1.0)
        c.translate(wx, wy)
        c.rotate(angle)
        c.drawString(0, 0, text)
        c.restoreState()
        y -= line_spacing

    def skip(n=1):
        nonlocal y
        y -= line_spacing * n

    def hw_underline(text, size=18, color=BLUE):
        """Write underlined heading in handwriting."""
        nonlocal y
        c.setFont("Caveat", size)
        c.setFillColor(color)
        tw = c.stringWidth(text, "Caveat", size)
        wx = x
        wy = jitter(y, 0.8)
        c.drawString(wx, wy, text)
        # Wobbly underline
        c.setStrokeColor(color)
        c.setLineWidth(0.9)
        p = c.beginPath()
        p.moveTo(wx, wy - 3)
        for i in range(1, 10):
            px = wx + (tw * i / 9)
            py = wy - 3 + random.uniform(-1.2, 1.2)
            p.lineTo(px, py)
        c.drawPath(p, stroke=1, fill=0)
        y -= line_spacing

    # ── Rubber stamp (top right) ──
    c.saveState()
    sx = W - 5.2 * cm
    sy = H - 3.2 * cm
    c.setStrokeColor(HexColor("#5555bb"))
    c.setLineWidth(1.8)
    c.setFillColor(Color(0.35, 0.35, 0.75, alpha=0.06))
    c.roundRect(sx - 1.2 * cm, sy - 0.6 * cm, 5.2 * cm, 2.4 * cm, 4, fill=1, stroke=1)
    c.setFont("Caveat", 14)
    c.setFillColor(HexColor("#5555bb"))
    c.drawCentredString(sx + 1.4 * cm, sy + 1.1 * cm, "ASIAPC DIRECT")
    c.setFont("Caveat", 10)
    c.drawCentredString(sx + 1.4 * cm, sy + 0.45 * cm, "Sim Lim Square #02-48")
    c.drawCentredString(sx + 1.4 * cm, sy - 0.05 * cm, "Tel: 6333 9988")
    c.setFont("Caveat", 9)
    c.drawCentredString(sx + 1.4 * cm, sy - 0.5 * cm, "UEN: 200898765D")
    c.restoreState()

    # ── Content ──
    hw_underline("Quotation - AsiaPC Direct", 20, BLUE)
    skip(0.15)

    hw("Date: 8 March 2026")
    hw("Ref: APC/Q/2026/0043")
    hw("To: Bright Analytics - Mr Alvin Toh")
    hw("Re: IT Refresh - 50 workstations + server")
    skip(0.2)

    hw("Dear Mr Toh,", color=BLACK)
    skip(0.1)
    hw("Thank you for your enquiry. Please find", color=BLACK)
    hw("our best prices below:", color=BLACK)
    skip(0.25)

    hw_underline("Items & Pricing:", 17, BLUE)
    skip(0.1)

    # Item 1
    hw("1) Desktop PC x 50 units", 15, BLACK)
    hw("   Lenovo V50t Gen2 - i5-12400, 8GB RAM,", 14, BLACK, 10)
    hw("   256GB SSD, Win11 Pro + 21.5\" monitor", 14, BLACK, 10)
    hw("   @ $2,090 /unit ........... $104,500", 15, BLACK, 10)
    skip(0.15)

    # Item 2
    hw("2) Server x 1 unit", 15, BLACK)
    hw("   Lenovo SR250 V2 - Xeon E-2378,", 14, BLACK, 10)
    hw("   32GB ECC, 2x 480GB SSD, Win Svr Essentials", 14, BLACK, 10)
    hw("   @ $6,500 .................. $6,500", 15, BLACK, 10)
    skip(0.15)

    # Item 3
    hw("3) Cabling + switch (basic Cat5e, 50 pts)", 15, BLACK)
    hw("   ............................ $2,500", 15, BLACK, 10)
    skip(0.1)

    # Item 4
    hw("4) Setup labour (2 techs x 3 days)", 15, BLACK)
    hw("   ............................ $6,000", 15, BLACK, 10)
    skip(0.2)

    # Wobbly line above totals
    c.setStrokeColor(BLUE)
    c.setLineWidth(1.0)
    p = c.beginPath()
    lx = x + 3.5 * cm
    p.moveTo(lx, y + line_spacing * 0.5)
    for i in range(18):
        lx += 0.55 * cm
        ly = y + line_spacing * 0.5 + random.uniform(-1, 1)
        p.lineTo(lx, ly)
    c.drawPath(p, stroke=1, fill=0)

    hw("      Subtotal:     $119,500", 17, BLUE, 80)
    hw("      GST 9%:        $10,755", 15, BLUE, 80)
    skip(0.05)
    hw("      TOTAL:        $130,255", 19, RED, 80)

    # Circle the total
    c.saveState()
    cx = x + 80 + 145
    cy = y + line_spacing + 1
    c.setStrokeColor(RED)
    c.setLineWidth(1.5)
    p = c.beginPath()
    for i in range(60):
        angle = (i / 59) * 2 * math.pi
        rx = 105 + random.uniform(-4, 4)
        ry = 13 + random.uniform(-2, 2)
        px = cx + rx * math.cos(angle)
        py = cy + ry * math.sin(angle)
        if i == 0:
            p.moveTo(px, py)
        else:
            p.lineTo(px, py)
    p.close()
    c.drawPath(p, stroke=1, fill=0)
    c.restoreState()

    skip(0.4)

    hw_underline("Terms:", 17, BLUE)
    skip(0.1)
    hw("- Payment: 100% FULL payment before delivery", 14, BLACK)
    hw("  (bank transfer only - no cheque/credit card)", 13, BLACK, 8)
    hw("- Delivery: 6 weeks (ship from China warehouse)", 14, BLACK)
    hw("- Warranty: 1yr manufacturer carry-in", 14, BLACK)
    hw("  (bring to our shop at Sim Lim Square)", 13, BLACK, 8)
    hw("- Support: email only - support@asiapc.com.sg", 14, BLACK)
    hw("- No on-site service. No phone support.", 14, RED)
    skip(0.2)

    hw("* Price is NETT - cannot negotiate further!", 14, RED)
    hw("* Stock subject to availability", 13, BLACK)
    hw("* No refund after payment. Exchange only", 13, BLACK)
    hw("  within 7 days if defective.", 13, BLACK, 8)
    skip(0.3)

    hw("Regards,", 15, BLACK)
    skip(0.15)

    # Signature scribble
    c.setStrokeColor(BLUE)
    c.setLineWidth(1.2)
    sig = c.beginPath()
    sx2 = x + 5
    sy2 = y + 12
    sig.moveTo(sx2, sy2)
    # More fluid signature shape
    points = [(10, 3), (15, -5), (8, -8), (20, 2), (12, 6),
              (18, -3), (10, -6), (15, 1), (20, -2), (8, 4),
              (12, -5), (18, 3), (15, -1), (10, 2), (8, -3)]
    for dx, dy in points:
        sx2 += dx + random.uniform(-2, 2)
        sy2 += dy + random.uniform(-1, 1)
        sig.lineTo(sx2, sy2)
    c.drawPath(sig, stroke=1, fill=0)

    y -= 8
    hw("Tommy Ang", 15, BLACK)
    hw("AsiaPC Direct - Sim Lim Square #02-48", 13, BLACK)
    hw("HP: 9111 2233 | asiapc.com.sg", 13, BLACK)

    # ── Scan artifacts ──
    # Edge shadows
    c.setFillColor(Color(0, 0, 0, alpha=0.03))
    c.rect(0, 0, 6, H, fill=1, stroke=0)
    c.rect(W - 6, 0, 6, H, fill=1, stroke=0)
    c.rect(0, 0, W, 5, fill=1, stroke=0)
    c.rect(0, H - 5, W, 5, fill=1, stroke=0)

    # CamScanner watermark
    c.setFont("Helvetica", 6)
    c.setFillColor(Color(0.65, 0.65, 0.65, alpha=0.5))
    c.drawCentredString(W / 2, 0.8 * cm, "--- Scanned with CamScanner 08/03/2026 15:22 ---")

    c.save()
    print(f"AsiaPC handwritten quote: {path}")


if __name__ == "__main__":
    build_handwritten()

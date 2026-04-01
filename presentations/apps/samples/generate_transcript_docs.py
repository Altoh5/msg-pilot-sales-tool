#!/usr/bin/env python3
"""Generate sample transcript PDF and target course requirements PDF for Transcript Evaluator demo."""

from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, HRFlowable
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT
import os

OUT = os.path.dirname(os.path.abspath(__file__))
styles = getSampleStyleSheet()

# ─── Custom styles ───
title_style = ParagraphStyle('Title2', parent=styles['Title'], fontSize=16, spaceAfter=6)
subtitle_style = ParagraphStyle('Subtitle2', parent=styles['Normal'], fontSize=11, alignment=TA_CENTER, textColor=colors.grey, spaceAfter=12)
heading_style = ParagraphStyle('Heading', parent=styles['Heading2'], fontSize=12, spaceBefore=14, spaceAfter=6, textColor=colors.HexColor('#1a3a5c'))
body_style = ParagraphStyle('Body', parent=styles['Normal'], fontSize=9, leading=12)
small_style = ParagraphStyle('Small', parent=styles['Normal'], fontSize=8, leading=10, textColor=colors.grey)
center_style = ParagraphStyle('Center', parent=styles['Normal'], fontSize=9, alignment=TA_CENTER)

# ═══════════════════════════════════════════
# 1. TRANSCRIPT PDF
# ═══════════════════════════════════════════
def build_transcript():
    path = os.path.join(OUT, 'sample-transcript-rachel-tan.pdf')
    doc = SimpleDocTemplate(path, pagesize=A4, topMargin=1.5*cm, bottomMargin=1.5*cm, leftMargin=2*cm, rightMargin=2*cm)
    story = []

    # Header
    story.append(Paragraph('<b>SINGAPORE POLYTECHNIC</b>', ParagraphStyle('SPHeader', parent=styles['Title'], fontSize=18, textColor=colors.HexColor('#003366'))))
    story.append(Paragraph('Office of Academic Affairs — Official Transcript', subtitle_style))
    story.append(HRFlowable(width="100%", thickness=2, color=colors.HexColor('#003366')))
    story.append(Spacer(1, 10))

    # Student info
    info_data = [
        ['Student Name:', 'Rachel Tan Mei Ling', 'Student ID:', 'SP2021-04582'],
        ['Programme:', 'Diploma in Business Information Technology', 'School:', 'School of Computing'],
        ['Date of Admission:', 'April 2021', 'Date of Graduation:', 'May 2024'],
        ['NRIC (last 4):', '***8921T', 'Cumulative GPA:', '3.52 / 4.00'],
    ]
    info_table = Table(info_data, colWidths=[3.2*cm, 6*cm, 3.5*cm, 4.5*cm])
    info_table.setStyle(TableStyle([
        ('FONTSIZE', (0, 0), (-1, -1), 8),
        ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
        ('FONTNAME', (2, 0), (2, -1), 'Helvetica-Bold'),
        ('TEXTCOLOR', (0, 0), (0, -1), colors.HexColor('#003366')),
        ('TEXTCOLOR', (2, 0), (2, -1), colors.HexColor('#003366')),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
        ('TOPPADDING', (0, 0), (-1, -1), 2),
    ]))
    story.append(info_table)
    story.append(Spacer(1, 12))
    story.append(HRFlowable(width="100%", thickness=0.5, color=colors.lightgrey))

    # Year 1
    story.append(Paragraph('<b>YEAR 1 (2021 – 2022)</b>', heading_style))

    y1_sem1 = [
        ['Module Code', 'Module Title', 'Credit Units', 'Grade', 'Grade Points'],
        ['BIT1001', 'Introduction to Programming', '4', 'A-', '3.7'],
        ['BIT1002', 'Computer Fundamentals', '3', 'B+', '3.3'],
        ['BIT1003', 'Mathematics for IT', '4', 'B', '3.0'],
        ['BIT1004', 'Business Communication', '3', 'A', '4.0'],
        ['GEN1001', 'Critical Thinking & Writing', '2', 'B+', '3.3'],
    ]
    story.append(Paragraph('<i>Semester 1</i>', body_style))
    t1 = Table(y1_sem1, colWidths=[2.5*cm, 7*cm, 2.5*cm, 2*cm, 2.5*cm])
    t1.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#003366')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 8),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.lightgrey),
        ('ALIGN', (2, 0), (-1, -1), 'CENTER'),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f5f8fc')]),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
        ('TOPPADDING', (0, 0), (-1, -1), 3),
    ]))
    story.append(t1)
    story.append(Paragraph('Semester GPA: 3.42 | Credits Earned: 16', small_style))
    story.append(Spacer(1, 6))

    y1_sem2 = [
        ['Module Code', 'Module Title', 'Credit Units', 'Grade', 'Grade Points'],
        ['BIT1005', 'Database Management Systems', '4', 'A', '4.0'],
        ['BIT1006', 'Web Application Development', '4', 'B+', '3.3'],
        ['BIT1007', 'Data Structures & Algorithms', '4', 'C+', '2.3'],
        ['BIT1008', 'Networking Fundamentals', '3', 'B', '3.0'],
        ['GEN1002', 'Innovation & Entrepreneurship', '2', 'A-', '3.7'],
    ]
    story.append(Paragraph('<i>Semester 2</i>', body_style))
    t2 = Table(y1_sem2, colWidths=[2.5*cm, 7*cm, 2.5*cm, 2*cm, 2.5*cm])
    t2.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#003366')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 8),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.lightgrey),
        ('ALIGN', (2, 0), (-1, -1), 'CENTER'),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f5f8fc')]),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
        ('TOPPADDING', (0, 0), (-1, -1), 3),
    ]))
    story.append(t2)
    story.append(Paragraph('Semester GPA: 3.22 | Credits Earned: 17', small_style))

    # Year 2
    story.append(Paragraph('<b>YEAR 2 (2022 – 2023)</b>', heading_style))

    y2_sem1 = [
        ['Module Code', 'Module Title', 'Credit Units', 'Grade', 'Grade Points'],
        ['BIT2001', 'Systems Analysis & Design', '4', 'B', '3.0'],
        ['BIT2002', 'Business Analytics', '4', 'A-', '3.7'],
        ['BIT2003', 'Object-Oriented Programming', '4', 'B+', '3.3'],
        ['BIT2004', 'Cybersecurity Fundamentals', '3', 'B', '3.0'],
        ['GEN2001', 'Professional Ethics', '2', 'A', '4.0'],
    ]
    story.append(Paragraph('<i>Semester 1</i>', body_style))
    t3 = Table(y2_sem1, colWidths=[2.5*cm, 7*cm, 2.5*cm, 2*cm, 2.5*cm])
    t3.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#003366')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 8),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.lightgrey),
        ('ALIGN', (2, 0), (-1, -1), 'CENTER'),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f5f8fc')]),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
        ('TOPPADDING', (0, 0), (-1, -1), 3),
    ]))
    story.append(t3)
    story.append(Paragraph('Semester GPA: 3.36 | Credits Earned: 17', small_style))
    story.append(Spacer(1, 6))

    y2_sem2 = [
        ['Module Code', 'Module Title', 'Credit Units', 'Grade', 'Grade Points'],
        ['BIT2005', 'Project Management', '3', 'B+', '3.3'],
        ['BIT2006', 'Cloud Computing Essentials', '3', 'A-', '3.7'],
        ['BIT2007', 'Mobile Application Development', '4', 'B', '3.0'],
        ['BIT2008', 'IT Service Management', '3', 'B+', '3.3'],
    ]
    story.append(Paragraph('<i>Semester 2</i>', body_style))
    t4 = Table(y2_sem2, colWidths=[2.5*cm, 7*cm, 2.5*cm, 2*cm, 2.5*cm])
    t4.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#003366')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 8),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.lightgrey),
        ('ALIGN', (2, 0), (-1, -1), 'CENTER'),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f5f8fc')]),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
        ('TOPPADDING', (0, 0), (-1, -1), 3),
    ]))
    story.append(t4)
    story.append(Paragraph('Semester GPA: 3.32 | Credits Earned: 13', small_style))

    # Year 3
    story.append(Paragraph('<b>YEAR 3 (2023 – 2024)</b>', heading_style))

    y3 = [
        ['Module Code', 'Module Title', 'Credit Units', 'Grade', 'Grade Points'],
        ['BIT3001', 'Final Year Project (Capstone)', '8', 'A', '4.0'],
        ['BIT3002', 'Industry Internship', '8', 'A', '4.0'],
        ['BIT3003', 'Emerging Technologies Seminar', '2', 'A-', '3.7'],
    ]
    story.append(Paragraph('<i>Semester 1 & 2 (Combined)</i>', body_style))
    t5 = Table(y3, colWidths=[2.5*cm, 7*cm, 2.5*cm, 2*cm, 2.5*cm])
    t5.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#003366')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 8),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.lightgrey),
        ('ALIGN', (2, 0), (-1, -1), 'CENTER'),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f5f8fc')]),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
        ('TOPPADDING', (0, 0), (-1, -1), 3),
    ]))
    story.append(t5)
    story.append(Paragraph('Semester GPA: 3.95 | Credits Earned: 18', small_style))

    story.append(Spacer(1, 14))
    story.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor('#003366')))
    story.append(Spacer(1, 6))

    # Summary
    summary = [
        ['Total Credit Units Earned:', '81', 'Cumulative GPA:', '3.52 / 4.00'],
        ['Award:', 'Diploma in Business Information Technology', 'Classification:', "Distinction (Dean's List — 3 semesters)"],
    ]
    st = Table(summary, colWidths=[4*cm, 5*cm, 3.5*cm, 5*cm])
    st.setStyle(TableStyle([
        ('FONTSIZE', (0, 0), (-1, -1), 9),
        ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
        ('FONTNAME', (2, 0), (2, -1), 'Helvetica-Bold'),
        ('TEXTCOLOR', (0, 0), (0, -1), colors.HexColor('#003366')),
        ('TEXTCOLOR', (2, 0), (2, -1), colors.HexColor('#003366')),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
    ]))
    story.append(st)

    story.append(Spacer(1, 20))
    story.append(Paragraph('This is an official transcript issued by Singapore Polytechnic. Any alteration renders this document invalid.', small_style))
    story.append(Paragraph('Issued: 15 June 2024 | Registrar: Dr. Lim Wei Kiat | Document Ref: SP-TRAN-2024-04582', small_style))

    doc.build(story)
    print(f"  ✅ Transcript: {path}")


# ═══════════════════════════════════════════
# 2. TARGET COURSE REQUIREMENTS PDF
# ═══════════════════════════════════════════
def build_requirements():
    path = os.path.join(OUT, 'target-course-requirements-suss-bsc-is.pdf')
    doc = SimpleDocTemplate(path, pagesize=A4, topMargin=1.5*cm, bottomMargin=1.5*cm, leftMargin=2*cm, rightMargin=2*cm)
    story = []

    # Header
    story.append(Paragraph('<b>SINGAPORE UNIVERSITY OF SOCIAL SCIENCES (SUSS)</b>', ParagraphStyle('SUSSHeader', parent=styles['Title'], fontSize=16, textColor=colors.HexColor('#8B0000'))))
    story.append(Paragraph('School of Science & Technology — Programme Requirements', subtitle_style))
    story.append(HRFlowable(width="100%", thickness=2, color=colors.HexColor('#8B0000')))
    story.append(Spacer(1, 10))

    story.append(Paragraph('<b>Bachelor of Science in Information Systems</b>', ParagraphStyle('ProgTitle', parent=styles['Heading1'], fontSize=14, textColor=colors.HexColor('#8B0000'))))
    story.append(Paragraph('Programme Code: BSC-IS | Duration: 3 years (full-time) / 6 years (part-time) | Total Credits Required: 130', body_style))
    story.append(Spacer(1, 6))

    # Admission
    story.append(Paragraph('<b>ADMISSION REQUIREMENTS</b>', heading_style))
    story.append(Paragraph('• Polytechnic Diploma holders: Minimum GPA 2.5 for standard admission; GPA 3.0+ eligible for advanced standing', body_style))
    story.append(Paragraph('• Advanced Standing: Up to 65 credits may be exempted based on prior learning assessment', body_style))
    story.append(Paragraph('• Minimum grade of B (GPA 3.0) required in relevant modules for credit transfer', body_style))
    story.append(Paragraph('• Partial credit transfer considered for modules with grade B- (GPA 2.7) with bridging requirement', body_style))
    story.append(Spacer(1, 8))

    # Tuition
    story.append(Paragraph('<b>TUITION FEES (2026 INTAKE)</b>', heading_style))
    fees = [
        ['', 'Singapore Citizens', 'Singapore PR', 'International'],
        ['Per Credit Unit', '$185', '$265', '$420'],
        ['Full Programme (130 CU)', '$24,050', '$34,450', '$54,600'],
        ['Per Semester (avg)', '$4,008', '$5,742', '$9,100'],
    ]
    ft = Table(fees, colWidths=[4.5*cm, 4*cm, 4*cm, 4*cm])
    ft.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#8B0000')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 8),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.lightgrey),
        ('ALIGN', (1, 0), (-1, -1), 'CENTER'),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#fdf5f5')]),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
        ('TOPPADDING', (0, 0), (-1, -1), 3),
    ]))
    story.append(ft)
    story.append(Spacer(1, 10))

    # Programme structure
    story.append(Paragraph('<b>PROGRAMME STRUCTURE</b>', heading_style))

    # Year 1
    story.append(Paragraph('<b>Year 1 — Foundation (44 Credit Units)</b>', ParagraphStyle('YearHead', parent=body_style, fontSize=10, textColor=colors.HexColor('#8B0000'), spaceBefore=8, spaceAfter=4)))

    y1_mods = [
        ['Module Code', 'Module Title', 'Credit Units', 'Min Grade', 'Prerequisite'],
        ['IS101', 'Introduction to Information Systems', '4', 'D', 'None'],
        ['IS102', 'Web Development Fundamentals', '4', 'D', 'None'],
        ['CS101', 'Programming Foundations', '4', 'D', 'None'],
        ['CS102', 'Computer Organisation', '4', 'D', 'None'],
        ['IS103', 'Business Process Management', '4', 'D', 'None'],
        ['CS201', 'Data Structures & Algorithms', '4', 'B', 'CS101'],
        ['IS201', 'Database Design & Management', '4', 'B', 'IS101'],
        ['IS202', 'IT Project Management', '4', 'D', 'None'],
        ['IS203', 'Networking & Security Foundations', '4', 'D', 'CS102'],
        ['GEX101', 'Ethics in the Digital Age', '4', 'D', 'None'],
        ['GEX102', 'Statistics for Computing', '4', 'D', 'None'],
    ]
    t_y1 = Table(y1_mods, colWidths=[2.5*cm, 6.5*cm, 2.5*cm, 2*cm, 3*cm])
    t_y1.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#8B0000')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 7.5),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.lightgrey),
        ('ALIGN', (2, 0), (-1, -1), 'CENTER'),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#fdf5f5')]),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 3),
        ('TOPPADDING', (0, 0), (-1, -1), 2),
    ]))
    story.append(t_y1)

    # Year 2
    story.append(Paragraph('<b>Year 2 — Core (44 Credit Units)</b>', ParagraphStyle('YearHead2', parent=body_style, fontSize=10, textColor=colors.HexColor('#8B0000'), spaceBefore=10, spaceAfter=4)))

    y2_mods = [
        ['Module Code', 'Module Title', 'Credit Units', 'Min Grade', 'Prerequisite'],
        ['IS205', 'Business Intelligence & Analytics', '4', 'B', 'IS201'],
        ['IS301', 'Systems Analysis & Design', '4', 'B', 'IS103'],
        ['IS302', 'Enterprise Architecture', '4', 'D', 'IS301'],
        ['IS303', 'Cloud Computing & DevOps', '4', 'D', 'IS203'],
        ['IS304', 'Information Security Management', '4', 'B', 'IS203'],
        ['IS305', 'Software Engineering', '4', 'D', 'CS201'],
        ['IS306', 'Data Analytics with Python', '4', 'D', 'IS205'],
        ['BUS301', 'Project Management Professional', '4', 'D', 'IS202'],
        ['BUS302', 'Digital Transformation Strategy', '4', 'D', 'IS103'],
        ['GEX201', 'Communication for IT Professionals', '4', 'D', 'None'],
        ['ELEC01', 'Elective Module 1 (choose from list)', '4', 'D', 'Varies'],
    ]
    t_y2 = Table(y2_mods, colWidths=[2.5*cm, 6.5*cm, 2.5*cm, 2*cm, 3*cm])
    t_y2.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#8B0000')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 7.5),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.lightgrey),
        ('ALIGN', (2, 0), (-1, -1), 'CENTER'),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#fdf5f5')]),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 3),
        ('TOPPADDING', (0, 0), (-1, -1), 2),
    ]))
    story.append(t_y2)

    # Year 3
    story.append(Paragraph('<b>Year 3 — Specialisation & Capstone (42 Credit Units)</b>', ParagraphStyle('YearHead3', parent=body_style, fontSize=10, textColor=colors.HexColor('#8B0000'), spaceBefore=10, spaceAfter=4)))

    y3_mods = [
        ['Module Code', 'Module Title', 'Credit Units', 'Min Grade', 'Prerequisite'],
        ['IS401', 'AI & Machine Learning for Business', '4', 'D', 'IS306'],
        ['IS402', 'Cybersecurity Governance & Risk', '4', 'D', 'IS304'],
        ['IS403', 'IT Governance & Compliance', '4', 'D', 'IS302'],
        ['IS490', 'Capstone Project', '8', 'B', 'Year 2 complete'],
        ['IS491', 'Industry Attachment / Internship', '8', 'Pass', 'Year 2 complete'],
        ['ELEC02', 'Elective Module 2', '4', 'D', 'Varies'],
        ['ELEC03', 'Elective Module 3', '4', 'D', 'Varies'],
        ['ELEC04', 'Elective Module 4 (or Minor)', '4', 'D', 'Varies'],
        ['GEX301', 'Integrated Work Study Programme', '2', 'Pass', 'None'],
    ]
    t_y3 = Table(y3_mods, colWidths=[2.5*cm, 6.5*cm, 2.5*cm, 2*cm, 3*cm])
    t_y3.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#8B0000')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 7.5),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.lightgrey),
        ('ALIGN', (2, 0), (-1, -1), 'CENTER'),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#fdf5f5')]),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 3),
        ('TOPPADDING', (0, 0), (-1, -1), 2),
    ]))
    story.append(t_y3)

    story.append(Spacer(1, 12))
    story.append(HRFlowable(width="100%", thickness=1, color=colors.HexColor('#8B0000')))
    story.append(Spacer(1, 6))

    # Advanced standing policy
    story.append(Paragraph('<b>ADVANCED STANDING & CREDIT TRANSFER POLICY</b>', heading_style))
    story.append(Paragraph('1. Polytechnic diploma holders with GPA ≥ 3.0 are eligible for advanced standing assessment.', body_style))
    story.append(Paragraph('2. Maximum exemption: 65 credit units (50% of programme). Students must complete at least 65 CU at SUSS.', body_style))
    story.append(Paragraph('3. Module mapping requires minimum grade of B (GPA 3.0) in the equivalent module for full exemption.', body_style))
    story.append(Paragraph('4. Modules with grade B- (GPA 2.7-2.9) may receive partial credit with a mandatory bridging assessment.', body_style))
    story.append(Paragraph('5. Capstone, internship, and elective modules cannot be exempted via credit transfer.', body_style))
    story.append(Paragraph('6. Credit transfers are assessed on a module-by-module basis by the Programme Director.', body_style))
    story.append(Paragraph('7. Students granted advanced standing to Year 2 typically complete the degree in 2 years (full-time).', body_style))

    story.append(Spacer(1, 14))
    story.append(Paragraph('Document Ref: SUSS-SST-BSC-IS-2026-v3.1 | Effective: January 2026 | Approved by: Academic Board', small_style))
    story.append(Paragraph('For enquiries: admissions@suss.edu.sg | +65 6248 9777', small_style))

    doc.build(story)
    print(f"  ✅ Course Requirements: {path}")


if __name__ == '__main__':
    print("Generating Transcript Evaluator sample documents...")
    build_transcript()
    build_requirements()
    print("Done!")

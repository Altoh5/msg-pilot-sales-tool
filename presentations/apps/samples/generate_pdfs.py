#!/usr/bin/env python3
"""Generate sample CV and Job Description PDFs for Smart Recruiter demo."""

from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm, cm
from reportlab.lib.colors import HexColor
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    HRFlowable, KeepTogether
)
from reportlab.lib import colors
import os

OUTPUT_DIR = os.path.dirname(os.path.abspath(__file__))

# Colors
NAVY = HexColor("#1a2744")
DARK_GRAY = HexColor("#333333")
MID_GRAY = HexColor("#666666")
LIGHT_GRAY = HexColor("#999999")
ACCENT = HexColor("#2563eb")
ACCENT_LIGHT = HexColor("#e8eefb")
DIVIDER = HexColor("#d1d5db")
WHITE = colors.white

# ─── Styles ────────────────────────────────────────────────────────────────

def cv_styles():
    return {
        "name": ParagraphStyle("name", fontName="Helvetica-Bold", fontSize=22, textColor=NAVY, alignment=TA_CENTER, spaceAfter=4),
        "contact": ParagraphStyle("contact", fontName="Helvetica", fontSize=9, textColor=MID_GRAY, alignment=TA_CENTER, spaceAfter=2),
        "section": ParagraphStyle("section", fontName="Helvetica-Bold", fontSize=11, textColor=ACCENT, spaceBefore=14, spaceAfter=4, borderPadding=(0, 0, 2, 0)),
        "body": ParagraphStyle("body", fontName="Helvetica", fontSize=9.5, textColor=DARK_GRAY, leading=13, alignment=TA_JUSTIFY),
        "company": ParagraphStyle("company", fontName="Helvetica-Bold", fontSize=10, textColor=NAVY, spaceBefore=6, spaceAfter=1),
        "role_date": ParagraphStyle("role_date", fontName="Helvetica-Oblique", fontSize=9, textColor=MID_GRAY, spaceAfter=3),
        "bullet": ParagraphStyle("bullet", fontName="Helvetica", fontSize=9, textColor=DARK_GRAY, leading=12.5, leftIndent=12, bulletIndent=0, spaceBefore=1),
        "tech": ParagraphStyle("tech", fontName="Helvetica-Oblique", fontSize=8.5, textColor=LIGHT_GRAY, leftIndent=12, spaceBefore=2, spaceAfter=2),
        "gap": ParagraphStyle("gap", fontName="Helvetica-Oblique", fontSize=9, textColor=HexColor("#b45309"), spaceBefore=6, spaceAfter=2, leftIndent=12),
        "skill_label": ParagraphStyle("skill_label", fontName="Helvetica-Bold", fontSize=9, textColor=NAVY),
        "skill_value": ParagraphStyle("skill_value", fontName="Helvetica", fontSize=9, textColor=DARK_GRAY),
    }


def jd_styles():
    return {
        "title": ParagraphStyle("title", fontName="Helvetica-Bold", fontSize=20, textColor=NAVY, alignment=TA_CENTER, spaceAfter=4),
        "subtitle": ParagraphStyle("subtitle", fontName="Helvetica", fontSize=11, textColor=MID_GRAY, alignment=TA_CENTER, spaceAfter=2),
        "meta": ParagraphStyle("meta", fontName="Helvetica", fontSize=9, textColor=MID_GRAY, alignment=TA_CENTER, spaceAfter=2),
        "section": ParagraphStyle("section", fontName="Helvetica-Bold", fontSize=11, textColor=ACCENT, spaceBefore=16, spaceAfter=4),
        "body": ParagraphStyle("body", fontName="Helvetica", fontSize=9.5, textColor=DARK_GRAY, leading=13, alignment=TA_JUSTIFY),
        "bullet": ParagraphStyle("bullet", fontName="Helvetica", fontSize=9.5, textColor=DARK_GRAY, leading=13, leftIndent=14, bulletIndent=0, spaceBefore=2),
        "comp_label": ParagraphStyle("comp_label", fontName="Helvetica-Bold", fontSize=9.5, textColor=NAVY),
        "comp_value": ParagraphStyle("comp_value", fontName="Helvetica", fontSize=9.5, textColor=DARK_GRAY),
    }

# ─── Helpers ───────────────────────────────────────────────────────────────

def section_divider():
    return HRFlowable(width="100%", thickness=0.5, color=DIVIDER, spaceBefore=2, spaceAfter=6)

def bullet_item(text, style):
    return Paragraph(f"<bullet>&bull;</bullet> {text}", style)

# ─── CV PDF ────────────────────────────────────────────────────────────────

def build_cv():
    path = os.path.join(OUTPUT_DIR, "sample-cv-junior-ai-engineer.pdf")
    doc = SimpleDocTemplate(path, pagesize=A4,
                            topMargin=1.8*cm, bottomMargin=1.5*cm,
                            leftMargin=2*cm, rightMargin=2*cm)
    s = cv_styles()
    story = []

    # Header
    story.append(Paragraph("MARCUS LIM WEI JIE", s["name"]))
    story.append(Paragraph("marcus.lim@email.com  |  +65 9876 5432  |  linkedin.com/in/marcuslimwj", s["contact"]))
    story.append(Paragraph("Singapore", s["contact"]))
    story.append(Spacer(1, 6))
    story.append(HRFlowable(width="100%", thickness=1.5, color=ACCENT, spaceBefore=0, spaceAfter=8))

    # Summary
    story.append(Paragraph("PROFESSIONAL SUMMARY", s["section"]))
    story.append(section_divider())
    story.append(Paragraph(
        "AI Engineer with 5 years of experience in machine learning, NLP, and data pipeline development. "
        "Built and deployed production ML models across fintech and analytics domains. Passionate about "
        "building scalable AI systems and seeking to transition into a senior engineering role with product impact.",
        s["body"]
    ))

    # Experience
    story.append(Paragraph("WORK EXPERIENCE", s["section"]))
    story.append(section_divider())

    # Job 1
    story.append(Paragraph("DataSpark Pte Ltd", s["company"]))
    story.append(Paragraph("AI Engineer  |  January 2024 - Present  (1 year 6 months)", s["role_date"]))
    for b in [
        "Built NLP pipelines for sentiment analysis on customer feedback using Python, spaCy, and HuggingFace Transformers",
        "Deployed 3 ML models to production using FastAPI and Docker containers on AWS",
        "Collaborated with product team on recommendation engine that improved click-through rate by 18%",
        "Implemented model monitoring dashboards and automated alerting for production models",
    ]:
        story.append(bullet_item(b, s["bullet"]))
    story.append(Paragraph("Tech: Python, PyTorch, FastAPI, Docker, AWS SageMaker, spaCy, HuggingFace", s["tech"]))

    # Job 2
    story.append(Paragraph("Qorvis Analytics", s["company"]))
    story.append(Paragraph("Machine Learning Engineer  |  March 2022 - September 2023  (1 year 7 months)", s["role_date"]))
    for b in [
        "Developed credit scoring models for fintech clients using XGBoost and LightGBM, achieving 0.87 AUC",
        "Built automated feature engineering pipelines in Apache Airflow processing 2M+ records daily",
        "Created real-time model monitoring dashboards in Streamlit for stakeholder visibility",
        "Worked with data engineering team to optimize BigQuery queries, reducing costs by 30%",
    ]:
        story.append(bullet_item(b, s["bullet"]))
    story.append(Paragraph("Tech: Python, scikit-learn, XGBoost, LightGBM, Airflow, Streamlit, GCP BigQuery", s["tech"]))

    # Gap 1
    story.append(Paragraph("October 2021 - February 2022  (5 months)  -  Career break / travel", s["gap"]))

    # Job 3
    story.append(Paragraph("TechBridge Solutions", s["company"]))
    story.append(Paragraph("Data Analyst, promoted to Junior ML Engineer  |  June 2020 - September 2021  (1 year 4 months)", s["role_date"]))
    for b in [
        "Started as data analyst creating BI reports; transitioned to ML role after completing internal AI training program",
        "Built classification models for customer churn prediction (logistic regression, random forest)",
        "Maintained and improved ETL pipelines in SQL and Python for daily data processing",
        "Created Tableau dashboards used by 15+ business stakeholders for weekly reporting",
    ]:
        story.append(bullet_item(b, s["bullet"]))
    story.append(Paragraph("Tech: Python, SQL, Pandas, scikit-learn, Tableau, PostgreSQL", s["tech"]))

    # Gap 2
    story.append(Paragraph("January 2020 - May 2020  (5 months)  -  Job search after graduation + freelance data projects", s["gap"]))

    # Education
    story.append(Paragraph("EDUCATION", s["section"]))
    story.append(section_divider())
    story.append(Paragraph("National University of Singapore (NUS)", s["company"]))
    story.append(Paragraph("Bachelor of Science in Computer Science  |  Graduated 2019", s["role_date"]))
    story.append(Paragraph("GPA: 3.4 / 5.0  |  Focus: Artificial Intelligence &amp; Machine Learning electives", s["body"]))

    # Certifications
    story.append(Paragraph("CERTIFICATIONS", s["section"]))
    story.append(section_divider())
    for cert in [
        "AWS Certified Machine Learning - Specialty (2024)",
        "Google Professional Machine Learning Engineer (2023)",
        "DeepLearning.AI TensorFlow Developer Certificate (2021)",
    ]:
        story.append(bullet_item(cert, s["bullet"]))

    # Skills
    story.append(Paragraph("TECHNICAL SKILLS", s["section"]))
    story.append(section_divider())

    skills_data = [
        ["Strong:", "Python, PyTorch, scikit-learn, NLP (spaCy, HuggingFace), Docker, FastAPI"],
        ["Moderate:", "AWS (SageMaker, EC2, S3), GCP (Vertex AI, BigQuery), Apache Airflow"],
        ["Basic:", "Kubernetes, Terraform, LangChain, RAG systems, LLM fine-tuning"],
        ["Gaps:", "No computer vision experience, limited MLOps/CI-CD for ML, no team leadership experience"],
    ]
    for label, value in skills_data:
        t = Table(
            [[Paragraph(label, s["skill_label"]), Paragraph(value, s["skill_value"])]],
            colWidths=[55, None],
            hAlign="LEFT"
        )
        t.setStyle(TableStyle([
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("TOPPADDING", (0, 0), (-1, -1), 1),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 1),
            ("LEFTPADDING", (0, 0), (0, 0), 0),
        ]))
        story.append(t)

    # Projects
    story.append(Paragraph("PROJECTS &amp; CONTRIBUTIONS", s["section"]))
    story.append(section_divider())
    for b in [
        "Open-source contributor to HuggingFace Transformers library (3 merged pull requests)",
        "Personal project: Resume Parser using GPT-4 API + LangChain - 120 GitHub stars",
    ]:
        story.append(bullet_item(b, s["bullet"]))

    # Languages
    story.append(Paragraph("LANGUAGES", s["section"]))
    story.append(section_divider())
    story.append(Paragraph("English (fluent)  |  Mandarin (native)  |  Malay (conversational)", s["body"]))

    doc.build(story)
    print(f"CV created: {path}")


# ─── JD PDF ────────────────────────────────────────────────────────────────

def build_jd():
    path = os.path.join(OUTPUT_DIR, "job-description-senior-ai-engineer-pm.pdf")
    doc = SimpleDocTemplate(path, pagesize=A4,
                            topMargin=2*cm, bottomMargin=1.5*cm,
                            leftMargin=2.2*cm, rightMargin=2.2*cm)
    s = jd_styles()
    story = []

    # Header
    story.append(Paragraph("FinTech Solutions Pte Ltd", s["meta"]))
    story.append(Spacer(1, 4))
    story.append(Paragraph("Senior AI Engineer, Product Manager", s["title"]))
    story.append(Paragraph("AI &amp; Product Innovation Department", s["subtitle"]))
    story.append(Paragraph("Singapore (Hybrid - 3 days in office)  |  Full-Time  |  Posted March 2026", s["meta"]))
    story.append(Spacer(1, 4))
    story.append(HRFlowable(width="100%", thickness=1.5, color=ACCENT, spaceBefore=0, spaceAfter=8))

    # About
    story.append(Paragraph("ABOUT US", s["section"]))
    story.append(section_divider())
    story.append(Paragraph(
        "FinTech Solutions is a Series B fintech startup (SGD 45M raised) building AI-powered financial "
        "tools for SMEs across Southeast Asia. Our products serve 2,000+ businesses and process SGD 500M "
        "in transactions monthly. We are backed by leading VCs including Sequoia Southeast Asia and "
        "GIC Ventures. Our engineering team of 35 is headquartered in Singapore with a satellite office in Ho Chi Minh City.",
        s["body"]
    ))

    # Role
    story.append(Paragraph("THE ROLE", s["section"]))
    story.append(section_divider())
    story.append(Paragraph(
        "We are looking for a Senior AI Engineer who can bridge the gap between technical AI development "
        "and product strategy. You will lead a team of 4 engineers, own the ML product roadmap, and work "
        "directly with the CTO and Head of Product to shape the next generation of our AI-powered financial tools. "
        "This is a high-impact role with significant autonomy and visibility to senior leadership.",
        s["body"]
    ))

    # Responsibilities
    story.append(Paragraph("KEY RESPONSIBILITIES", s["section"]))
    story.append(section_divider())
    for b in [
        "Lead the design and development of production ML systems including recommendation engines, fraud detection, and credit scoring models",
        "Own the AI product roadmap - prioritize features, define success metrics, and manage stakeholder expectations across business and engineering teams",
        "Architect scalable ML pipelines capable of handling 10M+ daily predictions with 99.9% uptime",
        "Mentor and grow a team of 4 junior-to-mid level AI engineers through code reviews, 1:1s, and career development",
        "Collaborate with Product, Engineering, and Business teams to translate complex business problems into ML solutions with measurable impact",
        "Establish MLOps best practices: CI/CD for ML, model versioning, monitoring, A/B testing frameworks, and automated retraining pipelines",
        "Present technical strategy and AI roadmap to leadership team and board of directors quarterly",
        "Stay current with AI/ML research and evaluate emerging technologies (LLMs, GenAI) for product integration",
    ]:
        story.append(bullet_item(b, s["bullet"]))

    # Must-have
    story.append(Paragraph("MUST-HAVE REQUIREMENTS", s["section"]))
    story.append(section_divider())
    for b in [
        "<b>6+ years</b> of experience in ML/AI engineering with production systems (not just research or prototyping)",
        "<b>Strong Python</b> proficiency with PyTorch or TensorFlow for model development and training",
        "Proven experience <b>deploying models at scale</b> using AWS SageMaker, GCP Vertex AI, or equivalent cloud ML platforms",
        "Demonstrated experience <b>leading or mentoring</b> engineering teams of 2+ people",
        "Strong understanding of <b>MLOps</b>: model versioning (MLflow, Weights &amp; Biases), monitoring, and automated retraining",
        "Hands-on experience with <b>NLP</b> AND at least one of: computer vision, recommendation systems, or fraud detection",
        "Excellent communication skills - ability to explain complex AI concepts to non-technical stakeholders and C-suite executives",
    ]:
        story.append(bullet_item(b, s["bullet"]))

    # Nice-to-have
    story.append(Paragraph("NICE-TO-HAVE", s["section"]))
    story.append(section_divider())
    for b in [
        "Experience in fintech, banking, or financial services domain",
        "Familiarity with LLM/GenAI applications (RAG pipelines, AI agents, model fine-tuning)",
        "Product management experience or certification (e.g., CSPO, Pragmatic Institute)",
        "Experience with Kubernetes, Terraform, or infrastructure-as-code for ML workloads",
        "Published research papers or significant open-source contributions in ML/AI",
    ]:
        story.append(bullet_item(b, s["bullet"]))

    # Compensation
    story.append(Paragraph("COMPENSATION &amp; BENEFITS", s["section"]))
    story.append(section_divider())

    comp_data = [
        ["Base Salary:", "SGD 12,000 - 16,000 / month (commensurate with experience)"],
        ["Annual Bonus:", "2 - 4 months (performance-based)"],
        ["Equity:", "Stock options (ESOP) with 4-year vesting"],
        ["Health:", "Comprehensive health insurance + dental for employee and dependents"],
        ["Learning:", "SGD 2,000 annual learning and conference budget"],
        ["Flexibility:", "Hybrid work (3 days office, 2 days remote), flexible hours"],
        ["Leave:", "18 days annual leave + birthday leave + wellness days"],
    ]
    for label, value in comp_data:
        t = Table(
            [[Paragraph(label, s["comp_label"]), Paragraph(value, s["comp_value"])]],
            colWidths=[85, None],
            hAlign="LEFT"
        )
        t.setStyle(TableStyle([
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("TOPPADDING", (0, 0), (-1, -1), 2),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 2),
            ("LEFTPADDING", (0, 0), (0, 0), 0),
        ]))
        story.append(t)

    # How to apply
    story.append(Paragraph("HOW TO APPLY", s["section"]))
    story.append(section_divider())
    story.append(Paragraph(
        "Send your CV and a brief cover letter to <b>careers@fintechsolutions.sg</b> with the subject line "
        "\"Senior AI Engineer - [Your Name]\". Shortlisted candidates will be contacted within 5 business days.",
        s["body"]
    ))
    story.append(Spacer(1, 12))
    story.append(Paragraph(
        "FinTech Solutions is an equal opportunity employer. We celebrate diversity and are committed to "
        "creating an inclusive environment for all employees.",
        ParagraphStyle("footer", fontName="Helvetica-Oblique", fontSize=8, textColor=LIGHT_GRAY, alignment=TA_CENTER)
    ))

    doc.build(story)
    print(f"JD created: {path}")


# ─── Main ──────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    build_cv()
    build_jd()
    print("\nDone! Both PDFs are ready for the Smart Recruiter demo.")

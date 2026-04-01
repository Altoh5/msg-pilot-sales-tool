#!/usr/bin/env python3
"""Generate 2 more CVs for Smart Recruiter demo:
   1. Sarah Lim — well-qualified, exceeds requirements (94% match)
   2. David Ong — underqualified, legacy stack, poor fit (72% match)
"""

from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm, cm
from reportlab.lib.colors import HexColor
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    HRFlowable
)
from reportlab.lib import colors
import os

OUTPUT_DIR = os.path.dirname(os.path.abspath(__file__))

NAVY = HexColor("#1a2744")
DARK_GRAY = HexColor("#333333")
MID_GRAY = HexColor("#666666")
LIGHT_GRAY = HexColor("#999999")
ACCENT = HexColor("#2563eb")
DIVIDER = HexColor("#d1d5db")


def cv_styles():
    return {
        "name": ParagraphStyle("name", fontName="Helvetica-Bold", fontSize=22, textColor=NAVY, alignment=TA_CENTER, spaceAfter=4),
        "contact": ParagraphStyle("contact", fontName="Helvetica", fontSize=9, textColor=MID_GRAY, alignment=TA_CENTER, spaceAfter=2),
        "section": ParagraphStyle("section", fontName="Helvetica-Bold", fontSize=11, textColor=ACCENT, spaceBefore=14, spaceAfter=4),
        "body": ParagraphStyle("body", fontName="Helvetica", fontSize=9.5, textColor=DARK_GRAY, leading=13, alignment=TA_JUSTIFY),
        "company": ParagraphStyle("company", fontName="Helvetica-Bold", fontSize=10, textColor=NAVY, spaceBefore=6, spaceAfter=1),
        "role_date": ParagraphStyle("role_date", fontName="Helvetica-Oblique", fontSize=9, textColor=MID_GRAY, spaceAfter=3),
        "bullet": ParagraphStyle("bullet", fontName="Helvetica", fontSize=9, textColor=DARK_GRAY, leading=12.5, leftIndent=12, bulletIndent=0, spaceBefore=1),
        "tech": ParagraphStyle("tech", fontName="Helvetica-Oblique", fontSize=8.5, textColor=LIGHT_GRAY, leftIndent=12, spaceBefore=2, spaceAfter=2),
        "skill_label": ParagraphStyle("skill_label", fontName="Helvetica-Bold", fontSize=9, textColor=NAVY),
        "skill_value": ParagraphStyle("skill_value", fontName="Helvetica", fontSize=9, textColor=DARK_GRAY),
    }


def section_divider():
    return HRFlowable(width="100%", thickness=0.5, color=DIVIDER, spaceBefore=2, spaceAfter=6)


def bullet_item(text, style):
    return Paragraph(f"<bullet>&bull;</bullet> {text}", style)


# ═══════════════════════════════════════════════════════════════════════════
# CV 1: Sarah Lim — Strong candidate, 6 years, NLP + Rec Systems, team lead
# Matches prototype: Rank 1, Score 94, Gap: No Kafka experience
# ═══════════════════════════════════════════════════════════════════════════

def build_sarah():
    path = os.path.join(OUTPUT_DIR, "sample-cv-sarah-lim-senior.pdf")
    doc = SimpleDocTemplate(path, pagesize=A4,
                            topMargin=1.8*cm, bottomMargin=1.5*cm,
                            leftMargin=2*cm, rightMargin=2*cm)
    s = cv_styles()
    story = []

    # Header
    story.append(Paragraph("SARAH LIM MEI XUAN", s["name"]))
    story.append(Paragraph("sarah.lim@email.com  |  +65 8234 5678  |  linkedin.com/in/sarahlimai", s["contact"]))
    story.append(Paragraph("Singapore  |  github.com/sarahlim-ml", s["contact"]))
    story.append(Spacer(1, 6))
    story.append(HRFlowable(width="100%", thickness=1.5, color=ACCENT, spaceBefore=0, spaceAfter=8))

    # Summary
    story.append(Paragraph("PROFESSIONAL SUMMARY", s["section"]))
    story.append(section_divider())
    story.append(Paragraph(
        "Senior AI Engineer with 6 years of hands-on experience building and deploying production ML systems "
        "at scale. Strong expertise in NLP and recommendation systems, with proven track record leading "
        "engineering teams. Experienced in end-to-end MLOps pipelines, model monitoring, and A/B testing. "
        "Passionate about translating complex business problems into measurable AI solutions.",
        s["body"]
    ))

    # Experience
    story.append(Paragraph("WORK EXPERIENCE", s["section"]))
    story.append(section_divider())

    # Job 1 — current
    story.append(Paragraph("GovTech Singapore", s["company"]))
    story.append(Paragraph("Senior AI Engineer &amp; Tech Lead  |  April 2023 - Present  (2 years)", s["role_date"]))
    for b in [
        "Lead a team of 3 ML engineers building NLP systems for government document processing and citizen services",
        "Architected production recommendation engine serving 2M+ daily predictions for government service portal",
        "Established MLOps pipeline: automated training, model versioning (MLflow), CI/CD for ML, and A/B testing framework",
        "Built named entity recognition (NER) system achieving 94% F1 score for multi-language document classification",
        "Presented AI strategy and roadmap to Director-level stakeholders quarterly",
        "Mentored 2 junior engineers through structured 1:1s and code review processes",
    ]:
        story.append(bullet_item(b, s["bullet"]))
    story.append(Paragraph("Tech: Python, PyTorch, HuggingFace, AWS SageMaker, MLflow, Airflow, Docker, Kubernetes", s["tech"]))

    # Job 2
    story.append(Paragraph("Shopee (Sea Group)", s["company"]))
    story.append(Paragraph("Machine Learning Engineer  |  January 2021 - March 2023  (2 years 3 months)", s["role_date"]))
    for b in [
        "Built real-time product recommendation engine processing 15M+ daily events using collaborative filtering and deep learning",
        "Developed fraud detection model (XGBoost + neural network ensemble) reducing fraudulent transactions by 34%",
        "Implemented NLP pipeline for review sentiment analysis across 5 languages (EN, ZH, MS, TH, VI) using multilingual BERT",
        "Optimized model serving latency from 120ms to 35ms through model quantization and TensorRT optimization",
        "Collaborated with product managers to define success metrics and translate business KPIs into ML objectives",
    ]:
        story.append(bullet_item(b, s["bullet"]))
    story.append(Paragraph("Tech: Python, TensorFlow, PyTorch, Spark, AWS (SageMaker, EC2, S3), Airflow, Redis, Docker", s["tech"]))

    # Job 3
    story.append(Paragraph("Grab Holdings", s["company"]))
    story.append(Paragraph("Junior Data Scientist  |  June 2019 - December 2020  (1 year 7 months)", s["role_date"]))
    for b in [
        "Built driver demand forecasting models using LSTM and gradient boosting, improving allocation efficiency by 12%",
        "Developed automated feature engineering pipelines in PySpark processing 50M+ daily ride records",
        "Created Streamlit dashboards for real-time model performance monitoring used by operations team",
        "Collaborated with data engineering team on ETL pipeline optimization, reducing processing time by 40%",
    ]:
        story.append(bullet_item(b, s["bullet"]))
    story.append(Paragraph("Tech: Python, PySpark, scikit-learn, TensorFlow, GCP (BigQuery, Vertex AI), Streamlit", s["tech"]))

    # Education
    story.append(Paragraph("EDUCATION", s["section"]))
    story.append(section_divider())
    story.append(Paragraph("National University of Singapore (NUS)", s["company"]))
    story.append(Paragraph("Bachelor of Computing (Honours) in Computer Science  |  Graduated 2019", s["role_date"]))
    story.append(Paragraph("First Class Honours  |  Dean's List 2017, 2018  |  Specialisation: Artificial Intelligence", s["body"]))
    story.append(Spacer(1, 4))
    story.append(Paragraph("NUS School of Computing", s["company"]))
    story.append(Paragraph("Graduate Certificate in Machine Learning  |  2021", s["role_date"]))

    # Certifications
    story.append(Paragraph("CERTIFICATIONS", s["section"]))
    story.append(section_divider())
    for cert in [
        "AWS Certified Machine Learning - Specialty (2023)",
        "Google Professional Machine Learning Engineer (2022)",
        "Certified Kubernetes Application Developer - CKAD (2023)",
        "DeepLearning.AI Deep Learning Specialization (2020)",
    ]:
        story.append(bullet_item(cert, s["bullet"]))

    # Skills
    story.append(Paragraph("TECHNICAL SKILLS", s["section"]))
    story.append(section_divider())
    skills_data = [
        ["Strong:", "Python, PyTorch, TensorFlow, NLP (HuggingFace, spaCy), Recommendation Systems, Spark"],
        ["Strong:", "AWS (SageMaker, EC2, S3, Lambda), MLflow, Airflow, Docker, FastAPI"],
        ["Moderate:", "Kubernetes, Terraform, GCP (Vertex AI, BigQuery), CI/CD for ML, LangChain"],
        ["Basic:", "Rust, Go, Ray Serve, Triton Inference Server"],
        ["Gaps:", "No Kafka/streaming experience, limited computer vision work"],
    ]
    for label, value in skills_data:
        t = Table(
            [[Paragraph(label, s["skill_label"]), Paragraph(value, s["skill_value"])]],
            colWidths=[55, None], hAlign="LEFT"
        )
        t.setStyle(TableStyle([
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("TOPPADDING", (0, 0), (-1, -1), 1),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 1),
            ("LEFTPADDING", (0, 0), (0, 0), 0),
        ]))
        story.append(t)

    # Publications & Contributions
    story.append(Paragraph("PUBLICATIONS &amp; CONTRIBUTIONS", s["section"]))
    story.append(section_divider())
    for b in [
        'Co-author: "Scalable Multi-Language NER for Government Document Processing" — EMNLP Workshop 2024',
        "Open-source: Contributed to HuggingFace Transformers (5 merged PRs on multilingual models)",
        "Speaker: AI Singapore meetup — \"Production ML at Scale: Lessons from GovTech\" (2024)",
        "Personal project: Southeast Asian language sentiment classifier — 800+ GitHub stars",
    ]:
        story.append(bullet_item(b, s["bullet"]))

    # Languages
    story.append(Paragraph("LANGUAGES", s["section"]))
    story.append(section_divider())
    story.append(Paragraph("English (fluent)  |  Mandarin (native)  |  Malay (conversational)  |  Japanese (basic — JLPT N3)", s["body"]))

    doc.build(story)
    print(f"Sarah Lim CV: {path}")


# ═══════════════════════════════════════════════════════════════════════════
# CV 2: David Ong — Underqualified, legacy stack, no cloud, no leadership
# Matches prototype: Rank 5, Score 72, Gap: Legacy stack, no cloud-native
# ═══════════════════════════════════════════════════════════════════════════

def build_david():
    path = os.path.join(OUTPUT_DIR, "sample-cv-david-ong-legacy.pdf")
    doc = SimpleDocTemplate(path, pagesize=A4,
                            topMargin=1.8*cm, bottomMargin=1.5*cm,
                            leftMargin=2*cm, rightMargin=2*cm)
    s = cv_styles()
    story = []

    # Header
    story.append(Paragraph("DAVID ONG CHEE KEONG", s["name"]))
    story.append(Paragraph("david.ong@hotmail.com  |  +65 9777 1234", s["contact"]))
    story.append(Paragraph("Singapore", s["contact"]))
    story.append(Spacer(1, 6))
    story.append(HRFlowable(width="100%", thickness=1.5, color=ACCENT, spaceBefore=0, spaceAfter=8))

    # Summary
    story.append(Paragraph("PROFESSIONAL SUMMARY", s["section"]))
    story.append(section_divider())
    story.append(Paragraph(
        "Software engineer with 7 years of experience in data processing and analytics. "
        "Background in Java-based enterprise systems and on-premise Hadoop deployments. "
        "Looking to transition into AI/ML engineering roles.",
        s["body"]
    ))

    # Experience
    story.append(Paragraph("WORK EXPERIENCE", s["section"]))
    story.append(section_divider())

    # Job 1
    story.append(Paragraph("DBS Bank — Technology &amp; Operations", s["company"]))
    story.append(Paragraph("Senior Software Engineer (Data Platform)  |  March 2021 - Present  (4 years)", s["role_date"]))
    for b in [
        "Maintain and support on-premise Hadoop cluster (200+ nodes) for bank's data warehouse operations",
        "Write Java MapReduce jobs and Hive queries for batch data processing of transaction records",
        "Developed ETL pipelines in Java and Shell scripts processing nightly batch loads of 500M+ records",
        "Manage Informatica PowerCenter workflows for data integration across banking systems",
        "Support legacy SAS analytics models used by risk management team",
        "Participated in proof-of-concept evaluation of cloud migration (no production deployment yet)",
    ]:
        story.append(bullet_item(b, s["bullet"]))
    story.append(Paragraph("Tech: Java, Hadoop (MapReduce, Hive, HDFS), Informatica, SAS, Oracle DB, Shell scripting", s["tech"]))

    # Job 2
    story.append(Paragraph("Accenture Singapore", s["company"]))
    story.append(Paragraph("Software Engineer  |  July 2018 - February 2021  (2 years 8 months)", s["role_date"]))
    for b in [
        "Developed Java Spring Boot microservices for insurance client's claims processing system",
        "Built reporting dashboards using Jasper Reports and Oracle BI for management reporting",
        "Wrote stored procedures and complex SQL queries for data extraction and transformation",
        "Participated in waterfall SDLC with quarterly release cycles",
        "Completed internal \"Introduction to Machine Learning\" online course (8 hours)",
    ]:
        story.append(bullet_item(b, s["bullet"]))
    story.append(Paragraph("Tech: Java, Spring Boot, Oracle DB, Jasper Reports, SQL, SVN", s["tech"]))

    # Job 3
    story.append(Paragraph("NCS Pte Ltd", s["company"]))
    story.append(Paragraph("Junior Developer  |  January 2018 - June 2018  (6 months)", s["role_date"]))
    for b in [
        "Developed government portal features using Java EE and JSP",
        "Fixed bugs and wrote unit tests for existing codebase",
        "Created technical documentation for team knowledge base",
    ]:
        story.append(bullet_item(b, s["bullet"]))
    story.append(Paragraph("Tech: Java EE, JSP, Oracle DB, JUnit", s["tech"]))

    # Education
    story.append(Paragraph("EDUCATION", s["section"]))
    story.append(section_divider())
    story.append(Paragraph("Singapore University of Social Sciences (SUSS)", s["company"]))
    story.append(Paragraph("Bachelor of Science in Information Technology  |  Graduated 2017 (Part-Time)", s["role_date"]))
    story.append(Paragraph("GPA: 3.1 / 5.0  |  No AI/ML specialisation", s["body"]))

    # Certifications
    story.append(Paragraph("CERTIFICATIONS", s["section"]))
    story.append(section_divider())
    for cert in [
        "Oracle Certified Professional - Java SE 11 Developer (2020)",
        "Cloudera Certified Developer for Apache Hadoop (2022)",
        "Coursera: Machine Learning by Andrew Ng (2023 - audit only, no certificate)",
        "Internal DBS: Introduction to Python for Data (2022 - 16 hours)",
    ]:
        story.append(bullet_item(cert, s["bullet"]))

    # Skills
    story.append(Paragraph("TECHNICAL SKILLS", s["section"]))
    story.append(section_divider())
    skills_data = [
        ["Strong:", "Java, SQL, Hadoop (MapReduce, Hive, HDFS), Shell scripting, Oracle DB"],
        ["Moderate:", "Python (basic scripting, not ML), Spring Boot, Informatica, SAS"],
        ["Basic:", "Git (recently transitioned from SVN), Linux administration, Tableau"],
        ["Learning:", "Currently studying: Python for ML (Coursera), AWS Cloud Practitioner"],
        ["Gaps:", "No Python ML libraries, no PyTorch/TensorFlow, no cloud-native ML, no NLP experience, "
                  "no team leadership, no MLOps, no Docker/Kubernetes, no modern CI/CD"],
    ]
    for label, value in skills_data:
        t = Table(
            [[Paragraph(label, s["skill_label"]), Paragraph(value, s["skill_value"])]],
            colWidths=[55, None], hAlign="LEFT"
        )
        t.setStyle(TableStyle([
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("TOPPADDING", (0, 0), (-1, -1), 1),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 1),
            ("LEFTPADDING", (0, 0), (0, 0), 0),
        ]))
        story.append(t)

    # Projects
    story.append(Paragraph("PERSONAL PROJECTS", s["section"]))
    story.append(section_divider())
    for b in [
        "Completed Kaggle \"Titanic\" beginner competition (top 40%)",
        "Built simple linear regression model in Jupyter Notebook for HDB resale price prediction (personal learning)",
        "Following fast.ai course — currently on Lesson 4 of 7",
    ]:
        story.append(bullet_item(b, s["bullet"]))

    # Languages
    story.append(Paragraph("LANGUAGES", s["section"]))
    story.append(section_divider())
    story.append(Paragraph("English (fluent)  |  Mandarin (native)  |  Hokkien (conversational)", s["body"]))

    # Note about availability
    story.append(Spacer(1, 10))
    story.append(Paragraph(
        "<i>Note: I am very keen to transition from enterprise Java/Hadoop into AI/ML engineering. "
        "I am willing to take a more junior role to make this transition and am committed to "
        "upskilling. Available to start with 1 month notice.</i>",
        ParagraphStyle("note", fontName="Helvetica-Oblique", fontSize=9, textColor=MID_GRAY, leading=12)
    ))

    doc.build(story)
    print(f"David Ong CV: {path}")


if __name__ == "__main__":
    build_sarah()
    build_david()
    print("\nDone! 2 additional CVs ready for Smart Recruiter demo.")

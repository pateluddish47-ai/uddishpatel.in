"""Generates uddish-patel-resume.pdf - a condensed, single-page resume matching
the cream/amber/teal editorial design supplied by Uddish (Design.pdf).
Run with the system python3 (the homebrew one has a broken pyexpat symbol):
  /usr/bin/python3 assets/resume/build_resume.py
"""
from fpdf import FPDF
from fpdf.enums import XPos, YPos

BG = (250, 248, 243)      # cream page background
AMBER = (176, 122, 45)    # section headers, subtitle, issuer names
TEAL = (47, 122, 116)     # link-style contact items
TEXT = (35, 32, 28)       # body text
MUTED = (110, 106, 98)    # secondary/meta text

PAGE_W = 215.9  # Letter width in mm
MARGIN = 18

pdf = FPDF(format="Letter")
pdf.set_auto_page_break(auto=True, margin=10)
pdf.set_margins(MARGIN, 10, MARGIN)
pdf.add_page()
pdf.set_title("Uddish Patel - Resume")
pdf.set_author("Uddish Patel")
pdf.set_fill_color(*BG)
pdf.rect(0, 0, PAGE_W, 279.4, style="F")

def h1(text):
    pdf.set_font("Times", "B", 22)
    pdf.set_text_color(*TEXT)
    pdf.cell(0, 10, text, new_x=XPos.LMARGIN, new_y=YPos.NEXT, align="C")

def subtitle(text):
    pdf.set_font("Helvetica", "B", 10)
    pdf.set_text_color(*AMBER)
    pdf.cell(0, 6, text, new_x=XPos.LMARGIN, new_y=YPos.NEXT, align="C")

def contact_line(parts, links):
    """parts: list of strings; links: set of indices rendered in TEAL."""
    pdf.set_font("Helvetica", "", 9)
    sep = "   |   "
    widths = [pdf.get_string_width(p) for p in parts]
    sep_w = pdf.get_string_width(sep)
    total_w = sum(widths) + sep_w * (len(parts) - 1)
    x = (PAGE_W - total_w) / 2
    pdf.set_xy(x, pdf.get_y())
    for i, p in enumerate(parts):
        pdf.set_text_color(*(TEAL if i in links else MUTED))
        pdf.cell(widths[i], 5.5, p)
        if i < len(parts) - 1:
            pdf.set_text_color(*MUTED)
            pdf.cell(sep_w, 5.5, sep)
    pdf.ln(6)

def section_title(text, y=None, x=None, w=None):
    if x is not None:
        pdf.set_xy(x, y)
    else:
        pdf.ln(1.8)
    pdf.set_font("Helvetica", "B", 11)
    pdf.set_text_color(*AMBER)
    line_w = w if w is not None else (PAGE_W - 2 * MARGIN)
    start_x = x if x is not None else MARGIN
    pdf.cell(line_w, 6.5, text, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    yy = pdf.get_y()
    pdf.set_draw_color(*AMBER)
    pdf.set_line_width(0.4)
    pdf.line(start_x, yy, start_x + line_w, yy)
    pdf.ln(1.8)
    if x is not None:
        pdf.set_x(x)

def body(text, size=9, leading=4.1, w=None):
    pdf.set_font("Helvetica", "", size)
    pdf.set_text_color(*TEXT)
    pdf.multi_cell(w if w else 0, leading, text, new_x=XPos.LMARGIN, new_y=YPos.NEXT)

def skill_line(label, items):
    pdf.set_font("Helvetica", "B", 9)
    pdf.set_text_color(*AMBER)
    pdf.write(4.5, label + "  -  ")
    pdf.set_font("Helvetica", "", 9)
    pdf.set_text_color(*TEXT)
    pdf.write(4.5, items)
    pdf.ln(4.7)

def project_title(name, stack):
    pdf.set_font("Helvetica", "B", 9.7)
    pdf.set_text_color(*TEXT)
    pdf.write(4.7, name)
    pdf.set_font("Helvetica", "", 8.7)
    pdf.set_text_color(*MUTED)
    pdf.write(4.7, "  -  " + stack)
    pdf.ln(4.8)

# ---- HEADER -----------------------------------------------------------
h1("Uddish Viralkumar Patel")
subtitle("SOFTWARE DEVELOPER & CYBERSECURITY ENTHUSIAST")
contact_line(
    ["+91 83209 05694", "pateluddish47@gmail.com", "uddishpatel.in", "github.com/pateluddish47-ai"],
    links={2, 3},
)
contact_line(["linkedin.com/in/uddish-patel-1b9895393"], links={0})

# ---- PROFILE ------------------------------------------------------------
section_title("PROFILE")
body(
    "Software Engineer & Cybersecurity Specialist with expertise in full-stack development, "
    "distributed systems, and application security. Hands-on experience in vulnerability "
    "assessment, web security testing, REST API design, database optimization, and production "
    "deployment. Proficient in building secure, scalable applications from architecture to "
    "deployment. Strong foundation in OWASP security practices, network fundamentals, and "
    "systems engineering."
)

# ---- TECHNICAL SKILLS ---------------------------------------------------
section_title("TECHNICAL SKILLS")
skill_line("Languages & Web", "Python | JavaScript | HTML5 | CSS3 | SQL | REST API design")
skill_line("Backend & Data", "Flask | SQLAlchemy | PostgreSQL | SQLite | schema design, indexing, query tuning, migrations")
skill_line("Security", "Vulnerability assessment | OWASP Top 10 | XSS/SQLi detection | input validation | security headers | IDS/WAF concepts | HTTP traffic analysis")
skill_line("Networking", "TCP/IP | DNS/WHOIS | port scanning | subdomain enumeration | HTTP/HTTPS lifecycle")
skill_line("Tools & DevOps", "Git/GitHub | Docker | Railway | Streamlit | Linux CLI | Postman | pytest | VS Code")

# ---- PROJECTS -------------------------------------------------------------
section_title("PROJECTS")

project_title("Password Cracking & Credential Attack Suite", "Python, Streamlit, pytest")
body(
    "Ethical password-security toolkit with a live dashboard: cracks Linux shadow "
    "($1/$5/$6$) and Windows NTLM hashes, benchmarks real hashing throughput at runtime, "
    "and scores passwords against NIST SP 800-63B using breach-corpus and entropy analysis. "
    "38 automated pytest tests; deployed on Streamlit Community Cloud."
)
pdf.ln(0.4)

project_title("SentinelShield - IDS / Web Application Firewall", "Flask, PostgreSQL")
body(
    "Analyses HTTP traffic to detect SQL injection and XSS, with packet inspection, "
    "real-time alerting and a monitoring dashboard. Secure request logging backed by "
    "indexed PostgreSQL queries for fast event lookup."
)
pdf.ln(0.4)

project_title("AegisScan - Web Vulnerability Scanner", "Python, Docker, REST")
body(
    "Modular scanner with separate DNS resolution, port scanning, API discovery and "
    "directory enumeration modules behind a REST API that handles concurrent scans with "
    "async result processing. XSS and SQLi detection modules; containerised with Docker "
    "for service isolation."
)
pdf.ln(0.4)

project_title("CA Management System - Full-Stack Production App", "Flask, SQLAlchemy, Railway")
body(
    "Client-management system in live use: RESTful APIs with structured error handling, "
    "migrated SQLite -> PostgreSQL for production reliability, deployed via Docker on "
    "Railway with environment-based secrets management."
)
pdf.ln(0.4)

project_title("Doctor Appointment System - Full-Stack Web App", "Flask, JavaScript")
body(
    "Appointment scheduling with role-based access control, a responsive HTML/CSS/JS "
    "frontend, and a schema tuned for scheduling queries and booking consistency; "
    "validation added to reduce authentication and input risks."
)

# ---- EDUCATION / TRAINING & CERTIFICATIONS (two columns) -----------------
col_gutter = 10
col_w = (PAGE_W - 2 * MARGIN - col_gutter) / 2
left_x = MARGIN
right_x = MARGIN + col_w + col_gutter
top_y = pdf.get_y() + 2

def edu_entry(title, meta, sub=None):
    pdf.set_x(left_x)
    pdf.set_font("Helvetica", "B", 9.5)
    pdf.set_text_color(*TEXT)
    pdf.multi_cell(col_w, 4.8, title, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.set_x(left_x)
    pdf.set_font("Helvetica", "", 8.8)
    pdf.set_text_color(*AMBER)
    pdf.multi_cell(col_w, 4.5, meta, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    if sub:
        pdf.set_x(left_x)
        pdf.set_font("Helvetica", "", 8.8)
        pdf.set_text_color(*MUTED)
        pdf.multi_cell(col_w, 4.5, sub, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.ln(1.4)

section_title("EDUCATION", y=top_y, x=left_x, w=col_w)
edu_entry("B.E. Computer Science & Engineering", "CGPA 7.80/10", "Narnarayan Shastri Institute of Technology, GTU")
edu_entry("Skillogic Cybersecurity Course", "In progress")
left_bottom_y = pdf.get_y()

def cert_entry(title, issuer, desc=None):
    pdf.set_x(right_x)
    pdf.set_font("Helvetica", "B", 8.9)
    pdf.set_text_color(*TEXT)
    pdf.multi_cell(col_w, 4.5, title, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.set_x(right_x)
    pdf.set_font("Helvetica", "", 8.6)
    pdf.set_text_color(*AMBER)
    pdf.multi_cell(col_w, 4.3, issuer, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    if desc:
        pdf.set_x(right_x)
        pdf.set_font("Helvetica", "", 8.6)
        pdf.set_text_color(*MUTED)
        pdf.multi_cell(col_w, 4.3, desc, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.ln(1.3)

certifications = [
    ("Cybersecurity Internship", "Unified Mentor", "3 months: network security, vulnerability assessment, ethical hacking"),
    ("Pre Security Path", "TryHackMe", "Completed - 19h of hands-on labs"),
    ("Complete Web Development", "Udemy", "100 hours"),
    ("Python Developer Training", "MeYou.AITech", "76h with capstone project"),
    ("Professional Exposure", "SkillFied Mentor"),
]
section_title("TRAINING & CERTIFICATIONS", y=top_y, x=right_x, w=col_w)
for entry in certifications:
    cert_entry(*entry)
right_bottom_y = pdf.get_y()

pdf.set_y(max(left_bottom_y, right_bottom_y))

pdf.output("uddish-patel-resume.pdf")
print("done")

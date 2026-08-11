"""
DeepShield AI – Full Project Documentation PDF Generator
Run: python generate_docs.py
Output: DeepShield_AI_Project_Documentation.pdf
"""
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import cm
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    HRFlowable, PageBreak, KeepTogether
)
from reportlab.platypus.tableofcontents import TableOfContents
from reportlab.lib.colors import HexColor, white, black
import datetime

# ── Colour palette ─────────────────────────────────────────────────────────
CYAN   = HexColor("#00BFFF")
DARK   = HexColor("#0A0E1A")
BLUE   = HexColor("#1A2035")
CARD   = HexColor("#1E2740")
ACCENT = HexColor("#7C3AED")
GREEN  = HexColor("#10B981")
RED    = HexColor("#EF4444")
GOLD   = HexColor("#F59E0B")
LGRAY  = HexColor("#CBD5E1")
MGRAY  = HexColor("#64748B")
DGRAY  = HexColor("#1E293B")

W, H = A4

# ── Styles ─────────────────────────────────────────────────────────────────
def make_styles():
    s = getSampleStyleSheet()

    def add(name, **kw):
        if name not in s:
            s.add(ParagraphStyle(name=name, **kw))

    add("Cover_Title",   fontName="Helvetica-Bold",   fontSize=32, textColor=CYAN,
        leading=38, alignment=TA_CENTER, spaceAfter=10)
    add("Cover_Sub",     fontName="Helvetica-Bold",   fontSize=16, textColor=LGRAY,
        leading=22, alignment=TA_CENTER, spaceAfter=6)
    add("Cover_Meta",    fontName="Helvetica",         fontSize=11, textColor=MGRAY,
        leading=16, alignment=TA_CENTER, spaceAfter=4)
    add("Section_Num",   fontName="Helvetica-Bold",   fontSize=18, textColor=CYAN,
        leading=24, spaceBefore=18, spaceAfter=4)
    add("DS_Section",    fontName="Helvetica-Bold",   fontSize=14, textColor=LGRAY,
        leading=18, spaceBefore=12, spaceAfter=4)
    add("SubSection",    fontName="Helvetica-Bold",   fontSize=11, textColor=CYAN,
        leading=16, spaceBefore=8, spaceAfter=3)
    add("DS_Body",       fontName="Helvetica",         fontSize=10, textColor=LGRAY,
        leading=15, alignment=TA_JUSTIFY, spaceAfter=6)
    add("DS_Bullet",     fontName="Helvetica",         fontSize=10, textColor=LGRAY,
        leading=15, leftIndent=18, bulletIndent=6, spaceAfter=3)
    add("DS_Code",       fontName="Courier",            fontSize=8.5, textColor=CYAN,
        leading=13, leftIndent=12, backColor=DGRAY, spaceAfter=6)
    add("Caption",       fontName="Helvetica-Oblique", fontSize=9, textColor=MGRAY,
        alignment=TA_CENTER, spaceAfter=8)
    add("TableHeader",   fontName="Helvetica-Bold",   fontSize=9,  textColor=white,
        alignment=TA_CENTER)
    add("TableCell",     fontName="Helvetica",         fontSize=9,  textColor=LGRAY,
        alignment=TA_LEFT, leading=13)
    add("Verdict_Fake",  fontName="Helvetica-Bold",   fontSize=11, textColor=RED,  alignment=TA_CENTER)
    add("Verdict_Real",  fontName="Helvetica-Bold",   fontSize=11, textColor=GREEN,alignment=TA_CENTER)
    add("Highlight",     fontName="Helvetica-Bold",   fontSize=10, textColor=GOLD)
    add("TOC_Title",     fontName="Helvetica-Bold",   fontSize=14, textColor=CYAN,
        leading=18, spaceAfter=6, alignment=TA_CENTER)
    add("TOC_Entry",     fontName="Helvetica",         fontSize=10, textColor=LGRAY, leading=16)
    return s


# ── Helpers ────────────────────────────────────────────────────────────────
def HR(color=CYAN, thickness=0.6):
    return HRFlowable(width="100%", thickness=thickness, color=color, spaceAfter=6, spaceBefore=2)

def section_header(num, title, styles):
    return [
        Spacer(1, 0.3*cm),
        HR(),
        Paragraph(f"{num}. {title}", styles["Section_Num"]),
        HR(ACCENT, 0.3),
        Spacer(1, 0.2*cm),
    ]

def sub(title, styles):
    return Paragraph(title, styles["SubSection"])

def body(text, styles):
    return Paragraph(text, styles["DS_Body"])

def bullet(text, styles):
    return Paragraph(f"• {text}", styles["DS_Bullet"])

def code(text, styles):
    return Paragraph(text.replace(" ", "&nbsp;"), styles["DS_Code"])

def make_table(headers, rows, col_widths=None):
    data = [[Paragraph(h, ParagraphStyle("th", fontName="Helvetica-Bold",
             fontSize=9, textColor=white, alignment=TA_CENTER)) for h in headers]]
    for row in rows:
        data.append([Paragraph(str(c), ParagraphStyle("td", fontName="Helvetica",
                     fontSize=9, textColor=LGRAY, leading=13)) for c in row])
    t = Table(data, colWidths=col_widths, repeatRows=1)
    t.setStyle(TableStyle([
        ("BACKGROUND",  (0,0), (-1,0), DARK),
        ("ROWBACKGROUNDS", (0,1), (-1,-1), [CARD, DGRAY]),
        ("GRID",        (0,0), (-1,-1), 0.3, ACCENT),
        ("ALIGN",       (0,0), (-1,-1), "LEFT"),
        ("VALIGN",      (0,0), (-1,-1), "MIDDLE"),
        ("TOPPADDING",  (0,0), (-1,-1), 5),
        ("BOTTOMPADDING",(0,0),(-1,-1), 5),
        ("LEFTPADDING", (0,0), (-1,-1), 6),
    ]))
    return t

# ── Page template ──────────────────────────────────────────────────────────
def on_page(canvas, doc):
    canvas.saveState()
    # Dark background
    canvas.setFillColor(DARK)
    canvas.rect(0, 0, W, H, fill=1, stroke=0)
    # Top bar
    canvas.setFillColor(BLUE)
    canvas.rect(0, H-1.1*cm, W, 1.1*cm, fill=1, stroke=0)
    canvas.setFont("Helvetica-Bold", 8)
    canvas.setFillColor(CYAN)
    canvas.drawString(1*cm, H-0.72*cm, "DeepShield AI – Project Documentation")
    canvas.setFillColor(MGRAY)
    canvas.drawRightString(W-1*cm, H-0.72*cm, f"VTU AIML Mini Project | 2026")
    # Bottom bar
    canvas.setFillColor(BLUE)
    canvas.rect(0, 0, W, 0.85*cm, fill=1, stroke=0)
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(MGRAY)
    canvas.drawString(1*cm, 0.28*cm, "Confidential – Academic Use Only")
    canvas.setFillColor(CYAN)
    canvas.drawRightString(W-1*cm, 0.28*cm, f"Page {doc.page}")
    canvas.restoreState()

def on_first_page(canvas, doc):
    canvas.saveState()
    canvas.setFillColor(DARK)
    canvas.rect(0, 0, W, H, fill=1, stroke=0)
    canvas.restoreState()

# ── Cover Page ─────────────────────────────────────────────────────────────
def cover_page(styles):
    elems = []
    elems.append(Spacer(1, 3.5*cm))

    # Shield emoji title block
    shield = Table([[Paragraph("🛡️", ParagraphStyle("emo", fontSize=52,
                     alignment=TA_CENTER, textColor=CYAN))]],
                   colWidths=[16*cm])
    shield.setStyle(TableStyle([("ALIGN",(0,0),(-1,-1),"CENTER"),
                                ("VALIGN",(0,0),(-1,-1),"MIDDLE")]))
    elems.append(shield)
    elems.append(Spacer(1, 0.5*cm))

    elems.append(Paragraph("DeepShield AI", styles["Cover_Title"]))
    elems.append(Paragraph("Deepfake Image Detection Platform", styles["Cover_Sub"]))
    elems.append(Spacer(1, 0.4*cm))
    elems.append(HR())
    elems.append(Spacer(1, 0.4*cm))

    elems.append(Paragraph("Full Project Documentation", styles["Cover_Meta"]))
    elems.append(Spacer(1, 1.2*cm))

    meta = [
        ["Subject",   "Artificial Intelligence & Machine Learning"],
        ["Course",    "VTU B.E. – AIML Mini Project"],
        ["Developers", "Hitha D S & Rakshitha H R"],
        ["Year",      "2025–2026"],
        ["Date",      datetime.date.today().strftime("%d %B %Y")],
        ["Version",   "2.0 (Image Detection – 7 Modules)"],
    ]
    tbl = Table([[Paragraph(k, ParagraphStyle("mk", fontName="Helvetica-Bold",
                 fontSize=10, textColor=CYAN)),
                  Paragraph(v, ParagraphStyle("mv", fontName="Helvetica",
                 fontSize=10, textColor=LGRAY))]
                 for k,v in meta], colWidths=[5*cm, 10*cm])
    tbl.setStyle(TableStyle([
        ("ROWBACKGROUNDS",(0,0),(-1,-1),[CARD, DGRAY]),
        ("GRID",(0,0),(-1,-1),0.3,ACCENT),
        ("TOPPADDING",(0,0),(-1,-1),6),
        ("BOTTOMPADDING",(0,0),(-1,-1),6),
        ("LEFTPADDING",(0,0),(-1,-1),10),
    ]))
    elems.append(tbl)
    elems.append(Spacer(1, 1.5*cm))
    elems.append(HR(ACCENT))
    elems.append(Paragraph(
        "This document provides a complete technical and conceptual overview of DeepShield AI — "
        "a full-stack web application that uses statistical signal processing to detect AI-generated "
        "and deepfake images. All seven detection modules are fully explained.",
        styles["Caption"]))
    elems.append(PageBreak())
    return elems

# ══════════════════════════════════════════════════════════════════════════
# CONTENT SECTIONS
# ══════════════════════════════════════════════════════════════════════════

def sec_abstract(styles):
    e = section_header("1", "Abstract", styles)
    e.append(body(
        "DeepShield AI is a full-stack web application designed to detect deepfake and "
        "AI-generated images using a 7-module statistical analysis pipeline. The system "
        "accepts JPG and PNG images, extracts numerical features from frequency, spatial, "
        "texture, and colour domains, and produces a weighted ensemble verdict of either "
        "<b>REAL</b> or <b>FAKE</b> along with a percentage confidence score. Results are "
        "stored in a per-user database and downloadable as formatted PDF reports. The "
        "platform is built on React (frontend) and Flask (backend) with JWT-based "
        "authentication and SQLite persistence.", styles))
    e.append(body(
        "Unlike approaches that rely on pre-trained convolutional neural networks requiring "
        "large GPU-trained datasets, DeepShield AI uses classical signal processing theory — "
        "making every decision fully explainable, auditable, and academically defensible at "
        "the VTU mini-project level.", styles))
    return e

def sec_motivation(styles):
    e = section_header("2", "Why We Chose This Project", styles)
    e.append(sub("2.1 The Deepfake Problem", styles))
    e.append(body(
        "AI image generation has reached a level where fabricated images are virtually "
        "indistinguishable from real photographs to the human eye. Tools such as Stable "
        "Diffusion, Midjourney, DALL·E 3, and face-swapping GANs can produce:", styles))
    for pt in [
        "Photorealistic portraits of people who do not exist",
        "AI-illustrated artwork rendered on clean white backgrounds",
        "Face-swapped videos and images of real individuals",
        "Fake evidence images used in political misinformation",
        "Synthetic identity documents used in fraud",
    ]:
        e.append(bullet(pt, styles))
    e.append(Spacer(1, 0.3*cm))

    e.append(sub("2.2 Why This Problem Matters", styles))
    e.append(body(
        "The consequences of undetected deepfakes are severe and growing:", styles))
    rows = [
        ["Domain", "Impact of Undetected Deepfakes"],
        ["Journalism", "Fake news images erode public trust in media"],
        ["Law Enforcement", "Fabricated evidence in criminal cases"],
        ["Finance", "Identity fraud using AI-generated ID photos"],
        ["Politics", "Manufactured images of leaders saying/doing things they didn't"],
        ["Personal", "Non-consensual deepfake images of private individuals"],
    ]
    e.append(make_table(rows[0], rows[1:], col_widths=[4*cm, 11*cm]))
    e.append(Spacer(1, 0.3*cm))

    e.append(sub("2.3 Why We Built This Solution", styles))
    for pt in [
        "No existing free, accessible tool provides real-time image authenticity verification with detailed explanations",
        "Classical statistical methods are fully transparent — every indicator can be explained mathematically",
        "The project demonstrates the complete AI pipeline: data input → feature extraction → classification → output",
        "It addresses a real, current societal problem — highly relevant for an AI/ML academic project",
        "A full-stack implementation proves engineering competence beyond just theory",
    ]:
        e.append(bullet(pt, styles))
    return e

def sec_objectives(styles):
    e = section_header("3", "Objectives", styles)
    rows = [
        ["#", "Objective", "Status"],
        ["1", "Detect AI-generated / deepfake images (JPG, PNG)", "✅ Achieved"],
        ["2", "Provide real-time authenticity verdict (REAL / FAKE)", "✅ Achieved"],
        ["3", "Show confidence score (0–100%)", "✅ Achieved"],
        ["4", "Detailed per-module analysis breakdown", "✅ Achieved"],
        ["5", "User registration, login, and secure sessions (JWT)", "✅ Achieved"],
        ["6", "Persistent detection history per user", "✅ Achieved"],
        ["7", "Downloadable PDF report for each detection", "✅ Achieved"],
        ["8", "Modern, responsive web UI", "✅ Achieved"],
    ]
    e.append(make_table(rows[0], rows[1:], col_widths=[1*cm, 11*cm, 3*cm]))
    return e

def sec_architecture(styles):
    e = section_header("4", "System Architecture", styles)
    e.append(body(
        "DeepShield AI follows a classic three-tier web architecture with a separation "
        "between the presentation layer (React), business logic layer (Flask API), and "
        "data layer (SQLite via SQLAlchemy).", styles))

    e.append(sub("4.1 Architecture Flowchart", styles))
    flow = [
        ("USER", "Uploads JPG/PNG via browser", CYAN),
        ("FRONTEND", "React + Vite — validates file, sends to API", ACCENT),
        ("FLASK API", "Receives file, checks format, saves temporarily", GOLD),
        ("PREPROCESSOR", "Pillow resizes to 256×256, converts to grayscale", GOLD),
        ("7 MODULES", "Run in parallel — extract numerical features", GREEN),
        ("ENSEMBLE", "Weighted voting → fake_probability score (0–1)", GREEN),
        ("DATABASE", "SQLite stores verdict, confidence, analysis JSON", CYAN),
        ("RESPONSE", "JSON: verdict + confidence + analysis breakdown", ACCENT),
        ("FRONTEND", "Renders verdict banner, confidence rings, breakdown", ACCENT),
        ("PDF REPORT", "ReportLab generates downloadable report on demand", GOLD),
    ]
    rows = [[Paragraph(layer, ParagraphStyle("fl", fontName="Helvetica-Bold",
             fontSize=9, textColor=c)),
             Paragraph(desc, ParagraphStyle("fd", fontName="Helvetica",
             fontSize=9, textColor=LGRAY))]
            for layer, desc, c in flow]
    tbl = Table(rows, colWidths=[4*cm, 11*cm])
    tbl.setStyle(TableStyle([
        ("ROWBACKGROUNDS",(0,0),(-1,-1),[CARD, DGRAY]),
        ("GRID",(0,0),(-1,-1),0.3,ACCENT),
        ("TOPPADDING",(0,0),(-1,-1),5),
        ("BOTTOMPADDING",(0,0),(-1,-1),5),
        ("LEFTPADDING",(0,0),(-1,-1),8),
    ]))
    e.append(tbl)
    e.append(Spacer(1, 0.3*cm))

    e.append(sub("4.2 Technology Stack", styles))
    rows2 = [
        ["Layer", "Technology", "Purpose"],
        ["Frontend", "React 18 + Vite", "SPA framework with hot-reload dev server"],
        ["Styling", "Vanilla CSS (custom design system)", "Cyber dark theme, glassmorphism, animations"],
        ["HTTP Client", "Axios", "API calls with JWT interceptor"],
        ["State", "React Context API", "Auth + Theme global state"],
        ["Backend", "Python 3.11 + Flask 3.0", "REST API server"],
        ["Auth", "Flask-JWT-Extended + bcrypt", "Stateless JWT tokens, password hashing"],
        ["ORM", "SQLAlchemy + Flask-SQLAlchemy", "Database abstraction layer"],
        ["Database", "SQLite", "Embedded, zero-config database"],
        ["Image AI", "NumPy + Pillow", "Matrix operations, image I/O"],
        ["Reports", "ReportLab", "PDF generation"],
        ["CORS", "Flask-CORS", "Cross-origin API access from React"],
    ]
    e.append(make_table(rows2[0], rows2[1:], col_widths=[3.5*cm, 5*cm, 6.5*cm]))
    return e

def sec_backend(styles):
    e = section_header("5", "Backend – Detailed Design", styles)

    e.append(sub("5.1 Project Structure", styles))
    e.append(code(
        "backend/\n"
        "├── run.py                  ← App entry point\n"
        "├── .env                    ← Secret keys, DB URL\n"
        "├── requirements.txt        ← Python dependencies\n"
        "└── app/\n"
        "    ├── __init__.py         ← Flask app factory\n"
        "    ├── database.py         ← SQLAlchemy instance\n"
        "    ├── models/\n"
        "    │   ├── user.py         ← User model (id,name,email,hash,created_at)\n"
        "    │   └── detection.py    ← DetectionHistory model\n"
        "    ├── routes/\n"
        "    │   ├── auth.py         ← /api/auth/* (register, login, me)\n"
        "    │   ├── detection.py    ← /api/detect, /api/history, /api/report\n"
        "    │   └── user.py         ← /api/profile\n"
        "    ├── ai/\n"
        "    │   ├── image_detector.py ← All 7 analysis modules\n"
        "    │   └── ensemble.py       ← Routes to image_detector\n"
        "    └── utils/\n"
        "        ├── auth_helpers.py   ← bcrypt hash/verify\n"
        "        ├── file_helpers.py   ← Upload validation (JPG/PNG only)\n"
        "        ├── pdf_generator.py  ← ReportLab PDF builder\n"
        "        └── logger.py         ← File + console logging", styles))

    e.append(sub("5.2 Flask App Factory Pattern", styles))
    e.append(body(
        "The application uses the Flask <i>factory pattern</i>: instead of a single "
        "global app object, <b>create_app()</b> in <b>app/__init__.py</b> creates and "
        "configures the Flask instance, registers blueprints, initialises the database, "
        "and sets up CORS and JWT. This enables clean separation of concerns and makes "
        "testing straightforward.", styles))

    e.append(sub("5.3 REST API Endpoints", styles))
    rows = [
        ["Method", "Endpoint", "Auth", "Description"],
        ["POST", "/api/auth/register", "None", "Create account (name, email, password)"],
        ["POST", "/api/auth/login", "None", "Authenticate → returns JWT token"],
        ["GET",  "/api/auth/me", "JWT", "Return current user profile"],
        ["POST", "/api/detect", "JWT", "Upload image → run detection → return result"],
        ["GET",  "/api/history", "JWT", "Paginated detection history (page, per_page)"],
        ["GET",  "/api/history/<id>", "JWT", "Single detection record with full analysis"],
        ["DELETE", "/api/history/<id>", "JWT", "Delete a detection record"],
        ["GET",  "/api/report/<id>", "JWT", "Download PDF report for a detection"],
        ["GET",  "/api/stats", "JWT", "User statistics (total/fake/real/avg_confidence)"],
        ["PUT",  "/api/profile", "JWT", "Update name / change password"],
    ]
    e.append(make_table(rows[0], rows[1:], col_widths=[1.8*cm, 4.5*cm, 1.5*cm, 7.2*cm]))

    e.append(sub("5.4 Authentication Flow", styles))
    e.append(body(
        "DeepShield AI uses <b>JSON Web Tokens (JWT)</b> for stateless authentication:", styles))
    for step in [
        "User registers: password is hashed with bcrypt (12 rounds) before storage",
        "User logs in: bcrypt.verify() compares submitted password with stored hash",
        "On success: Flask-JWT-Extended creates a signed token (HS256, 7-day expiry)",
        "Frontend: stores token in localStorage, attaches to every request as 'Authorization: Bearer <token>'",
        "Backend: @jwt_required() decorator validates token on each protected endpoint",
        "No session cookies — fully stateless, scales horizontally",
    ]:
        e.append(bullet(step, styles))

    e.append(sub("5.5 Database Models", styles))
    rows2 = [
        ["Model", "Field", "Type", "Description"],
        ["User", "id", "Integer PK", "Auto-increment primary key"],
        ["User", "name", "String(100)", "Display name"],
        ["User", "email", "String(120) UNIQUE", "Login identifier"],
        ["User", "password_hash", "String(255)", "bcrypt hash"],
        ["User", "created_at", "DateTime", "Account creation timestamp"],
        ["DetectionHistory", "id", "Integer PK", "Auto-increment"],
        ["DetectionHistory", "user_id", "FK → users.id", "Owner of the detection"],
        ["DetectionHistory", "filename", "String(255)", "UUID-renamed saved file"],
        ["DetectionHistory", "original_name", "String(255)", "Original uploaded filename"],
        ["DetectionHistory", "media_type", "String(20)", "Always 'image'"],
        ["DetectionHistory", "verdict", "String(10)", "'REAL' or 'FAKE'"],
        ["DetectionHistory", "confidence", "Float", "0.0 – 100.0"],
        ["DetectionHistory", "details_json", "Text", "Full analysis as JSON string"],
        ["DetectionHistory", "file_size", "Integer", "Bytes"],
        ["DetectionHistory", "timestamp", "DateTime", "Detection time (UTC)"],
    ]
    e.append(make_table(rows2[0], rows2[1:], col_widths=[3.5*cm, 3.5*cm, 3*cm, 5*cm]))
    return e

def sec_modules(styles):
    e = section_header("6", "AI Detection Engine – 7 Modules in Detail", styles)
    e.append(body(
        "Every image uploaded to DeepShield AI passes through seven independent analysis "
        "modules. Each module operates on the same preprocessed 256×256 grayscale "
        "(or RGB) NumPy array. Each module returns a count of <b>fake_indicators</b> and "
        "a <b>max_indicators</b>. A weighted ensemble combines all scores into a final "
        "<b>fake_probability</b> (0–1).", styles))

    e.append(sub("Preprocessing (before modules run)", styles))
    e.append(body(
        "The uploaded file is opened with Pillow, converted to RGB (strips EXIF, normalises "
        "channels), then resized to exactly 256×256 pixels using LANCZOS resampling. "
        "A separate grayscale version (single-channel, float64) is produced for "
        "frequency and texture modules. The original RGB array is used by background "
        "and colour modules. This standardisation ensures all modules receive identical "
        "input dimensions regardless of the uploaded image's original size.", styles))
    e.append(Spacer(1, 0.2*cm))

    modules = [
        {
            "num": "6.1",
            "title": "Module 1 – Noise Residual Analysis",
            "weight": "20%",
            "max_ind": 3,
            "theory": (
                "Real digital camera sensors produce natural Gaussian noise — a random, "
                "spatially uniform signal with a noise mean of 3–14 grey levels and a "
                "kurtosis (peakedness) of 2.5–4.5. AI-generated images are synthesised "
                "without any sensor noise process; they are unnaturally smooth. AI art "
                "rendered on white backgrounds has near-zero noise residual."
            ),
            "method": (
                "A Gaussian blur (radius=2) is applied to the grayscale image using Pillow's "
                "ImageFilter. The residual is computed as: <b>residual = gray − blurred</b>. "
                "Three statistical measures are extracted from the residual array: "
                "<b>noise_mean</b> (mean absolute value), <b>noise_std</b> (standard deviation), "
                "and <b>noise_kurtosis</b> (4th-order moment normalised by σ⁴)."
            ),
            "thresholds": [
                ["Metric", "Real Photo Range", "AI/Fake Signal", "Indicator Triggered"],
                ["noise_mean", "3.5 – 18.0", "< 3.5 or > 18.0", "Over-smoothed or synthetic noise"],
                ["noise_std", "2.5+", "< 2.5", "Unnaturally low variance in residual"],
                ["noise_kurtosis", "1.5 – 12.0", "< 1.5 or > 12.0", "Abnormal distribution shape"],
            ],
        },
        {
            "num": "6.2",
            "title": "Module 2 – DCT Frequency Analysis",
            "weight": "10%",
            "max_ind": 1,
            "theory": (
                "The 2D Fast Fourier Transform decomposes an image into its constituent "
                "spatial frequencies. Real photographs contain energy distributed across "
                "both low (smooth areas) and high (edges, textures) frequency bands. "
                "GAN generators leave characteristic checkerboard artefacts in high-frequency "
                "bands due to transposed convolution operations. AI illustrations have "
                "most energy concentrated in the DC (zero-frequency) component because of "
                "large uniform background regions."
            ),
            "method": (
                "np.fft.fft2() computes the 2D Discrete Fourier Transform. np.fft.fftshift() "
                "recentres the DC component. The magnitude spectrum |F| is computed. A "
                "circular mask of radius min(H,W)/4 isolates the low-frequency region. "
                "<b>high_ratio = 1 − (low_energy / total_energy)</b>."
            ),
            "thresholds": [
                ["Metric", "Real Photo Range", "AI/Fake Signal", "Indicator Triggered"],
                ["high_ratio", "0.25 – 0.73", "< 0.25 or > 0.73", "Spectrum too concentrated or too spread"],
            ],
        },
        {
            "num": "6.3",
            "title": "Module 3 – Block Compression Analysis",
            "weight": "10%",
            "max_ind": 1,
            "theory": (
                "JPEG images are compressed in 8×8 pixel blocks using DCT. The boundaries "
                "between blocks in real JPEG photos show characteristic discontinuities "
                "(blocking artefacts). AI-generated PNG images rendered on clean backgrounds "
                "have no such block structure — boundaries are completely smooth."
            ),
            "method": (
                "The image is truncated to the largest multiple of 8 in each dimension. "
                "Row differences: abs(img[7::8] − img[8::8]). Column differences: "
                "abs(img[:,7::8] − img[:,8::8]). <b>block_score = (h_diffs + v_diffs) / 2</b>."
            ),
            "thresholds": [
                ["Metric", "Real JPEG Range", "AI/Fake Signal", "Indicator Triggered"],
                ["block_score", "2.0 – 22.0", "< 2.0 or > 22.0", "Too smooth (AI PNG) or corrupt"],
            ],
        },
        {
            "num": "6.4",
            "title": "Module 4 – Texture Smoothness Analysis",
            "weight": "20%",
            "max_ind": 2,
            "theory": (
                "Natural photographs contain rich local texture: skin pores, fabric weave, "
                "hair strands, surface grain. AI illustrations and renders produce large "
                "uniform regions (white background, solid colour fills) and unnaturally "
                "smooth gradients within object regions. The key metric is the fraction of "
                "8×8 patches with near-zero local variance."
            ),
            "method": (
                "The image is tiled into non-overlapping 8×8 patches. np.std() is computed "
                "for each patch. <b>blank_ratio</b> = fraction of patches with std < 4.0. "
                "<b>std_mean</b> = mean of all patch standard deviations."
            ),
            "thresholds": [
                ["Metric", "Real Photo Range", "AI/Fake Signal", "Indicator Triggered"],
                ["blank_ratio", "< 0.35", "> 0.35", "Too many uniform/blank patches"],
                ["std_mean", "> 8.0", "< 8.0", "Very low overall texture diversity"],
            ],
        },
        {
            "num": "6.5",
            "title": "Module 5 – Background Detection",
            "weight": "20%",
            "max_ind": 3,
            "theory": (
                "AI-generated illustration art and AI-rendered images are almost always "
                "placed on pure white or solid-colour backgrounds. Real photographs taken "
                "with cameras rarely have more than 5–10% near-pure-white pixels because "
                "natural environments contain texture and variation. A high near-white "
                "pixel ratio is one of the strongest indicators of AI-generated art."
            ),
            "method": (
                "For each pixel in the RGB array, check if all three channels exceed 240. "
                "<b>near_white_ratio</b> = fraction of such pixels. Additionally, "
                "<b>color_std</b> = global standard deviation across all RGB channels "
                "measures overall colour diversity."
            ),
            "thresholds": [
                ["Metric", "Real Photo Range", "AI/Fake Signal", "Indicator Triggered"],
                ["near_white_ratio (mild)", "< 0.25", "> 0.25", "Significant white background"],
                ["near_white_ratio (strong)", "< 0.50", "> 0.50", "Dominant white background"],
                ["color_std", "> 40.0", "< 40.0", "Very low colour diversity"],
            ],
            "extra": (
                "Hard Override Rule: If near_white_ratio > 0.40, fake_probability is "
                "forced to at least 0.82. If > 0.60, forced to at least 0.90. This "
                "override catches AI illustration art that might score borderline on "
                "other modules."
            ),
        },
        {
            "num": "6.6",
            "title": "Module 6 – Gradient Smoothness Analysis",
            "weight": "12%",
            "max_ind": 2,
            "theory": (
                "Real camera images captured in natural scenes have a rich distribution of "
                "local gradient magnitudes — sharp edges at object boundaries, medium "
                "gradients in textured regions, and soft gradients in smooth areas. "
                "AI image generators (especially illustration models) produce images with "
                "unnaturally smooth, mathematically perfect gradients throughout."
            ),
            "method": (
                "Horizontal gradient: gx = abs(diff(gray, axis=1)). Vertical gradient: "
                "gy = abs(diff(gray, axis=0)). <b>grad_mean = (mean(gx) + mean(gy)) / 2</b>. "
                "<b>grad_std = (std(gx) + std(gy)) / 2</b>."
            ),
            "thresholds": [
                ["Metric", "Real Photo Range", "AI/Fake Signal", "Indicator Triggered"],
                ["grad_mean", "6.0+", "< 6.0", "Unnaturally smooth gradients"],
                ["grad_std", "8.0+", "< 8.0", "Very low gradient variation"],
            ],
        },
        {
            "num": "6.7",
            "title": "Module 7 – Colour Cluster Analysis",
            "weight": "8%",
            "max_ind": 1,
            "theory": (
                "Real photographs contain millions of distinct colour values arising from "
                "continuous real-world lighting, sensor noise, and surface variation. "
                "AI-generated images, especially illustrations, tend to use restricted, "
                "mathematically clean colour palettes — fewer distinct colour clusters. "
                "Colour richness (unique colours per pixel) is consistently lower in "
                "synthetic images."
            ),
            "method": (
                "Each pixel's RGB values are right-shifted by 3 bits (>> 3), reducing "
                "each channel to 5-bit precision (32 levels). Pixels are encoded as "
                "unique integers: code = R*1024 + G*32 + B. "
                "<b>colour_richness = unique_count / total_pixels</b>."
            ),
            "thresholds": [
                ["Metric", "Real Photo Range", "AI/Fake Signal", "Indicator Triggered"],
                ["colour_richness", "> 0.03", "< 0.03", "Restricted synthetic colour palette"],
            ],
        },
    ]

    weights_summary = [
        ["Module", "Weight", "Max Indicators"],
        ["Noise Residual", "20%", "3"],
        ["DCT Frequency", "10%", "1"],
        ["Block Compression", "10%", "1"],
        ["Texture Smoothness", "20%", "2"],
        ["Background Detection", "20%", "3"],
        ["Gradient Smoothness", "12%", "2"],
        ["Colour Cluster", "8%", "1"],
        ["TOTAL", "100%", "13"],
    ]
    e.append(make_table(weights_summary[0], weights_summary[1:],
                        col_widths=[7*cm, 3*cm, 5*cm]))
    e.append(Spacer(1, 0.4*cm))

    for m in modules:
        e.append(KeepTogether([
            Spacer(1, 0.3*cm),
            HR(ACCENT, 0.3),
            Paragraph(f"{m['num']} {m['title']}", styles["DS_Section"]),
            Paragraph(f"Weight in ensemble: <b>{m['weight']}</b> | Max indicators: <b>{m['max_ind']}</b>",
                      ParagraphStyle("wt", fontName="Helvetica-Oblique", fontSize=9,
                                     textColor=GOLD, spaceAfter=6)),
            Paragraph("<b>Theory / Why It Works:</b>", styles["SubSection"]),
            body(m["theory"], styles),
            Paragraph("<b>Implementation Method:</b>", styles["SubSection"]),
            body(m["method"], styles),
            Paragraph("<b>Detection Thresholds:</b>", styles["SubSection"]),
            make_table(m["thresholds"][0], m["thresholds"][1:],
                       col_widths=[3.5*cm, 3.5*cm, 3.5*cm, 4.5*cm]),
        ]))
        if "extra" in m:
            e.append(Spacer(1, 0.2*cm))
            e.append(Paragraph(f"⚠ Override Rule: {m['extra']}",
                                ParagraphStyle("warn", fontName="Helvetica-Bold",
                                               fontSize=9, textColor=GOLD,
                                               backColor=DGRAY, leftIndent=8,
                                               spaceAfter=6, leading=14)))
        e.append(Spacer(1, 0.2*cm))
    return e

def sec_scoring(styles):
    e = section_header("7", "Ensemble Scoring – How the Final Verdict is Computed", styles)
    e.append(body(
        "After all 7 modules have run, their results are combined using a weighted "
        "average. Each module contributes a normalised score (0–1) multiplied by its "
        "weight. The formula is:", styles))
    e.append(code(
        "weighted_score = Σ (weight_i × (1.0 if fake_indicators_i > 0 else 0.0))\n"
        "\n"
        "Example:\n"
        "  Noise:      0.20 × 1.0 = 0.200  (kurtosis triggered)\n"
        "  DCT:        0.10 × 0.0 = 0.000\n"
        "  Compression:0.10 × 0.0 = 0.000\n"
        "  Texture:    0.20 × 1.0 = 0.200  (blank patch triggered)\n"
        "  Background: 0.20 × 0.0 = 0.000\n"
        "  Gradient:   0.12 × 1.0 = 0.120  (mean gradient triggered)\n"
        "  Colour:     0.08 × 1.0 = 0.080  (richness triggered)\n"
        "  ─────────────────────────────────\n"
        "  fake_probability = 0.600 → FAKE (60.0% confidence)", styles))
    e.append(body(
        "The <b>verdict</b> is determined by thresholding: "
        "<b>FAKE if fake_probability ≥ 0.50, REAL otherwise</b>. "
        "Confidence is reported as <b>fake_probability</b> for FAKE verdicts, or "
        "<b>(100 − fake_probability)</b> for REAL verdicts.", styles))
    e.append(body(
        "<b>Hard overrides</b> are applied after the weighted sum to handle "
        "clear-cut cases (e.g., AI illustration with >40% white background).", styles))
    e.append(Spacer(1, 0.3*cm))

    e.append(sub("7.1 Score Interpretation Table", styles))
    rows = [
        ["Fake Probability", "Verdict", "Interpretation"],
        ["0.00 – 0.35", "REAL (high confidence)", "Strong indicators of authentic photograph"],
        ["0.35 – 0.49", "REAL (low confidence)", "Likely real, some AI-like features detected"],
        ["0.50 – 0.65", "FAKE (low confidence)", "Borderline — some AI indicators present"],
        ["0.65 – 0.80", "FAKE (medium confidence)", "Multiple strong AI signals detected"],
        ["0.80 – 1.00", "FAKE (high confidence)", "Clear AI-generated or deepfake image"],
    ]
    e.append(make_table(rows[0], rows[1:], col_widths=[4*cm, 5*cm, 6*cm]))
    return e

def sec_detection_procedure(styles):
    e = section_header("8", "Step-by-Step Image Detection Procedure", styles)
    e.append(body("The following describes exactly what happens from upload to result:", styles))

    steps = [
        ("Step 1", "File Upload Validation",
         "The browser sends a multipart/form-data POST request to /api/detect with the image file. "
         "Flask's file_helpers.py checks the file extension. Only .jpg, .jpeg, and .png are permitted. "
         "Any other format returns HTTP 415 Unsupported Media Type immediately."),
        ("Step 2", "Authentication Check",
         "The @jwt_required() decorator validates the Authorization: Bearer <token> header. "
         "If the token is missing, expired, or invalid, HTTP 401 is returned. The user ID "
         "is extracted from the JWT claims for database association."),
        ("Step 3", "Temporary File Save",
         "A UUID-based unique filename is generated (e.g., a3f9c12d.jpg) and the file is "
         "saved to the backend uploads/ folder. This prevents filename collisions between users."),
        ("Step 4", "Image Preprocessing",
         "Pillow opens the file, converts to RGB (strips EXIF metadata, normalises to 3 channels). "
         "The image is resized to exactly 256×256 pixels using LANCZOS high-quality resampling. "
         "Two arrays are produced: rgb (H×W×3, uint8) and gray (H×W, float64)."),
        ("Step 5", "Module Execution",
         "All 7 detection modules run sequentially on the arrays. Each returns a dict with "
         "fake_indicators (int) and max_indicators (int). Individual feature metrics are also returned "
         "for display in the breakdown report."),
        ("Step 6", "Ensemble Scoring",
         "The weighted_score formula is applied. Hard overrides are checked. The final "
         "fake_probability is clipped to [0, 1]. Verdict and confidence are computed."),
        ("Step 7", "Database Persistence",
         "A DetectionHistory record is created with: user_id, filename, original_name, "
         "verdict, confidence, file_size, and the full analysis JSON serialised as a string. "
         "db.session.commit() persists it to SQLite."),
        ("Step 8", "Temporary File Cleanup",
         "The uploaded file is deleted from disk using cleanup_file(). This happens in a "
         "finally block, ensuring cleanup occurs even if detection raises an exception."),
        ("Step 9", "JSON Response",
         "The API returns a JSON response containing: id, verdict, confidence, fake_probability, "
         "media_type, original_name, full analysis breakdown (all 7 modules), summary, timestamp."),
        ("Step 10", "Frontend Rendering",
         "React receives the response. The Detector page transitions from 'analysing' to 'done' "
         "state. The ResultCard component renders: the verdict banner (red/green), two SVG confidence "
         "rings (confidence %, fake probability %), file metadata, and the 7-module breakdown."),
    ]
    for title, sub_title, detail in steps:
        e.append(KeepTogether([
            Spacer(1, 0.2*cm),
            Table([[
                Paragraph(title, ParagraphStyle("st", fontName="Helvetica-Bold",
                          fontSize=9, textColor=DARK)),
                Paragraph(sub_title, ParagraphStyle("ss", fontName="Helvetica-Bold",
                          fontSize=9, textColor=CYAN)),
            ]], colWidths=[2.5*cm, 12.5*cm],
            style=[("BACKGROUND",(0,0),(-1,-1),BLUE),
                   ("GRID",(0,0),(-1,-1),0.3,ACCENT),
                   ("TOPPADDING",(0,0),(-1,-1),5),
                   ("BOTTOMPADDING",(0,0),(-1,-1),5),
                   ("LEFTPADDING",(0,0),(-1,-1),8)]),
            Paragraph(detail, ParagraphStyle("det", fontName="Helvetica", fontSize=9.5,
                      textColor=LGRAY, leftIndent=12, leading=14, spaceAfter=4)),
        ]))
    return e

def sec_frontend(styles):
    e = section_header("9", "Frontend – Detailed Design", styles)
    e.append(sub("9.1 Project Structure", styles))
    e.append(code(
        "frontend/src/\n"
        "├── main.jsx              ← React DOM root\n"
        "├── App.jsx               ← Router + public/protected routes\n"
        "├── index.css             ← Full design system (variables, components)\n"
        "├── context/\n"
        "│   ├── AuthContext.jsx   ← JWT login/logout/register state\n"
        "│   └── ThemeContext.jsx  ← Dark/light theme toggle\n"
        "├── services/\n"
        "│   └── api.js            ← Axios instance + auth interceptor\n"
        "├── components/\n"
        "│   ├── Navbar.jsx        ← Responsive nav with brand, links, actions\n"
        "│   ├── UploadZone.jsx    ← Drag-and-drop image upload with preview\n"
        "│   ├── ResultCard.jsx    ← Verdict banner + confidence rings + breakdown\n"
        "│   ├── ConfidenceRing.jsx← Animated SVG donut chart\n"
        "│   ├── HistoryTable.jsx  ← Detection records table with actions\n"
        "│   └── ProtectedRoute.jsx← Route guard requiring JWT\n"
        "└── pages/\n"
        "    ├── Home.jsx          ← Landing page (hero, features, how-it-works)\n"
        "    ├── Login.jsx         ← Sign-in form\n"
        "    ├── Register.jsx      ← Account creation form\n"
        "    ├── Dashboard.jsx     ← Stats overview + recent history\n"
        "    ├── Detector.jsx      ← Upload → analyse → result flow\n"
        "    ├── History.jsx       ← Paginated history + filter chips\n"
        "    ├── ResultDetail.jsx  ← Full single-detection view\n"
        "    ├── Profile.jsx       ← Name + password settings\n"
        "    └── About.jsx         ← Project info + methodology", styles))

    e.append(sub("9.2 Pages and Features", styles))
    rows = [
        ["Page", "Route", "Description"],
        ["Home", "/", "Hero section, 7-module feature cards, how-it-works steps, CTA"],
        ["Login", "/login", "Email/password form, show/hide password, error alerts"],
        ["Register", "/register", "Name/email/password/confirm, client-side validation"],
        ["Dashboard", "/dashboard", "3-stat cards (total/fake/real), recent 5 detections"],
        ["Detector", "/detector", "Upload zone → animated steps → verdict + rings + breakdown"],
        ["History", "/history", "All scans, filter by All/FAKE/REAL, pagination, delete"],
        ["Result Detail", "/result/:id", "Full breakdown for a past detection, PDF download"],
        ["Profile", "/profile", "Update display name, optionally change password"],
        ["About", "/about", "All 7 modules explained, architecture, team, tech stack"],
    ]
    e.append(make_table(rows[0], rows[1:], col_widths=[2.5*cm, 3.5*cm, 9*cm]))

    e.append(sub("9.3 Design System", styles))
    for pt in [
        "Cyber dark theme: primary background #0A0E1A, surface #1A2035",
        "Glassmorphism cards: backdrop-filter blur + semi-transparent backgrounds",
        "Animated SVG confidence rings (donut charts with stroke-dashoffset animation)",
        "CSS custom properties (variables) for all colours, spacing, typography",
        "Animated orbs and scan-line effects on the hero section",
        "Google Fonts: Outfit (headings) + Inter (body) + JetBrains Mono (code)",
        "Smooth page transitions using CSS animation classes (fadeInUp, scaleIn)",
        "Responsive grid layouts (3-col, 4-col, 2-col) with flexbox fallback",
        "react-icons (Remix Icons) for consistent icon language throughout",
    ]:
        e.append(bullet(pt, styles))

    e.append(sub("9.4 Authentication Flow (Frontend)", styles))
    for step in [
        "AuthContext wraps the entire app, exposes: user, token, login(), register(), logout()",
        "On mount: checks localStorage for 'ds_token', calls GET /api/auth/me to validate",
        "login(email, pwd): POST /api/auth/login → stores token → updates user state",
        "Axios interceptor attaches Bearer token to every outgoing request automatically",
        "ProtectedRoute: redirects unauthenticated users to /login with Navigate replace",
        "logout(): removes token from localStorage, clears auth headers, resets user state",
    ]:
        e.append(bullet(step, styles))
    return e

def sec_pdf_report(styles):
    e = section_header("10", "PDF Report – Detailed Information", styles)
    e.append(body(
        "Every detection result stored in the database can be downloaded as a professionally "
        "formatted PDF report. The report is generated on-demand by the backend using "
        "<b>ReportLab</b> — a pure-Python PDF generation library. No intermediate HTML or "
        "browser rendering is involved.", styles))

    e.append(sub("10.1 How the PDF is Generated", styles))
    for step in [
        "User clicks 'Download PDF Report' on the ResultCard or History table",
        "Frontend fetches GET /api/report/<id> with Bearer token in the Authorization header",
        "Backend loads the DetectionHistory record and User record from SQLite",
        "pdf_generator.py builds a ReportLab Story (list of Flowable objects)",
        "SimpleDocTemplate renders to an in-memory BytesIO buffer",
        "Flask returns the buffer as application/pdf with Content-Disposition: attachment",
        "Browser triggers a file download named deepshield_report_<id>.pdf",
    ]:
        e.append(bullet(step, styles))

    e.append(sub("10.2 Report Contents", styles))
    rows = [
        ["Section", "Content"],
        ["Cover Header", "DeepShield AI logo, report title, generation date/time"],
        ["Case Information", "Detection ID, analysed filename, media type, detection timestamp"],
        ["User Information", "Name of the account that ran the detection"],
        ["Verdict Banner", "Large REAL or FAKE verdict with colour coding (green/red)"],
        ["Confidence Score", "Percentage confidence and fake probability"],
        ["Detection Summary", "Total modules, passed checks, failed checks, detection method"],
        ["Analysis Breakdown", "All 7 modules with their metric values and indicator counts"],
        ["Individual Metrics", "Every numerical value (noise_mean, high_ratio, etc.) per module"],
        ["Conclusion", "Plain-language explanation of the verdict"],
        ["Footer", "Disclaimer: for academic use only, not a legal determination"],
    ]
    e.append(make_table(rows[0], rows[1:], col_widths=[4.5*cm, 10.5*cm]))

    e.append(sub("10.3 Report Styling", styles))
    e.append(body(
        "The PDF uses ReportLab's Paragraph and Table flowables with custom ParagraphStyle "
        "objects. Dark background is simulated using DARK-filled Rectangle canvas operations. "
        "Colour coding uses HexColor values consistent with the web UI (cyan for REAL, "
        "red for FAKE). Tables use alternating row backgrounds and ACCENT-coloured grid lines.", styles))
    return e

def sec_security(styles):
    e = section_header("11", "Security Considerations", styles)
    rows = [
        ["Threat", "Mitigation"],
        ["Password storage", "bcrypt with 12 salt rounds — computationally infeasible to reverse"],
        ["Session hijacking", "JWT with 7-day expiry signed with 40-char secret key (HS256)"],
        ["Unauthorized access", "@jwt_required() decorator on all protected endpoints"],
        ["File type bypass", "Server-side extension whitelist (.jpg, .jpeg, .png only)"],
        ["File retention", "Uploaded files deleted immediately after detection completes"],
        ["Cross-origin attacks", "Flask-CORS configured for frontend origin only"],
        ["SQL injection", "SQLAlchemy ORM — no raw SQL queries used"],
        ["Large file DoS", "Max file size limit configurable in Flask config"],
        ["Data isolation", "Every query filters by user_id from JWT — users see only their own data"],
    ]
    e.append(make_table(rows[0], rows[1:], col_widths=[5*cm, 10*cm]))
    return e

def sec_limitations(styles):
    e = section_header("12", "Limitations and Future Scope", styles)
    e.append(sub("12.1 Current Limitations", styles))
    for pt in [
        "Statistical analysis may not catch all photorealistic deepfakes — adversarial images designed to bypass these checks",
        "Only JPG and PNG formats are supported (WebP, BMP, HEIC excluded)",
        "No GPU or deep learning model — higher false positive/negative rate than CNN-based systems",
        "256×256 resize loses fine detail that might be indicative of manipulation",
        "White-background hard override may flag some real product photography on white backgrounds",
    ]:
        e.append(bullet(pt, styles))

    e.append(sub("12.2 Future Scope", styles))
    for pt in [
        "Integrate a lightweight pre-trained CNN (EfficientNet-B0) for photorealistic deepface detection",
        "Add face-specific analysis using MediaPipe face landmarks for biometric consistency checks",
        "Extend to WebP, HEIC, and BMP image formats",
        "Add video frame-by-frame analysis with temporal consistency checking",
        "Implement a REST API key system for third-party integrations",
        "Add a browser extension for on-the-fly image verification",
        "Deploy to cloud (AWS/GCP/Azure) with Docker containerisation",
        "Add EXIF metadata analysis — AI images have no camera EXIF data",
    ]:
        e.append(bullet(pt, styles))
    return e

def sec_conclusion(styles):
    e = section_header("13", "Conclusion", styles)
    e.append(body(
        "DeepShield AI successfully demonstrates a full-stack AI application that addresses "
        "a real-world problem — the proliferation of AI-generated deepfake images. The project "
        "covers every stage of the AI pipeline: data ingestion, preprocessing, multi-feature "
        "extraction, classification, and result presentation.", styles))
    e.append(body(
        "The 7-module detection engine is built entirely on well-established signal processing "
        "and statistical theory — DCT frequency analysis, Gaussian noise residuals, 8×8 block "
        "compression analysis, texture statistics, background colour distribution, gradient "
        "smoothness, and colour palette quantisation. Each module is individually explainable "
        "and mathematically grounded.", styles))
    e.append(body(
        "The weighted ensemble scoring system combines these signals into a single, "
        "interpretable confidence score. Hard override rules handle clear-cut cases such as "
        "AI-illustrated art on white backgrounds, which are extremely common in AI-generated content.", styles))
    e.append(body(
        "The full-stack implementation — React frontend with JWT authentication, Flask REST API, "
        "SQLite persistence, and ReportLab PDF generation — demonstrates competence across "
        "the entire software development lifecycle, not just AI theory. DeepShield AI is a "
        "complete, deployable, academically rigorous VTU mini-project.", styles))
    return e

def sec_references(styles):
    e = section_header("14", "References", styles)
    refs = [
        "Rossler, A. et al. (2019). FaceForensics++: Learning to Detect Manipulated Facial Images. ICCV 2019.",
        "Wang, S. et al. (2020). CNN-generated images are surprisingly easy to spot... for now. CVPR 2020.",
        "Farid, H. (2009). Image forgery detection. IEEE Signal Processing Magazine.",
        "Goodfellow, I. et al. (2014). Generative Adversarial Networks. NeurIPS 2014.",
        "Flask Documentation (2024). Pallets Projects. https://flask.palletsprojects.com",
        "React Documentation (2024). Meta Open Source. https://react.dev",
        "ReportLab User Guide (2024). ReportLab Inc. https://www.reportlab.com/docs",
        "NumPy Reference (2024). NumPy Developers. https://numpy.org/doc",
        "Pillow Documentation (2024). Python Imaging Library Fork. https://pillow.readthedocs.io",
        "VTU B.E. AIML Curriculum – Mini Project Guidelines 2025–26.",
    ]
    for i, r in enumerate(refs, 1):
        e.append(bullet(f"[{i}] {r}", styles))
    return e

# ══════════════════════════════════════════════════════════════════════════
# MAIN
# ══════════════════════════════════════════════════════════════════════════

def build_pdf(out_path="DeepShield_AI_Project_Documentation.pdf"):
    doc = SimpleDocTemplate(
        out_path,
        pagesize=A4,
        leftMargin=1.8*cm, rightMargin=1.8*cm,
        topMargin=1.6*cm,  bottomMargin=1.6*cm,
        title="DeepShield AI – Project Documentation",
        author="Hitha D S & Rakshitha H R",
        subject="VTU AIML Mini Project",
    )

    styles = make_styles()
    story  = []

    story += cover_page(styles)
    story += sec_abstract(styles)
    story.append(PageBreak())
    story += sec_motivation(styles)
    story.append(PageBreak())
    story += sec_objectives(styles)
    story += sec_architecture(styles)
    story.append(PageBreak())
    story += sec_backend(styles)
    story.append(PageBreak())
    story += sec_modules(styles)
    story.append(PageBreak())
    story += sec_scoring(styles)
    story += sec_detection_procedure(styles)
    story.append(PageBreak())
    story += sec_frontend(styles)
    story.append(PageBreak())
    story += sec_pdf_report(styles)
    story += sec_security(styles)
    story += sec_limitations(styles)
    story += sec_conclusion(styles)
    story += sec_references(styles)

    doc.build(story,
              onFirstPage=on_first_page,
              onLaterPages=on_page)

    print(f"\n[SUCCESS] PDF generated: {out_path}\n")

if __name__ == "__main__":
    build_pdf()

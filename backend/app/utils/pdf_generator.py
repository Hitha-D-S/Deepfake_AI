"""
DeepShield AI – PDF Report Generator
"""
import io
from datetime import datetime

try:
    from reportlab.lib.pagesizes import A4
    from reportlab.lib import colors
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.lib.units import cm
    from reportlab.platypus import (
        SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable
    )
    HAS_REPORTLAB = True
except ImportError:
    HAS_REPORTLAB = False


def generate_detection_pdf(user_name: str, record: dict) -> bytes:
    """Generate a PDF detection report and return as bytes."""
    if not HAS_REPORTLAB:
        # Fallback: plain text
        text = f"""DeepShield AI – Detection Report
User: {user_name}
File: {record.get('original_name', 'N/A')}
Type: {record.get('media_type', 'N/A').upper()}
Verdict: {record.get('verdict', 'N/A')}
Confidence: {record.get('confidence', 0):.1f}%
Timestamp: {record.get('timestamp', 'N/A')}
"""
        return text.encode("utf-8")

    buf = io.BytesIO()

    # Colours
    NAVY   = colors.HexColor("#0D1B2A")
    CYAN   = colors.HexColor("#00D4FF")
    RED    = colors.HexColor("#FF3355")
    GREEN  = colors.HexColor("#00E676")
    GREY   = colors.HexColor("#8892A4")
    WHITE  = colors.white

    doc = SimpleDocTemplate(
        buf, pagesize=A4,
        leftMargin=2*cm, rightMargin=2*cm,
        topMargin=2*cm, bottomMargin=2*cm
    )

    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        "Title", parent=styles["Heading1"],
        fontSize=22, textColor=NAVY, spaceAfter=4,
        fontName="Helvetica-Bold"
    )
    subtitle_style = ParagraphStyle(
        "Sub", parent=styles["Normal"],
        fontSize=10, textColor=GREY, spaceAfter=12
    )
    section_style = ParagraphStyle(
        "Section", parent=styles["Heading2"],
        fontSize=13, textColor=NAVY, spaceBefore=16, spaceAfter=6,
        fontName="Helvetica-Bold"
    )
    body_style = ParagraphStyle(
        "Body", parent=styles["Normal"],
        fontSize=10, textColor=NAVY, spaceAfter=4
    )

    verdict      = record.get("verdict", "UNKNOWN")
    confidence   = record.get("confidence", 0)
    verdict_color = CYAN if verdict == "DOCUMENT" else (RED if verdict == "FAKE" else GREEN)
    details      = record.get("details", {})
    summary      = details.get("summary", {})

    elements = []

    # Header
    elements.append(Paragraph("🛡️ DeepShield AI", title_style))
    elements.append(Paragraph("Deepfake Detection Report", subtitle_style))
    elements.append(HRFlowable(width="100%", thickness=2, color=CYAN, spaceAfter=12))

    # Meta table
    meta_data = [
        ["Report ID",     str(record.get("id", "N/A"))],
        ["User",          user_name],
        ["Filename",      record.get("original_name", "N/A")],
        ["Media Type",    record.get("media_type", "N/A").upper()],
        ["Analysis Date", record.get("timestamp", "N/A")[:19].replace("T", " ") if record.get("timestamp") else "N/A"],
    ]
    meta_table = Table(meta_data, colWidths=[4*cm, 12*cm])
    meta_table.setStyle(TableStyle([
        ("FONTNAME",    (0,0), (-1,-1), "Helvetica"),
        ("FONTSIZE",    (0,0), (-1,-1), 10),
        ("TEXTCOLOR",   (0,0), (0,-1), GREY),
        ("TEXTCOLOR",   (1,0), (1,-1), NAVY),
        ("ROWBACKGROUNDS", (0,0), (-1,-1), [colors.HexColor("#F8FAFC"), WHITE]),
        ("BOTTOMPADDING", (0,0), (-1,-1), 6),
        ("TOPPADDING",    (0,0), (-1,-1), 6),
    ]))
    elements.append(meta_table)
    elements.append(Spacer(1, 16))

    # Verdict banner
    elements.append(Paragraph("Detection Verdict", section_style))
    verdict_data = [
        [
            Paragraph(f"<font color='#{verdict_color.hexval()[2:]}'><b>{verdict}</b></font>", body_style),
            Paragraph(f"Confidence: <b>{confidence:.1f}%</b>", body_style),
            Paragraph(f"Method: {summary.get('method', 'Statistical Analysis')}", body_style),
        ]
    ]
    verdict_table = Table(verdict_data, colWidths=[5*cm, 5*cm, 8*cm])
    verdict_table.setStyle(TableStyle([
        ("BACKGROUND",   (0,0), (-1,-1), colors.HexColor("#F0F9FF")),
        ("FONTSIZE",     (0,0), (-1,-1), 11),
        ("BOTTOMPADDING",(0,0), (-1,-1), 12),
        ("TOPPADDING",   (0,0), (-1,-1), 12),
        ("LEFTPADDING",  (0,0), (-1,-1), 10),
        ("ROUNDEDCORNERS", [6]),
    ]))
    elements.append(verdict_table)
    elements.append(Spacer(1, 16))

    # Analysis breakdown
    elements.append(Paragraph("Analysis Breakdown", section_style))
    analysis = details.get("analysis", {})

    for section_name, section_data in analysis.items():
        if isinstance(section_data, dict):
            elements.append(Paragraph(section_name.replace("_", " ").title(), body_style))
            rows = []
            for k, v in section_data.items():
                if k not in ("fake_indicators", "max_indicators"):
                    rows.append([k.replace("_", " ").title(), str(v)])
            if rows:
                t = Table(rows, colWidths=[7*cm, 9*cm])
                t.setStyle(TableStyle([
                    ("FONTSIZE",    (0,0), (-1,-1), 9),
                    ("TEXTCOLOR",   (0,0), (0,-1), GREY),
                    ("TEXTCOLOR",   (1,0), (1,-1), NAVY),
                    ("ROWBACKGROUNDS", (0,0), (-1,-1), [colors.HexColor("#FAFAFA"), WHITE]),
                    ("BOTTOMPADDING", (0,0), (-1,-1), 4),
                    ("TOPPADDING",    (0,0), (-1,-1), 4),
                ]))
                elements.append(t)
                elements.append(Spacer(1, 8))

    # Footer
    elements.append(HRFlowable(width="100%", thickness=1, color=GREY, spaceAfter=8))
    elements.append(Paragraph(
        f"Generated by DeepShield AI | VTU AIML Mini Project | {datetime.now().strftime('%Y-%m-%d %H:%M')}",
        subtitle_style
    ))

    doc.build(elements)
    return buf.getvalue()

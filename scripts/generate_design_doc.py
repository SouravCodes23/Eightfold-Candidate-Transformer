"""
generate_design_doc.py

Generate the required one-page Technical Design Document PDF for the Eightfold assignment.
Filename: Sourav_Kumar_Parida_Eightfold.pdf
"""

from pathlib import Path
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle

def generate_pdf():
    pdf_path = Path("Sourav_Kumar_Parida_Eightfold.pdf")
    
    # Page setup
    doc = SimpleDocTemplate(
        str(pdf_path),
        pagesize=letter,
        leftMargin=36,
        rightMargin=36,
        topMargin=36,
        bottomMargin=36
    )
    
    styles = getSampleStyleSheet()
    
    # Custom styles
    title_style = ParagraphStyle(
        'DocTitle',
        parent=styles['Heading1'],
        fontSize=18,
        leading=22,
        textColor=colors.HexColor('#1a365d'),
        spaceAfter=6
    )
    
    subtitle_style = ParagraphStyle(
        'DocSubtitle',
        parent=styles['Normal'],
        fontSize=10,
        leading=12,
        textColor=colors.HexColor('#4a5568'),
        spaceAfter=12
    )
    
    h1_style = ParagraphStyle(
        'SectionH1',
        parent=styles['Heading2'],
        fontSize=11,
        leading=14,
        textColor=colors.HexColor('#2b6cb0'),
        spaceBefore=8,
        spaceAfter=4,
        keepWithNext=True
    )
    
    body_style = ParagraphStyle(
        'Body',
        parent=styles['Normal'],
        fontSize=8.5,
        leading=11,
        textColor=colors.HexColor('#2d3748'),
        spaceAfter=4
    )
    
    bullet_style = ParagraphStyle(
        'Bullet',
        parent=body_style,
        leftIndent=12,
        firstLineIndent=-8,
        spaceAfter=2
    )

    story = []
    
    # Header
    story.append(Paragraph("TECHNICAL DESIGN: MULTI-SOURCE CANDIDATE DATA TRANSFORMER", title_style))
    story.append(Paragraph("<b>Candidate:</b> Sourav Kumar Parida &nbsp;|&nbsp; <b>Email:</b> sourav@example.com &nbsp;|&nbsp; <b>Role:</b> Engineering Intern", subtitle_style))
    
    # 1. Pipeline Breakdown
    story.append(Paragraph("1. System Ingestion Pipeline Architecture", h1_style))
    pipeline_text = (
        "The system processes multiple structured and unstructured sources end-to-end:<br/>"
        "<b>Ingestion & Discovery:</b> Auto-detects input file formats (.csv, .pdf, .txt) and validates accessibility.<br/>"
        "<b>Parsing (Extract):</b> Extracts raw candidate data utilizing source-specific Parsers.<br/>"
        "<b>Normalization:</b> Sanitizes values: phones to <b>E.164</b>, dates to <b>YYYY-MM</b>, location to <b>ISO-3166-1 alpha-2</b>, skills to a <b>Canonical Vocabulary</b>.<br/>"
        "<b>Deduplication & Merging:</b> Groups candidates by primary ID and merges entries using deterministic resolution rules.<br/>"
        "<b>Confidence & Provenance:</b> Assigns field-level confidence scores, tracks metadata heritage, and computes overall confidence.<br/>"
        "<b>Projection & Validation:</b> Reshapes canonical profile using runtime JSON schema configs, validates, and emits outputs."
    )
    story.append(Paragraph(pipeline_text, body_style))
    
    # 2. Canonical Output Schema & Normalizations
    story.append(Paragraph("2. Canonical Output Schema & Normalizations", h1_style))
    schema_intro = (
        "To achieve consistency, the system represents candidates internally with the following canonical standards:<br/>"
        "• <b>Phones:</b> Extracted numbers normalized using the standard <i>E.164</i> formatting via Google's <i>phonenumbers</i> library.<br/>"
        "• <b>Dates:</b> parsed with <i>python-dateutil</i>, formatting experience/education start & end dates as <i>YYYY-MM</i> (present/current to 'Present').<br/>"
        "• <b>Location:</b> Mapped from unstructured strings into structured <code>{city, region, country}</code> (country as ISO-3166 alpha-2).<br/>"
        "• <b>Skills:</b> Sanitized against a canonical synonym vocabulary (e.g., 'k8s' -> 'Kubernetes', 'js' -> 'JavaScript')."
    )
    story.append(Paragraph(schema_intro, body_style))
    
    # 3. Merge Policy & Conflict Resolution
    story.append(Paragraph("3. Merge / Conflict-Resolution & Confidence Engine", h1_style))
    merge_text = (
        "<b>Deduplication:</b> Groups candidate instances across CSV and Resume sources by primary candidate_id.<br/>"
        "<b>Conflict Resolution Policy:</b><br/>"
        "• <i>Scalar values</i> (name, title, current_company): deterministic pick from the highest-priority source (recruiter CSV > JSON > PDF > TXT).<br/>"
        "• <i>Contact arrays</i> (emails, phones): union, normalize, and deduplicate to preserve completeness.<br/>"
        "• <i>List-based details</i> (skills, experience bullets, education entries): Consolidated, deduplicated, and normalized.<br/>"
        "<b>Confidence Engine:</b> Base trust scores are assigned by source type (CSV: 0.95, PDF: 0.80, TXT: 0.75). "
        "A <b>+0.05 boost</b> is applied for values validated by normalizers. "
        "Overall confidence is a weighted average of fields (e.g., Name: 15%, Emails: 15%, Skills: 15%, Experience: 15%)."
    )
    story.append(Paragraph(merge_text, body_style))
    
    # 4. Runtime Configuration (Projection & Validation)
    story.append(Paragraph("4. Runtime Custom-Output Config (Projection & Validation)", h1_style))
    runtime_text = (
        "A runtime JSON config shapes the final schema without code changes. "
        "The **Projection Engine** resolves dot-notation paths (e.g. <code>emails[0]</code>, <code>skills[].name</code>) "
        "to extract and rename fields. Missing-value behaviors are strictly config-driven: <code>null</code> (pad with null), "
        "<code>omit</code> (remove field), or <code>error</code> (abort candidate). "
        "The **Schema Validator** enforces the target schema and raises detailed validation warnings without breaking execution."
    )
    story.append(Paragraph(runtime_text, body_style))
    
    # 5. Edge Cases & Constraints
    story.append(Paragraph("5. Handled Edge Cases & Deliberate Exclusions", h1_style))
    edge_cases = [
        "<b>Malformed / Conflicting Emails:</b> The CSV parser filters out malformed emails (e.g. 'john@', 'john@gmail'). Merging aggregates multiple emails into a clean list.",
        "<b>Missing Resume Section:</b> The resume parser degrades gracefully; if a section like 'ACHIEVEMENTS' is missing, it populates an empty list and overall validation continues.",
        "<b>Corrupted PDF Files:</b> Handled gracefully with try-except blocks; does not halt pipeline execution, logs error, and uses remaining valid inputs.",
        "<b>Deliberate Exclusions:</b> Left out fully interactive terminal wizards and NLP-based entity linking under time pressure. Focused instead on highly robust, deterministic schema mapping, normalizations, and complete confidence/provenance tracking."
    ]
    for case in edge_cases:
        story.append(Paragraph(f"• {case}", bullet_style))
        
    doc.build(story)
    print(f"Generated design doc at: {pdf_path.absolute()}")

if __name__ == "__main__":
    generate_pdf()

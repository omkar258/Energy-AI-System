"""
PDF Report Generator
====================
Generates attractive, well-formatted PDF reports for Energy AI System.
Uses reportlab for professional-grade PDF output with dark header and clean white body.
"""

import io
from datetime import datetime
from typing import Dict, Any, List, Optional

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch, mm
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_RIGHT
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    HRFlowable, KeepTogether
)


# ── Colors ──
ACCENT = colors.HexColor("#0066cc")
ACCENT_LIGHT = colors.HexColor("#e8f0fe")
GREEN = colors.HexColor("#1a7f37")
GREEN_BG = colors.HexColor("#dafbe1")
AMBER = colors.HexColor("#9a6700")
AMBER_BG = colors.HexColor("#fff8c5")
RED = colors.HexColor("#cf222e")
RED_BG = colors.HexColor("#ffebe9")
DARK = colors.HexColor("#1b1f24")
HEADER_BG = colors.HexColor("#0d1117")
BODY_TEXT = colors.HexColor("#1f2328")
MUTED = colors.HexColor("#656d76")
BORDER = colors.HexColor("#d0d7de")
LIGHT_BG = colors.HexColor("#f6f8fa")
WHITE = colors.white


def _get_styles():
    """Create custom paragraph styles for the report."""
    styles = getSampleStyleSheet()

    styles.add(ParagraphStyle(
        'ReportTitle', parent=styles['Title'],
        fontSize=26, textColor=WHITE, spaceAfter=4,
        fontName='Helvetica-Bold', alignment=TA_LEFT
    ))
    styles.add(ParagraphStyle(
        'ReportSubtitle', parent=styles['Normal'],
        fontSize=11, textColor=colors.HexColor("#8b949e"), spaceAfter=12,
        fontName='Helvetica'
    ))
    styles.add(ParagraphStyle(
        'SectionHeader', parent=styles['Heading2'],
        fontSize=16, textColor=ACCENT, spaceBefore=20, spaceAfter=10,
        fontName='Helvetica-Bold',
    ))
    styles.add(ParagraphStyle(
        'SubSection', parent=styles['Heading3'],
        fontSize=12, textColor=DARK, spaceBefore=12,
        spaceAfter=6, fontName='Helvetica-Bold'
    ))
    styles.add(ParagraphStyle(
        'BodyText2', parent=styles['Normal'],
        fontSize=10, textColor=BODY_TEXT, spaceAfter=8,
        fontName='Helvetica', leading=14
    ))
    styles.add(ParagraphStyle(
        'KPIValue', parent=styles['Normal'],
        fontSize=20, textColor=DARK, fontName='Helvetica-Bold',
        alignment=TA_CENTER
    ))
    styles.add(ParagraphStyle(
        'KPILabel', parent=styles['Normal'],
        fontSize=8, textColor=MUTED, fontName='Helvetica',
        alignment=TA_CENTER, spaceBefore=2, spaceAfter=2,
        textTransform='uppercase'
    ))
    styles.add(ParagraphStyle(
        'FooterStyle', parent=styles['Normal'],
        fontSize=8, textColor=MUTED, fontName='Helvetica',
        alignment=TA_CENTER
    ))
    styles.add(ParagraphStyle(
        'InsightBullet', parent=styles['Normal'],
        fontSize=10, textColor=BODY_TEXT,
        fontName='Helvetica', leading=14, leftIndent=16,
        spaceBefore=3, spaceAfter=3,
    ))
    styles.add(ParagraphStyle(
        'RecBullet', parent=styles['Normal'],
        fontSize=10, textColor=GREEN,
        fontName='Helvetica', leading=14, leftIndent=16,
        spaceBefore=3, spaceAfter=3,
    ))
    return styles


def _header_footer(canvas, doc):
    """Draw page header bar and footer on each page."""
    w, h = A4
    canvas.saveState()

    # Dark header bar on first page only
    if doc.page == 1:
        canvas.setFillColor(HEADER_BG)
        canvas.rect(0, h - 90, w, 90, fill=1, stroke=0)
        # Accent stripe
        canvas.setFillColor(ACCENT)
        canvas.rect(0, h - 93, w, 3, fill=1, stroke=0)

    # Footer line + text
    canvas.setStrokeColor(BORDER)
    canvas.setLineWidth(0.5)
    canvas.line(35, 35, w - 35, 35)
    canvas.setFillColor(MUTED)
    canvas.setFont('Helvetica', 7)
    canvas.drawCentredString(w / 2, 22, f"Energy AI System  |  Confidential Report  |  Page {doc.page}")

    canvas.restoreState()


def _make_kpi_table(kpis: List[Dict[str, str]], styles):
    """Build a row of KPI cards as a styled table."""
    label_cells = []
    value_cells = []
    for kpi in kpis:
        label_cells.append(Paragraph(kpi['label'].upper(), styles['KPILabel']))
        color = kpi.get('color', '#0066cc')
        value_cells.append(Paragraph(
            f"<font color='{color}'><b>{kpi['value']}</b></font>",
            styles['KPIValue']
        ))

    t = Table([label_cells, value_cells], colWidths=[125] * len(kpis))
    t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), LIGHT_BG),
        ('BOX', (0, 0), (-1, -1), 0.5, BORDER),
        ('INNERGRID', (0, 0), (-1, -1), 0.5, BORDER),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('TOPPADDING', (0, 0), (-1, -1), 10),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 10),
        ('LEFTPADDING', (0, 0), (-1, -1), 8),
        ('RIGHTPADDING', (0, 0), (-1, -1), 8),
    ]))
    return t


def _make_data_table(headers: List[str], rows: List[List]):
    """Build a styled data table with dark header row."""
    data = [headers] + rows
    col_count = len(headers)
    col_w = min(130, (A4[0] - 80) / col_count)
    t = Table(data, colWidths=[col_w] * col_count, repeatRows=1)
    t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), HEADER_BG),
        ('TEXTCOLOR', (0, 0), (-1, 0), WHITE),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 9),
        ('FONTSIZE', (0, 1), (-1, -1), 9),
        ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
        ('TEXTCOLOR', (0, 1), (-1, -1), BODY_TEXT),
        ('BACKGROUND', (0, 1), (-1, -1), WHITE),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [WHITE, LIGHT_BG]),
        ('GRID', (0, 0), (-1, -1), 0.5, BORDER),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('TOPPADDING', (0, 0), (-1, -1), 6),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
        ('LEFTPADDING', (0, 0), (-1, -1), 6),
        ('RIGHTPADDING', (0, 0), (-1, -1), 6),
    ]))
    return t


def _severity_color(severity: str) -> str:
    mapping = {'critical': '#cf222e', 'high': '#9a6700', 'medium': '#0066cc', 'low': '#1a7f37'}
    return mapping.get(severity.lower(), '#656d76')


# ============================================================================
# Public API
# ============================================================================

def generate_energy_report_pdf(
    energy_stats: Dict[str, Any],
    outage_stats: Optional[Dict[str, Any]],
    predictions: Optional[List[Dict[str, Any]]],
    alerts: Optional[List[Dict[str, Any]]],
    analysis_result: Optional[Dict[str, Any]] = None,
) -> bytes:
    """Generate a comprehensive PDF report. Returns PDF content as bytes."""
    buf = io.BytesIO()
    doc = SimpleDocTemplate(
        buf, pagesize=A4,
        topMargin=100,  # space for dark header bar
        bottomMargin=50,
        leftMargin=40, rightMargin=40,
        title="Energy AI System Report",
        author="Energy AI System"
    )
    styles = _get_styles()
    story = []
    now = datetime.now()

    # ── Title (rendered on top of dark header via onFirstPage) ──
    story.append(Paragraph("Energy AI System", styles['ReportTitle']))
    story.append(Paragraph(
        f"Comprehensive Analysis Report  —  {now.strftime('%B %d, %Y at %I:%M %p')}",
        styles['ReportSubtitle']
    ))
    story.append(Spacer(1, 8))

    # ── Executive Summary ──
    story.append(Paragraph("Executive Summary", styles['SectionHeader']))
    if energy_stats:
        peak = energy_stats.get('peak_demand', {})
        summary_text = (
            f"This report covers <b>{energy_stats.get('total_records', 0)}</b> energy consumption records "
            f"across <b>{len(energy_stats.get('regions', []))}</b> regions. "
            f"Peak demand reached <b>{peak.get('value_mw', 0):.1f} MW</b> "
            f"in the <b>{peak.get('region', 'N/A')}</b> region. "
            f"Average demand is <b>{energy_stats.get('average_demand', 0):.1f} MW</b> "
            f"with total consumption of <b>{energy_stats.get('total_demand', 0):.0f} MW</b>."
        )
        story.append(Paragraph(summary_text, styles['BodyText2']))

    if outage_stats:
        mar = outage_stats.get('most_affected_region', {})
        outage_text = (
            f"The system recorded <b>{outage_stats.get('total_outages', 0)}</b> outage events "
            f"across <b>{outage_stats.get('regions_affected', 0)}</b> regions, "
            f"totaling <b>{outage_stats.get('total_duration_hours', 0):.1f}</b> hours of downtime. "
            f"The most affected region is <b>{mar.get('region', 'N/A')}</b> "
            f"with <b>{mar.get('duration_hours', 0):.1f}</b> hours and <b>{mar.get('count', 0)}</b> outages."
        )
        story.append(Paragraph(outage_text, styles['BodyText2']))

    story.append(Spacer(1, 6))

    # ── KPI Cards ──
    story.append(Paragraph("Key Performance Indicators", styles['SectionHeader']))
    kpis = []
    if energy_stats:
        kpis.append({'label': 'Total Records', 'value': str(energy_stats.get('total_records', 0)), 'color': '#0066cc'})
        peak = energy_stats.get('peak_demand', {})
        kpis.append({'label': 'Peak Demand', 'value': f"{peak.get('value_mw', 0):.1f} MW", 'color': '#9a6700'})
        kpis.append({'label': 'Avg Demand', 'value': f"{energy_stats.get('average_demand', 0):.1f} MW", 'color': '#1a7f37'})
    if outage_stats:
        kpis.append({'label': 'Total Outages', 'value': str(outage_stats.get('total_outages', 0)), 'color': '#cf222e'})

    if kpis:
        story.append(_make_kpi_table(kpis[:4], styles))
        story.append(Spacer(1, 14))

    # ── Energy Analysis ──
    if energy_stats:
        story.append(Paragraph("Energy Consumption Analysis", styles['SectionHeader']))
        dr = energy_stats.get('date_range', {})
        if dr:
            start = dr.get('start', '')
            end = dr.get('end', '')
            if hasattr(start, 'strftime'):
                start = start.strftime('%Y-%m-%d')
            if hasattr(end, 'strftime'):
                end = end.strftime('%Y-%m-%d')
            story.append(Paragraph(f"<b>Date Range:</b> {start} to {end}", styles['BodyText2']))

        regions = energy_stats.get('regions', [])
        story.append(Paragraph(f"<b>Regions Covered:</b> {len(regions)}", styles['BodyText2']))

        # Show top 10 regions
        if regions:
            story.append(Paragraph("Top Regions (sample)", styles['SubSection']))
            region_rows = [[r] for r in regions[:10]]
            story.append(_make_data_table(['Region Name'], region_rows))
            story.append(Spacer(1, 10))

    # ── Outage Analysis ──
    if outage_stats:
        story.append(Paragraph("Outage Analysis", styles['SectionHeader']))
        mar = outage_stats.get('most_affected_region', {})
        out_kpis = [
            {'label': 'Regions Affected', 'value': str(outage_stats.get('regions_affected', 0)), 'color': '#9a6700'},
            {'label': 'Total Duration', 'value': f"{outage_stats.get('total_duration_hours', 0):.1f} hrs", 'color': '#0066cc'},
            {'label': 'Avg Duration', 'value': f"{outage_stats.get('average_duration_hours', 0):.1f} hrs", 'color': '#1a7f37'},
            {'label': 'Worst Region', 'value': str(mar.get('region', 'N/A'))[:20], 'color': '#cf222e'},
        ]
        story.append(_make_kpi_table(out_kpis, styles))
        story.append(Spacer(1, 10))

    # ── Predictions ──
    if predictions:
        story.append(Paragraph("AI Predictions &amp; Forecasts", styles['SectionHeader']))
        story.append(Paragraph(
            f"The AI engine generated <b>{len(predictions)}</b> predictions.",
            styles['BodyText2']
        ))
        pred_rows = []
        for p in predictions[:15]:
            pdate = p.get('predicted_date', '')
            if hasattr(pdate, 'strftime'):
                pdate = pdate.strftime('%Y-%m-%d')
            elif isinstance(pdate, str) and len(pdate) > 10:
                pdate = pdate[:10]
            pred_rows.append([
                str(p.get('prediction_type', '')),
                str(p.get('region', '')),
                str(pdate),
                f"{p.get('predicted_value', 0):.1f}",
                f"{p.get('confidence_lower', 0) or 0:.1f} - {p.get('confidence_upper', 0) or 0:.1f}",
            ])
        if pred_rows:
            story.append(_make_data_table(
                ['Type', 'Region', 'Date', 'Value (MW)', 'Confidence'],
                pred_rows
            ))
        story.append(Spacer(1, 10))

    # ── Alerts ──
    if alerts:
        story.append(Paragraph("System Alerts", styles['SectionHeader']))
        active = [a for a in alerts if not a.get('is_resolved', False)]
        resolved = [a for a in alerts if a.get('is_resolved', False)]
        story.append(Paragraph(
            f"<b>{len(active)}</b> active alerts, <b>{len(resolved)}</b> resolved.",
            styles['BodyText2']
        ))

        alert_rows = []
        for a in alerts[:20]:
            sev = a.get('severity', 'low')
            sev_colored = f"<font color='{_severity_color(sev)}'><b>{sev.upper()}</b></font>"
            status_str = "Resolved" if a.get('is_resolved') else "Active"
            alert_rows.append([
                Paragraph(sev_colored, styles['BodyText2']),
                str(a.get('title', ''))[:45],
                str(a.get('region', '-'))[:20],
                status_str,
            ])
        if alert_rows:
            story.append(_make_data_table(
                ['Severity', 'Title', 'Region', 'Status'],
                alert_rows
            ))
        story.append(Spacer(1, 10))

    # ── Analysis Results ──
    if analysis_result:
        story.append(Paragraph("Analysis Run Details", styles['SectionHeader']))
        story.append(Paragraph(
            f"<b>Run ID:</b> {analysis_result.get('run_id', 'N/A')} &nbsp;|&nbsp; "
            f"<b>Execution Time:</b> {analysis_result.get('execution_time_seconds', 0):.2f}s",
            styles['BodyText2']
        ))
        peak_info = analysis_result.get('peak_demand', {})
        if peak_info:
            story.append(Paragraph(
                f"<b>Peak Demand:</b> {peak_info.get('value_mw', 0):.1f} MW "
                f"in {peak_info.get('region', 'N/A')} on {peak_info.get('date', 'N/A')}",
                styles['BodyText2']
            ))

    # ── Recommendations ──
    story.append(Paragraph("Recommendations", styles['SectionHeader']))
    recs = [
        "Monitor and enhance grid capacity in peak demand regions to prevent overload.",
        "Improve grid resilience in regions with extended outage durations.",
        "Conduct infrastructure assessment in frequently affected regions.",
        "Implement real-time monitoring systems across all regions for proactive response.",
        "Review anomaly detection results and investigate flagged consumption patterns.",
    ]
    for i, rec in enumerate(recs, 1):
        story.append(Paragraph(f"<b>{i}.</b>  {rec}", styles['InsightBullet']))

    story.append(Spacer(1, 20))

    # ── Closing ──
    story.append(HRFlowable(width="100%", thickness=0.5, color=BORDER, spaceAfter=8))
    story.append(Paragraph(
        f"Generated by Energy AI System v2.5.0 on {now.strftime('%Y-%m-%d %H:%M:%S')}",
        styles['FooterStyle']
    ))
    story.append(Paragraph(
        "This report is auto-generated for decision support purposes.",
        styles['FooterStyle']
    ))

    # Build PDF
    doc.build(story, onFirstPage=_header_footer, onLaterPages=_header_footer)
    return buf.getvalue()

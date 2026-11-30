#!/usr/bin/env python3
"""Render docs/logbook/logbook.md to a printable PDF.

Run from the repository root: python3 docs/logbook/render-logbook.py
Requires reportlab only; no images are embedded, so the renderer is deterministic.
"""
from pathlib import Path
import re
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (BaseDocTemplate, Frame, PageTemplate, Paragraph,
                                Spacer, Table, TableStyle, PageBreak, KeepTogether,
                                NextPageTemplate, HRFlowable)

root = Path(__file__).resolve().parents[2]
src = root / 'docs/logbook/logbook.md'
out = root / 'docs/logbook/logbook.pdf'

INK = colors.HexColor('#1d2935')
ACCENT = colors.HexColor('#175989')
MUTED = colors.HexColor('#555f67')
RULE = colors.HexColor('#b9cbd6')

styles = {
    'cover-kicker': ParagraphStyle('ck', fontName='Helvetica', fontSize=10, leading=14,
                                   textColor=ACCENT, spaceAfter=10),
    'cover-title': ParagraphStyle('ct', fontName='Helvetica-Bold', fontSize=26, leading=30,
                                  textColor=INK, spaceAfter=14),
    'cover-line': ParagraphStyle('cl', fontName='Helvetica', fontSize=11.5, leading=17,
                                 textColor=INK, spaceAfter=4),
    'h2': ParagraphStyle('h2', fontName='Helvetica-Bold', fontSize=14, leading=17,
                         textColor=ACCENT, spaceBefore=14, spaceAfter=6, keepWithNext=True),
    'h3': ParagraphStyle('h3', fontName='Helvetica-Bold', fontSize=12.0, leading=15,
                         textColor=colors.HexColor('#123a52'), spaceBefore=6, spaceAfter=5,
                         keepWithNext=True),
    'body': ParagraphStyle('body', fontName='Helvetica', fontSize=10.2, leading=13.6,
                           textColor=INK, spaceAfter=6),
    'bullet': ParagraphStyle('bullet', fontName='Helvetica', fontSize=10.2, leading=13.4,
                             textColor=INK, spaceAfter=3, leftIndent=12, bulletIndent=2),
    'cell': ParagraphStyle('cell', fontName='Helvetica', fontSize=9.0, leading=11.4, textColor=INK),
    'head': ParagraphStyle('head', fontName='Helvetica-Bold', fontSize=9.0, leading=11.4,
                           textColor=colors.HexColor('#234357')),
}

def inline(s: str) -> str:
    s = escape(s)
    s = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', s)
    s = re.sub(r'(?<![\w*])\*([^*]+)\*', r'<i>\1</i>', s)
    s = re.sub(r'`([^`]+)`', r'<font name="Courier" size="9">\1</font>', s)
    s = re.sub(r'\[([^\]]+)\]\((https?://[^)]+)\)', r'<link href="\2" color="#1764a5">\1</link>', s)
    return s

def make_table(rows):
    ncol = len(rows[0])
    head = rows[0][0].strip().lower()
    if head == "checkpoint":
        widths = [0.12, 0.22, 0.46, 0.20]
    elif ncol == 2:
        widths = [0.30, 0.70]
    elif ncol == 3:
        widths = [0.24, 0.44, 0.32]
    elif ncol == 4:
        widths = [0.32, 0.40, 0.16, 0.12]
    else:
        widths = [1 / ncol] * ncol
    data = [[Paragraph(inline(c.strip()), styles['head' if i == 0 else 'cell'])
             for c in row] for i, row in enumerate(rows)]
    t = Table(data, colWidths=[w * (A4[0] - 90) for w in widths], hAlign='LEFT', repeatRows=1)
    t.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#edf4f8')),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('LINEBELOW', (0, 0), (-1, 0), .6, RULE),
        ('LINEBELOW', (0, 1), (-1, -1), .25, colors.HexColor('#e0e5e8')),
        ('LEFTPADDING', (0, 0), (-1, -1), 5),
        ('RIGHTPADDING', (0, 0), (-1, -1), 5),
        ('TOPPADDING', (0, 0), (-1, -1), 3.2),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 3.2),
    ]))
    return t

def footer(canvas, doc):
    canvas.saveState()
    canvas.setFont('Helvetica', 8)
    canvas.setFillColor(MUTED)
    canvas.drawString(45, 26, 'COMP 3500SEF · Individual logbook · Tang Yi Jie · Group 42')
    canvas.drawRightString(A4[0] - 45, 26, 'Page %d' % doc.page)
    canvas.setStrokeColor(colors.HexColor('#dfe5e9'))
    canvas.setLineWidth(.5)
    canvas.line(45, 38, A4[0] - 45, 38)
    canvas.restoreState()

def cover_footer(canvas, doc):
    canvas.saveState()
    canvas.setFont('Helvetica', 8)
    canvas.setFillColor(MUTED)
    canvas.drawString(45, 26, 'Submitted 8 December 2026 · https://github.com/Et1enneee/comp3500-logistics')
    canvas.restoreState()

lines = src.read_text(encoding='utf-8').splitlines()
story = [NextPageTemplate('later')]
i = 0
first_heading = True

while i < len(lines):
    line = lines[i]
    if not line.strip():
        i += 1
        continue

    if line.startswith('# ') and first_heading:
        story += [Spacer(1, 120),
                  Paragraph('INDIVIDUAL PROJECT LOGBOOK', styles['cover-kicker']),
                  Paragraph(inline(line[2:]), styles['cover-title'])]
        first_heading = False
        i += 1
        continue

    if line.startswith('## '):
        story.append(Paragraph(inline(line[3:]), styles['h2']))
        i += 1
        continue

    if line.startswith('### '):
        story.append(Spacer(1, 8))
        story.append(HRFlowable(width='100%', thickness=.6, color=RULE, spaceBefore=0, spaceAfter=4))
        story.append(Paragraph(inline(line[4:]), styles['h3']))
        i += 1
        continue

    if line.strip() == '<!-- pagebreak -->':
        story.append(PageBreak())
        i += 1
        continue

    if line.startswith('|'):
        j = i
        while j < len(lines) and lines[j].startswith('|'):
            j += 1
        rows = [[c for c in l.strip().strip('|').split('|')] for l in lines[i:j]]
        rows = [rows[0]] + rows[2:]
        story.extend([make_table(rows), Spacer(1, 8)])
        i = j
        continue

    if re.match(r'^\d+\.\s', line):
        story.append(Paragraph(inline(re.sub(r'^\d+\.\s', '', line)),
                               styles['bullet'], bulletText=line.split('.')[0] + '.'))
        i += 1
        continue

    if line.startswith('- '):
        story.append(Paragraph(inline(line[2:]), styles['bullet'], bulletText='•'))
        i += 1
        continue

    j = i
    while j < len(lines) and lines[j].strip() and not re.match(r'^(#|\||\d+\.\s|- )', lines[j]):
        j += 1
    para = ' '.join(l.strip() for l in lines[i:j])
    style = styles['cover-line'] if i < 8 else styles['body']
    story.append(Paragraph(inline(para), style))
    i = j

doc = BaseDocTemplate(str(out), pagesize=A4, leftMargin=45, rightMargin=45,
                      topMargin=48, bottomMargin=50,
                      title='COMP 3500SEF Individual Project Logbook — Tang Yi Jie',
                      author='Tang Yi Jie')
frame = Frame(45, 50, A4[0] - 90, A4[1] - 98, id='body')
doc.addPageTemplates([
    PageTemplate(id='first', frames=[frame], onPage=cover_footer),
    PageTemplate(id='later', frames=[frame], onPage=footer),
])
doc.build(story)
size = out.stat().st_size
pages = out.read_bytes().count(b'/Type /Page') - out.read_bytes().count(b'/Type /Pages')
print('PDF:', out.relative_to(root), 'pages:', pages, 'bytes:', size)

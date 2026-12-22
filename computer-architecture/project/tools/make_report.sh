#!/bin/sh
# make_report.sh - rebuild report/project_report.docx from report/project_report.md (needs pandoc + python-docx)
set -e
cd "$(dirname "$0")/../report"
pandoc project_report.md -o project_report.docx --resource-path=.
python3 - <<'PY'
from docx import Document
from docx.shared import Cm, Pt
d = Document('project_report.docx')
for s in d.sections:                       # A4 page, 2 cm margins
    s.page_width, s.page_height = Cm(21), Cm(29.7)
    s.left_margin = s.right_margin = Cm(2); s.top_margin = s.bottom_margin = Cm(2)
for t in d.tables:                         # smaller table text, visible grid
    t.style = d.styles['Table Grid'] if 'Table Grid' in [st.name for st in d.styles] else t.style
    for row in t.rows:
        for cell in row.cells:
            for p in cell.paragraphs:
                for r in p.runs:
                    r.font.size = Pt(8.5)
d.save('project_report.docx')
print('report/project_report.docx written')
PY

# -*- coding: utf-8 -*-
"""Convert preview/试用期转正答辩_预览.pdf into preview/slide-XX.png.

Optional developer tool. Requires PyMuPDF (`pip install pymupdf`).
The PDF can be produced from the PPTX with LibreOffice:
    soffice --headless --convert-to pdf --outdir preview template/试用期转正答辩_原创模板.pptx
"""
from pathlib import Path
import sys

import pymupdf

sys.stdout.reconfigure(encoding='utf-8')
root = Path(__file__).resolve().parent.parent
out = root / 'preview'
pdf = out / '试用期转正答辩_预览.pdf'
doc = pymupdf.open(str(pdf))
print('pdf pages', len(doc))
for i, page in enumerate(doc):
    pix = page.get_pixmap(dpi=120, alpha=False)
    pix.save(str(out / f'slide-{i + 1:02d}.png'))
print('rendered', len(doc), 'PNG previews at', out)

from pptx import Presentation

prs = Presentation(str(root / 'template' / '试用期转正答辩_原创模板.pptx'))
print('slides:', len(prs.slides), 'size(in):', prs.slide_width / 914400, prs.slide_height / 914400)
fonts = set()
shapes_total = 0
notes = 0
pics = 0
for i, s in enumerate(prs.slides, 1):
    n = 0
    for sh in s.shapes:
        n += 1
        if sh.shape_type == 13:
            pics += 1
        if sh.has_text_frame:
            for p in sh.text_frame.paragraphs:
                for r in p.runs:
                    if r.font.name:
                        fonts.add(r.font.name)
    shapes_total += n
    note = s.notes_slide.notes_text_frame.text if s.has_notes_slide else ''
    if len(note) > 30:
        notes += 1
    print(f'slide {i:02d}: {n:3d} shapes, notes {len(note):4d} chars')
print('total shapes', shapes_total, 'picture shapes', pics, 'notes slides', notes, 'fonts', sorted(fonts))
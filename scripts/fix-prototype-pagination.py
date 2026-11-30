#!/usr/bin/env python3
"""Rebuild the submission copy from the original PDF, fixing wrapped folios.
Requires PyMuPDF. The original proposal-era slide content remains unchanged.
"""
from pathlib import Path
import pymupdf
ROOT = Path(__file__).resolve().parents[1]
doc = pymupdf.open(ROOT/'Proposal/TimeLens AI - Minimal MVP Presentation-2.pdf')
for i, page in enumerate(doc):
    sample = page.get_pixmap(clip=pymupdf.Rect(695,370,697,372), alpha=False)
    rgb = tuple(v / 255 for v in sample.samples[:3])
    page.add_redact_annot(pymupdf.Rect(665,377,685,400), fill=rgb)
    page.apply_redactions(images=0, graphics=0)
    ink = (1,1,1) if sum(rgb) < 1.5 else (.12,.17,.24)
    page.insert_textbox(pymupdf.Rect(650,379,682,395), f'{i+1:02}',
                        fontsize=8, fontname='hebo', color=ink, align=2)
doc.save(ROOT/'docs/prototype/presentation.pdf', garbage=4, deflate=True)

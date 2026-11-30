#!/usr/bin/env python3
"""Validate the explicit evaluation formats and report/slide inclusions.
Visual overlap review must additionally inspect the rendered pages.
"""
from pathlib import Path
from html.parser import HTMLParser
import json
import pymupdf
ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT/'docs'
checks = []
def require(condition, label):
    if not condition:
        raise AssertionError(label)
    checks.append(label)
for folder in ('proposal','prototype','final'):
    for name in ('report.tex','report.pdf','presentation.pdf'):
        require((DOCS/folder/name).is_file(), f'{folder}/{name} exists')
require((ROOT/'MVP/src/app/page.tsx').is_file(), 'Project source exists')
for who in ('Devyang_1024030765','Vansh_Jain_1024030770','Bhavik_1024030772'):
    require((ROOT/f'Journal/{who}.md').is_file(), f'{who} Markdown journal exists')
folders = sorted((DOCS/'uml').iterdir())
require(len(folders)==8, 'Exactly eight UML folders')
for folder in folders:
    require((folder/'diagram.puml').is_file() and (folder/'diagram.png').is_file(),
            f'{folder.name}: editable source and rendered diagram')
for name in ('gantt/gantt.pdf','test-cases/test-cases.pdf'):
    require((DOCS/name).is_file(), f'{name} exists')
final = pymupdf.open(DOCS/'final/report.pdf')
text = '\n'.join(page.get_text() for page in final)
for title in ('Use case Diagram','Activity Diagram','Class Diagram','Sequence Diagram',
              'State machine Diagram','Component Diagram','Deployment Diagram','Package Diagram',
              'Gantt Chart','Test Cases'):
    require(title in text, f'Final report contains {title}')
require(all(f'TC{i:02}' in text for i in range(1,17)), 'All 16 test specifications are in final report')
# TOC is excluded: require an embedded image on each actual UML subsection page.
for title in ('Use case Diagram','Activity Diagram','Class Diagram','Sequence Diagram',
              'State machine Diagram','Component Diagram','Deployment Diagram','Package Diagram'):
    require(any(title in p.get_text() and len(p.get_images())>0 for p in final),
            f'Final report embeds image for {title}')
require(any(p.rect.width>p.rect.height and '24 Aug' in p.get_text() for p in final),
        'Final report embeds readable vector Gantt on a landscape page')
slides = pymupdf.open(DOCS/'final/presentation.pdf')
expected = ['Introduction','Background','Problem Statement','Your Solution','Results']
require(len(slides)==6 and all(title in slides[i+1].get_text() for i,title in enumerate(expected)),
        'Final presentation sections follow required order after title slide')
prototype = pymupdf.open(DOCS/'prototype/presentation.pdf')
for i,p in enumerate(prototype):
    footer = p.get_text(clip=pymupdf.Rect(650,377,685,401)).strip()
    require(footer==f'{i+1:02}', f'Prototype slide {i+1} has an unwrapped folio')
class Links(HTMLParser):
    def handle_starttag(self,tag,attrs):
        for key,value in attrs:
            if key=='href' and not value.startswith(('http:','https:','#')):
                require((DOCS/value).is_file(),f'Website download resolves: {value}')
Links().feed((DOCS/'index.html').read_text())
clipped=[]
for f in sorted(DOCS.glob('*/*.pdf')):
    for i,p in enumerate(pymupdf.open(f)):
        for word in p.get_text('words'):
            rect = pymupdf.Rect(word[:4]) * p.rotation_matrix
            if rect.x0 < -1 or rect.y0 < -1 or rect.x1 > p.rect.width+1 or rect.y1 > p.rect.height+1:
                clipped.append((str(f.relative_to(ROOT)),i+1,word[4]))
require(not clipped, f'No extracted text extends beyond PDF page boundaries: {clipped}')
print(json.dumps({'result':'PASS','checks':checks},indent=2))

"""Add continuation labels/bookmarks, then audit every generated PDF page.

Requires PyMuPDF. Run once after build.py (which writes fresh PDFs).
Rendered text and geometry checks cannot certify user comprehension.
"""
import json
import re
from pathlib import Path
import pymupdf

ROOT = Path(__file__).resolve().parent.parent
TASK = re.compile(r'^([A-Z]+-[A-Za-z0-9_-]+)\s+—\s+(.*)')


def inspect(path, annotate=False):
    path = path.resolve()
    doc = pymupdf.open(path)
    current = None
    toc = []
    continuations = []
    for number, page in enumerate(doc):
        if annotate:
            # Re-running the annotator is safe: remove only its margin labels.
            old = [s for b in page.get_text('dict')['blocks'] if 'lines' in b for line in b['lines'] for s in line['spans']
                   if s['bbox'][1] < 40 and s['text'].startswith(('Suite de ', 'Continued: '))]
            for span in old:
                page.add_redact_annot(pymupdf.Rect(span['bbox']))
            if old:
                page.apply_redactions(images=0, graphics=0)
        spans = [s for b in page.get_text('dict')['blocks'] if 'lines' in b for line in b['lines'] for s in line['spans']]
        headings = [s for s in spans if s['size'] >= 15.5]
        tasks = [s for s in headings if TASK.match(s['text'])]
        if tasks:
            current = TASK.match(tasks[0]['text']).group(1)
            toc.append([1, tasks[0]['text'], number + 1])
        elif any(s['size'] >= 16.8 for s in headings):
            current = None
        elif current and number > 1:
            continuations.append(dict(page=number + 1, task=current))
            if annotate:
                label = ('Suite de ' if path.parent.name == 'fr' else 'Continued: ') + current
                page.insert_text((45.4, 36), label, fontsize=8, color=(.35,.35,.35))
    if annotate:
        doc.set_toc(toc)
        doc.set_metadata(dict(doc.metadata, subject='BrainStore ERP task guides 2.0 · 2026-12-15'))
        temporary = path.with_suffix('.checked.pdf')
        doc.save(temporary, garbage=4, deflate=True)
        doc.close()
        temporary.replace(path)
        doc = pymupdf.open(path)
    errors = []
    expected = sum(t['guide'] == path.stem for t in json.loads((ROOT/'task-coverage.json').read_text()))
    if len(doc.get_toc()) != expected:
        errors.append(f'Expected {expected} task bookmarks, found {len(doc.get_toc())}')
    for number, page in enumerate(doc):
        text = page.get_text()
        if '**' in text or '\ufffd' in text:
            errors.append(f'Page {number+1}: unrendered Markdown or replacement character')
        if len(text.strip()) < 50:
            errors.append(f'Page {number+1}: almost empty')
        for block in page.get_text('dict')['blocks']:
            for line in block.get('lines', []):
                for span in line['spans']:
                    if span['size'] < 8.1 or not span['text'].strip():
                        continue
                    x0,y0,x1,y1=span['bbox']
                    if x0 < 42 or x1 > page.rect.width-41 or y0 < 40 or y1 > page.rect.height-44:
                        errors.append(f'Page {number+1}: text outside content area: {span["text"][:90]}')
        for link in page.get_links():
            if link.get('kind') == pymupdf.LINK_GOTO and not 0 <= link.get('page', -1) < len(doc):
                errors.append(f'Page {number+1}: invalid internal destination')
    result = dict(file=str(path.relative_to(ROOT)), pages=len(doc), bookmarks=len(doc.get_toc()),
        links=sum(len(p.get_links()) for p in doc), continuations=continuations, errors=errors)
    doc.close()
    return result


def main():
    import sys
    reports = [inspect(p, '--annotate' in sys.argv) for lang in ('fr','en') for p in sorted((ROOT/lang).glob('*.pdf'))]
    data=dict(version='2.0',date='2026-12-15',files=reports,
        total_pages=sum(r['pages'] for r in reports),errors=sum(len(r['errors']) for r in reports))
    (ROOT/'pdf-check.json').write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
    for r in reports:
        print(r['file'],r['pages'],'pages,',r['links'],'links,',len(r['continuations']),'continuations,',len(r['errors']),'errors')
        for err in r['errors']:print(' ',err)
    raise SystemExit(bool(data['errors']))


if __name__=='__main__':main()

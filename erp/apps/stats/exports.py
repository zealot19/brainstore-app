"""Dependency-free paginated PDF export and spreadsheet-safe text values."""
from io import BytesIO


def safe_cell(value):
    # Prevent spreadsheet formula injection in names, codes and descriptions.
    if isinstance(value, str) and value.lstrip().startswith(('=', '+', '-', '@')):
        return "'" + value
    return value


def pdf_report(title, columns, rows):
    """Landscape A4 PDF with repeated column headings, WinAnsi text and page numbers."""
    def esc(value):
        return str(value).replace('\\', '\\\\').replace('(', '\\(').replace(')', '\\)').replace('\r', ' ').replace('\n', ' ')
    headings = [str(c[1]) for c in columns]
    widths = [max(8, min(28, max([len(headings[i])] + [len(str(r.get(c[0], ''))) for r in rows]))) for i, c in enumerate(columns)]
    def line(values):
        return ' | '.join(str(v)[:widths[i]].ljust(widths[i]) for i, v in enumerate(values))
    body = [line([r.get(c[0], '') for c in columns]) for r in rows]
    chunks = [body[i:i+43] for i in range(0, len(body), 43)] or [[]]
    objects = [b'<< /Type /Catalog /Pages 2 0 R >>', b'', b'<< /Type /Font /Subtype /Type1 /BaseFont /Courier /Encoding /WinAnsiEncoding >>']
    pages = []
    for index, chunk in enumerate(chunks):
        page_id, content_id = len(objects) + 1, len(objects) + 2
        pages.append(page_id)
        size = min(9, 770 / max(1, len(line(headings))) / .6)
        lines = [title, f'Page {index+1}/{len(chunks)}', '', line(headings), ''] + chunk
        stream = (f'BT /F1 {size:.2f} Tf 32 560 Td 11 TL\n' + '\n'.join(f'({esc(v)}) Tj T*' for v in lines) + '\nET').encode('cp1252', errors='replace')
        objects += [f'<< /Type /Page /Parent 2 0 R /MediaBox [0 0 842 595] /Resources << /Font << /F1 3 0 R >> >> /Contents {content_id} 0 R >>'.encode(),
            b'<< /Length ' + str(len(stream)).encode() + b' >>\nstream\n' + stream + b'\nendstream']
    objects[1] = f'<< /Type /Pages /Count {len(pages)} /Kids [{" ".join(f"{p} 0 R" for p in pages)}] >>'.encode()
    out = BytesIO(); out.write(b'%PDF-1.4\n'); offsets = [0]
    for i, obj in enumerate(objects, 1):
        offsets.append(out.tell()); out.write(f'{i} 0 obj\n'.encode() + obj + b'\nendobj\n')
    start = out.tell()
    out.write(f'xref\n0 {len(offsets)}\n0000000000 65535 f \n'.encode())
    for offset in offsets[1:]:
        out.write(f'{offset:010d} 00000 n \n'.encode())
    out.write(f'trailer << /Size {len(offsets)} /Root 1 0 R >>\nstartxref\n{start}\n%%EOF'.encode())
    return out.getvalue()

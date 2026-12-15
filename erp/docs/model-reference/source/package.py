"""Validate and package the Markdown reference, excluding caches and records."""
import hashlib
import json
from pathlib import Path
from zipfile import ZIP_DEFLATED,ZipFile
from validate import main as validate

ROOT=Path(__file__).resolve().parent.parent


def main():
    validate()
    target=ROOT.parent/'Model-field-reference.zip'
    files=sorted(p for p in ROOT.rglob('*') if p.is_file() and p.suffix in ('.md','.json','.py') and '__pycache__' not in p.parts)
    with ZipFile(target,'w',ZIP_DEFLATED) as archive:
        for path in files:archive.write(path,str(path.relative_to(ROOT.parent)))
    with ZipFile(target) as archive:
        if archive.testzip():raise RuntimeError('Archive integrity check failed')
        expected={str(p.relative_to(ROOT.parent)) for p in files}
        if set(archive.namelist())!=expected:raise RuntimeError('Archive membership mismatch')
        for path in files:
            if archive.read(str(path.relative_to(ROOT.parent))) != path.read_bytes():
                raise RuntimeError('Archive differs from source: '+str(path))
    delivery=dict(file=target.name,bytes=target.stat().st_size,sha256=hashlib.sha256(target.read_bytes()).hexdigest(),
        files=len(files),field_pages=json.loads((ROOT/'manifest.json').read_text())['fields'],integrity='All members match source files')
    (ROOT.parent/'Model-field-reference-delivery.json').write_text(json.dumps(delivery,indent=2)+'\n')
    print(json.dumps(delivery,indent=2))


if __name__=='__main__':main()

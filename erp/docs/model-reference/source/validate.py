"""Check completeness against live Django model definitions and all local links."""
import ast
import json
import re
from collections import Counter
from pathlib import Path
from urllib.parse import unquote
from extract import collect,ROOT,ERP
from build import model_path


def main():
    snapshot=json.loads((ROOT/'schema.json').read_text())
    live=collect()
    errors=[]
    if snapshot != live:errors.append('schema.json differs from the current code metadata; run extract.py and build.py.')
    manifest=json.loads((ROOT/'manifest.json').read_text())
    expected={(m['label'],f['name']) for m in live['models'] for f in m['fields']}
    actual=[(x['model'],x['field']) for x in manifest['entries']]
    if set(actual)!=expected:errors.append('The field manifest differs from live model fields.')
    if len(actual)!=len(set(actual)):errors.append('Duplicate field entries in manifest.')
    if manifest['fields']!=len(expected) or manifest['models']!=len(live['models']):errors.append('Manifest totals do not match live metadata.')
    field_paths={str((ROOT/x['path']).resolve()) for x in manifest['entries']}
    for row in manifest['entries']:
        path=ROOT/row['path']
        if not path.exists():errors.append('Missing field file: '+row['path']);continue
        text=path.read_text()
        for heading in ['# '+row['model']+'.'+row['field'],'## Role','## Definition','## Validation and lifecycle','## Source and located consumers']:
            if heading not in text:errors.append(row['path']+': missing '+heading)
        role=text.split('## Role\n\n',1)[-1].split('\n\n',1)[0]
        # A precise role such as "The number of vehicle doors" needs no padding.
        if len(role)<20 or re.search(r'\b(TODO|TBD|FIXME)\b',role):errors.append(row['path']+': missing/placeholder role')
    for model in live['models']:
        if not model_path(model['label']).exists():errors.append('Missing model index '+model['label'])
    all_md=list(ROOT.rglob('*.md'))
    link_count=0
    for path in all_md:
        text=path.read_text()
        if '\ufffd' in text:errors.append(str(path.relative_to(ROOT))+': replacement character')
        for raw in re.findall(r'(?<!!)\[[^\]\n]*\]\(([^)\n]+)\)',text):
            if raw.startswith(('http://','https://','mailto:','#')):continue
            url,_,fragment=raw.partition('#');target=(path.parent/unquote(url)).resolve()
            if not target.exists():errors.append(str(path.relative_to(ROOT))+': broken link '+raw);continue
            link_count+=1
            if re.fullmatch(r'L\d+',fragment) and target.is_file():
                if int(fragment[1:])>len(target.read_text().splitlines()):errors.append(str(path.relative_to(ROOT))+': source line outside file '+raw)
    # Every generated model folder must contain exactly its index and manifest fields.
    for model in live['models']:
        for path in model_path(model['label']).parent.glob('*.md'):
            if path.name!='README.md' and str(path.resolve()) not in field_paths:errors.append('Stale/unmapped field page '+str(path.relative_to(ROOT)))
    required_files=['README.md','99-intermodule-communication.md','relationships.json','usage.json','VERIFICATION.md']
    for name in required_files:
        if not (ROOT/name).exists():errors.append('Missing delivery file '+name)
    for path in (ROOT/'source').glob('*.py'):
        try:ast.parse(path.read_text())
        except SyntaxError as exc:errors.append(path.name+': '+str(exc))
    overrides=Counter(x['role_source'] for x in manifest['entries'])
    result=dict(date='2026-12-15',django=live['django'],models=len(live['models']),
        concrete=sum(not m['abstract'] for m in live['models']),abstract=sum(m['abstract'] for m in live['models']),
        generated_membership_models=sum(m['auto_created'] for m in live['models']),
        framework_models=sum(m['framework'] for m in live['models']),fields=len(expected),markdown_files=len(all_md),
        verified_local_links=link_count,role_sources=dict(overrides),database_access='Blocked by extractor',errors=errors)
    (ROOT/'verification.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps(result,ensure_ascii=False,indent=2))
    if errors:
        raise SystemExit(1)
    return result


if __name__=='__main__':main()

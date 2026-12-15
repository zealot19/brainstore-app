"""Check procedure structure and traceability; this is not a usability test."""
import json
import re
from collections import Counter
from pathlib import Path
from compose import FIELD_SCREENS, GUIDES, HERE, INVENTORY, load_tasks


def main():
    groups = load_tasks()
    errors = []
    covered = set()
    for guide, tasks in groups.items():
        ids = Counter(t['id'] for t in tasks)
        errors += [f'{guide}: duplicate {key}' for key, n in ids.items() if n != 1]
        for task in tasks:
            for lang in ('fr', 'en'):
                for key in ('title', 'role', 'goal', 'before', 'result', 'trouble'):
                    if not task.get(key, {}).get(lang, '').strip():
                        errors.append(f'{guide}/{task["id"]}: missing {lang}/{key}')
                if len(task.get('steps', [])) < 3 or any(not s.get(lang, '').strip() for s in task['steps']):
                    errors.append(f'{guide}/{task["id"]}: incomplete {lang} steps')
            if task.get('field_screen') and task['field_screen'] not in FIELD_SCREENS:
                errors.append(f'{task["id"]}: missing field table')
            covered.update(task.get('covers', []))
        for lang in ('fr', 'en'):
            text = (HERE / lang / (guide + '.md')).read_text()
            for task in tasks:
                if text.count('## ' + task['id'] + ' — ') != 1:
                    errors.append(f'{guide}/{lang}: missing or repeated {task["id"]}')
            if re.search(r'\b(?:TODO|TBD|FIXME)\b', text):
                errors.append(f'{guide}/{lang}: unfinished placeholder')
            if not (HERE / 'tasks' / f'{guide}-{lang}-help.md').exists():
                errors.append(f'{guide}/{lang}: missing FAQ/glossary')
    requirements = set()
    for screen in INVENTORY['screens']:
        if screen.get('can_create'):
            requirements.add(screen['id'] + ':create')
        for action in screen.get('row_actions', []) + screen.get('toolbar', []) + screen.get('transitions', []):
            requirements.add(screen['id'] + ':' + action['id'])
    missing = sorted(requirements - covered)
    errors += ['Unmapped CRUD operation: ' + x for x in missing]
    report = dict(tasks=sum(map(len, groups.values())),
        authored=sum('generated_from' not in t for ts in groups.values() for t in ts),
        guides=len(groups), languages=['fr', 'en'], crud_operations=len(requirements),
        missing_crud_operations=missing, errors=errors,
        scope='Structural and source-action traceability only. No claim of human usability or execution of all transactions.')
    (HERE.parent / 'structure-check.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps(report, ensure_ascii=False, indent=2))
    raise SystemExit(bool(errors))


if __name__ == '__main__':
    main()

"""Conservative source index of model-qualified ORM field references.

Only calls rooted in an imported model class are indexed. An untyped obj.field
is not guessed from its name. References show where to inspect code, not proof
that every execution path reaches that statement.
"""
import ast
from collections import defaultdict
from pathlib import Path

METHODS={'filter','exclude','get','create','update','get_or_create','update_or_create','order_by','values','values_list','only','defer','select_related','prefetch_related'}


def dotted(node):
    if isinstance(node,ast.Name):return node.id
    if isinstance(node,ast.Attribute):
        prefix=dotted(node.value)
        return prefix+'.'+node.attr if prefix else None
    return None


def collect(erp,models):
    by_python={}
    by_label={m['label']:m for m in models}
    for m in models:
        if m['auto_created']:continue
        provider=(m.get('source') or {}).get('provider')
        if provider:by_python[provider+'.'+m['name']]=m['label']
        by_python['apps.'+m['app']+'.models.'+m['name']]=m['label']
    uses=defaultdict(dict)
    for path in sorted((erp/'apps').rglob('*.py')):
        if any(x in path.parts for x in ['migrations','tests','__pycache__']):continue
        try:text=path.read_text();tree=ast.parse(text)
        except (OSError,SyntaxError,UnicodeError):continue
        candidates=defaultdict(set)
        # Imports inside functions are common in producer integrations.
        for n in ast.walk(tree):
            if isinstance(n,ast.ImportFrom) and n.module:
                for a in n.names:candidates[a.asname or a.name].add(n.module+'.'+a.name)
            elif isinstance(n,ast.Import):
                for a in n.names:
                    if a.asname:candidates[a.asname].add(a.name)
        imports={name:next(iter(paths)) for name,paths in candidates.items() if len(paths)==1}
        def resolve(expr):
            if isinstance(expr,ast.Call):return resolve(expr.func)
            name=dotted(expr)
            if not name:return None
            parts=name.split('.')
            full=imports.get(parts[0],parts[0])+('.'+'.'.join(parts[1:]) if len(parts)>1 else '')
            for python,label in by_python.items():
                if full==python or full.startswith(python+'.objects') or full.startswith(python+'.all_objects'):
                    return label
            return None
        lines=text.splitlines()
        for n in ast.walk(tree):
            if not isinstance(n,ast.Call):continue
            label=resolve(n.func)
            if not label:continue
            method=n.func.attr if isinstance(n.func,ast.Attribute) else '__init__'
            if method not in METHODS and method!='__init__':continue
            names=[]
            for kw in n.keywords:
                if kw.arg:names.append(kw.arg.split('__')[0])
                if kw.arg in ('defaults','create_defaults') and isinstance(kw.value,ast.Dict):
                    names += [k.value.split('__')[0] for k in kw.value.keys if isinstance(k,ast.Constant) and isinstance(k.value,str)]
            if method in ('filter','exclude','get'):
                for arg in n.args:
                    for q in ast.walk(arg):
                        if isinstance(q,ast.keyword) and q.arg:names.append(q.arg.split('__')[0])
            if method in ('order_by','values','values_list','only','defer','select_related','prefetch_related'):
                names += [a.value.lstrip('-').split('__')[0] for a in n.args if isinstance(a,ast.Constant) and isinstance(a.value,str)]
            known={f['name']:f for f in by_label[label]['fields']}
            known.update({f['attname']:f for f in by_label[label]['fields']})
            for name in names:
                if name not in known:continue
                key=label+'.'+known[name]['name']
                rel=str(path.relative_to(erp))
                uses[key][(rel,n.lineno)]=dict(path=rel,line=n.lineno,operation=method)
    return {key:sorted(values.values(),key=lambda v:(v['path'],v['line'])) for key,values in sorted(uses.items())}

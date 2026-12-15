"""Extract schema metadata without connecting to a database or reading records.

Run with the project's Python environment. Callable defaults are named, never run.
"""
import ast
import inspect
import json
import os
import sys
from functools import lru_cache
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parent
ERP=HERE.parents[2]
sys.path.insert(0,str(ERP))
os.environ.setdefault('DJANGO_SETTINGS_MODULE','config.settings.test')
from django.db.backends.base.base import BaseDatabaseWrapper


def deny_connection(*args,**kwargs):
    raise RuntimeError('Schema documentation must not connect to a database')


BaseDatabaseWrapper.ensure_connection=deny_connection
import django
django.setup()
from django.apps import apps
from django.db import models
from django.db.models.fields import NOT_PROVIDED
from apps.sync import membership,registry


def serial(value):
    if value is NOT_PROVIDED:return {'kind':'not_provided'}
    if callable(value):return {'kind':'callable','value':getattr(value,'__module__','')+'.'+getattr(value,'__qualname__',type(value).__name__)}
    if value is None or isinstance(value,(str,int,float,bool)):return value
    if isinstance(value,dict):return {str(k):serial(v) for k,v in value.items()}
    if isinstance(value,(list,tuple)):return [serial(v) for v in value]
    return str(value)


@lru_cache(maxsize=None)
def source_of(cls):
    try:
        path=Path(inspect.getfile(cls)).resolve()
        source=path.read_text()
        tree=ast.parse(source)
        node=next((n for n in tree.body if isinstance(n,ast.ClassDef) and n.name==cls.__name__),None)
        if node is None:return None
        try:rel=str(path.relative_to(ERP))
        except ValueError:rel=None
        return dict(path=rel,provider=cls.__module__,line=node.lineno,end_line=node.end_lineno,node=node,text=source)
    except (OSError,TypeError,StopIteration):return None


def declaration(model,field):
    # Abstract fields are cloned into concrete models; recover their real origin.
    for cls in model.__mro__:
        if not hasattr(cls,'_meta'):continue
        src=source_of(cls)
        if not src:continue
        for node in src['node'].body:
            name=node.targets[0].id if isinstance(node,ast.Assign) and isinstance(node.targets[0],ast.Name) else (node.target.id if isinstance(node,ast.AnnAssign) and isinstance(node.target,ast.Name) else None)
            if name==field.name:
                lines=src['text'].splitlines()
                comments=[]
                k=node.lineno-2
                while k>=0 and lines[k].lstrip().startswith('#'):
                    comments.insert(0,lines[k].strip().removeprefix('#').strip());k-=1
                methods=[]
                for fn in src['node'].body:
                    if isinstance(fn,(ast.FunctionDef,ast.AsyncFunctionDef)):
                        if any(isinstance(x,ast.Attribute) and isinstance(x.value,ast.Name) and x.value.id=='self' and x.attr in (field.name,field.attname) for x in ast.walk(fn)):
                            methods.append(dict(name=fn.name,path=src['path'],line=fn.lineno,provider=src['provider']))
                return dict(model=getattr(cls._meta,'label',cls.__name__),path=src['path'],provider=src['provider'],line=node.lineno,end_line=node.end_lineno,code=ast.get_source_segment(src['text'],node),comments=comments,methods=methods)
    if model._meta.auto_created:
        owner=model._meta.auto_created
        for f in owner._meta.many_to_many:
            if f.remote_field.through is model:
                parent=declaration(owner,f)
                return dict(model=model._meta.label,path=parent.get('path'),provider=parent.get('provider'),line=parent.get('line'),end_line=parent.get('end_line'),code=None,comments=[],methods=[],generated_from=owner._meta.label+'.'+f.name)
    src=source_of(model)
    return dict(model=model._meta.label,path=src['path'] if src else None,provider=model.__module__,line=src['line'] if src else None,end_line=src['line'] if src else None,code=None,comments=[],methods=[],automatic=True)


def constraint_data(c):
    _,_,kwargs=c.deconstruct()
    return dict(type=type(c).__name__,name=c.name,fields=list(getattr(c,'fields',[])),definition=serial(kwargs))


def field_data(model,f):
    relation=None
    if f.is_relation and f.remote_field:
        target=f.remote_field.model
        if isinstance(target,str) and target != 'self':
            target=apps.get_model(target)
        relation=dict(target=target._meta.label if hasattr(target,'_meta') else str(target),
            kind='many_to_many' if f.many_to_many else 'one_to_one' if f.one_to_one else 'many_to_one',
            related_name=f.remote_field.related_name,
            on_delete=getattr(getattr(f.remote_field,'on_delete',None),'__name__',None),
            target_field=(getattr(f.remote_field,'field_name',None) or (target._meta.pk.name if hasattr(target,'_meta') and target._meta.pk else None)) if not f.many_to_many else None,
            through=f.remote_field.through._meta.label if f.many_to_many else None)
    validators=[]
    for v in f.validators:
        value=dict(name=type(v).__module__+'.'+type(v).__name__)
        for key in ['limit_value','regex','code','message']:
            if hasattr(v,key):value[key]=serial(getattr(v,key))
        validators.append(value)
    return dict(name=f.name,attname=f.attname,column=f.column,type=type(f).__name__,label=str(f.verbose_name),
        help_text=str(f.help_text),primary_key=f.primary_key,unique=f.unique,null=f.null,blank=f.blank,
        editable=f.editable,db_index=f.db_index,auto_created=f.auto_created,
        max_length=f.max_length,max_digits=getattr(f,'max_digits',None),decimal_places=getattr(f,'decimal_places',None),
        default=serial(f.default),db_default=serial(f.db_default),
        auto_now=getattr(f,'auto_now',False),auto_now_add=getattr(f,'auto_now_add',False),
        choices=serial(list(f.flatchoices)) if f.choices else [],validators=validators,
        upload_to=serial(getattr(f,'upload_to',None)),relation=relation,declaration=declaration(model,f))


def collect():
    concrete=list(apps.get_models(include_auto_created=True))
    abstract=set()
    for model in concrete:
        for cls in model.__mro__:
            if getattr(getattr(cls,'_meta',None),'abstract',False) and cls.__module__.startswith('apps.'):
                abstract.add(cls)
    for config in apps.get_app_configs():
        if config.models_module:
            for cls in vars(config.models_module).values():
                if inspect.isclass(cls) and getattr(getattr(cls,'_meta',None),'abstract',False) and cls.__module__.startswith('apps.'):
                    abstract.add(cls)
    rows=[]
    for model in sorted(concrete+list(abstract),key=lambda m:m._meta.label):
        src=source_of(model)
        spec=registry.spec_for(model._meta.label_lower)
        eligibility=False if model._meta.abstract else (membership.is_syncable_m2m(model) if model._meta.auto_created else membership.is_syncable_model(model))
        properties=[]
        for cls in model.__mro__:
            definition=source_of(cls)
            if not definition:continue
            for n in definition['node'].body:
                if isinstance(n,ast.FunctionDef) and any(isinstance(d,ast.Name) and d.id=='property' for d in n.decorator_list):
                    if not any(p['name']==n.name for p in properties):
                        properties.append(dict(name=n.name,doc=ast.get_docstring(n) or '',path=definition['path'],line=n.lineno,provider=definition['provider'],code=ast.get_source_segment(definition['text'],n)))
        rows.append(dict(label=model._meta.label,app=model._meta.app_label,name=model.__name__,
            verbose_name=str(model._meta.verbose_name),table=model._meta.db_table,
            abstract=model._meta.abstract,auto_created=bool(model._meta.auto_created),
            through_owner=model._meta.auto_created._meta.label if model._meta.auto_created else None,
            framework=not model.__module__.startswith('apps.'),
            sync=dict(eligible=eligibility,direction=spec.direction if spec else 'default exchange' if eligibility else 'not eligible',configured_conflict=spec.conflict if spec else None),
            doc=inspect.getdoc(model) or '',source=dict(path=src['path'],line=src['line'],provider=src['provider']) if src else None,
            fields=[field_data(model,f) for f in list(model._meta.fields)+list(model._meta.many_to_many)],
            properties=properties,methods=[dict(name=n.name,line=n.lineno,path=src['path'],provider=src['provider'],doc=ast.get_docstring(n) or '') for n in src['node'].body if isinstance(n,ast.FunctionDef)] if src else [],ordering=serial(model._meta.ordering),
            constraints=[constraint_data(c) for c in model._meta.constraints],unique_together=serial(model._meta.unique_together),
            indexes=[dict(name=i.name,fields=i.fields) for i in model._meta.indexes]))
    return dict(django=django.get_version(),scope='All installed concrete models, automatic M2M intermediary models, and application abstract model bases. Reverse accessors and computed properties are indexed separately, not counted as stored fields.',database_access='Blocked: ensure_connection raises; no application records or secret values are read.',models=rows)


if __name__=='__main__':
    data=collect()
    (ROOT/'schema.json').write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
    print(f"{len(data['models'])} models, {sum(len(m['fields']) for m in data['models'])} field occurrences; no database access")

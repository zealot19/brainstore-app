"""Wrap existing authorized document contexts without changing their data queries."""
from django import template
from django.utils.safestring import mark_safe
from apps.documents.layouts import render_layout,template_for,preview_fragment,business_layout

register=template.Library()


class LayoutNode(template.Node):
    def __init__(self,code,body,options):self.code,self.body,self.options=code,body,options

    def render(self,context):
        code=self.code.resolve(context)
        request=context.get('request')
        if request is None:return self.body.render(context)
        tpl=template_for(request,code)
        if tpl is None:return self.body.render(context)
        sources=[tpl.source]+[t.source for t in (tpl.header_template,tpl.footer_template) if t]
        default=self.body.render(context) if any('contenu' in s for s in sources) else ''
        options={key:value.resolve(context) for key,value in self.options.items()}
        html=render_layout(request,code,context.flatten(),default,template=tpl,toolbar=bool(options.get('standalone')))
        if options.get('standalone'):return mark_safe(html)
        if options.get('fragment'):
            # Batch-print pages are standalone documents, not ERP application surfaces.
            from apps.documents.layouts import extract_body
            return mark_safe(extract_body(html))
        return mark_safe(preview_fragment(html,tpl.label))


@register.tag('document_layout')
def document_layout(parser,token):
    parts=token.split_contents()
    if len(parts)<2:raise template.TemplateSyntaxError('document_layout requires a document code')
    code=parser.compile_filter(parts[1]);options={}
    for part in parts[2:]:
        name,sep,value=part.partition('=')
        if not sep or name not in ('standalone','fragment'):raise template.TemplateSyntaxError('Unknown layout option')
        options[name]=parser.compile_filter(value)
    body=parser.parse(('enddocument_layout',));parser.delete_first_token()
    return LayoutNode(code,body,options)


register.simple_tag(business_layout,name='business_layout')


@register.simple_tag
def layout_batch_assets():
    from apps.documents.layouts import PRINT_SCRIPT
    from django.conf import settings
    from pathlib import Path
    import hashlib,base64
    from html import escape
    digest=base64.b64encode(hashlib.sha256(PRINT_SCRIPT.encode()).digest()).decode()
    policy="default-src 'none'; style-src 'unsafe-inline'; img-src data:; font-src data:; script-src 'sha256-"+digest+"'; base-uri 'none'; form-action 'none'; object-src 'none'; frame-src 'none'"
    css=(Path(settings.BASE_DIR)/'apps/ui/static/ui/app.css').read_text()
    return mark_safe('<meta http-equiv="Content-Security-Policy" content="'+escape(policy,quote=True)+'"><style>'+css+'</style>')


@register.simple_tag
def layout_runtime():
    from apps.documents.layouts import PRINT_SCRIPT
    return mark_safe('<script>'+PRINT_SCRIPT+'</script>')

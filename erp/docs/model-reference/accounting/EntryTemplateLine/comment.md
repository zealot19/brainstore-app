# accounting.EntryTemplateLine.comment

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

A free-text explanation accompanying this operation or configuration.

**Model context:** One expected debit/credit/balancing flow in an entry template, with allowed account prefixes.

## Definition

- Display label: **Commentaire**.
- Django type: `CharField`.
- Model attribute: `comment`; stored value attribute: `comment`.
- Database column: `comment` in `accounting_entrytemplateline`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **200** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=200, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/accounting/models.py#L205).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
comment = models.CharField("Commentaire", max_length=200, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)

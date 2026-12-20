# accounting.Entry.source_ref

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

A producer-supplied business reference used to trace the originating transaction. It is a text reference, not an enforced relationship.

**Model context:** A balanced accounting entry header, manual/import/system/reversal origin and validation stamps.

## Definition

- Display label: **source ref**.
- Django type: `CharField`.
- Model attribute: `source_ref`; stored value attribute: `source_ref`.
- Database column: `source_ref` in `accounting_entry`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=False`: excluded from ordinary editable model forms; internal services can still assign it.
- Maximum configured length: **80** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=80, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/accounting/models.py#L256).
- ORM reference: [create()](../../../../apps/accounting/services.py#L669).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
source_ref = models.CharField(max_length=80, blank=True, editable=False)
```

---

[How the modules communicate](../../99-intermodule-communication.md)

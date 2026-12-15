# business.Numbering.format

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The commercial object-number pattern. %n is the sequence number; supported date/branch placeholders are expanded by the numbering service.

**Model context:** A per-document-object manual/automatic/semi-automatic numbering format.

## Definition

- Display label: **format**.
- Django type: `CharField`.
- Model attribute: `format`; stored value attribute: `format`.
- Database column: `format` in `business_numbering`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **40** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=40, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/business/models.py#L96).
- ORM reference: [get_or_create()](../../../../apps/business/seeds.py#L29).
- ORM reference: [create()](../../../../apps/business/services.py#L50).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
format = models.CharField(max_length=40)
```

---

[How the modules communicate](../../99-intermodule-communication.md)

# business.Numbering.key

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

A named configuration/preference/sequence identifier. The owning model’s unique constraint defines whether it is per user, company or object type.

**Model context:** A per-document-object manual/automatic/semi-automatic numbering format.

## Definition

- Display label: **key**.
- Django type: `CharField`.
- Model attribute: `key`; stored value attribute: `key`.
- Database column: `key` in `business_numbering`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **12** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=12, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/business/models.py#L93).
- ORM reference: [get_or_create()](../../../../apps/business/seeds.py#L29).
- ORM reference: [filter()](../../../../apps/business/services.py#L45).
- ORM reference: [create()](../../../../apps/business/services.py#L50).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
key = models.CharField(max_length=12)
```

---

[How the modules communicate](../../99-intermodule-communication.md)

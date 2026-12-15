# business.Numbering.size

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The zero-padded numeric digit width of this object’s commercial number, not a file-size value.

**Model context:** A per-document-object manual/automatic/semi-automatic numbering format.

## Definition

- Display label: **size**.
- Django type: `PositiveSmallIntegerField`.
- Model attribute: `size`; stored value attribute: `size`.
- Database column: `size` in `business_numbering`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `3`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

- `django.core.validators.MinValueValidator`: limit_value=1, code=min_value, message=Assurez-vous que cette valeur est supérieure ou égale à %(limit_value)s..
- `django.core.validators.MaxValueValidator`: limit_value=10, code=max_value, message=Assurez-vous que cette valeur est inférieure ou égale à %(limit_value)s..

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/business/models.py#L97).
- ORM reference: [get_or_create()](../../../../apps/business/seeds.py#L29).
- ORM reference: [create()](../../../../apps/business/services.py#L50).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
size = models.PositiveSmallIntegerField(default=3, validators=[MinValueValidator(1), MaxValueValidator(10)])
```

---

[How the modules communicate](../../99-intermodule-communication.md)

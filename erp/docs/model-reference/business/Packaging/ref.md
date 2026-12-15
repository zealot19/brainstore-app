# business.Packaging.ref

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The catalogue/business reference used to identify this item in transactions.

**Model context:** A stocked/depositable packaging reference distinct from the goods it accompanies.

## Definition

- Display label: **Référence**.
- Django type: `CharField`.
- Model attribute: `ref`; stored value attribute: `ref`.
- Database column: `ref` in `business_packaging`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **30** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=30, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/business/models.py#L284).
- Model behavior: [__str__()](../../../../apps/business/models.py#L297).
- ORM reference: [filter()](../../../../apps/business/documents.py#L123).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
ref = models.CharField("Référence", max_length=30, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)

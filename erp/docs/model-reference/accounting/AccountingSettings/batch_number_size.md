# accounting.AccountingSettings.batch_number_size

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The zero-padded numeric digit width for generated accounting import batch numbers.

**Model context:** Company accounting year, journals, numbering and posting/validation policy.

## Definition

- Display label: **Taille n° transaction**.
- Django type: `PositiveSmallIntegerField`.
- Model attribute: `batch_number_size`; stored value attribute: `batch_number_size`.
- Database column: `batch_number_size` in `accounting_accountingsettings`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `5`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

- `django.core.validators.MinValueValidator`: limit_value=3, code=min_value, message=Assurez-vous que cette valeur est supérieure ou égale à %(limit_value)s..
- `django.core.validators.MaxValueValidator`: limit_value=10, code=max_value, message=Assurez-vous que cette valeur est inférieure ou égale à %(limit_value)s..

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/accounting/models.py#L34).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
batch_number_size = models.PositiveSmallIntegerField("Taille n° transaction", default=5,
                                                         validators=[MinValueValidator(3), MaxValueValidator(10)])
```

---

[How the modules communicate](../../99-intermodule-communication.md)

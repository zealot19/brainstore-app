# accounting.Entry.total_credit

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The stored sum of credit lines on the accounting entry, recomputed from its children.

**Model context:** A balanced accounting entry header, manual/import/system/reversal origin and validation stamps.

## Definition

- Display label: **total credit**.
- Django type: `BigIntegerField`.
- Model attribute: `total_credit`; stored value attribute: `total_credit`.
- Database column: `total_credit` in `accounting_entry`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `0`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=False`: excluded from ordinary editable model forms; internal services can still assign it.

## Validation and lifecycle

- `django.core.validators.MinValueValidator`: limit_value=-9223372036854775808, code=min_value, message=Assurez-vous que cette valeur est supérieure ou égale à %(limit_value)s..
- `django.core.validators.MaxValueValidator`: limit_value=9223372036854775807, code=max_value, message=Assurez-vous que cette valeur est inférieure ou égale à %(limit_value)s..

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/accounting/models.py#L264).
- Model behavior: [gap()](../../../../apps/accounting/models.py#L279).
- Model behavior: [recompute_totals()](../../../../apps/accounting/models.py#L282).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
total_credit = models.BigIntegerField(default=0, editable=False)
```

---

[How the modules communicate](../../99-intermodule-communication.md)

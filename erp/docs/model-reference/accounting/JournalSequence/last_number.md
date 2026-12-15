# accounting.JournalSequence.last_number

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The last voucher number allocated by this journal/year sequence.

**Model context:** The last validated voucher number for one journal/year, separate from entry identity.

## Definition

- Display label: **last number**.
- Django type: `PositiveIntegerField`.
- Model attribute: `last_number`; stored value attribute: `last_number`.
- Database column: `last_number` in `accounting_journalsequence`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `0`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

- `django.core.validators.MinValueValidator`: limit_value=0, code=min_value, message=Assurez-vous que cette valeur est supérieure ou égale à %(limit_value)s..
- `django.core.validators.MaxValueValidator`: limit_value=9223372036854775807, code=max_value, message=Assurez-vous que cette valeur est inférieure ou égale à %(limit_value)s..

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/accounting/models.py#L162).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
last_number = models.PositiveIntegerField(default=0)
```

---

[How the modules communicate](../../99-intermodule-communication.md)

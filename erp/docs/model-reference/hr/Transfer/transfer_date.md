# hr.Transfer.transfer_date

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The date from which the employee branch/department reassignment is intended to apply.

**Model context:** A dated branch/department reassignment with application state and previous assignment snapshot.

## Definition

- Display label: **Date du transfert**.
- Django type: `DateField`.
- Model attribute: `transfer_date`; stored value attribute: `transfer_date`.
- Database column: `transfer_date` in `hr_transfer`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/hr/models.py#L763).
- ORM reference: [filter()](../../../../apps/hr/services.py#L456).
- ORM reference: [filter()](../../../../apps/hr/services.py#L482).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
transfer_date = models.DateField("Date du transfert")
```

---

[How the modules communicate](../../99-intermodule-communication.md)

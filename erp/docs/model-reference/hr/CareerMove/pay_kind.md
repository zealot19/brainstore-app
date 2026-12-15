# hr.CareerMove.pay_kind

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The remuneration basis (monthly/hourly/daily/weekly/task) determining how the salary amount is interpreted.

**Model context:** A dated promotion/reclassification decision with new compensation/job values and a reversible previous-value snapshot.

## Definition

- Display label: **Rémunération**.
- Django type: `CharField`.
- Model attribute: `pay_kind`; stored value attribute: `pay_kind`.
- Database column: `pay_kind` in `hr_careermove`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"MONTHLY"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **8** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| MONTHLY | Salaire mensuel |
| HOURLY | Salaire horaire |
| DAILY | Salaire journalier |
| WEEKLY | Salaire hebdomadaire |
| TASK | Salaire à la tâche |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=8, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/hr/models.py#L745).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
pay_kind = models.CharField("Rémunération", max_length=8, choices=PAY_KINDS, default="MONTHLY")
```

---

[How the modules communicate](../../99-intermodule-communication.md)

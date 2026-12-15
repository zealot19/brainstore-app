# hr.Allowance.period_unit

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The unit used to interpret/prorate an earning amount in payroll configuration.

**Model context:** An earning/benefit item with attribution, proration/tax and ledger-mapping rules.

## Definition

- Display label: **Base salaire**.
- Django type: `CharField`.
- Model attribute: `period_unit`; stored value attribute: `period_unit`.
- Database column: `period_unit` in `hr_allowance`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"MONTH"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **6** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| MONTH | Mois |
| WEEK | Semaine |
| DAY | Jour |
| HOUR | Heure |
| TASK | Tâche |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=6, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/hr/models.py#L321).
- ORM reference: [get_or_create()](../../../../apps/hr/seeds.py#L160).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
period_unit = models.CharField("Base salaire", max_length=6, default="MONTH",
                                   choices=[("MONTH", "Mois"), ("WEEK", "Semaine"), ("DAY", "Jour"), ("HOUR", "Heure"),
                                            ("TASK", "Tâche")])
```

---

[How the modules communicate](../../99-intermodule-communication.md)

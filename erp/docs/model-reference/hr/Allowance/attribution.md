# hr.Allowance.attribution

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Whether the earning/deduction is applied automatically by payroll rules or requires manual assignment.

**Model context:** An earning/benefit item with attribution, proration/tax and ledger-mapping rules.

## Definition

- Display label: **Attribution**.
- Django type: `CharField`.
- Model attribute: `attribution`; stored value attribute: `attribution`.
- Database column: `attribution` in `hr_allowance`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"MANUAL"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **6** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| MANUAL | Manuel |
| AUTO | Automatique |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=6, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/hr/models.py#L318).
- ORM reference: [filter()](../../../../apps/hr/forms.py#L352).
- ORM reference: [get_or_create()](../../../../apps/hr/seeds.py#L160).
- ORM reference: [filter()](../../../../apps/payroll/views.py#L43).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
attribution = models.CharField("Attribution", max_length=6, choices=ATTRIBUTION, default="MANUAL")
```

---

[How the modules communicate](../../99-intermodule-communication.md)

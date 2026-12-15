# hr.Allowance.kind

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The category selecting how the application interprets or processes this record. The stored codes and visible meanings are listed below.

**Model context:** An earning/benefit item with attribution, proration/tax and ledger-mapping rules.

## Definition

- Display label: **Type d'avantage**.
- Django type: `CharField`.
- Model attribute: `kind`; stored value attribute: `kind`.
- Database column: `kind` in `hr_allowance`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"BONUS"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **12** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| BASE_SALARY | Salaire Base |
| OVERTIME | Heure supplémentaire |
| BONUS | Prime |
| INDEMNITY | Indemnité |
| EXCEPTIONAL | Élément exceptionnel |
| IN_KIND | Avantage en nature |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=12, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/hr/models.py#L317).
- ORM reference: [get_or_create()](../../../../apps/hr/seeds.py#L160).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
kind = models.CharField("Type d'avantage", max_length=12, choices=ALLOWANCE_KINDS, default="BONUS")
```

---

[How the modules communicate](../../99-intermodule-communication.md)

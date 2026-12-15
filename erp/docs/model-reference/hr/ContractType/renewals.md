# hr.ContractType.renewals

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The configured maximum renewal count for this contract type.

**Model context:** A contract category with duration, renewal and maximum-term limits.

## Definition

- Display label: **Renouvellement**.
- Django type: `CharField`.
- Model attribute: `renewals`; stored value attribute: `renewals`.
- Database column: `renewals` in `hr_contracttype`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"NONE"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **10** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| NONE | Non renouvelable |
| ONCE | 1 fois |
| TWICE | 2 fois |
| UNLIMITED | Illimité |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=10, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/hr/models.py#L225).
- Model behavior: [max_renewals()](../../../../apps/hr/models.py#L237).
- ORM reference: [get_or_create()](../../../../apps/hr/seeds.py#L136).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
renewals = models.CharField("Renouvellement", max_length=10, default="NONE",
                                choices=[("NONE", "Non renouvelable"), ("ONCE", "1 fois"), ("TWICE", "2 fois"), ("UNLIMITED", "Illimité")])
```

---

[How the modules communicate](../../99-intermodule-communication.md)

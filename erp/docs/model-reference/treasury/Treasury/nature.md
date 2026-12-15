# treasury.Treasury.nature

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The treasury account’s operational role (principal, counter, branch, third party or deposit), distinct from cash/bank/Mobile Money kind.

**Model context:** The shared cash, bank or Mobile Money account used by transport, payroll and commerce.

## Definition

- Display label: **Nature**.
- Django type: `CharField`.
- Model attribute: `nature`; stored value attribute: `nature`.
- Database column: `nature` in `treasury_treasury`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"COUNTER"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **12** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| MAIN | Principal |
| COUNTER | Guichet |
| BRANCH | Agence |
| THIRD_PARTY | Tiers |
| DEPOSIT | Dépôt |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=12, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/treasury/models.py#L23).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
nature = models.CharField("Nature", max_length=12, choices=NATURES, default="COUNTER")
```

---

[How the modules communicate](../../99-intermodule-communication.md)

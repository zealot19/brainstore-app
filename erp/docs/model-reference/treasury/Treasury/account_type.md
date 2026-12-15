# treasury.Treasury.account_type

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Classifies a bank account as current or savings for commercial account details.

**Model context:** The shared cash, bank or Mobile Money account used by transport, payroll and commerce.

## Definition

- Display label: **Type de compte**.
- Django type: `CharField`.
- Model attribute: `account_type`; stored value attribute: `account_type`.
- Database column: `account_type` in `treasury_treasury`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"CURRENT"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **8** characters.

**Source comment:** ── Mercantis : usages, coordonnées bancaires, solde d'ouverture, caisse fermée

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| CURRENT | Courant |
| SAVINGS | Épargne |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=8, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/treasury/models.py#L41).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
account_type = models.CharField("Type de compte", max_length=8, default="CURRENT",
                                    choices=[("CURRENT", "Courant"), ("SAVINGS", "Épargne")])
```

---

[How the modules communicate](../../99-intermodule-communication.md)

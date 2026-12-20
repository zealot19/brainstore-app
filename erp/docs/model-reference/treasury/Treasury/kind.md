# treasury.Treasury.kind

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The category selecting how the application interprets or processes this record. The stored codes and visible meanings are listed below.

**Model context:** The shared cash, bank or Mobile Money account used by transport, payroll and commerce.

## Definition

- Display label: **Type**.
- Django type: `CharField`.
- Model attribute: `kind`; stored value attribute: `kind`.
- Database column: `kind` in `treasury_treasury`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"CASH"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **12** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| CASH | Caisse |
| BANK | Banque |
| MOBILE_MONEY | Mobile Money |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=12, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/treasury/models.py#L22).
- ORM reference: [filter()](../../../../apps/business/pos_recovery.py#L19).
- ORM reference: [filter()](../../../../apps/business/reconciliation.py#L19).
- ORM reference: [filter()](../../../../apps/business/screens.py#L234).
- ORM reference: [filter()](../../../../apps/business/views.py#L167).
- ORM reference: [filter()](../../../../apps/business/views.py#L191).
- ORM reference: [filter()](../../../../apps/hr/forms.py#L324).
- ORM reference: [filter()](../../../../apps/hr/screens.py#L149).
- ORM reference: [filter()](../../../../apps/payroll/forms.py#L43).
- 8 further located references are listed in `usage.json`.

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
kind = models.CharField("Type", max_length=12, choices=KINDS, default=CASH)
```

---

[How the modules communicate](../../99-intermodule-communication.md)

# accounting.EntryTemplateLine.side

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The debit/credit or movement direction selected by the owning accounting/commercial workflow.

**Model context:** One expected debit/credit/balancing flow in an entry template, with allowed account prefixes.

## Definition

- Display label: **Type de flux**.
- Django type: `CharField`.
- Model attribute: `side`; stored value attribute: `side`.
- Database column: `side` in `accounting_entrytemplateline`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"DEBIT"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **14** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| DEBIT | Débit |
| CREDIT | Crédit |
| BALANCE_DEBIT | Équilibre débit |
| BALANCE_CREDIT | Équilibre crédit |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=14, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/accounting/models.py#L199).
- ORM reference: [create()](../../../../apps/accounting/seeds.py#L292).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
side = models.CharField("Type de flux", max_length=14, choices=SIDES, default="DEBIT")
```

---

[How the modules communicate](../../99-intermodule-communication.md)

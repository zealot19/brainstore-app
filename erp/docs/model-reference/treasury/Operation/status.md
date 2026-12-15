# treasury.Operation.status

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The record’s lifecycle state. Services use it to decide which actions are allowed; changing its text directly does not perform the side effects of those actions.

**Model context:** The shared validated treasury movement journal for expenses, receipts and transfers, including producer/reversal links.

## Definition

- Display label: **Statut**.
- Django type: `CharField`.
- Model attribute: `status`; stored value attribute: `status`.
- Database column: `status` in `treasury_operation`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"DRAFT"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **12** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| DRAFT | Brouillon |
| VALIDATED | Validée |
| INVALIDATED | Invalidée |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=12, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/treasury/models.py#L169).
- ORM reference: [filter()](../../../../apps/business/reconciliation.py#L84).
- ORM reference: [filter()](../../../../apps/business/reports.py#L136).
- ORM reference: [filter()](../../../../apps/stats/reports.py#L89).
- ORM reference: [filter()](../../../../apps/stats/reports.py#L114).
- ORM reference: [filter()](../../../../apps/treasury/services.py#L31).
- ORM reference: [filter()](../../../../apps/treasury/services.py#L100).
- ORM reference: [create()](../../../../apps/treasury/services.py#L178).
- ORM reference: [filter()](../../../../apps/treasury/services.py#L255).
- 6 further located references are listed in `usage.json`.

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
status = models.CharField("Statut", max_length=12, choices=[(DRAFT, "Brouillon"), (VALIDATED, "Validée"),
                                                                 (INVALIDATED, "Invalidée")], default=DRAFT)
```

---

[How the modules communicate](../../99-intermodule-communication.md)

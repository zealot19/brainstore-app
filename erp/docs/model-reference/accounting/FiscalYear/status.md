# accounting.FiscalYear.status

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The record’s lifecycle state. Services use it to decide which actions are allowed; changing its text directly does not perform the side effects of those actions.

**Model context:** An accounting exercise with dates, open/closed state and stored closing result/snapshot.

## Definition

- Display label: **Statut**.
- Django type: `CharField`.
- Model attribute: `status`; stored value attribute: `status`.
- Database column: `status` in `accounting_fiscalyear`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"OPEN"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **10** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| OPEN | En cours |
| CLOSED | Clôturé |
| CANCELLED | Annulé |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=10, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/accounting/models.py#L77).
- ORM reference: [filter()](../../../../apps/accounting/forms.py#L59).
- ORM reference: [filter()](../../../../apps/accounting/seeds.py#L303).
- ORM reference: [filter()](../../../../apps/accounting/services.py#L161).
- ORM reference: [filter()](../../../../apps/accounting/services.py#L782).
- ORM reference: [filter()](../../../../apps/core/services/recycle_bin.py#L165).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
status = models.CharField("Statut", max_length=10, choices=STATUS, default=OPEN)
```

---

[How the modules communicate](../../99-intermodule-communication.md)

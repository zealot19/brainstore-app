# accounting.Account.is_leaf

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Whether this ledger account has no child account and is a final posting account under the configured posting policy.

**Model context:** A general-ledger account in the number-prefix hierarchy, with opening balance and posting eligibility.

## Definition

- Display label: **is leaf**.
- Django type: `BooleanField`.
- Model attribute: `is_leaf`; stored value attribute: `is_leaf`.
- Database column: `is_leaf` in `accounting_account`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `true`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=False`: excluded from ordinary editable model forms; internal services can still assign it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/accounting/models.py#L104).
- Model behavior: [level_label()](../../../../apps/accounting/models.py#L124).
- ORM reference: [filter()](../../../../apps/accounting/services.py#L315).
- ORM reference: [filter()](../../../../apps/accounting/views.py#L254).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
is_leaf = models.BooleanField(default=True, editable=False)
```

---

[How the modules communicate](../../99-intermodule-communication.md)

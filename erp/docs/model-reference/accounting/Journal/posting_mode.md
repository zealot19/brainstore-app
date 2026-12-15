# accounting.Journal.posting_mode

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Whether the journal is intended for manual entries or producer-driven automatic posting.

**Model context:** An accounting journal with posting mode, permitted account prefixes, voucher numbering and authorized managers.

## Definition

- Display label: **Imputation**.
- Django type: `CharField`.
- Model attribute: `posting_mode`; stored value attribute: `posting_mode`.
- Database column: `posting_mode` in `accounting_journal`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"MANUAL"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **10** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| MANUAL | Manuel |
| AUTOMATIC | Automatique |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=10, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/accounting/models.py#L135).
- ORM reference: [get_or_create()](../../../../apps/accounting/seeds.py#L282).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
posting_mode = models.CharField("Imputation", max_length=10, default="MANUAL",
                                    choices=[("MANUAL", "Manuel"), ("AUTOMATIC", "Automatique")])
```

---

[How the modules communicate](../../99-intermodule-communication.md)

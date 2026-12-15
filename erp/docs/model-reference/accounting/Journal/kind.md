# accounting.Journal.kind

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The category selecting how the application interprets or processes this record. The stored codes and visible meanings are listed below.

**Model context:** An accounting journal with posting mode, permitted account prefixes, voucher numbering and authorized managers.

## Definition

- Display label: **kind**.
- Django type: `CharField`.
- Model attribute: `kind`; stored value attribute: `kind`.
- Database column: `kind` in `accounting_journal`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"GENERAL"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=False`: excluded from ordinary editable model forms; internal services can still assign it.
- Maximum configured length: **8** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| GENERAL | Général |
| OPENING | À-nouveaux |
| CLOSING | Clôture |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=8, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/accounting/models.py#L143).
- ORM reference: [filter()](../../../../apps/accounting/forms.py#L64).
- ORM reference: [filter()](../../../../apps/accounting/forms.py#L65).
- ORM reference: [filter()](../../../../apps/accounting/forms.py#L173).
- ORM reference: [filter()](../../../../apps/accounting/screens.py#L490).
- ORM reference: [filter()](../../../../apps/accounting/screens.py#L719).
- ORM reference: [get_or_create()](../../../../apps/accounting/seeds.py#L282).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
kind = models.CharField(max_length=8, default=GENERAL, editable=False,
                            choices=[(GENERAL, "Général"), (OPENING, "À-nouveaux"), (CLOSING, "Clôture")])
```

---

[How the modules communicate](../../99-intermodule-communication.md)

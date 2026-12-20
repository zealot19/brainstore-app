# accounting.Entry.system_kind

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Marks an accounting entry as a generated opening or closing entry, protected by special edit/closing rules.

**Model context:** A balanced accounting entry header, manual/import/system/reversal origin and validation stamps.

## Definition

- Display label: **system kind**.
- Django type: `CharField`.
- Model attribute: `system_kind`; stored value attribute: `system_kind`.
- Database column: `system_kind` in `accounting_entry`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=False`: excluded from ordinary editable model forms; internal services can still assign it.
- Maximum configured length: **8** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| OPENING | À-nouveaux |
| CLOSING | Clôture |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=8, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/accounting/models.py#L260).
- ORM reference: [create()](../../../../apps/accounting/services.py#L826).
- ORM reference: [filter()](../../../../apps/accounting/services.py#L921).
- ORM reference: [filter()](../../../../apps/accounting/services.py#L923).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
system_kind = models.CharField(max_length=8, blank=True, editable=False,
                                   choices=[("OPENING", "À-nouveaux"), ("CLOSING", "Clôture")])
```

---

[How the modules communicate](../../99-intermodule-communication.md)

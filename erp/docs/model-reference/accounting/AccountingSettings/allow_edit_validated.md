# accounting.AccountingSettings.allow_edit_validated

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Allows the save-entry service to invalidate/rewrite/revalidate an ordinary validated entry with traceability. It does not permit editing protected system entries or bypassing a closed exercise.

**Model context:** Company accounting year, journals, numbering and posting/validation policy.

## Definition

- Display label: **Ancienne option de modification (désactivée)**.
- Django type: `BooleanField`.
- Model attribute: `allow_edit_validated`; stored value attribute: `allow_edit_validated`.
- Database column: `allow_edit_validated` in `accounting_accountingsettings`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `false`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=False`: excluded from ordinary editable model forms; internal services can still assign it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/accounting/models.py#L39).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
allow_edit_validated = models.BooleanField("Ancienne option de modification (désactivée)", default=False, editable=False)
```

---

[How the modules communicate](../../99-intermodule-communication.md)

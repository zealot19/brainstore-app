# documents.PrintSettings.logo

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The stored image used for company/user-facing document identity; the file contents live in storage rather than in this database column.

**Model context:** Company document appearance, wording and paper sizes. Physical printer selection belongs to each workstation.

## Definition

- Display label: **Logo**.
- Django type: `ImageField`.
- Model attribute: `logo`; stored value attribute: `logo`.
- Database column: `logo` in `documents_printsettings`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **100** characters.
- File-storage destination rule: `"documents/print/"`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/documents/models.py#L76).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
logo = models.ImageField('Logo', upload_to='documents/print/', blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)

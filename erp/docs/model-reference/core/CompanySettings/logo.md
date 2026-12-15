# core.CompanySettings.logo

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The stored image used for company/user-facing document identity; the file contents live in storage rather than in this database column.

**Model context:** Company identity, regional/document preferences, session policy and replication settings.

## Definition

- Display label: **Logo**.
- Django type: `ImageField`.
- Model attribute: `logo`; stored value attribute: `logo`.
- Database column: `logo` in `core_companysettings`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **100** characters.
- File-storage destination rule: `"company/logo/"`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/core/models.py#L69).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
logo = models.ImageField("Logo", upload_to="company/logo/", null=True, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)

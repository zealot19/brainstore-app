# core.CompanySettings.replication_site_code

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The configured identifier used to distinguish the local replication site.

**Model context:** Company identity, regional/document preferences, session policy and replication settings.

## Definition

- Display label: **Identifiant du site**.
- Django type: `CharField`.
- Model attribute: `replication_site_code`; stored value attribute: `replication_site_code`.
- Database column: `replication_site_code` in `core_companysettings`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **40** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=40, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/core/models.py#L88).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
replication_site_code = models.CharField("Identifiant du site", max_length=40, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)

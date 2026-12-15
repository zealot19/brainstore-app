# core.CompanySettingsVersion.data

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The serialized settings values captured at this saved revision, so later configuration changes can be compared with their historical state.

**Model context:** A saved snapshot of a company-settings revision, with its author and time.

## Definition

- Display label: **data**.
- Django type: `JSONField`.
- Model attribute: `data`; stored value attribute: `data`.
- Database column: `data` in `core_companysettingsversion`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/core/models.py#L109).
- ORM reference: [create()](../../../../apps/core/services/company.py#L36).
- ORM reference: [create()](../../../../apps/plateforme/services/institutions.py#L42).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
data = models.JSONField()
```

---

[How the modules communicate](../../99-intermodule-communication.md)

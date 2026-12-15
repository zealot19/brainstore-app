# core.CompanySettings.timezone

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The configured time zone used to interpret/display local dates and times; timestamps remain timezone-aware under the application settings.

**Model context:** Company identity, regional/document preferences, session policy and replication settings.

## Definition

- Display label: **Fuseau horaire**.
- Django type: `CharField`.
- Model attribute: `timezone`; stored value attribute: `timezone`.
- Database column: `timezone` in `core_companysettings`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"Africa/Douala"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **40** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| Africa/Douala | Africa/Douala (UTC+1) |
| Africa/Lagos | Africa/Lagos (UTC+1) |
| Africa/Ndjamena | Africa/Ndjamena (UTC+1) |
| Africa/Abidjan | Africa/Abidjan (UTC+0) |
| Europe/Paris | Europe/Paris |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=40, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/core/models.py#L83).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
timezone = models.CharField("Fuseau horaire", max_length=40, choices=TIMEZONES, default="Africa/Douala")
```

---

[How the modules communicate](../../99-intermodule-communication.md)

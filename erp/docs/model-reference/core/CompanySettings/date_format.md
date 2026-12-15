# core.CompanySettings.date_format

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The company’s preferred date presentation pattern, not the database date-storage format.

**Model context:** Company identity, regional/document preferences, session policy and replication settings.

## Definition

- Display label: **Format de date**.
- Django type: `CharField`.
- Model attribute: `date_format`; stored value attribute: `date_format`.
- Database column: `date_format` in `core_companysettings`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"DD/MM/YYYY"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **12** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| DD/MM/YYYY | JJ/MM/AAAA |
| YYYY-MM-DD | AAAA-MM-JJ |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=12, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/core/models.py#L84).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
date_format = models.CharField("Format de date", max_length=12, choices=DATE_FORMATS, default="DD/MM/YYYY")
```

---

[How the modules communicate](../../99-intermodule-communication.md)

# core.CompanySettings.legal_name

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The company’s registered/full legal name used in official document headings.

**Model context:** Company identity, regional/document preferences, session policy and replication settings.

## Definition

- Display label: **Raison sociale**.
- Django type: `CharField`.
- Model attribute: `legal_name`; stored value attribute: `legal_name`.
- Database column: `legal_name` in `core_companysettings`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **150** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=150, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/core/models.py#L48).
- Model behavior: [__str__()](../../../../apps/core/models.py#L97).
- ORM reference: [create()](../../../../apps/core/management/commands/init_erp.py#L101).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
legal_name = models.CharField("Raison sociale", max_length=150)
```

---

[How the modules communicate](../../99-intermodule-communication.md)

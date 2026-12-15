# core.Currency.code

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

A compact business identifier used to select, match or classify this record. Its uniqueness scope is stated in the model constraints; it is not necessarily globally unique.

**Model context:** A company currency and its local/display identity; dated exchange rates are kept separately.

## Definition

- Display label: **Symbole / code ISO**.
- Django type: `CharField`.
- Model attribute: `code`; stored value attribute: `code`.
- Database column: `code` in `core_currency`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **3** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=3, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/core/models.py#L145).
- Model behavior: [__str__()](../../../../apps/core/models.py#L160).
- ORM reference: [create()](../../../../apps/core/management/commands/init_erp.py#L104).
- ORM reference: [filter()](../../../../apps/core/services/references.py#L15).
- ORM reference: [create()](../../../../apps/plateforme/services/institutions.py#L45).
- ORM reference: [filter()](../../../../apps/transport/services.py#L98).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
code = models.CharField("Symbole / code ISO", max_length=3)
```

---

[How the modules communicate](../../99-intermodule-communication.md)

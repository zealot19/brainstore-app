# core.Branch.country_code

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

A stored country code used to classify the address/jurisdiction in the configured choice list.

**Model context:** A shared company branch/site used to scope users, operations and reports across modules.

## Definition

- Display label: **Pays**.
- Django type: `CharField`.
- Model attribute: `country_code`; stored value attribute: `country_code`.
- Database column: `country_code` in `core_branch`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `"CM"`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **2** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| CM | Cameroun |
| TD | Tchad |
| CF | RCA |
| GA | Gabon |
| CG | Congo |
| GQ | Guinée équatoriale |
| NG | Nigeria |
| FR | France |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=2, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/core/models.py#L125).
- ORM reference: [create()](../../../../apps/plateforme/services/institutions.py#L48).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
country_code = models.CharField("Pays", max_length=2, choices=COUNTRIES, default="CM")
```

---

[How the modules communicate](../../99-intermodule-communication.md)

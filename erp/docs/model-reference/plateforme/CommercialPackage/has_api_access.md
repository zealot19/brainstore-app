# plateforme.CommercialPackage.has_api_access

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Commercial offer metadata advertising API access; it is not an authorization token or a substitute for signed/licensed access checks.

**Model context:** Commercial offer metadata and limits; it is not the signed licence that authorizes module access.

## Definition

- Display label: **Accès API prévu au contrat**.
- Django type: `BooleanField`.
- Model attribute: `has_api_access`; stored value attribute: `has_api_access`.
- Database column: `has_api_access` in `plateforme_commercialpackage`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `false`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/plateforme/models.py#L222).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
has_api_access = models.BooleanField("Accès API prévu au contrat", default=False)
```

---

[How the modules communicate](../../99-intermodule-communication.md)

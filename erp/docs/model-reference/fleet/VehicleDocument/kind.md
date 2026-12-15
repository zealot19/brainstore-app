# fleet.VehicleDocument.kind

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The category selecting how the application interprets or processes this record. The stored codes and visible meanings are listed below.

**Model context:** A vehicle’s numbered/dated document, used for expiry alerts and departure readiness.

## Definition

- Display label: **Document historique**.
- Django type: `CharField`.
- Model attribute: `kind`; stored value attribute: `kind`.
- Database column: `kind` in `fleet_vehicledocument`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **20** characters.

## Accepted choice codes

| Stored value | Display meaning |
|---|---|
| REGISTRATION | Carte grise |
| INSURANCE | Assurance |
| INSPECTION | Visite technique |
| BLUE_CARD | Carte bleue |
| PATENT | Patente |
| TRANSPORT_LICENCE | Licence de transport |

Choices are model/form-level definitions. They do not themselves execute a state transition or guarantee a database CHECK constraint.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=20, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/fleet/models.py#L129).
- Model behavior: [document_label()](../../../../apps/fleet/models.py#L138).
- Model behavior: [clean()](../../../../apps/fleet/models.py#L145).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
kind = models.CharField("Document historique", max_length=20, choices=KINDS, blank=True)
```

---

[How the modules communicate](../../99-intermodule-communication.md)

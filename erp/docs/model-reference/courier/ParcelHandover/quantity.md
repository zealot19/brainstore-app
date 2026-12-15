# courier.ParcelHandover.quantity

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The number of units/SMS/pieces recorded by this operation; the owning model defines the unit.

**Model context:** One actual handover of some/all received pieces, including recipient identity and home-delivery fee.

## Definition

- Display label: **quantity**.
- Django type: `PositiveSmallIntegerField`.
- Model attribute: `quantity`; stored value attribute: `quantity`.
- Database column: `quantity` in `courier_parcelhandover`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

- `django.core.validators.MinValueValidator`: limit_value=0, code=min_value, message=Assurez-vous que cette valeur est supérieure ou égale à %(limit_value)s..
- `django.core.validators.MaxValueValidator`: limit_value=9223372036854775807, code=max_value, message=Assurez-vous que cette valeur est inférieure ou égale à %(limit_value)s..

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/courier/models.py#L128).
- ORM reference: [create()](../../../../apps/courier/services.py#L230).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
quantity = models.PositiveSmallIntegerField()
```

---

[How the modules communicate](../../99-intermodule-communication.md)

# dataio.PortabilityArchive.size_bytes

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Stored encrypted artifact size counted toward the administrative storage quota.

**Model context:** Receipt for an encrypted inspection-only portability ZIP. It does not activate or replay the source financial records.

## Definition

- Display label: **size bytes**.
- Django type: `PositiveBigIntegerField`.
- Model attribute: `size_bytes`; stored value attribute: `size_bytes`.
- Database column: `size_bytes` in `dataio_portabilityarchive`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `0`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

- `django.core.validators.MinValueValidator`: limit_value=0, code=min_value, message=Assurez-vous que cette valeur est supérieure ou égale à %(limit_value)s..
- `django.core.validators.MaxValueValidator`: limit_value=9223372036854775807, code=max_value, message=Assurez-vous que cette valeur est inférieure ou égale à %(limit_value)s..

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/dataio/models.py#L96).
- ORM reference: [create()](../../../../apps/dataio/portability.py#L245).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
size_bytes=models.PositiveBigIntegerField(default=0)
```

---

[How the modules communicate](../../99-intermodule-communication.md)

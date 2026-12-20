# dataio.PortabilityArchive.checksum

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

SHA-256 of the original ZIP bytes, used to deduplicate inspection uploads within a company; not proof of authorship.

**Model context:** Receipt for an encrypted inspection-only portability ZIP. It does not activate or replay the source financial records.

## Definition

- Display label: **checksum**.
- Django type: `CharField`.
- Model attribute: `checksum`; stored value attribute: `checksum`.
- Database column: `checksum` in `dataio_portabilityarchive`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **64** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=64, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/dataio/models.py#L94).
- ORM reference: [filter()](../../../../apps/dataio/portability.py#L234).
- ORM reference: [create()](../../../../apps/dataio/portability.py#L245).
- ORM reference: [get()](../../../../apps/dataio/portability.py#L247).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
checksum=models.CharField(max_length=64)
```

---

[How the modules communicate](../../99-intermodule-communication.md)

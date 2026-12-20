# dataio.PortabilityArchive.manifest

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Non-content summary of source identity, modules, counts, date and continuation cursor shown in inspection receipts.

**Model context:** Receipt for an encrypted inspection-only portability ZIP. It does not activate or replay the source financial records.

## Definition

- Display label: **manifest**.
- Django type: `JSONField`.
- Model attribute: `manifest`; stored value attribute: `manifest`.
- Database column: `manifest` in `dataio_portabilityarchive`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `builtins.dict` (callable; evaluated by the application, not by this documentation build).
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/dataio/models.py#L97).
- ORM reference: [create()](../../../../apps/dataio/portability.py#L245).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
manifest=models.JSONField(default=dict)
```

---

[How the modules communicate](../../99-intermodule-communication.md)

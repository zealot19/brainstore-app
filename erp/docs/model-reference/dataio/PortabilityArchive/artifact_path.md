# dataio.PortabilityArchive.artifact_path

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Private server path of the encrypted inspection archive under the company backup directory; never a public media URL.

**Model context:** Receipt for an encrypted inspection-only portability ZIP. It does not activate or replay the source financial records.

## Definition

- Display label: **artifact path**.
- Django type: `CharField`.
- Model attribute: `artifact_path`; stored value attribute: `artifact_path`.
- Database column: `artifact_path` in `dataio_portabilityarchive`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=False`: excluded from ordinary editable model forms; internal services can still assign it.
- Maximum configured length: **500** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=500, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/dataio/models.py#L95).
- ORM reference: [create()](../../../../apps/dataio/portability.py#L245).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
artifact_path=models.CharField(max_length=500,editable=False)
```

---

[How the modules communicate](../../99-intermodule-communication.md)

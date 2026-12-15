# core.CompanySettings.replication_secret_enc

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The encrypted shared synchronization credential. Documentation reads only its declaration, never its stored secret value.

**Model context:** Company identity, regional/document preferences, session policy and replication settings.

## Definition

- Display label: **replication secret enc**.
- Django type: `BinaryField`.
- Model attribute: `replication_secret_enc`; stored value attribute: `replication_secret_enc`.
- Database column: `replication_secret_enc` in `core_companysettings`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=False`: excluded from ordinary editable model forms; internal services can still assign it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

**Credential/security material:** this reference describes the field, never stored secret values. Use the authentication/encryption/worker service rather than exposing or manually substituting its contents.

## Source and located consumers

- [Declaration](../../../../apps/core/models.py#L89).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
replication_secret_enc = models.BinaryField(null=True, blank=True, editable=False)
```

---

[How the modules communicate](../../99-intermodule-communication.md)

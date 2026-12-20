# sync.SyncConflict.fingerprint

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Stable digest of the quarantined stock attempt identity/content used to avoid duplicate conflict evidence.

**Model context:** A recorded disagreement between local/remote row versions and the resolution taken.

## Definition

- Display label: **fingerprint**.
- Django type: `CharField`.
- Model attribute: `fingerprint`; stored value attribute: `fingerprint`.
- Database column: `fingerprint` in `sync_syncconflict`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: `""`.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.
- Maximum configured length: **64** characters.

## Validation and lifecycle

- `django.core.validators.MaxLengthValidator`: limit_value=64, code=max_length, message=.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/sync/models.py#L139).
- ORM reference: [get_or_create()](../../../../apps/sync/conflicts.py#L40).
- ORM reference: [get()](../../../../apps/sync/conflicts.py#L55).
- ORM reference: [get_or_create()](../../../../apps/sync/conflicts.py#L67).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
fingerprint=models.CharField(max_length=64,blank=True,default='')
```

---

[How the modules communicate](../../99-intermodule-communication.md)

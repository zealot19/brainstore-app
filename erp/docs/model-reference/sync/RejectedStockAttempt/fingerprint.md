# sync.RejectedStockAttempt.fingerprint

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Digest identity of the exact rejected stock attempt; its presence skips only that attempt on retry, not unrelated batch records.

**Model context:** Preserved fingerprint of a specific stock attempt explicitly rejected after authorized reconciliation, allowing safe retry of the rest of its batch.

## Definition

- Display label: **fingerprint**.
- Django type: `CharField`.
- Model attribute: `fingerprint`; stored value attribute: `fingerprint`.
- Database column: `fingerprint` in `sync_rejectedstockattempt`.
- Primary key: **True**; individually unique: **True**; declared field index: **False**.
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

- [Declaration](../../../../apps/sync/models.py#L192).
- ORM reference: [get_or_create()](../../../../apps/sync/conflicts.py#L83).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
fingerprint=models.CharField(primary_key=True,max_length=64)
```

---

[How the modules communicate](../../99-intermodule-communication.md)

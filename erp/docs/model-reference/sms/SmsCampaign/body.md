# sms.SmsCampaign.body

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The stored message/notice content delivered or displayed by the owning communication workflow.

**Model context:** A grouped SMS send operation and its aggregate recipient/segment outcomes.

## Definition

- Display label: **body**.
- Django type: `TextField`.
- Model attribute: `body`; stored value attribute: `body`.
- Database column: `body` in `sms_smscampaign`.
- Primary key: **False**; individually unique: **False**; declared field index: **False**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/sms/models.py#L96).
- ORM reference: [create()](../../../../apps/sms/services.py#L125).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
body = models.TextField()
```

---

[How the modules communicate](../../99-intermodule-communication.md)

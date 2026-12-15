# sms.SmsTopup.account

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

The actual ledger Account posted by this entry line, subject to posting eligibility and journal/template restrictions.

**Model context:** An auditable application SMS-credit top-up with before/after balance and payment reference.

## Definition

- Display label: **account**.
- Django type: `ForeignKey`.
- Model attribute: `account`; stored value attribute: `account_id`.
- Database column: `account_id` in `sms_smstopup`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=False`: the model does not permit SQL NULL for this scalar/foreign-key column.
- `blank=False`: ordinary model-form validation expects a value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [sms.SmsAccount](../SmsAccount/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"topups"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **CASCADE**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/sms/models.py#L38).
- ORM reference: [create()](../../../../apps/sms/services.py#L189).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
account = models.ForeignKey(SmsAccount, on_delete=models.CASCADE, related_name="topups")
```

---

[How the modules communicate](../../99-intermodule-communication.md)

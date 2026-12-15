# sms.SmsMessage.campaign

[Model and all its fields](README.md) · [Reference index](../../README.md)

## Role

Links this sms.SmsMessage record to its associated sms campaign (sms.SmsCampaign). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below.

**Model context:** One recipient’s SMS payload, queue/provider outcome and originating business reference.

## Definition

- Display label: **campaign**.
- Django type: `ForeignKey`.
- Model attribute: `campaign`; stored value attribute: `campaign_id`.
- Database column: `campaign_id` in `sms_smsmessage`.
- Primary key: **False**; individually unique: **False**; declared field index: **True**.
- Default: No explicit model default.
- Database default: No explicit model default.
- `null=True`: the model permits SQL NULL.
- `blank=True`: ordinary model-form validation permits an empty value.
- `editable=True`: eligible for model-form inclusion; the screen/service can still restrict it.

## Relationship

- Target: [sms.SmsCampaign](../SmsCampaign/README.md).
- Cardinality: **many to one**.
- Reverse accessor configuration: `"messages"` (`+` suppresses a reverse accessor).
- ORM deletion policy: **SET_NULL**. This describes Django deletion handling; it does not override logical deletion or business-service guards.
- Referenced target field: `id`.

## Validation and lifecycle

No additional validators are listed on this field beyond its type/model configuration.

Model `clean()`, forms and service methods can impose additional cross-field, permission and lifecycle checks. `save()` does not automatically run every model validator. See the [model constraints and methods](README.md) before writing data directly.

## Source and located consumers

- [Declaration](../../../../apps/sms/models.py#L111).
- ORM reference: [create()](../../../../apps/sms/services.py#L130).

Consumer links are a conservative static index of model-qualified calls, not a complete execution trace. An absent link does not establish that a field is unused.

```python
campaign = models.ForeignKey(SmsCampaign, null=True, blank=True, on_delete=models.SET_NULL, related_name="messages")
```

---

[How the modules communicate](../../99-intermodule-communication.md)

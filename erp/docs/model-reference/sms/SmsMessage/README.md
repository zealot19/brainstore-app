# sms.SmsMessage

One recipient’s SMS payload, queue/provider outcome and originating business reference.

[Transvia / SMS](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `sms_smsmessage`.
- Source: [Declaration](../../../../apps/sms/models.py#L106).
- Default ordering: `["-queued_at"]`.
- Replication membership/direction metadata: `{"eligible": true, "direction": "default exchange", "configured_conflict": null}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [id](id.md) | `UUIDField` | The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code. |
| [company](company.md) | `ForeignKey` | The tenant company owning this record. Services and access checks must scope operations to this company; the foreign key alone does not enforce every related record’s company. |
| [campaign](campaign.md) | `ForeignKey` | Links this sms.SmsMessage record to its associated sms campaign (sms.SmsCampaign). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [to_phone](to_phone.md) | `CharField` | The recipient telephone number submitted to the SMS gateway. |
| [to_name](to_name.md) | `CharField` | The addressee’s display name recorded on the individual SMS. |
| [body](body.md) | `TextField` | The stored message/notice content delivered or displayed by the owning communication workflow. |
| [segments](segments.md) | `PositiveSmallIntegerField` | The SMS segment count used for credit accounting; one displayed message can consume multiple segments. |
| [auto_event](auto_event.md) | `CharField` | The business-event identifier used to select/trace an automatic SMS template or message. |
| [source_ref](source_ref.md) | `CharField` | A producer-supplied business reference used to trace the originating transaction. It is a text reference, not an enforced relationship. |
| [status](status.md) | `CharField` | The record’s lifecycle state. Services use it to decide which actions are allowed; changing its text directly does not perform the side effects of those actions. |
| [provider_message_id](provider_message_id.md) | `CharField` | The external SMS gateway’s returned message identifier used for provider tracing. |
| [error](error.md) | `CharField` | The error text recorded by the last failed processing attempt; it is diagnostic state, not a successful business result. |
| [queued_at](queued_at.md) | `DateTimeField` | When the SMS was placed in the application send queue. |
| [sent_at](sent_at.md) | `DateTimeField` | The recorded send timestamp for the message; provider submission is not proof that the recipient read it. |
| [updated_at](updated_at.md) | `DateTimeField` | The last recorded modification time. auto_now fields are refreshed by normal model saves; bulk/queryset updates may need explicit timestamp handling. |
| [is_deleted](is_deleted.md) | `BooleanField` | The SMS-history logical-deletion marker. This model does not inherit BaseModel’s filtered manager, so consumers must apply the appropriate visibility filter. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

No explicit Meta constraints/unique-together groups are declared here; field-level primary-key/unique rules still apply.

## Declared model methods

- [is_auto()](../../../../apps/sms/models.py#L130).

## Computed properties (not stored fields)

### is_auto

Calculated/read from the model by the following implementation; it has no independent database column.

[Implementation](../../../../apps/sms/models.py#L130)

```python
def is_auto(self):
        return self.auto_event != "NONE"
```


## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

No incoming declared relationship is present in this inventory.

---

[How the modules communicate](../../99-intermodule-communication.md)

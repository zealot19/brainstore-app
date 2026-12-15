# sms.SmsCampaign

A grouped SMS send operation and its aggregate recipient/segment outcomes.

[Transvia / SMS](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `sms_smscampaign`.
- Source: [Declaration](../../../../apps/sms/models.py#L91).
- Default ordering: `[]`.
- Replication membership/direction metadata: `{"eligible": true, "direction": "default exchange", "configured_conflict": null}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [id](id.md) | `UUIDField` | The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code. |
| [company](company.md) | `ForeignKey` | The tenant company owning this record. Services and access checks must scope operations to this company; the foreign key alone does not enforce every related record’s company. |
| [sms_list](sms_list.md) | `ForeignKey` | Links this sms.SmsCampaign record to its associated sms list (sms.SmsList). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [name](name.md) | `CharField` | The human-readable name used to identify the record in lists and selections. |
| [body](body.md) | `TextField` | The stored message/notice content delivered or displayed by the owning communication workflow. |
| [total](total.md) | `PositiveIntegerField` | The number of recipients included in this SMS campaign, not its financial amount. |
| [sent](sent.md) | `PositiveIntegerField` | The campaign’s recorded count of successfully submitted/sent messages, not proof that recipients read them. |
| [failed](failed.md) | `PositiveIntegerField` | The campaign’s recorded count of failed message attempts. |
| [segments](segments.md) | `PositiveSmallIntegerField` | The SMS segment count used for credit accounting; one displayed message can consume multiple segments. |
| [user](user.md) | `ForeignKey` | The user who initiated the grouped SMS send. |
| [at](at.md) | `DateTimeField` | When this event, action or snapshot was recorded. |
| [updated_at](updated_at.md) | `DateTimeField` | The last recorded modification time. auto_now fields are refreshed by normal model saves; bulk/queryset updates may need explicit timestamp handling. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

No explicit Meta constraints/unique-together groups are declared here; field-level primary-key/unique rules still apply.

## Declared model methods

No methods are declared directly on this class. Inherited base behavior still applies.

## Computed properties (not stored fields)

No @property values were found on this model or its inherited application bases.

## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

- [sms.SmsMessage.campaign](../SmsMessage/campaign.md)

---

[How the modules communicate](../../99-intermodule-communication.md)

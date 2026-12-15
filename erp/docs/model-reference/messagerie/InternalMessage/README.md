# messagerie.InternalMessage

A message/draft inside the application, distinct from SMTP/IMAP mail.

[Pilotis / mail and internal messages](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `messagerie_internalmessage`.
- Source: [Declaration](../../../../apps/messagerie/models.py#L110).
- Default ordering: `["-sent_at"]`.
- Replication membership/direction metadata: `{"eligible": true, "direction": "up", "configured_conflict": "master_wins"}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [id](id.md) | `UUIDField` | The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code. |
| [company](company.md) | `ForeignKey` | The tenant company owning this record. Services and access checks must scope operations to this company; the foreign key alone does not enforce every related record’s company. |
| [sender](sender.md) | `ForeignKey` | The application user composing/sending this internal message. |
| [subject](subject.md) | `CharField` | The short subject/heading of the message or explanation request. |
| [body](body.md) | `TextField` | The stored message/notice content delivered or displayed by the owning communication workflow. |
| [sent_at](sent_at.md) | `DateTimeField` | The recorded send timestamp for the message; provider submission is not proof that the recipient read it. |
| [is_draft](is_draft.md) | `BooleanField` | Whether the internal message is still a draft rather than a sent message. |
| [updated_at](updated_at.md) | `DateTimeField` | The last recorded modification time. auto_now fields are refreshed by normal model saves; bulk/queryset updates may need explicit timestamp handling. |
| [attachments](attachments.md) | `ManyToManyField` | The uploaded attachment records associated with this internal message. A stored relation does not imply every compose/send path implements attachment transmission. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

No explicit Meta constraints/unique-together groups are declared here; field-level primary-key/unique rules still apply.

## Declared model methods

No methods are declared directly on this class. Inherited base behavior still applies.

## Computed properties (not stored fields)

No @property values were found on this model or its inherited application bases.

## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

- [messagerie.InternalMessage_attachments.internalmessage](../InternalMessage_attachments/internalmessage.md)
- [messagerie.InternalRecipient.message](../InternalRecipient/message.md)

---

[How the modules communicate](../../99-intermodule-communication.md)

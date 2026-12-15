# messagerie.MailMessage

A local cache of an external mailbox message; the remote mail server remains authoritative for mailbox contents.

[Pilotis / mail and internal messages](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `messagerie_mailmessage`.
- Source: [Declaration](../../../../apps/messagerie/models.py#L78).
- Default ordering: `["-sent_at"]`.
- Replication membership/direction metadata: `{"eligible": false, "direction": "not eligible", "configured_conflict": null}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [id](id.md) | `UUIDField` | The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code. |
| [account](account.md) | `ForeignKey` | The actual ledger Account posted by this entry line, subject to posting eligibility and journal/template restrictions. |
| [folder](folder.md) | `CharField` | The remote mailbox folder identifier/name used with UID to distinguish cached messages. |
| [uid](uid.md) | `BigIntegerField` | The remote mailbox’s per-folder message UID used to identify cached messages. |
| [message_id](message_id.md) | `CharField` | The external email Message-ID header, used for message identification separately from the mailbox UID. |
| [from_addr](from_addr.md) | `TextField` | The email sender’s address/header identity. |
| [to_addrs](to_addrs.md) | `TextField` | The stored To recipient address list for the external email. |
| [cc_addrs](cc_addrs.md) | `TextField` | The stored carbon-copy recipient address list for the external email. |
| [bcc_addrs](bcc_addrs.md) | `TextField` | The stored blind-carbon-copy address list where available to the account; it must not be exposed to unrelated recipients. |
| [subject](subject.md) | `CharField` | The short subject/heading of the message or explanation request. |
| [sent_at](sent_at.md) | `DateTimeField` | The recorded send timestamp for the message; provider submission is not proof that the recipient read it. |
| [seen](seen.md) | `BooleanField` | The locally cached read/seen flag of an external mailbox message. |
| [has_attachments](has_attachments.md) | `BooleanField` | Cached indication that an external email contains attachments; attachment rows/files are stored separately. |
| [snippet](snippet.md) | `CharField` | A short cached preview of an external email’s body. |
| [body](body.md) | `TextField` | The stored message/notice content delivered or displayed by the owning communication workflow. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

No explicit Meta constraints/unique-together groups are declared here; field-level primary-key/unique rules still apply.

## Declared model methods

No methods are declared directly on this class. Inherited base behavior still applies.

## Computed properties (not stored fields)

No @property values were found on this model or its inherited application bases.

## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

- [messagerie.MailAttachment.message](../MailAttachment/message.md)

---

[How the modules communicate](../../99-intermodule-communication.md)

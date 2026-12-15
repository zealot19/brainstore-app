# messagerie.MailAttachment

A file belonging to a cached external email message.

[Pilotis / mail and internal messages](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `messagerie_mailattachment`.
- Source: [Declaration](../../../../apps/messagerie/models.py#L101).
- Default ordering: `[]`.
- Replication membership/direction metadata: `{"eligible": false, "direction": "not eligible", "configured_conflict": null}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [id](id.md) | `UUIDField` | The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code. |
| [message](message.md) | `ForeignKey` | Links this messagerie.MailAttachment record to its associated mail message (messagerie.MailMessage). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [file_name](file_name.md) | `CharField` | The original/display filename retained for identification and download. |
| [mime](mime.md) | `CharField` | The stored media/MIME type used to identify and serve the attached file. |
| [size](size.md) | `BigIntegerField` | The declared/stored file size in bytes, except when a numbering configuration explicitly uses this name for digit width. |
| [file](file.md) | `FileField` | The storage reference for an uploaded/generated file. The database keeps its path/name; the binary content is held by the configured storage backend. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

No explicit Meta constraints/unique-together groups are declared here; field-level primary-key/unique rules still apply.

## Declared model methods

No methods are declared directly on this class. Inherited base behavior still applies.

## Computed properties (not stored fields)

No @property values were found on this model or its inherited application bases.

## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

No incoming declared relationship is present in this inventory.

---

[How the modules communicate](../../99-intermodule-communication.md)

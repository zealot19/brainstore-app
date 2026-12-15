# core.Attachment

An uploaded file attached by object type and UUID to a record in any module.

[Pilotis / shared foundation](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `core_attachment`.
- Source: [Declaration](../../../../apps/core/models.py#L227).
- Default ordering: `["-created_at"]`.
- Replication membership/direction metadata: `{"eligible": true, "direction": "up", "configured_conflict": "master_wins"}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [id](id.md) | `UUIDField` | The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code. |
| [company](company.md) | `ForeignKey` | The tenant company owning this record. Services and access checks must scope operations to this company; the foreign key alone does not enforce every related record’s company. |
| [object_type](object_type.md) | `CharField` | The application/model discriminator used with object_id to identify the affected/attached record across modules. |
| [object_id](object_id.md) | `UUIDField` | The identifier paired with an object type/screen/entity to find the referenced business record; it is not automatically an enforced cross-model foreign key. |
| [file](file.md) | `FileField` | The storage reference for an uploaded/generated file. The database keeps its path/name; the binary content is held by the configured storage backend. |
| [file_name](file_name.md) | `CharField` | The original/display filename retained for identification and download. |
| [size](size.md) | `BigIntegerField` | The declared/stored file size in bytes, except when a numbering configuration explicitly uses this name for digit width. |
| [mime](mime.md) | `CharField` | The stored media/MIME type used to identify and serve the attached file. |
| [uploaded_by](uploaded_by.md) | `ForeignKey` | The user recorded as supplying this uploaded document. |
| [created_at](created_at.md) | `DateTimeField` | When this record was created. Used to order events and trace when work entered the system. |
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

- [messagerie.InternalMessage.attachments](../../messagerie/InternalMessage/attachments.md)
- [messagerie.InternalMessage_attachments.attachment](../../messagerie/InternalMessage_attachments/attachment.md)

---

[How the modules communicate](../../99-intermodule-communication.md)

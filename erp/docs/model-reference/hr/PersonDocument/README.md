# hr.PersonDocument

A file stored in an employee dossier, with category and expiry evidence.

[Talencia / human resources](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `hr_persondocument`.
- Source: [Declaration](../../../../apps/hr/models.py#L529).
- Default ordering: `["-uploaded_at"]`.
- Replication membership/direction metadata: `{"eligible": true, "direction": "default exchange", "configured_conflict": null}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [id](id.md) | `UUIDField` | The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code. |
| [person](person.md) | `ForeignKey` | The HR person/dossier associated with this contract, payslip or payment; it is separate from the login account. |
| [doc_type](doc_type.md) | `CharField` | The HR dossier document category, such as identity, contract or qualification evidence; it is distinct from a printable document-layout type. |
| [file](file.md) | `FileField` | The storage reference for an uploaded/generated file. The database keeps its path/name; the binary content is held by the configured storage backend. |
| [file_name](file_name.md) | `CharField` | The original/display filename retained for identification and download. |
| [size](size.md) | `PositiveIntegerField` | The declared/stored file size in bytes, except when a numbering configuration explicitly uses this name for digit width. |
| [expires_on](expires_on.md) | `DateField` | The last valid date of this document or licence, used for expiry checks and alerts. |
| [uploaded_by](uploaded_by.md) | `ForeignKey` | The user recorded as supplying this uploaded document. |
| [uploaded_at](uploaded_at.md) | `DateTimeField` | When this document upload was recorded. |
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

No incoming declared relationship is present in this inventory.

---

[How the modules communicate](../../99-intermodule-communication.md)

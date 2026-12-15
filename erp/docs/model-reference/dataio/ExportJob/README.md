# dataio.ExportJob

A record of an export request, its filters and row count.

[Pilotis / import and export](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `dataio_exportjob`.
- Source: [Declaration](../../../../apps/dataio/models.py#L80).
- Default ordering: `[]`.
- Replication membership/direction metadata: `{"eligible": false, "direction": "not eligible", "configured_conflict": null}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [id](id.md) | `UUIDField` | The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code. |
| [routine](routine.md) | `ForeignKey` | Links this dataio.ExportJob record to its associated Routine d'import (dataio.ImportRoutine). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [filters](filters.md) | `JSONField` | The requested export selection criteria retained with this export record. |
| [status](status.md) | `CharField` | The record’s lifecycle state. Services use it to decide which actions are allowed; changing its text directly does not perform the side effects of those actions. |
| [rows](rows.md) | `PositiveIntegerField` | The number of rows recorded as exported; it is a count, not a file or serialized row list. |
| [user](user.md) | `ForeignKey` | The user who requested this export. |
| [at](at.md) | `DateTimeField` | When this event, action or snapshot was recorded. |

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

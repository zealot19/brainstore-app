# dataio.ImportJob

The uploaded source, preview, validation report, pre-import backup and outcome of an import attempt.

[Pilotis / import and export](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `dataio_importjob`.
- Source: [Declaration](../../../../apps/dataio/models.py#L54).
- Default ordering: `["-created_at"]`.
- Replication membership/direction metadata: `{"eligible": false, "direction": "not eligible", "configured_conflict": null}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [id](id.md) | `UUIDField` | The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code. |
| [routine](routine.md) | `ForeignKey` | Links this dataio.ImportJob record to its associated Routine d'import (dataio.ImportRoutine). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [file](file.md) | `FileField` | The storage reference for an uploaded/generated file. The database keeps its path/name; the binary content is held by the configured storage backend. |
| [file_name](file_name.md) | `CharField` | The original/display filename retained for identification and download. |
| [mode](mode.md) | `CharField` | Chooses importing valid rows only or all-or-nothing behavior when an error occurs, according to the importer’s transaction handling. |
| [status](status.md) | `CharField` | The record’s lifecycle state. Services use it to decide which actions are allowed; changing its text directly does not perform the side effects of those actions. |
| [rows_total](rows_total.md) | `PositiveIntegerField` | The total source-row count considered in the import job. |
| [rows_ok](rows_ok.md) | `PositiveIntegerField` | The number of source rows accepted/processed successfully in the import result. |
| [rows_error](rows_error.md) | `PositiveIntegerField` | The number of source rows rejected by import validation/processing. |
| [preview](preview.md) | `JSONField` | The structured source-data preview and row-validation findings produced before commit. |
| [report](report.md) | `TextField` | The human-readable import result/error report retained after validation or execution. |
| [pre_backup](pre_backup.md) | `ForeignKey` | The safety backup associated with this import/update attempt, retained so the pre-operation state can be identified. |
| [user](user.md) | `ForeignKey` | The user who submitted/executed this import job. |
| [created_at](created_at.md) | `DateTimeField` | When this record was created. Used to order events and trace when work entered the system. |
| [finished_at](finished_at.md) | `DateTimeField` | When the processing attempt finished, whether successfully or unsuccessfully as indicated by status. |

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

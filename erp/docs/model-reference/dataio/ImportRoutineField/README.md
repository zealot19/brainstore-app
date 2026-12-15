# dataio.ImportRoutineField

One source-column-to-model-field mapping, with its conversion rule.

[Pilotis / import and export](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `dataio_importroutinefield`.
- Source: [Declaration](../../../../apps/dataio/models.py#L35).
- Default ordering: `["position"]`.
- Replication membership/direction metadata: `{"eligible": true, "direction": "down", "configured_conflict": "master_wins"}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [id](id.md) | `UUIDField` | The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code. |
| [routine](routine.md) | `ForeignKey` | Links this dataio.ImportRoutineField record to its associated Routine d'import (dataio.ImportRoutine). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [position](position.md) | `PositiveSmallIntegerField` | The sequence/order of this child row within its parent, not an employee job position when stored as a number. |
| [source_column](source_column.md) | `CharField` | The incoming file column name/index selected by an import routine mapping. |
| [target_field](target_field.md) | `CharField` | The model field/path to receive this import source column after its transformation. |
| [transform](transform.md) | `CharField` | The allow-listed conversion applied to a mapped import value; see the importer for supported transformation names. |
| [is_ignored](is_ignored.md) | `BooleanField` | Whether this source column is intentionally skipped by an import mapping. |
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

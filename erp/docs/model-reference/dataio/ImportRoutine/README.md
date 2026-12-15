# dataio.ImportRoutine

A reusable import/export definition: target table, columns, related tables and default values.

[Pilotis / import and export](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `dataio_importroutine`.
- Source: [Declaration](../../../../apps/dataio/models.py#L11).
- Default ordering: `["module_code", "label"]`.
- Replication membership/direction metadata: `{"eligible": true, "direction": "down", "configured_conflict": "master_wins"}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [id](id.md) | `UUIDField` | The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code. |
| [company](company.md) | `ForeignKey` | The tenant company owning this record. Services and access checks must scope operations to this company; the foreign key alone does not enforce every related record’s company. |
| [created_at](created_at.md) | `DateTimeField` | When this record was created. Used to order events and trace when work entered the system. |
| [created_by](created_by.md) | `ForeignKey` | The user recorded as the creator. BaseModel fills it from the current request context when available. |
| [updated_at](updated_at.md) | `DateTimeField` | The last recorded modification time. auto_now fields are refreshed by normal model saves; bulk/queryset updates may need explicit timestamp handling. |
| [updated_by](updated_by.md) | `ForeignKey` | The most recently recorded modifying user; BaseModel takes it from the current request context when available. |
| [version](version.md) | `PositiveIntegerField` | The revision counter used to identify successive saved states. For BaseModel it increments on updates; that increment alone is not a compare-and-swap lock. |
| [is_deleted](is_deleted.md) | `BooleanField` | Logical-deletion marker. BaseModel.objects hides marked rows while all_objects retains them for history/synchronization; this is different from physically deleting a row. |
| [deleted_at](deleted_at.md) | `DateTimeField` | When logical deletion was recorded. It allows retained rows to be distinguished from currently usable data. |
| [module_code](module_code.md) | `CharField` | The stable application module identifier used for catalogue, access, audit, backup or document routing. Display brands may change without changing this stored code. |
| [label](label.md) | `CharField` | The display wording describing this record or transaction; it is separate from its technical identifier. |
| [main_table](main_table.md) | `CharField` | The import/export routine’s target table identifier; deployment and allow-list checks decide whether it may actually be written. |
| [parent_tables](parent_tables.md) | `CharField` | Comma-separated parent-table identifiers used by supported natural-key resolution in imports. |
| [child_tables](child_tables.md) | `CharField` | The related child-table identifiers configured for the routine; actual support depends on deployed importer targets. |
| [headers](headers.md) | `TextField` | The ordered input-column header specification. The model helper accepts comma/semicolon-separated names and trims whitespace. |
| [defaults](defaults.md) | `TextField` | Text assignments such as table.field=value, with supported values/constants including now(), current_user and current_branch. These are parsed by the importer, not arbitrary Python code. |
| [last_run_at](last_run_at.md) | `DateTimeField` | When the import/export routine last ran according to its management workflow. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

No explicit Meta constraints/unique-together groups are declared here; field-level primary-key/unique rules still apply.

## Declared model methods

- [__str__()](../../../../apps/dataio/models.py#L27).
- [header_list()](../../../../apps/dataio/models.py#L31).

## Computed properties (not stored fields)

### header_list

Calculated/read from the model by the following implementation; it has no independent database column.

[Implementation](../../../../apps/dataio/models.py#L31)

```python
def header_list(self):
        return [h.strip() for h in (self.headers or "").replace(";", ",").split(",") if h.strip()]
```


## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

- [dataio.ExportJob.routine](../ExportJob/routine.md)
- [dataio.ImportJob.routine](../ImportJob/routine.md)
- [dataio.ImportRoutineField.routine](../ImportRoutineField/routine.md)

---

[How the modules communicate](../../99-intermodule-communication.md)

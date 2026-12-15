# plateforme.Backup

An instance-local module backup/archive with integrity, encryption and restoration metadata.

[Pilotis / modules and platform](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `plateforme_backup`.
- Source: [Declaration](../../../../apps/plateforme/models.py#L96).
- Default ordering: `["-started_at"]`.
- Replication membership/direction metadata: `{"eligible": false, "direction": "not eligible", "configured_conflict": null}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [id](id.md) | `UUIDField` | The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code. |
| [company](company.md) | `ForeignKey` | The tenant company owning this record. Services and access checks must scope operations to this company; the foreign key alone does not enforce every related record’s company. |
| [module_code](module_code.md) | `CharField` | The stable application module identifier used for catalogue, access, audit, backup or document routing. Display brands may change without changing this stored code. |
| [kind](kind.md) | `CharField` | The category selecting how the application interprets or processes this record. The stored codes and visible meanings are listed below. |
| [module_version](module_version.md) | `CharField` | The module version represented by this backup archive. |
| [size_bytes](size_bytes.md) | `BigIntegerField` | The backup archive’s recorded size in bytes. |
| [origin](origin.md) | `CharField` | The source classification of the backup or stock movement; exact codes below identify which workflow created it. |
| [status](status.md) | `CharField` | The record’s lifecycle state. Services use it to decide which actions are allowed; changing its text directly does not perform the side effects of those actions. |
| [file_path](file_path.md) | `CharField` | The storage path of the backup archive; it references a file rather than containing the backup bytes in the database. |
| [file_name](file_name.md) | `CharField` | The original/display filename retained for identification and download. |
| [checksum_sha256](checksum_sha256.md) | `CharField` | The SHA-256 digest used to verify the backup archive’s integrity. |
| [encryption_key_id](encryption_key_id.md) | `CharField` | The identifier of the encryption key needed for the archive, not the key material itself. |
| [rows](rows.md) | `PositiveIntegerField` | The archive’s table/model row-count summary, used to describe/check the backup contents; these are not live application records in this field. |
| [started_at](started_at.md) | `DateTimeField` | When this processing run or operational journey actually began. |
| [finished_at](finished_at.md) | `DateTimeField` | When the processing attempt finished, whether successfully or unsuccessfully as indicated by status. |
| [error](error.md) | `TextField` | The error text recorded by the last failed processing attempt; it is diagnostic state, not a successful business result. |
| [restored_at](restored_at.md) | `DateTimeField` | When this backup archive was last used for a recorded restoration. |
| [restored_by](restored_by.md) | `ForeignKey` | The user who performed the recorded backup restoration. |
| [legal_hold](legal_hold.md) | `BooleanField` | Prevents routine backup removal where the retention workflow honors the hold. |
| [created_by](created_by.md) | `ForeignKey` | The user recorded as the creator. BaseModel fills it from the current request context when available. |
| [updated_at](updated_at.md) | `DateTimeField` | The last recorded modification time. auto_now fields are refreshed by normal model saves; bulk/queryset updates may need explicit timestamp handling. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

No explicit Meta constraints/unique-together groups are declared here; field-level primary-key/unique rules still apply.

## Declared model methods

- [__str__()](../../../../apps/plateforme/models.py#L133).
- [size_mb()](../../../../apps/plateforme/models.py#L137).
- [status_ui()](../../../../apps/plateforme/models.py#L141): Statut affiché (« Restaurée » quand restored_at est renseigné)..

## Computed properties (not stored fields)

### size_mb

Calculated/read from the model by the following implementation; it has no independent database column.

[Implementation](../../../../apps/plateforme/models.py#L137)

```python
def size_mb(self):
        return round(self.size_bytes / 1048576, 1)
```

### status_ui

Statut affiché (« Restaurée » quand restored_at est renseigné).

[Implementation](../../../../apps/plateforme/models.py#L141)

```python
def status_ui(self):
        """Statut affiché (« Restaurée » quand restored_at est renseigné)."""
        return "RESTORED" if self.restored_at and self.status == self.DONE else self.status
```


## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

- [dataio.ImportJob.pre_backup](../../dataio/ImportJob/pre_backup.md)
- [plateforme.ModuleUpdateJob.pre_backup](../ModuleUpdateJob/pre_backup.md)

---

[How the modules communicate](../../99-intermodule-communication.md)

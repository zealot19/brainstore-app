# plateforme.InstalledModule

The company’s installed module, version, signed-licence information, maintenance state and backup/quota configuration.

[Pilotis / modules and platform](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `plateforme_installedmodule`.
- Source: [Declaration](../../../../apps/plateforme/models.py#L18).
- Default ordering: `["installed_at", "code"]`.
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
| [code](code.md) | `CharField` | A compact business identifier used to select, match or classify this record. Its uniqueness scope is stated in the model constraints; it is not necessarily globally unique. |
| [name](name.md) | `CharField` | The human-readable name used to identify the record in lists and selections. |
| [semver](semver.md) | `CharField` | The installed module’s semantic version used when evaluating updates and package compatibility. |
| [installed_at](installed_at.md) | `DateTimeField` | When the module was first installed for the company. |
| [upgraded_at](upgraded_at.md) | `DateTimeField` | When the installed module’s version was last upgraded. |
| [status](status.md) | `CharField` | The record’s lifecycle state. Services use it to decide which actions are allowed; changing its text directly does not perform the side effects of those actions. |
| [is_system](is_system.md) | `BooleanField` | Marks a seeded or application-owned reference that normal management flows may protect from deletion or alteration. |
| [licence_key_enc](licence_key_enc.md) | `BinaryField` | The encrypted signed module licence payload; licence verification, not the commercial offer row, determines licensed access. |
| [licence_expires_on](licence_expires_on.md) | `DateField` | The expiry date extracted/stored for the installed module’s licence. |
| [licence_max_users](licence_max_users.md) | `PositiveIntegerField` | The user-count limit supplied by the installed module’s signed licence. |
| [licence_max_branches](licence_max_branches.md) | `PositiveIntegerField` | The branch-count limit supplied by the installed module’s signed licence. |
| [backup_data_every](backup_data_every.md) | `CharField` | The configured recurrence for module data backups; the stored format/choices below show the supported intervals. |
| [backup_files_every](backup_files_every.md) | `CharField` | The configured recurrence for module attachment/file backups. |
| [quota_max_mb](quota_max_mb.md) | `PositiveIntegerField` | The configured maximum module storage allocation in megabytes. |
| [quota_alert_mb](quota_alert_mb.md) | `PositiveIntegerField` | The configured module storage-usage warning threshold in megabytes. |
| [storage_used_bytes](storage_used_bytes.md) | `BigIntegerField` | The module’s recorded storage usage in bytes, compared with its configured quota. |
| [manifest](manifest.md) | `JSONField` | The installed module-package metadata (dependencies, features, functions and package identity where supplied). It describes the package; executable behavior remains in reviewed application code. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

### uniq_installed_module

```json
{
  "type": "UniqueConstraint",
  "name": "uniq_installed_module",
  "fields": [
    "company",
    "code"
  ],
  "definition": {
    "name": "uniq_installed_module",
    "fields": [
      "company",
      "code"
    ]
  }
}
```


## Declared model methods

- [__str__()](../../../../apps/plateforme/models.py#L46).
- [display_name()](../../../../apps/plateforme/models.py#L50).
- [licence_days()](../../../../apps/plateforme/models.py#L54).
- [licence_pct()](../../../../apps/plateforme/models.py#L60).
- [short()](../../../../apps/plateforme/models.py#L67).

## Computed properties (not stored fields)

### display_name

Calculated/read from the model by the following implementation; it has no independent database column.

[Implementation](../../../../apps/plateforme/models.py#L50)

```python
def display_name(self):
        return module_label(self.code, self.name)
```

### licence_days

Calculated/read from the model by the following implementation; it has no independent database column.

[Implementation](../../../../apps/plateforme/models.py#L54)

```python
def licence_days(self):
        if not self.licence_expires_on:
            return None
        return (self.licence_expires_on - timezone.localdate()).days
```

### licence_pct

Calculated/read from the model by the following implementation; it has no independent database column.

[Implementation](../../../../apps/plateforme/models.py#L60)

```python
def licence_pct(self):
        d = self.licence_days
        if d is None:
            return 100
        return max(4, min(100, round(d / 3650 * 100)))
```

### short

Calculated/read from the model by the following implementation; it has no independent database column.

[Implementation](../../../../apps/plateforme/models.py#L67)

```python
def short(self):
        return self.display_name[:2]
```


## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

No incoming declared relationship is present in this inventory.

---

[How the modules communicate](../../99-intermodule-communication.md)

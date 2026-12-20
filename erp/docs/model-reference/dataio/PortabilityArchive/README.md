# dataio.PortabilityArchive

Receipt for an encrypted inspection-only portability ZIP. It does not activate or replay the source financial records.

[Pilotis / import and export](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `dataio_portabilityarchive`.
- Source: [Declaration](../../../../apps/dataio/models.py#L90).
- Default ordering: `["-created_at"]`.
- Replication membership/direction metadata: `{"eligible": false, "direction": "not eligible", "configured_conflict": null}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [id](id.md) | `UUIDField` | The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code. |
| [company](company.md) | `ForeignKey` | The tenant company owning this record. Services and access checks must scope operations to this company; the foreign key alone does not enforce every related record’s company. |
| [checksum](checksum.md) | `CharField` | SHA-256 of the original ZIP bytes, used to deduplicate inspection uploads within a company; not proof of authorship. |
| [artifact_path](artifact_path.md) | `CharField` | Private server path of the encrypted inspection archive under the company backup directory; never a public media URL. |
| [size_bytes](size_bytes.md) | `PositiveBigIntegerField` | Stored encrypted artifact size counted toward the administrative storage quota. |
| [manifest](manifest.md) | `JSONField` | Non-content summary of source identity, modules, counts, date and continuation cursor shown in inspection receipts. |
| [created_by](created_by.md) | `ForeignKey` | The user recorded as the creator. BaseModel fills it from the current request context when available. |
| [created_at](created_at.md) | `DateTimeField` | When this record was created. Used to order events and trace when work entered the system. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

### uniq_portability_archive

```json
{
  "type": "UniqueConstraint",
  "name": "uniq_portability_archive",
  "fields": [
    "company",
    "checksum"
  ],
  "definition": {
    "name": "uniq_portability_archive",
    "fields": [
      "company",
      "checksum"
    ]
  }
}
```


## Declared model methods

No methods are declared directly on this class. Inherited base behavior still applies.

## Computed properties (not stored fields)

No @property values were found on this model or its inherited application bases.

## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

No incoming declared relationship is present in this inventory.

---

[How the modules communicate](../../99-intermodule-communication.md)

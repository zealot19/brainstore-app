# core.NumberSequence

An instance-local sequence used to allocate human-readable business numbers.

[Pilotis / shared foundation](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `core_numbersequence`.
- Source: [Declaration](../../../../apps/core/models.py#L186).
- Default ordering: `[]`.
- Replication membership/direction metadata: `{"eligible": false, "direction": "not eligible", "configured_conflict": null}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [id](id.md) | `UUIDField` | The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code. |
| [company](company.md) | `ForeignKey` | The tenant company owning this record. Services and access checks must scope operations to this company; the foreign key alone does not enforce every related record’s company. |
| [key](key.md) | `CharField` | A named configuration/preference/sequence identifier. The owning model’s unique constraint defines whether it is per user, company or object type. |
| [prefix](prefix.md) | `CharField` | The text prepended to numbers allocated by the sequence. |
| [padding](padding.md) | `PositiveSmallIntegerField` | The minimum digit width used to zero-pad numbers from this sequence. |
| [next_value](next_value.md) | `PositiveIntegerField` | The next numeric value to allocate from this business-number sequence. |
| [updated_at](updated_at.md) | `DateTimeField` | The last recorded modification time. auto_now fields are refreshed by normal model saves; bulk/queryset updates may need explicit timestamp handling. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

### uniq_sequence_key

```json
{
  "type": "UniqueConstraint",
  "name": "uniq_sequence_key",
  "fields": [
    "company",
    "key"
  ],
  "definition": {
    "name": "uniq_sequence_key",
    "fields": [
      "company",
      "key"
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

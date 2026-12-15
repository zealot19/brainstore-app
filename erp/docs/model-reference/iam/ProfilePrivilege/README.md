# iam.ProfilePrivilege

A profile’s explicit grant of an action permission.

[Pilotis / identity and access](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `iam_profileprivilege`.
- Source: [Declaration](../../../../apps/iam/models.py#L124).
- Default ordering: `[]`.
- Replication membership/direction metadata: `{"eligible": true, "direction": "down", "configured_conflict": "master_wins"}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [id](id.md) | `UUIDField` | The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code. |
| [created_at](created_at.md) | `DateTimeField` | When this record was created. Used to order events and trace when work entered the system. |
| [updated_at](updated_at.md) | `DateTimeField` | The last recorded modification time. auto_now fields are refreshed by normal model saves; bulk/queryset updates may need explicit timestamp handling. |
| [profile](profile.md) | `ForeignKey` | Links this iam.ProfilePrivilege record to its associated Profil (iam.Profile). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [privilege](privilege.md) | `ForeignKey` | The exact action permission granted to the profile by this membership row. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

### uniq_profile_privilege

```json
{
  "type": "UniqueConstraint",
  "name": "uniq_profile_privilege",
  "fields": [
    "profile",
    "privilege"
  ],
  "definition": {
    "name": "uniq_profile_privilege",
    "fields": [
      "profile",
      "privilege"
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

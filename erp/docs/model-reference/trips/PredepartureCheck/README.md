# trips.PredepartureCheck

The recorded departure checklist, blocking/warning results and any authorized override.

[Transvia / journeys](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `trips_predeparturecheck`.
- Source: [Declaration](../../../../apps/trips/models.py#L165).
- Default ordering: `["-checked_at"]`.
- Replication membership/direction metadata: `{"eligible": true, "direction": "default exchange", "configured_conflict": null}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [id](id.md) | `UUIDField` | The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code. |
| [trip](trip.md) | `ForeignKey` | Links this trips.PredepartureCheck record to its associated trip (trips.Trip). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [items](items.md) | `JSONField` | The recorded checklist item results submitted/evaluated for this departure check. |
| [verdict](verdict.md) | `CharField` | The predeparture checklist’s overall compliant/non-compliant outcome. |
| [blocking_items](blocking_items.md) | `JSONField` | The list of failed mandatory checks that block ordinary departure. |
| [warning_items](warning_items.md) | `JSONField` | The list of findings presented as warnings rather than ordinary blocking checks. |
| [checked_by](checked_by.md) | `ForeignKey` | The user recorded as performing the departure-compliance check. |
| [checked_at](checked_at.md) | `DateTimeField` | When the predeparture checklist result was recorded. |
| [forced](forced.md) | `BooleanField` | Records an authorized departure override despite a non-compliant check; it does not silently erase the blocking findings. |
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

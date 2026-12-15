# fleet.Intervention

A dated vehicle service/contract intervention, its mileage and cost.

[Transvia / fleet](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `fleet_intervention`.
- Source: [Declaration](../../../../apps/fleet/catalog_models.py#L123).
- Default ordering: `["-started_on"]`.
- Replication membership/direction metadata: `{"eligible": true, "direction": "default exchange", "configured_conflict": null}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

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
| [vehicle](vehicle.md) | `ForeignKey` | Links this fleet.Intervention record to its associated vehicle (fleet.Vehicle). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [intervention_type](intervention_type.md) | `ForeignKey` | Links this fleet.Intervention record to its associated intervention type (fleet.InterventionType). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [started_on](started_on.md) | `DateField` | The business start date of a vehicle intervention. |
| [completed_on](completed_on.md) | `DateField` | When a vehicle intervention was completed; blank means no completion date has been recorded. |
| [odometer_km](odometer_km.md) | `PositiveIntegerField` | The recorded vehicle mileage in kilometres, used for service/history context. |
| [cost](cost.md) | `DecimalField` | The recorded vehicle-intervention cost; recording it is distinct from validating a treasury payment. |
| [description](description.md) | `TextField` | Additional descriptive information explaining the record beyond its short name or code. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

No explicit Meta constraints/unique-together groups are declared here; field-level primary-key/unique rules still apply.

## Declared model methods

- [clean()](../../../../apps/fleet/catalog_models.py#L135).
- [__str__()](../../../../apps/fleet/catalog_models.py#L140).

## Computed properties (not stored fields)

No @property values were found on this model or its inherited application bases.

## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

No incoming declared relationship is present in this inventory.

---

[How the modules communicate](../../99-intermodule-communication.md)

# fleet.CrewMember

An operational crew member assigned to planned/actual trips; it is not the HR employee/contract record.

[Transvia / fleet](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `fleet_crewmember`.
- Source: [Declaration](../../../../apps/fleet/models.py#L193).
- Default ordering: `["name"]`.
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
| [branch](branch.md) | `ForeignKey` | The company branch associated with this record, used by the applicable visibility, operation or reporting scope. It does not independently grant the user access. |
| [crew_type](crew_type.md) | `ForeignKey` | Links this fleet.CrewMember record to its associated crew type (fleet.CrewType). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [name](name.md) | `CharField` | The human-readable name used to identify the record in lists and selections. |
| [sex](sex.md) | `CharField` | The stored sex category used in the personal dossier and applicable reports/calculation context. |
| [role](role.md) | `CharField` | The business role/classification of this record, distinct from an application permission grant unless the model is an access-control model. |
| [phone](phone.md) | `CharField` | A contact telephone number used to identify/contact the person or organization; it may also supply notification recipients. |
| [id_number](id_number.md) | `CharField` | The identity-document number recorded for the person participating in this sale, crew record or handover. |
| [licence_number](licence_number.md) | `CharField` | The crew member’s driving-licence identity, required for driver categories. |
| [status](status.md) | `CharField` | The record’s lifecycle state. Services use it to decide which actions are allowed; changing its text directly does not perform the side effects of those actions. |
| [address](address.md) | `TextField` | The recorded postal/street address used for contact, documents or operational location. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

No explicit Meta constraints/unique-together groups are declared here; field-level primary-key/unique rules still apply.

## Declared model methods

- [is_driver()](../../../../apps/fleet/models.py#L211).
- [clean()](../../../../apps/fleet/models.py#L214).
- [save()](../../../../apps/fleet/models.py#L219).
- [__str__()](../../../../apps/fleet/models.py#L229).

## Computed properties (not stored fields)

### is_driver

Calculated/read from the model by the following implementation; it has no independent database column.

[Implementation](../../../../apps/fleet/models.py#L211)

```python
def is_driver(self):
        return self.crew_type.is_driver if self.crew_type_id else self.role == self.DRIVER
```


## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

- [trips.ScheduleSlot.crew](../../trips/ScheduleSlot/crew.md)
- [trips.ScheduleSlot_crew.crewmember](../../trips/ScheduleSlot_crew/crewmember.md)
- [trips.Trip.crew](../../trips/Trip/crew.md)
- [trips.Trip_crew.crewmember](../../trips/Trip_crew/crewmember.md)

---

[How the modules communicate](../../99-intermodule-communication.md)

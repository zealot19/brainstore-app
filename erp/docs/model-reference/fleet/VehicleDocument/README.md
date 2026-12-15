# fleet.VehicleDocument

A vehicle’s numbered/dated document, used for expiry alerts and departure readiness.

[Transvia / fleet](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `fleet_vehicledocument`.
- Source: [Declaration](../../../../apps/fleet/models.py#L123).
- Default ordering: `["vehicle__plate", "kind"]`.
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
| [vehicle](vehicle.md) | `ForeignKey` | Links this fleet.VehicleDocument record to its associated vehicle (fleet.Vehicle). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [document_type](document_type.md) | `ForeignKey` | Links this fleet.VehicleDocument record to its associated document type (fleet.DocumentType). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [kind](kind.md) | `CharField` | The category selecting how the application interprets or processes this record. The stored codes and visible meanings are listed below. |
| [number](number.md) | `CharField` | The human-readable business/document reference used for lookup and printed evidence. It is separate from the database primary key. |
| [issued_on](issued_on.md) | `DateField` | The issue date on a vehicle identity/compliance document. |
| [expires_on](expires_on.md) | `DateField` | The last valid date of this document or licence, used for expiry checks and alerts. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

No explicit Meta constraints/unique-together groups are declared here; field-level primary-key/unique rules still apply.

## Declared model methods

- [document_label()](../../../../apps/fleet/models.py#L138).
- [get_kind_display()](../../../../apps/fleet/models.py#L141).
- [clean()](../../../../apps/fleet/models.py#L145).
- [state()](../../../../apps/fleet/models.py#L158).
- [state_label()](../../../../apps/fleet/models.py#L171).
- [__str__()](../../../../apps/fleet/models.py#L174).

## Computed properties (not stored fields)

### document_label

Calculated/read from the model by the following implementation; it has no independent database column.

[Implementation](../../../../apps/fleet/models.py#L138)

```python
def document_label(self):
        return self.document_type.label if self.document_type_id else dict(self.KINDS).get(self.kind, self.kind)
```

### state

Calculated/read from the model by the following implementation; it has no independent database column.

[Implementation](../../../../apps/fleet/models.py#L158)

```python
def state(self):
        if not self.expires_on:
            return "PERMANENT"
        today = timezone.localdate()
        if self.expires_on < today:
            return "EXPIRED"
        if self.expires_on < today + timedelta(days=warning_days(self.company_id)):
            return "TO_RENEW"
        return "VALID"
```

### state_label

Calculated/read from the model by the following implementation; it has no independent database column.

[Implementation](../../../../apps/fleet/models.py#L171)

```python
def state_label(self):
        return self.STATE_LABELS[self.state]
```


## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

No incoming declared relationship is present in this inventory.

---

[How the modules communicate](../../99-intermodule-communication.md)

# iam.ModuleCatalog

Catalogue of the module codes understood by the application’s access-control system.

[Pilotis / identity and access](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `iam_modulecatalog`.
- Source: [Declaration](../../../../apps/iam/models.py#L37).
- Default ordering: `["sort_order", "code"]`.
- Replication membership/direction metadata: `{"eligible": true, "direction": "down", "configured_conflict": "master_wins"}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [id](id.md) | `UUIDField` | The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code. |
| [created_at](created_at.md) | `DateTimeField` | When this record was created. Used to order events and trace when work entered the system. |
| [updated_at](updated_at.md) | `DateTimeField` | The last recorded modification time. auto_now fields are refreshed by normal model saves; bulk/queryset updates may need explicit timestamp handling. |
| [code](code.md) | `CharField` | The stable permission/module key (for example ADMIN, BOOKING, BUSINESS, HRPAYROLL or ACCOUNTING). Display brands such as Pilotis or Transvia do not replace this key. |
| [name](name.md) | `CharField` | The human-readable name used to identify the record in lists and selections. |
| [sort_order](sort_order.md) | `PositiveSmallIntegerField` | The order in which this reference or calculation line is presented/processed relative to its peers. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

No explicit Meta constraints/unique-together groups are declared here; field-level primary-key/unique rules still apply.

## Declared model methods

- [__str__()](../../../../apps/iam/models.py#L45).
- [display_name()](../../../../apps/iam/models.py#L49).

## Computed properties (not stored fields)

### display_name

Calculated/read from the model by the following implementation; it has no independent database column.

[Implementation](../../../../apps/iam/models.py#L49)

```python
def display_name(self):
        from apps.core.module_names import module_label
        return module_label(self.code, self.name)
```


## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

No incoming declared relationship is present in this inventory.

---

[How the modules communicate](../../99-intermodule-communication.md)

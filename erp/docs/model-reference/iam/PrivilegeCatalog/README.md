# iam.PrivilegeCatalog

One action permission belonging to a function, such as read, create or validate.

[Pilotis / identity and access](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `iam_privilegecatalog`.
- Source: [Declaration](../../../../apps/iam/models.py#L70).
- Default ordering: `["function", "sort_order"]`.
- Replication membership/direction metadata: `{"eligible": true, "direction": "down", "configured_conflict": "master_wins"}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [id](id.md) | `UUIDField` | The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code. |
| [created_at](created_at.md) | `DateTimeField` | When this record was created. Used to order events and trace when work entered the system. |
| [updated_at](updated_at.md) | `DateTimeField` | The last recorded modification time. auto_now fields are refreshed by normal model saves; bulk/queryset updates may need explicit timestamp handling. |
| [function](function.md) | `ForeignKey` | Links this iam.PrivilegeCatalog record to its associated function catalog (iam.FunctionCatalog). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [code](code.md) | `CharField` | A compact business identifier used to select, match or classify this record. Its uniqueness scope is stated in the model constraints; it is not necessarily globally unique. |
| [label](label.md) | `CharField` | The display wording describing this record or transaction; it is separate from its technical identifier. |
| [is_read](is_read.md) | `BooleanField` | Identifies the privilege representing view/read access, used when assembling access grants. |
| [sort_order](sort_order.md) | `PositiveSmallIntegerField` | The order in which this reference or calculation line is presented/processed relative to its peers. |
| [is_active](is_active.md) | `BooleanField` | Whether this account/reference is enabled. Disabling it is different from deleting historical records. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

### uniq_privilege_code

```json
{
  "type": "UniqueConstraint",
  "name": "uniq_privilege_code",
  "fields": [
    "function",
    "code"
  ],
  "definition": {
    "name": "uniq_privilege_code",
    "fields": [
      "function",
      "code"
    ]
  }
}
```


## Declared model methods

- [full_code()](../../../../apps/iam/models.py#L83).
- [__str__()](../../../../apps/iam/models.py#L86).

## Computed properties (not stored fields)

### full_code

Calculated/read from the model by the following implementation; it has no independent database column.

[Implementation](../../../../apps/iam/models.py#L83)

```python
def full_code(self):
        return f"{self.function.module_code}.{self.function.code}.{self.code}"
```


## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

- [iam.ProfilePrivilege.privilege](../ProfilePrivilege/privilege.md)

---

[How the modules communicate](../../99-intermodule-communication.md)

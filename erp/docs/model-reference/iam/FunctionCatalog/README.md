# iam.FunctionCatalog

A function within a module, used to group screens/actions in permission assignment.

[Pilotis / identity and access](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `iam_functioncatalog`.
- Source: [Declaration](../../../../apps/iam/models.py#L54).
- Default ordering: `["module_code", "sort_order", "label"]`.
- Replication membership/direction metadata: `{"eligible": true, "direction": "down", "configured_conflict": "master_wins"}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [id](id.md) | `UUIDField` | The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code. |
| [created_at](created_at.md) | `DateTimeField` | When this record was created. Used to order events and trace when work entered the system. |
| [updated_at](updated_at.md) | `DateTimeField` | The last recorded modification time. auto_now fields are refreshed by normal model saves; bulk/queryset updates may need explicit timestamp handling. |
| [module_code](module_code.md) | `CharField` | The stable application module identifier used for catalogue, access, audit, backup or document routing. Display brands may change without changing this stored code. |
| [code](code.md) | `CharField` | A compact business identifier used to select, match or classify this record. Its uniqueness scope is stated in the model constraints; it is not necessarily globally unique. |
| [label](label.md) | `CharField` | The display wording describing this record or transaction; it is separate from its technical identifier. |
| [menu_path](menu_path.md) | `CharField` | The catalogue navigation/menu path used to organize function permissions; it is not a permission grant by itself. |
| [sort_order](sort_order.md) | `PositiveSmallIntegerField` | The order in which this reference or calculation line is presented/processed relative to its peers. |
| [is_active](is_active.md) | `BooleanField` | Whether this account/reference is enabled. Disabling it is different from deleting historical records. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

### uniq_function_code

```json
{
  "type": "UniqueConstraint",
  "name": "uniq_function_code",
  "fields": [
    "module_code",
    "code"
  ],
  "definition": {
    "name": "uniq_function_code",
    "fields": [
      "module_code",
      "code"
    ]
  }
}
```


## Declared model methods

- [__str__()](../../../../apps/iam/models.py#L66).

## Computed properties (not stored fields)

No @property values were found on this model or its inherited application bases.

## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

- [iam.PrivilegeCatalog.function](../PrivilegeCatalog/function.md)
- [iam.ProfileFunction.function](../ProfileFunction/function.md)

---

[How the modules communicate](../../99-intermodule-communication.md)

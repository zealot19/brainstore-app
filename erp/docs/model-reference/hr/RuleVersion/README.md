# hr.RuleVersion

A historical formula revision preserved for calculation traceability.

[Talencia / human resources](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `hr_ruleversion`.
- Source: [Declaration](../../../../apps/hr/models.py#L295).
- Default ordering: `["-version"]`.
- Replication membership/direction metadata: `{"eligible": true, "direction": "default exchange", "configured_conflict": null}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [id](id.md) | `UUIDField` | The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code. |
| [rule](rule.md) | `ForeignKey` | Links this hr.RuleVersion record to its associated rule (hr.Rule). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [version](version.md) | `PositiveIntegerField` | The saved revision number of this historical template/formula snapshot; it is not a mutable BaseModel row-version counter. |
| [source](source.md) | `TextField` | The restricted payroll-formula source interpreted by apps.hr.rules. It uses the supported variables/operators/functions rather than executing unrestricted Python/JavaScript. |
| [params](params.md) | `CharField` | The named formula-parameter configuration parsed by the HR rule engine; supported syntax and values are defined by parse_params and the formula editor. |
| [created_by](created_by.md) | `ForeignKey` | The user recorded as the creator. BaseModel fills it from the current request context when available. |
| [created_at](created_at.md) | `DateTimeField` | When this record was created. Used to order events and trace when work entered the system. |
| [updated_at](updated_at.md) | `DateTimeField` | The last recorded modification time. auto_now fields are refreshed by normal model saves; bulk/queryset updates may need explicit timestamp handling. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

Unique-together groups: `[["rule", "version"]]`.


## Declared model methods

No methods are declared directly on this class. Inherited base behavior still applies.

## Computed properties (not stored fields)

No @property values were found on this model or its inherited application bases.

## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

No incoming declared relationship is present in this inventory.

---

[How the modules communicate](../../99-intermodule-communication.md)

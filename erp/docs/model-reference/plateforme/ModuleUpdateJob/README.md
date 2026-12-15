# plateforme.ModuleUpdateJob

Progress, pre-update backup and outcome of a module package installation/update job.

[Pilotis / modules and platform](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `plateforme_moduleupdatejob`.
- Source: [Declaration](../../../../apps/plateforme/models.py#L71).
- Default ordering: `["-started_at"]`.
- Replication membership/direction metadata: `{"eligible": false, "direction": "not eligible", "configured_conflict": null}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [id](id.md) | `UUIDField` | The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code. |
| [company](company.md) | `ForeignKey` | The tenant company owning this record. Services and access checks must scope operations to this company; the foreign key alone does not enforce every related record’s company. |
| [module_code](module_code.md) | `CharField` | The stable application module identifier used for catalogue, access, audit, backup or document routing. Display brands may change without changing this stored code. |
| [package_name](package_name.md) | `CharField` | The module-update package filename/reference used by this update job. |
| [from_version](from_version.md) | `CharField` | The installed semantic version before the update attempt. |
| [to_version](to_version.md) | `CharField` | The semantic version targeted by the module update attempt. |
| [status](status.md) | `CharField` | The record’s lifecycle state. Services use it to decide which actions are allowed; changing its text directly does not perform the side effects of those actions. |
| [step_label](step_label.md) | `CharField` | The human-readable current stage of the module-update job. |
| [progress](progress.md) | `PositiveSmallIntegerField` | The module-update job’s recorded percentage completion for display. |
| [pre_backup](pre_backup.md) | `ForeignKey` | The safety backup associated with this import/update attempt, retained so the pre-operation state can be identified. |
| [log](log.md) | `JSONField` | The progress/diagnostic text retained by the module-update operation. |
| [error](error.md) | `TextField` | The error text recorded by the last failed processing attempt; it is diagnostic state, not a successful business result. |
| [started_at](started_at.md) | `DateTimeField` | When this processing run or operational journey actually began. |
| [finished_at](finished_at.md) | `DateTimeField` | When the processing attempt finished, whether successfully or unsuccessfully as indicated by status. |
| [user](user.md) | `ForeignKey` | The user who initiated this module-update attempt. |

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

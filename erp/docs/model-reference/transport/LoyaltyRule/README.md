# transport.LoyaltyRule

A dated points-earning/redemption rule selected by priority and effective date.

[Transvia / transport policy and references](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `transport_loyaltyrule`.
- Source: [Declaration](../../../../apps/transport/models.py#L365).
- Default ordering: `["priority", "-valid_from", "label", "id"]`.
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
| [valid_from](valid_from.md) | `DateField` | The beginning of the period in which this rate/rule/plan can be selected. |
| [valid_to](valid_to.md) | `DateField` | The last date of applicability for this rate/rule/plan; nullable values permit an open-ended configuration where the selector supports it. |
| [label](label.md) | `CharField` | The display wording describing this record or transaction; it is separate from its technical identifier. |
| [points_one_way](points_one_way.md) | `PositiveSmallIntegerField` | The loyalty points awarded for an eligible one-way ticket under this rule/default. |
| [points_return](points_return.md) | `PositiveSmallIntegerField` | The loyalty points awarded for an eligible outward/return ticket under this rule/default. |
| [points_for_gift](points_for_gift.md) | `PositiveSmallIntegerField` | The point cost/threshold configured for a loyalty reward redemption. |
| [gift_label](gift_label.md) | `CharField` | The description of the loyalty reward offered when points are redeemed. |
| [priority](priority.md) | `PositiveSmallIntegerField` | The loyalty-rule selection order: smaller numbers win, then the most recent applicable start date. |
| [active](active.md) | `BooleanField` | Whether this reference/rule is enabled for normal selection or processing. Existing historical links are not physically deleted by switching it off. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

No explicit Meta constraints/unique-together groups are declared here; field-level primary-key/unique rules still apply.

## Declared model methods

- [__str__()](../../../../apps/transport/models.py#L377).

## Computed properties (not stored fields)

No @property values were found on this model or its inherited application bases.

## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

No incoming declared relationship is present in this inventory.

---

[How the modules communicate](../../99-intermodule-communication.md)

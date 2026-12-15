# business.PriceRange

One quantity bracket offering a discount or fixed sales price for an article.

[Mercantis / commerce and stock](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `business_pricerange`.
- Source: [Declaration](../../../../apps/business/models.py#L267).
- Default ordering: `["min_qty"]`.
- Replication membership/direction metadata: `{"eligible": true, "direction": "default exchange", "configured_conflict": null}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [id](id.md) | `UUIDField` | The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code. |
| [article](article.md) | `ForeignKey` | Links this business.PriceRange record to its associated article (business.Article). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [min_qty](min_qty.md) | `DecimalField` | The inclusive lower quantity boundary of an article price bracket. |
| [max_qty](max_qty.md) | `DecimalField` | The upper quantity boundary of an article price bracket; nullable values permit an open-ended range. |
| [kind](kind.md) | `CharField` | The category selecting how the application interprets or processes this record. The stored codes and visible meanings are listed below. |
| [rate](rate.md) | `DecimalField` | The percentage or conversion factor used by this rule; the specific calculation is described by the owning model. |
| [price](price.md) | `DecimalField` | The price charged or offered by this item/rule. Model context determines whether it is a unit price, fixed fare or total fee. |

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

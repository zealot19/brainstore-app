# fleet.Partner

A vehicle owner/operator partner, including the company’s own fleet and revenue-retention settings.

[Transvia / fleet](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `fleet_partner`.
- Source: [Declaration](../../../../apps/fleet/models.py#L15).
- Default ordering: `["code"]`.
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
| [code](code.md) | `CharField` | A compact business identifier used to select, match or classify this record. Its uniqueness scope is stated in the model constraints; it is not necessarily globally unique. |
| [label](label.md) | `CharField` | The display wording describing this record or transaction; it is separate from its technical identifier. |
| [kind](kind.md) | `CharField` | The category selecting how the application interprets or processes this record. The stored codes and visible meanings are listed below. |
| [gl_account](gl_account.md) | `CharField` | A general-ledger account number/prefix supplied to accounting integration. It is text, not a database foreign key to accounting.Account. |
| [retention_rate](retention_rate.md) | `DecimalField` | The percentage of an external fleet partner’s revenue retained by the company, used as an input to trip revenue calculations. |
| [is_own_fleet](is_own_fleet.md) | `BooleanField` | Identifies the fleet partner representing the company’s own vehicles rather than an external owner. |
| [po_box](po_box.md) | `CharField` | Postal box/address details used in correspondence and printed documents. |
| [phone](phone.md) | `CharField` | A contact telephone number used to identify/contact the person or organization; it may also supply notification recipients. |
| [email](email.md) | `EmailField` | A contact email address. Storing it does not prove mail has been sent or delivered. |
| [tax_id](tax_id.md) | `CharField` | The partner’s taxpayer identity printed or referenced in business records. |
| [trade_register](trade_register.md) | `CharField` | The partner’s commercial registration identifier. |
| [address](address.md) | `TextField` | The recorded postal/street address used for contact, documents or operational location. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

### uniq_partner_code

```json
{
  "type": "UniqueConstraint",
  "name": "uniq_partner_code",
  "fields": [
    "company",
    "code"
  ],
  "definition": {
    "name": "uniq_partner_code",
    "fields": [
      "company",
      "code"
    ],
    "condition": "(AND: ('is_deleted', False))"
  }
}
```


## Declared model methods

- [__str__()](../../../../apps/fleet/models.py#L38).

## Computed properties (not stored fields)

No @property values were found on this model or its inherited application bases.

## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

- [fleet.Vehicle.partner](../Vehicle/partner.md)
- [treasury.Operation.partner](../../treasury/Operation/partner.md)
- [treasury.Treasury.partner](../../treasury/Treasury/partner.md)
- [trips.CommissionRule.partner](../../trips/CommissionRule/partner.md)
- [trips.RoadFeeRule.partner](../../trips/RoadFeeRule/partner.md)
- [trips.RuleCriteria.partner](../../trips/RuleCriteria/partner.md)

---

[How the modules communicate](../../99-intermodule-communication.md)

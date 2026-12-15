# ticketing.Customer

A transport loyalty customer, with identity/contact details and accumulated points.

[Transvia / passenger sales](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `ticketing_customer`.
- Source: [Declaration](../../../../apps/ticketing/models.py#L15).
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
| [code](code.md) | `CharField` | A compact business identifier used to select, match or classify this record. Its uniqueness scope is stated in the model constraints; it is not necessarily globally unique. |
| [name](name.md) | `CharField` | The human-readable name used to identify the record in lists and selections. |
| [phone](phone.md) | `CharField` | A contact telephone number used to identify/contact the person or organization; it may also supply notification recipients. |
| [title](title.md) | `CharField` | The person’s civility/honorific code, such as Monsieur/Madame. It is not a job title or message title. |
| [id_type](id_type.md) | `CharField` | The classification of the passenger/customer’s identity document, such as national ID or passport. |
| [id_number](id_number.md) | `CharField` | The identity-document number recorded for the person participating in this sale, crew record or handover. |
| [birth_date](birth_date.md) | `DateField` | The person’s date of birth used for identity and age-related context. |
| [email](email.md) | `EmailField` | A contact email address. Storing it does not prove mail has been sent or delivered. |
| [points](points.md) | `IntegerField` | The customer’s current loyalty-point balance, updated through point-movement workflows. |
| [last_gift_on](last_gift_on.md) | `DateField` | The date of the customer’s most recently recorded loyalty reward redemption. |
| [sms_opt_out](sms_opt_out.md) | `BooleanField` | Excludes this customer from promotional SMS population where the service applies opt-out filtering. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

### uniq_customer_phone

```json
{
  "type": "UniqueConstraint",
  "name": "uniq_customer_phone",
  "fields": [
    "company",
    "phone"
  ],
  "definition": {
    "name": "uniq_customer_phone",
    "fields": [
      "company",
      "phone"
    ],
    "condition": "(AND: ('is_deleted', False))"
  }
}
```


## Declared model methods

- [__str__()](../../../../apps/ticketing/models.py#L33).

## Computed properties (not stored fields)

No @property values were found on this model or its inherited application bases.

## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

- [ticketing.LoyaltyMove.customer](../LoyaltyMove/customer.md)
- [ticketing.Ticket.customer](../Ticket/customer.md)

---

[How the modules communicate](../../99-intermodule-communication.md)

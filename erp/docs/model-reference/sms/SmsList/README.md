# sms.SmsList

A dynamic or manually entered recipient list and its population filters.

[Transvia / SMS](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `sms_smslist`.
- Source: [Declaration](../../../../apps/sms/models.py#L68).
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
| [type](type.md) | `CharField` | The SMS-list population type selecting staff, customers, reservations, senders, recipients or manual contacts. |
| [code](code.md) | `CharField` | A compact business identifier used to select, match or classify this record. Its uniqueness scope is stated in the model constraints; it is not necessarily globally unique. |
| [label](label.md) | `CharField` | The display wording describing this record or transaction; it is separate from its technical identifier. |
| [period_field](period_field.md) | `CharField` | Selects which date of the population source is used by a dynamic SMS list’s date filters. |
| [date_from](date_from.md) | `DateField` | The beginning date used to select recipients for a dynamic SMS list. |
| [date_to](date_to.md) | `DateField` | The ending date used to select recipients for a dynamic SMS list. |
| [min_points](min_points.md) | `PositiveIntegerField` | The minimum loyalty-point balance required to include customers in this SMS list. |
| [contacts_text](contacts_text.md) | `TextField` | Manual recipient entries, one per line in the accepted name/telephone format, used for a manual SMS distribution list. |
| [status](status.md) | `CharField` | The record’s lifecycle state. Services use it to decide which actions are allowed; changing its text directly does not perform the side effects of those actions. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

### uniq_smslist_code

```json
{
  "type": "UniqueConstraint",
  "name": "uniq_smslist_code",
  "fields": [
    "company",
    "code"
  ],
  "definition": {
    "name": "uniq_smslist_code",
    "fields": [
      "company",
      "code"
    ],
    "condition": "(AND: ('is_deleted', False))"
  }
}
```


## Declared model methods

- [__str__()](../../../../apps/sms/models.py#L87).

## Computed properties (not stored fields)

No @property values were found on this model or its inherited application bases.

## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

- [sms.SmsCampaign.sms_list](../SmsCampaign/sms_list.md)

---

[How the modules communicate](../../99-intermodule-communication.md)

# transport.ParcelType

A parcel/baggage category with size limits, price bounds and usage restrictions.

[Transvia / transport policy and references](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `transport_parceltype`.
- Source: [Declaration](../../../../apps/transport/models.py#L190).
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
| [code](code.md) | `CharField` | A compact business identifier used to select, match or classify this record. Its uniqueness scope is stated in the model constraints; it is not necessarily globally unique. |
| [label](label.md) | `CharField` | The display wording describing this record or transaction; it is separate from its technical identifier. |
| [label_en](label_en.md) | `CharField` | The parcel/baggage category’s English display label, separate from its source-language label. |
| [max_weight_kg](max_weight_kg.md) | `DecimalField` | The parcel/baggage category’s maximum permitted weight in kilograms. |
| [max_volume_m3](max_volume_m3.md) | `DecimalField` | The parcel/baggage category’s maximum permitted volume in cubic metres. |
| [applies_to](applies_to.md) | `CharField` | Restricts the category to baggage, parcels or both. |
| [min_price](min_price.md) | `PositiveIntegerField` | The lower permitted selling-price bound for the article or parcel/baggage category. |
| [max_price](max_price.md) | `PositiveIntegerField` | The configured upper price bound for this article or parcel/baggage category. |
| [is_default](is_default.md) | `BooleanField` | Whether this reference is proposed as the default choice in its applicable selection flow. |
| [price_editable](price_editable.md) | `BooleanField` | Whether an authorized clerk can edit the parcel/baggage category’s proposed price in its entry flow. |
| [description](description.md) | `TextField` | Additional descriptive information explaining the record beyond its short name or code. |
| [active](active.md) | `BooleanField` | Whether this reference/rule is enabled for normal selection or processing. Existing historical links are not physically deleted by switching it off. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

### uniq_parceltype_code

```json
{
  "type": "UniqueConstraint",
  "name": "uniq_parceltype_code",
  "fields": [
    "company",
    "code"
  ],
  "definition": {
    "name": "uniq_parceltype_code",
    "fields": [
      "company",
      "code"
    ],
    "condition": "(AND: ('is_deleted', False))"
  }
}
```

### parceltype_min_max

```json
{
  "type": "CheckConstraint",
  "name": "parceltype_min_max",
  "fields": [],
  "definition": {
    "name": "parceltype_min_max",
    "condition": "(AND: ('max_price__gte', F(min_price)))"
  }
}
```


## Declared model methods

- [__str__()](../../../../apps/transport/models.py#L213).
- [clamp()](../../../../apps/transport/models.py#L216).

## Computed properties (not stored fields)

No @property values were found on this model or its inherited application bases.

## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

- [courier.Baggage.type](../../courier/Baggage/type.md)
- [courier.Parcel.type](../../courier/Parcel/type.md)

---

[How the modules communicate](../../99-intermodule-communication.md)

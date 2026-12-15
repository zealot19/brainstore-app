# plateforme.CommercialPackage

Commercial offer metadata and limits; it is not the signed licence that authorizes module access.

[Pilotis / modules and platform](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `plateforme_commercialpackage`.
- Source: [Declaration](../../../../apps/plateforme/models.py#L210).
- Default ordering: `["code"]`.
- Replication membership/direction metadata: `{"eligible": false, "direction": "not eligible", "configured_conflict": null}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [id](id.md) | `UUIDField` | The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code. |
| [code](code.md) | `CharField` | A compact business identifier used to select, match or classify this record. Its uniqueness scope is stated in the model constraints; it is not necessarily globally unique. |
| [name](name.md) | `CharField` | The human-readable name used to identify the record in lists and selections. |
| [currency_code](currency_code.md) | `CharField` | The currency code used to present the commercial offer’s prices. |
| [price_monthly](price_monthly.md) | `DecimalField` | The commercial package’s displayed monthly subscription price, in currency_code. |
| [price_yearly](price_yearly.md) | `DecimalField` | The commercial package’s displayed yearly subscription price, in currency_code. |
| [max_users](max_users.md) | `PositiveIntegerField` | The commercial offer’s advertised user limit; signed module licence limits remain a separate authority. |
| [max_agencies](max_agencies.md) | `PositiveIntegerField` | The commercial offer’s advertised branch limit; signed module licence limits remain separate. |
| [has_api_access](has_api_access.md) | `BooleanField` | Commercial offer metadata advertising API access; it is not an authorization token or a substitute for signed/licensed access checks. |
| [is_active](is_active.md) | `BooleanField` | Whether this account/reference is enabled. Disabling it is different from deleting historical records. |
| [updated_at](updated_at.md) | `DateTimeField` | The last recorded modification time. auto_now fields are refreshed by normal model saves; bulk/queryset updates may need explicit timestamp handling. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

### commercial_package_nonnegative_prices

```json
{
  "type": "CheckConstraint",
  "name": "commercial_package_nonnegative_prices",
  "fields": [],
  "definition": {
    "name": "commercial_package_nonnegative_prices",
    "condition": "(AND: ('price_monthly__gte', 0), ('price_yearly__gte', 0))"
  }
}
```

### commercial_package_positive_limits

```json
{
  "type": "CheckConstraint",
  "name": "commercial_package_positive_limits",
  "fields": [],
  "definition": {
    "name": "commercial_package_positive_limits",
    "condition": "(AND: ('max_agencies__gte', 1), ('max_users__gte', 1))"
  }
}
```


## Declared model methods

- [__str__()](../../../../apps/plateforme/models.py#L233).

## Computed properties (not stored fields)

No @property values were found on this model or its inherited application bases.

## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

- [plateforme.InstitutionCommercialProfile.package](../InstitutionCommercialProfile/package.md)

---

[How the modules communicate](../../99-intermodule-communication.md)

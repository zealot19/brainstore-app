# core.Currency

A company currency and its local/display identity; dated exchange rates are kept separately.

[Pilotis / shared foundation](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `core_currency`.
- Source: [Declaration](../../../../apps/core/models.py#L144).
- Default ordering: `["-is_local", "code"]`.
- Replication membership/direction metadata: `{"eligible": true, "direction": "down", "configured_conflict": "master_wins"}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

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
| [symbol](symbol.md) | `CharField` | A compact display symbol for a currency/article, separate from its stable code/reference. |
| [is_local](is_local.md) | `BooleanField` | Marks the company’s local currency; its effective rate is one rather than a fetched exchange-rate row. |
| [is_active](is_active.md) | `BooleanField` | Whether this account/reference is enabled. Disabling it is different from deleting historical records. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

### uniq_currency_code

```json
{
  "type": "UniqueConstraint",
  "name": "uniq_currency_code",
  "fields": [
    "company",
    "code"
  ],
  "definition": {
    "name": "uniq_currency_code",
    "fields": [
      "company",
      "code"
    ],
    "condition": "(AND: ('is_deleted', False))"
  }
}
```

### uniq_local_currency

```json
{
  "type": "UniqueConstraint",
  "name": "uniq_local_currency",
  "fields": [
    "company"
  ],
  "definition": {
    "name": "uniq_local_currency",
    "fields": [
      "company"
    ],
    "condition": "(AND: ('is_deleted', False), ('is_local', True))"
  }
}
```


## Declared model methods

- [__str__()](../../../../apps/core/models.py#L160).
- [rate()](../../../../apps/core/models.py#L164): Taux courant : dernier taux daté ≤ maintenant (1 pour la devise locale)..

## Computed properties (not stored fields)

### rate

Taux courant : dernier taux daté ≤ maintenant (1 pour la devise locale).

[Implementation](../../../../apps/core/models.py#L164)

```python
def rate(self):
        """Taux courant : dernier taux daté ≤ maintenant (1 pour la devise locale)."""
        if self.is_local:
            return Decimal(1)
        r = self.rates.filter(valid_from__lte=timezone.now()).order_by("-valid_from").first()
        return r.rate if r else None
```


## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

- [core.ExchangeRate.currency](../ExchangeRate/currency.md)

---

[How the modules communicate](../../99-intermodule-communication.md)

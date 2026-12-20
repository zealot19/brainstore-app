# treasury.MobileMoneyIntent

Durable provider reference, request identity, verification state and linked treasury effect for one collection or full refund.

[Shared treasury (Transvia, Talencia and Mercantis)](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `treasury_mobilemoneyintent`.
- Source: [Declaration](../../../../apps/treasury/models.py#L291).
- Default ordering: `["-created_at"]`.
- Replication membership/direction metadata: `{"eligible": false, "direction": "not eligible", "configured_conflict": null}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [id](id.md) | `UUIDField` | The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code. |
| [company](company.md) | `ForeignKey` | The tenant company owning this record. Services and access checks must scope operations to this company; the foreign key alone does not enforce every related record’s company. |
| [account](account.md) | `ForeignKey` | The actual ledger Account posted by this entry line, subject to posting eligibility and journal/template restrictions. |
| [provider_reference](provider_reference.md) | `UUIDField` | Stable UUID supplied to the provider and reused on uncertain or duplicate submission. |
| [request_key](request_key.md) | `CharField` | Company-unique local request reference retained across browser retries. |
| [request_hash](request_hash.md) | `CharField` | Digest binding the local reference to the actor/account/amount/payer request; rejects changed-input reuse. |
| [kind](kind.md) | `CharField` | The category selecting how the application interprets or processes this record. The stored codes and visible meanings are listed below. |
| [amount](amount.md) | `PositiveBigIntegerField` | The financial amount attached to this record. Its direction and effect are determined by the owning workflow, not by the field alone. |
| [currency](currency.md) | `CharField` | The currency code in which this configuration/price/account is denominated. It is not itself an exchange-rate history. |
| [payer_enc](payer_enc.md) | `BinaryField` | Encrypted payer telephone number needed for verified provider matching; excluded from portability bundles. |
| [payer_hint](payer_hint.md) | `CharField` | Last four telephone digits displayed to identify the payer without exposing the full number. |
| [state](state.md) | `CharField` | Internal verified lifecycle state; PENDING or REVIEW is not proof of payment. |
| [provider_status](provider_status.md) | `CharField` | Last observed provider status, checked with amount/currency/reference/payer identity before creating money effects. |
| [financial_id](financial_id.md) | `CharField` | Provider transaction identity, unique when populated within the merchant account. |
| [operation](operation.md) | `OneToOneField` | Single linked treasury receipt or expense created only after provider confirmation. |
| [refund_of](refund_of.md) | `OneToOneField` | Original collection for a full refund; one linked refund intent is allowed, original evidence remains. |
| [reason](reason.md) | `CharField` | The recorded business reason for this decision, movement or adjustment. |
| [created_by](created_by.md) | `ForeignKey` | The user recorded as the creator. BaseModel fills it from the current request context when available. |
| [created_at](created_at.md) | `DateTimeField` | When this record was created. Used to order events and trace when work entered the system. |
| [updated_at](updated_at.md) | `DateTimeField` | The last recorded modification time. auto_now fields are refreshed by normal model saves; bulk/queryset updates may need explicit timestamp handling. |
| [submitted_at](submitted_at.md) | `DateTimeField` | Time the durable intent was submitted or marked for provider processing. |
| [checked_at](checked_at.md) | `DateTimeField` | When the predeparture checklist result was recorded. |
| [next_check_at](next_check_at.md) | `DateTimeField` | Next eligible reconciliation poll time; callbacks can request an earlier poll but do not confirm money. |
| [last_error](last_error.md) | `CharField` | Bounded diagnostic code for uncertain submission, unverified status, identity mismatch or local posting failure; no raw provider secret/body. |
| [lease_token](lease_token.md) | `UUIDField` | Fencing UUID identifying the worker that currently owns provider processing. |
| [lease_until](lease_until.md) | `DateTimeField` | Expiry of the temporary processing lease, allowing controlled retry after worker interruption. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

### uniq_momo_request

```json
{
  "type": "UniqueConstraint",
  "name": "uniq_momo_request",
  "fields": [
    "company",
    "request_key"
  ],
  "definition": {
    "name": "uniq_momo_request",
    "fields": [
      "company",
      "request_key"
    ]
  }
}
```

### uniq_momo_financial_id

```json
{
  "type": "UniqueConstraint",
  "name": "uniq_momo_financial_id",
  "fields": [
    "account",
    "financial_id"
  ],
  "definition": {
    "name": "uniq_momo_financial_id",
    "fields": [
      "account",
      "financial_id"
    ],
    "condition": "(NOT (AND: ('financial_id', '')))"
  }
}
```

### momo_positive_amount

```json
{
  "type": "CheckConstraint",
  "name": "momo_positive_amount",
  "fields": [],
  "definition": {
    "name": "momo_positive_amount",
    "condition": "(AND: ('amount__gt', 0))"
  }
}
```


## Declared model methods

- [error_label()](../../../../apps/treasury/models.py#L321).

## Computed properties (not stored fields)

### error_label

Calculated/read from the model by the following implementation; it has no independent database column.

[Implementation](../../../../apps/treasury/models.py#L321)

```python
def error_label(self):
        return {'SUBMISSION_UNCERTAIN':'Envoi incertain : vérifiez la même référence.',
                'STATUS_UNVERIFIED':'Résultat du prestataire indisponible.',
                'IDENTITY_MISMATCH':'Résultat incohérent : contrôle requis.',
                'POSTING_FAILED':'Confirmation reçue : comptabilisation à vérifier.'}.get(self.last_error,'')
```


## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

- [treasury.MobileMoneyIntent.refund_of](refund_of.md)

---

[How the modules communicate](../../99-intermodule-communication.md)

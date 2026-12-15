# sms.SmsAccount

The company SMS gateway configuration, encrypted API credential and application credit balance.

[Transvia / SMS](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `sms_smsaccount`.
- Source: [Declaration](../../../../apps/sms/models.py#L18).
- Default ordering: `[]`.
- Replication membership/direction metadata: `{"eligible": true, "direction": "default exchange", "configured_conflict": null}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [id](id.md) | `UUIDField` | The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code. |
| [company](company.md) | `OneToOneField` | The tenant company owning this record. Services and access checks must scope operations to this company; the foreign key alone does not enforce every related record’s company. |
| [provider](provider.md) | `CharField` | Selects no SMS transport or the configured HTTP gateway. Saving an HTTP provider can dispatch messages already queued by the service. |
| [endpoint](endpoint.md) | `URLField` | The SMS HTTP gateway URL to which the sender submits message requests. |
| [api_token_enc](api_token_enc.md) | `BinaryField` | The encrypted SMS gateway API credential used to authorize external submissions. |
| [sender_id](sender_id.md) | `CharField` | The SMS originator identifier supplied to the gateway, limited by the field’s length and provider rules. |
| [balance](balance.md) | `IntegerField` | The application’s SMS segment-credit balance; it does not independently prove credit exists at the external provider. |
| [updated_at](updated_at.md) | `DateTimeField` | The last recorded modification time. auto_now fields are refreshed by normal model saves; bulk/queryset updates may need explicit timestamp handling. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

No explicit Meta constraints/unique-together groups are declared here; field-level primary-key/unique rules still apply.

## Declared model methods

- [set_token()](../../../../apps/sms/models.py#L29).
- [get_token()](../../../../apps/sms/models.py#L32).

## Computed properties (not stored fields)

No @property values were found on this model or its inherited application bases.

## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

- [sms.SmsTopup.account](../SmsTopup/account.md)

---

[How the modules communicate](../../99-intermodule-communication.md)

# iam.MfaDevice

Privileged user authenticator enrollment and replay/recovery/session-assurance state; not a portable login credential.

[Pilotis / identity and access](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `iam_mfadevice`.
- Source: [Declaration](../../../../apps/iam/models.py#L309).
- Default ordering: `[]`.
- Replication membership/direction metadata: `{"eligible": false, "direction": "not eligible", "configured_conflict": null}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [id](id.md) | `UUIDField` | The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code. |
| [user](user.md) | `OneToOneField` | Links this iam.MfaDevice record to its associated Utilisateur (iam.User). This preserves the relationship without copying the target record’s full data; target and deletion behavior are specified below. |
| [secret_enc](secret_enc.md) | `BinaryField` | Encrypted authenticator seed used by the established TOTP verifier; never expose it in exports, logs or model documentation values. |
| [enabled_at](enabled_at.md) | `DateTimeField` | Time enrollment was completed with a valid authenticator proof. |
| [last_counter](last_counter.md) | `BigIntegerField` | Highest accepted TOTP time counter, advanced atomically to prevent reuse of the same proof. |
| [recovery_hashes](recovery_hashes.md) | `JSONField` | One-way digests of unused single-use recovery codes, consumed atomically; plaintext codes are shown only at generation. |
| [generation](generation.md) | `UUIDField` | Assurance revision used to invalidate earlier verified sessions after authenticator reset or replacement. |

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

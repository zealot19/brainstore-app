# accounting.AccountingSettings

Company accounting year, journals, numbering and posting/validation policy.

[Equilibra / general ledger](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `accounting_accountingsettings`.
- Source: [Declaration](../../../../apps/accounting/models.py#L24).
- Default ordering: `[]`.
- Replication membership/direction metadata: `{"eligible": false, "direction": "not eligible", "configured_conflict": null}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [id](id.md) | `BigAutoField` | The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code. |
| [company](company.md) | `OneToOneField` | The tenant company owning this record. Services and access checks must scope operations to this company; the foreign key alone does not enforce every related record’s company. |
| [current_year](current_year.md) | `ForeignKey` | The company’s selected accounting exercise used as the default context for entry/report operations. |
| [currency](currency.md) | `CharField` | The currency code in which this configuration/price/account is denominated. It is not itself an exchange-rate history. |
| [entry_number_format](entry_number_format.md) | `CharField` | The human-readable accounting entry numbering pattern interpreted by accounting formatting. Supported percent placeholders represent the sequence/date; see the numbering service. |
| [entry_number_size](entry_number_size.md) | `PositiveSmallIntegerField` | The zero-padded numeric digit width for generated accounting entry numbers. |
| [batch_number_format](batch_number_format.md) | `CharField` | The human-readable accounting import batch numbering pattern interpreted by accounting formatting. Supported percent placeholders represent the sequence/date; see the numbering service. |
| [batch_number_size](batch_number_size.md) | `PositiveSmallIntegerField` | The zero-padded numeric digit width for generated accounting import batch numbers. |
| [post_final_only](post_final_only.md) | `BooleanField` | Restricts posting to final/leaf accounts when accounting eligibility is checked. |
| [require_balance](require_balance.md) | `BooleanField` | Compatibility/settings flag for balanced posting. The current entry validation and model guards require equal debit/credit and at least two lines; turning off a stored flag is not a safe bypass. |
| [allow_out_of_year](allow_out_of_year.md) | `BooleanField` | Configured permission for dates outside the normal open-exercise selection policy, subject to accounting service checks. |
| [allow_edit_validated](allow_edit_validated.md) | `BooleanField` | Allows the save-entry service to invalidate/rewrite/revalidate an ordinary validated entry with traceability. It does not permit editing protected system entries or bypassing a closed exercise. |
| [auto_validate_imports](auto_validate_imports.md) | `BooleanField` | Requests validation after import creation; individual rejected entries can leave the batch partially validated. |
| [require_attachment](require_attachment.md) | `BooleanField` | Requires supporting attachment evidence during accounting validation according to the service’s checks. |
| [account_profit](account_profit.md) | `CharField` | The configured ledger account number used to close a profitable exercise. |
| [account_loss](account_loss.md) | `CharField` | The configured ledger account number used to close a loss-making exercise. |
| [account_retained_credit](account_retained_credit.md) | `CharField` | The configured retained-earnings credit-side account used in year-end carryforward. |
| [account_retained_debit](account_retained_debit.md) | `CharField` | The configured retained-earnings debit-side account used in year-end carryforward. |
| [opening_journal](opening_journal.md) | `ForeignKey` | The dedicated accounting journal used for generated brought-forward/opening entries. |
| [closing_journal](closing_journal.md) | `ForeignKey` | The dedicated accounting journal used for generated year-end closing entries. |
| [cash_alert_threshold](cash_alert_threshold.md) | `BigIntegerField` | The configured XAF cash-balance threshold used by accounting dashboard alerts. |
| [updated_at](updated_at.md) | `DateTimeField` | The last recorded modification time. auto_now fields are refreshed by normal model saves; bulk/queryset updates may need explicit timestamp handling. |
| [version](version.md) | `PositiveIntegerField` | The accounting-settings revision maintained by its settings-save workflow, independent of BaseModel row versioning. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

No explicit Meta constraints/unique-together groups are declared here; field-level primary-key/unique rules still apply.

## Declared model methods

No methods are declared directly on this class. Inherited base behavior still applies.

## Computed properties (not stored fields)

No @property values were found on this model or its inherited application bases.

## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

- [accounting.AccountingSettingsVersion.settings](../AccountingSettingsVersion/settings.md)

---

[How the modules communicate](../../99-intermodule-communication.md)

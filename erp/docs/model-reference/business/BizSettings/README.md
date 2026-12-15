# business.BizSettings

Company commercial tax, credit, stock, default-payment and archiving policy.

[Mercantis / commerce and stock](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `business_bizsettings`.
- Source: [Declaration](../../../../apps/business/models.py#L36).
- Default ordering: `[]`.
- Replication membership/direction metadata: `{"eligible": true, "direction": "default exchange", "configured_conflict": null}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [id](id.md) | `UUIDField` | The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code. |
| [company](company.md) | `OneToOneField` | The tenant company owning this record. Services and access checks must scope operations to this company; the foreign key alone does not enforce every related record’s company. |
| [vat_rate](vat_rate.md) | `DecimalField` | The VAT percentage used when calculating this transaction’s tax snapshot; it is configuration, not proof of the legally applicable rate. |
| [precompte_registered](precompte_registered.md) | `DecimalField` | The configured prepayment/withholding percentage proposed for registered commercial partners. |
| [precompte_unregistered](precompte_unregistered.md) | `DecimalField` | The configured prepayment/withholding percentage proposed for unregistered commercial partners. |
| [excise_rate](excise_rate.md) | `DecimalField` | The configured/snapshotted excise-duty percentage used by commercial total calculation. |
| [default_payment_days](default_payment_days.md) | `PositiveSmallIntegerField` | The company default payment delay proposed when commercial terms do not supply another value. |
| [default_credit_limit](default_credit_limit.md) | `BigIntegerField` | The default customer-credit ceiling proposed by commercial setup. |
| [allow_over_limit](allow_over_limit.md) | `BooleanField` | The company setting permitting credit-limit overrides where the commercial service allows them and the user has the required authority. |
| [allow_negative_stock](allow_negative_stock.md) | `BooleanField` | The company setting allowing stock operations to leave a negative quantity, subject to workflow validation. |
| [stock_alerts](stock_alerts.md) | `BooleanField` | Enables the configured commercial low-stock alert behavior. |
| [default_location](default_location.md) | `CharField` | The default physical location text proposed for stored stock lots. |
| [currency](currency.md) | `CharField` | The currency code in which this configuration/price/account is denominated. It is not itself an exchange-rate history. |
| [archive_request](archive_request.md) | `DateField` | The configured archiving cutoff date for price requests; archival processing uses it to decide which eligible records leave normal active views. |
| [archive_quote](archive_quote.md) | `DateField` | The configured archiving cutoff date for quotes; archival processing uses it to decide which eligible records leave normal active views. |
| [archive_order](archive_order.md) | `DateField` | The configured archiving cutoff date for orders; archival processing uses it to decide which eligible records leave normal active views. |
| [archive_delivery](archive_delivery.md) | `DateField` | The configured archiving cutoff date for deliveries; archival processing uses it to decide which eligible records leave normal active views. |
| [archive_return](archive_return.md) | `DateField` | The configured archiving cutoff date for returns; archival processing uses it to decide which eligible records leave normal active views. |
| [archive_invoice](archive_invoice.md) | `DateField` | The configured archiving cutoff date for invoices; archival processing uses it to decide which eligible records leave normal active views. |
| [archive_credit_note](archive_credit_note.md) | `DateField` | The configured archiving cutoff date for credit notes; archival processing uses it to decide which eligible records leave normal active views. |
| [archive_settlement](archive_settlement.md) | `DateField` | The configured archiving cutoff date for settlements; archival processing uses it to decide which eligible records leave normal active views. |
| [archive_operation](archive_operation.md) | `DateField` | The configured archiving cutoff date for miscellaneous operations; archival processing uses it to decide which eligible records leave normal active views. |
| [updated_at](updated_at.md) | `DateTimeField` | The last recorded modification time. auto_now fields are refreshed by normal model saves; bulk/queryset updates may need explicit timestamp handling. |
| [version](version.md) | `PositiveIntegerField` | The commercial-settings revision maintained by its settings-save workflow and version snapshots. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

No explicit Meta constraints/unique-together groups are declared here; field-level primary-key/unique rules still apply.

## Declared model methods

No methods are declared directly on this class. Inherited base behavior still applies.

## Computed properties (not stored fields)

No @property values were found on this model or its inherited application bases.

## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

- [business.BizSettingsVersion.settings](../BizSettingsVersion/settings.md)

---

[How the modules communicate](../../99-intermodule-communication.md)

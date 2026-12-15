# core.CompanySettings

Company identity, regional/document preferences, session policy and replication settings.

[Pilotis / shared foundation](../README.md) · [All models](../../README.md)

## Model contract

- Type: **concrete model**.
- Table name metadata: `core_companysettings`.
- Source: [Declaration](../../../../apps/core/models.py#L41).
- Default ordering: `[]`.
- Replication membership/direction metadata: `{"eligible": true, "direction": "down", "configured_conflict": "master_wins"}`. Eligibility is configuration/schema policy, not proof that a live node is enabled or connected.

## Fields

| Field | Type | Role |
|---|---|---|
| [id](id.md) | `UUIDField` | The internal primary key identifying this row. Relationships use it, and registered replication uses row identity where applicable; it is distinct from a printed document number or employee code. |
| [company](company.md) | `OneToOneField` | The tenant company owning this record. Services and access checks must scope operations to this company; the foreign key alone does not enforce every related record’s company. |
| [name](name.md) | `CharField` | The human-readable name used to identify the record in lists and selections. |
| [short_name](short_name.md) | `CharField` | The company’s abbreviated name/sigle used in compact identification. |
| [legal_name](legal_name.md) | `CharField` | The company’s registered/full legal name used in official document headings. |
| [slogan](slogan.md) | `CharField` | Company wording shown with the identity on supported document layouts. |
| [legal_form](legal_form.md) | `CharField` | The company’s registered legal form stored for administrative and printed identity. |
| [cnps_number](cnps_number.md) | `CharField` | The company social-security identity shown in administrative/document details. |
| [vat_number](vat_number.md) | `CharField` | The company VAT identity stored for document/administrative display. |
| [postal_code](postal_code.md) | `CharField` | The company’s postal/ZIP code stored with its address. |
| [business_activity](business_activity.md) | `CharField` | The company’s described business activity printed/stored with its legal identity. |
| [share_capital](share_capital.md) | `DecimalField` | The company’s declared share capital stored for administrative/document identity. |
| [rccm](rccm.md) | `CharField` | The commercial-register identifier recorded for company/partner documents. |
| [niu](niu.md) | `CharField` | The taxpayer identifier included in the organization’s tax/contact/document details; model validation and administrative verification are separate. |
| [local_currency_code](local_currency_code.md) | `CharField` | The configured company-local currency code, used as the base for dated exchange-rate conversions. |
| [phone](phone.md) | `CharField` | A contact telephone number used to identify/contact the person or organization; it may also supply notification recipients. |
| [fax](fax.md) | `CharField` | The company fax contact included in administrative identity details. |
| [email](email.md) | `EmailField` | A contact email address. Storing it does not prove mail has been sent or delivered. |
| [website](website.md) | `CharField` | The company website address stored in administrative/contact identity. |
| [po_box](po_box.md) | `CharField` | Postal box/address details used in correspondence and printed documents. |
| [address](address.md) | `CharField` | The recorded postal/street address used for contact, documents or operational location. |
| [city](city.md) | `CharField` | The city associated with this company/person/site; it supplies location and printed address information. |
| [country_code](country_code.md) | `CharField` | A stored country code used to classify the address/jurisdiction in the configured choice list. |
| [logo](logo.md) | `ImageField` | The stored image used for company/user-facing document identity; the file contents live in storage rather than in this database column. |
| [lock_after_minutes](lock_after_minutes.md) | `PositiveSmallIntegerField` | The inactivity duration in minutes after which a tracked application session requires password unlock. |
| [password_min_length](password_min_length.md) | `PositiveSmallIntegerField` | The company’s minimum password-length policy; it is enforced through authentication/account forms and services. |
| [password_expiry_days](password_expiry_days.md) | `PositiveSmallIntegerField` | The company policy defining maximum password age in days. |
| [max_failed_logins](max_failed_logins.md) | `PositiveSmallIntegerField` | The company policy threshold for failed authentication attempts before the account is locked. |
| [max_concurrent_sessions](max_concurrent_sessions.md) | `PositiveSmallIntegerField` | The company policy limiting simultaneously active application sessions per user. |
| [default_language](default_language.md) | `CharField` | The company’s printed-document language. The user’s interface language is configured independently. |
| [timezone](timezone.md) | `CharField` | The configured time zone used to interpret/display local dates and times; timestamps remain timezone-aware under the application settings. |
| [date_format](date_format.md) | `CharField` | The company’s preferred date presentation pattern, not the database date-storage format. |
| [replication_server_name](replication_server_name.md) | `CharField` | The descriptive local replication server/site name used in supervision/audit context. |
| [replication_url](replication_url.md) | `CharField` | The configured remote replication address; actual registered site and authentication checks still govern synchronization. |
| [replication_site_code](replication_site_code.md) | `CharField` | The configured identifier used to distinguish the local replication site. |
| [replication_secret_enc](replication_secret_enc.md) | `BinaryField` | The encrypted shared synchronization credential. Documentation reads only its declaration, never its stored secret value. |
| [storage_quota_mb](storage_quota_mb.md) | `PositiveIntegerField` | The company storage allowance in megabytes used by platform storage controls. |
| [updated_at](updated_at.md) | `DateTimeField` | The last recorded modification time. auto_now fields are refreshed by normal model saves; bulk/queryset updates may need explicit timestamp handling. |
| [version](version.md) | `PositiveIntegerField` | The company-settings revision incremented by its settings-save workflow and used to identify historical CompanySettingsVersion snapshots. |

## Cross-field constraints

These are the declared model constraints. Form/service checks may add more; a field marked blank=False is not by itself a database non-empty-string constraint.

No explicit Meta constraints/unique-together groups are declared here; field-level primary-key/unique rules still apply.

## Declared model methods

- [__str__()](../../../../apps/core/models.py#L97).
- [full_address()](../../../../apps/core/models.py#L101).

## Computed properties (not stored fields)

### full_address

Calculated/read from the model by the following implementation; it has no independent database column.

[Implementation](../../../../apps/core/models.py#L101)

```python
def full_address(self):
        return ", ".join(x for x in [self.address, self.city] if x)
```


## Incoming relationships

These links are declared fields on other models. Django reverse accessors are navigation aids, not extra stored fields.

- [core.CompanySettingsVersion.settings](../CompanySettingsVersion/settings.md)

---

[How the modules communicate](../../99-intermodule-communication.md)

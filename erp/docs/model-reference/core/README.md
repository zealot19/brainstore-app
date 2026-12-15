# Pilotis / shared foundation

[All applications and models](../README.md)

| Model | Field pages | Purpose |
|---|---:|---|
| [core.Attachment](Attachment/README.md) | 11 | An uploaded file attached by object type and UUID to a record in any module. |
| [core.BaseModel](BaseModel/README.md) | 9 | Shared contract for company-owned records: UUID identity, audit stamps, version counter and logical deletion. |
| [core.Branch](Branch/README.md) | 19 | A shared company branch/site used to scope users, operations and reports across modules. |
| [core.Company](Company/README.md) | 5 | A tenant company. It is the root used to separate one company’s records from another’s. |
| [core.CompanySettings](CompanySettings/README.md) | 39 | Company identity, regional/document preferences, session policy and replication settings. |
| [core.CompanySettingsVersion](CompanySettingsVersion/README.md) | 6 | A saved snapshot of a company-settings revision, with its author and time. |
| [core.Currency](Currency/README.md) | 14 | A company currency and its local/display identity; dated exchange rates are kept separately. |
| [core.Draft](Draft/README.md) | 7 | A user’s unfinished form data for a screen, separate from a saved business record. |
| [core.ExchangeRate](ExchangeRate/README.md) | 7 | A dated currency conversion rate. Currency.rate selects the latest eligible rate rather than overwriting rate history. |
| [core.Notification](Notification/README.md) | 10 | A notice addressed to one user, with a link to the record or action requiring attention. |
| [core.NumberSequence](NumberSequence/README.md) | 7 | An instance-local sequence used to allocate human-readable business numbers. |

[Final chapter: intermodule communication](../99-intermodule-communication.md)

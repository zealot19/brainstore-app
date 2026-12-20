# Equilibra / general ledger

[All applications and models](../README.md)

| Model | Field pages | Purpose |
|---|---:|---|
| [accounting.Account](Account/README.md) | 18 | A general-ledger account in the number-prefix hierarchy, with opening balance and posting eligibility. |
| [accounting.AccountingSettings](AccountingSettings/README.md) | 23 | Company accounting year, journals, numbering and posting/validation policy. |
| [accounting.AccountingSettingsVersion](AccountingSettingsVersion/README.md) | 5 | A historical saved accounting-settings snapshot. |
| [accounting.Entry](Entry/README.md) | 29 | A balanced accounting entry header, manual/import/system/reversal origin and validation stamps. |
| [accounting.EntryLine](EntryLine/README.md) | 7 | One debit or credit posting to a ledger account inside an entry. |
| [accounting.EntryTemplate](EntryTemplate/README.md) | 19 | A reusable accounting-entry scheme, its editable/controlled behavior and required evidence. |
| [accounting.EntryTemplateLine](EntryTemplateLine/README.md) | 9 | One expected debit/credit/balancing flow in an entry template, with allowed account prefixes. |
| [accounting.EntryTemplate_managers](EntryTemplate_managers/README.md) | 3 | Django-generated membership table connecting the two ends of a many-to-many relationship owned by accounting.EntryTemplate. Each row represents one association, not a separate business transaction. |
| [accounting.FiscalYear](FiscalYear/README.md) | 18 | An accounting exercise with dates, open/closed state and stored closing result/snapshot. |
| [accounting.ImportBatch](ImportBatch/README.md) | 21 | A batch built from a producer module and date range, with duplicate fingerprint and validation report. |
| [accounting.ImportSource](ImportSource/README.md) | 13 | A producer-source-code-to-ledger-account mapping used when importing other modules. |
| [accounting.Journal](Journal/README.md) | 19 | An accounting journal with posting mode, permitted account prefixes, voucher numbering and authorized managers. |
| [accounting.JournalSequence](JournalSequence/README.md) | 4 | The last validated voucher number for one journal/year, separate from entry identity. |
| [accounting.Journal_managers](Journal_managers/README.md) | 3 | Django-generated membership table connecting the two ends of a many-to-many relationship owned by accounting.Journal. Each row represents one association, not a separate business transaction. |

[Final chapter: intermodule communication](../99-intermodule-communication.md)

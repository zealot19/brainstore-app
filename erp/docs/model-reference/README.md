# Application model and field reference

**Edition 1.1 · 20 December 2026.** One Markdown file per field, grouped by application and model. The descriptions explain the current code; they are not instructions to edit production rows directly.

This edition includes **236 model indexes** and **3427 field pages**. Counts include inherited fields on each model, application abstract bases, Django framework models and generated many-to-many intermediate models. They are field occurrences, not a count of unique physical database columns.

## Find a field

1. Open the application below, then the model.
2. Choose a field in its field table. Each field page states its role, type, default, choices, validation and relationship details, with source links.
3. Use the model index for cross-field constraints, computed properties and incoming relationships.
4. Read the final intermodule chapter to follow financial, rendering, audit and replication flows.

| Application | Business area | Models | Field pages |
|---|---|---:|---:|
| [accounting](accounting/README.md) | Equilibra / general ledger | 14 | 191 |
| [audit](audit/README.md) | Shared audit | 2 | 41 |
| [auth](auth/README.md) | Django framework / permissions | 3 | 10 |
| [business](business/README.md) | Mercantis / commerce and stock | 32 | 477 |
| [contenttypes](contenttypes/README.md) | Django framework / model registry | 1 | 3 |
| [core](core/README.md) | Pilotis / shared foundation | 11 | 134 |
| [courier](courier/README.md) | Transvia / baggage and parcels | 4 | 90 |
| [dataio](dataio/README.md) | Pilotis / import and export | 5 | 55 |
| [documents](documents/README.md) | Shared document rendering | 4 | 66 |
| [espace](espace/README.md) | Personal workspace | 3 | 50 |
| [fleet](fleet/README.md) | Transvia / fleet | 21 | 315 |
| [hr](hr/README.md) | Talencia / human resources | 39 | 622 |
| [iam](iam/README.md) | Pilotis / identity and access | 16 | 138 |
| [messagerie](messagerie/README.md) | Pilotis / mail and internal messages | 7 | 81 |
| [payroll](payroll/README.md) | Talencia / payroll | 10 | 158 |
| [plateforme](plateforme/README.md) | Pilotis / modules and platform | 8 | 105 |
| [sessions](sessions/README.md) | Django framework / session storage | 1 | 3 |
| [sms](sms/README.md) | Transvia / SMS | 6 | 78 |
| [sync](sync/README.md) | Shared instance synchronization | 9 | 81 |
| [ticketing](ticketing/README.md) | Transvia / passenger sales | 4 | 79 |
| [transport](transport/README.md) | Transvia / transport policy and references | 14 | 256 |
| [treasury](treasury/README.md) | Shared treasury (Transvia, Talencia and Mercantis) | 13 | 250 |
| [trips](trips/README.md) | Transvia / journeys | 9 | 144 |

## How to interpret the reference

- A foreign-key attribute such as `treasury` has a stored identifier attribute such as `treasury_id`. These describe one field, not two independent fields.
- Reverse accessors and `@property` values are indexed on the model pages. They are not counted as extra stored fields.
- `blank` concerns model/form validation; `null` concerns SQL NULL. Service methods may require additional fields depending on status or payment method.
- Callable defaults are named without executing them. No company records, credentials or real field values are read to generate this reference.
- Display labels and source help text retain the source-language wording so you can match them to code/UI. Explanations are written in English.
- A field’s declared existence does not prove that every screen edits it or every service enforces it. Consumer links are conservative static references, not an exhaustive runtime trace.
- Replication eligibility shown on model pages is the current schema/membership policy, distinct from an enabled/connected live deployment.

## Sources, checks and updates

[Schema metadata](schema.json) · [Field manifest](manifest.json) · [Relationships](relationships.json) · [Located ORM uses](usage.json) · [Verification](VERIFICATION.md)

Edit semantic descriptions in `source/descriptions.py`. Regenerate metadata after model changes, then rebuild and validate. Extraction uses the project Django environment and blocks database connections.

```sh
erp/.venv/bin/python erp/docs/model-reference/source/extract.py
erp/.venv/bin/python erp/docs/model-reference/source/build.py
erp/.venv/bin/python erp/docs/model-reference/source/validate.py
```

The extraction/build scripts and reviewed descriptions are versioned alongside the generated Markdown. The generated schema is a code snapshot, not an export of application records.

## Final chapter: how the modules communicate

[Read the intermodule communication explanation](99-intermodule-communication.md). It follows shared company/user/treasury data, direct Python service calls, accounting imports, HTML document contexts, audit events, external messaging, background jobs and agency-to-central replication. Local transaction processing and inter-instance synchronization are separate mechanisms.

# Verification and scope

Edition 1.1 · 20 December 2026. This is a schema/implementation reference, not an export of company records or a new simulation of app transactions.

## Coverage definition

One Markdown page is produced for every forward Django field on every installed concrete model, every automatic many-to-many membership model, and every application abstract model base. An inherited field is repeated under its concrete model so each model remains self-contained. `treasury` and its stored `treasury_id` are one foreign-key field; reverse accessors are indexed as incoming relationships rather than counted as additional columns. Computed `@property` values are documented in model indexes separately.

Application models from secondary definition files, including `fleet/catalog_models.py` and `core/models_base.py`, are included through the live Django registry/class hierarchy. Framework auth/content-type/session records are included and identified as such. Applications such as reporting/UI that declare no registered models do not receive fabricated model pages.

## How the evidence is obtained

- `source/extract.py` uses the installed project Django version, model metadata and Python AST/source inspection. It replaces the database wrapper’s connection method with a function that raises. It does not run migrations, query application records, evaluate callable defaults, decrypt credentials or write model rows.
- `source/descriptions.py` contains reviewed model purposes, shared field meanings, model-specific exceptions and named relationship explanations. The generator refuses an unexplained scalar field instead of silently using its type as its purpose.
- Field pages reproduce default/choice/validator definitions and link to declaration lines, inherited origins, model methods and conservatively located model-qualified ORM calls. Static consumer indexing deliberately omits untyped attribute guesses and ambiguous import aliases.
- `source/validate.py` re-collects metadata from live code, compares it with `schema.json`, checks that every expected model/field is indexed exactly once, checks all required field-page sections, detects stale field pages, parses the documentation scripts, and resolves local documentation/source links and line bounds.
- `verification.json` contains the actual check result and totals. Source metadata/role tables are the auditable inputs; the count alone does not establish semantic correctness.

## Semantic checks made while preparing the reference

The review distinguished commercial advance payment from loan prior repayment, payroll approval from settlement, actual FK links from plain UUID/text source references, shared treasury from ledger imports, integer business revisions from timestamp replication versions, document HTML from payroll formula source, and separate fleet/HR/commerce partner records.

The final chapter was traced against the actual ticket, courier, payroll, commercial, treasury, accounting-import, document, audit, SMS and synchronization services. It also records current implementation boundaries: replication membership is broader than the direction registry, ordinary rows use timestamp comparison while stock uses predecessor/conflict checks, the peer interface has explicit company/branch/model/direction grants, stock conflicts are quarantined, large media paths do not prove file transfer, and producer transactions do not universally create validated ledger entries immediately.

## Limits

Model declarations describe types, defaults and validators. Forms, service methods, permissions and lifecycle checks add behavior; Django `save()` does not automatically run every validator. Located source references are not an exhaustive runtime data-flow proof. Some shared field terms have context-specific uses, so each page includes its model context, exact type/choices and source declaration.

The reference describes code checked into this repository. It does not certify legal tax/payroll rules, live network topology, successful external notification delivery, production data quality or the deployment of every optional feature. No stored credential or real company field value is included. Source links resolve within the repository checkout; a standalone archive needs the application source checkout to open those code links.

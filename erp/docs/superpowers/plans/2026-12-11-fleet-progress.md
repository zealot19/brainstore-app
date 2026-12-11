# Fleet implementation evidence

Task 2 of `2026-12-11-reference-adoption.md`; scope F01–F15 and T09.

Decisions: combine existing company scoping, soft deletion, seat maps, trip safety guards and retained-percentage semantics with the reference's configurable fleet catalogs. Keep legacy brand/kind/fuel/crew roles readable. Catalog selections are company scoped, reject inactive new choices, and retain existing inactive choices for editing. Independent percentage fields represent the company's retained revenue, matching existing settlement semantics; blank falls back and zero remains explicit.

Implemented:

- F01–F07: company-owned brand (country), reusable model defaults, category, fuel, transmission, traction and tag catalogs; model and vehicle technical specifications.
- F08: configurable document types with mandatory-at-departure and expiration-required rules; existing kind constants remain fallback for unmigrated records.
- F09–F10: intervention types, dated/costed intervention records, parking locations and agency association.
- F11–F12: vehicle code, colour, chassis number, manufacturing year, registration date, catalogue/purchase/residual values and fiscal horsepower.
- F13: separate ticket/parcel/baggage retained percentages and `Vehicle.revenue_share(kind)`; transport rules agent owns settlement consumption/snapshots.
- F14–F15: custom crew types and driver classification; agency assignment; driver licences validated; legacy driver roles synchronized without changing courier roles.
- T09: company-specific warning days, default 30, consumed by document status, list filters and counts; zero disables advance warnings.
- Editors: all catalogs and intervention records expose existing scoped/audited BkScreen CRUD patterns; existing vehicle, document and crew editors expose additions.
- Migration 0003 is additive. Migration 0004 attaches existing vehicle brand/category/fuel, document and crew classification to editable catalog records, preserving legacy fields. Existing companies receive additional hybrid/electric/LPG/CNG fuel options.

Verification evidence:

- Initial targeted RED: 8 failures for missing capabilities, as expected.
- Inactive-choice regression: RED then GREEN.
- Legacy courier preservation regression: RED then GREEN.
- `.venv/bin/python -m pytest apps/fleet/tests --no-migrations -q`: 20 passed against canonical application routes, including HTTP list/new rendering for every catalog, create/edit/delete protection, cross-company rejection, vehicle technical/financial/default/tag persistence, singleton settings, and legacy data adoption replay.
- Custom-document labels retain compatibility with existing `get_kind_display()` consumers; regression RED then GREEN.
- `.venv/bin/python manage.py makemigrations fleet --check --dry-run`: no changes detected.
- Initial actual migration process ended with exit 120 during filesystem-full incident and no output. After space was restored, `.venv/bin/python -m pytest apps/fleet/tests/test_catalogs.py -q` passed 13/13 with real migrations enabled. Full 20-test migrated run pending.
- `.venv/bin/python manage.py check`: no issues.
- Parent repository `git diff --check -- erp/apps/fleet`: clean.

Root integration: `catalog_screens.SCREENS` has been added to global screen route aggregation in config/urls.py. Shared navigation entries remain root-owned. Catalog function privilege: `BOOKING.flotte-config.{read,create,edit,delete}`; intervention records use existing `BOOKING.vehicules.*`. `catalog_urls.py` is optional standalone route aggregation; do not register both it and the same screens' URLs twice.

No commits: parent repository tracks source and nested ERP main has no commits. Root owns global system/suite/browser verification.

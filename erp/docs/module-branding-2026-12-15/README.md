# Module names — 15 December 2026

| Stable module code | Previous name | New public name |
|---|---|---|
| ADMIN | Administration | Pilotis · Administration |
| BOOKING | G-Booking | Transvia · Transport |
| BUSINESS | G-Business | Mercantis · Commerce & Stock |
| HRPAYROLL | G-HR & Payroll | Talencia · RH & Paie |
| ACCOUNTING | G-Accounting | Equilibra · Comptabilité |

The names are distinct within BrainStore. Functional subtitles remain visible so users can identify the right workspace. English uses HR & Payroll, Accounting, and Commerce & Inventory for the translated subtitles.

Public names are defined in `apps/core/module_names.py` and used in navigation, built-in manifests, installed-module cards, permission catalogs, module selectors, document configuration, import sources, and new operational messages. Record IDs, permission codes, URLs and accounting import values (`G_BOOKING`, `G_HR`, `G_BUSINESS`) remain stable. Historical audit descriptions and signed manifest payloads are preserved. Unknown extensions keep their publisher's name.

Reversible migrations rename installed-module/catalog records, update model choice labels and rename only matching default journal labels. Known modules restored from an older backup also display the new name through the model's display-name property. Package installation normalizes the stored display name without changing the verified manifest payload. Confirmation prompts for uninstall/restore use the displayed name.

## Verification

- `manage.py check`: no issues; `makemigrations --check --dry-run`: no missing migrations.
- 58 tests passed across `test_module_branding.py`, `test_platform.py`, `test_reference_navigation.py` and `test_i18n.py`.
- Final confirmation check: 17 tests passed when rerunning `test_module_branding.py` and `test_platform.py`, including three new English-label cases. Restore/uninstall accept the current French name or its translation for the acting user's language; an unrelated name and a stale publisher name are rejected. `manage.py check` passed again after this adjustment.
- The signed-package test installs a valid package with the legacy name and verifies the current stored name while retaining the legacy signed manifest name. Backup/restore and uninstall tests use the new confirmation labels.
- All four new migrations applied successfully to the isolated Amour Mezam demo. Comparing its pre-migration copy with the migrated database showed identical installed-module IDs/codes/manifest JSON and unchanged record counts: 11 installed modules, 5 module catalogs, 778 profile-function grants, 79 profile-module grants, 60 tickets, 22 payslips and 18 accounting import batches.
- Browser: switched through all five modules; checked their sidebar labels and landing pages, module cards/switcher in French and English, document-template module options, accounting import-source options, and HTML-layout module labels. No operational forms were submitted. Language was returned to French.
- The manuals' sources and six PDFs were updated to edition 1.1. Existing screenshots may retain earlier labels; the manuals index explains that distinction.

[French module cards](modules-fr.png) · [English cards and module switcher](modules-en.png)

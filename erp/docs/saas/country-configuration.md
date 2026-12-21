# Cameroon country configuration

Pack: `CM-2026-12-21.1`. Source: `apps.tenancy.countries.cameroon`.

The provisioning service calls `apply_country(company, "CM", initial=True)`
once in the company's database context. This sets XAF, Africa/Douala,
fr-FR, DD/MM/YYYY, +237 and nine national digits, and creates the local currency.
It creates no employees, customers, funds or posted transactions.

Use `initial=False` for an existing company: regional values and historical
payroll remain unchanged. Repeating an already applied pack preserves company
choices. The applied version and source defaults are retained on CompanySettings.
Unsupported country packs are rejected rather than replaced with Cameroon.

Company administrators can edit the calling code and national digit count in
company regional settings. Explicit international contacts remain supported.
National contact input is normalized on new entry or modification; correcting
an old employee/branch name does not rewrite an unchanged historical number.
Import preview and execution apply the same contact rules. Ticket/customer and
courier registration validate before committing business effects.

Examples: `690 00 00 01` becomes `+237690000001`; `222-12-34-56` becomes
`+237222123456`; `+33 1 23 45 67 89` remains `+33123456789`.

The pack does not certify current tax, payroll or collective-agreement values.
Its `statutory_review` status is `REQUIRED`. Review the installed HR references
with the responsible HR/accounting officer before first payroll. New country-mode
HR seeding omits a driver rotation and a mutual scheme. Existing company history
and legacy standalone seed behavior remain intact.

Numbering references: [ITU Cameroon numbering plan](https://www.itu.int/dms_pub/itu-t/oth/02/02/T02020000240001PDFE.pdf)
and [ART national numbering plan](https://www.art.cm/fr/content/plan-national-de-num%C3%A9rotation-0).

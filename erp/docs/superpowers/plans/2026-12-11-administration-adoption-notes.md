# Administration reference adoption: A05–A07

## Implemented decisions

- **A05 — combine:** local global-operator institution console at `/plateforme/institutions/` provides list, create and edit. Provisioning is atomic and creates Company, CompanySettings, local XAF currency/rate, headquarters, initial company administrator and the existing system ADMIN module. No business module, signed licence or tenant database is created. The initial password must be changed on first login; no notification is sent. Company activation affects fresh logins and existing sessions. An operator cannot disable their own home institution, preventing accidental console lockout.
- **A06 — adopt commercial data, retain signed access authority:** `/plateforme/offres/` provides actual package creation/editing with monthly/yearly prices and currency, user/agency contractual limits, contractual API access and availability. An institution may be associated with a package. These fields never mutate InstalledModule licence material, issue licences, grant privileges or enable API access. Signed licences and existing licence limit checks remain authoritative.
- **A07 — adopt:** CompanySettings and both institution and company-settings forms expose slogan, legal form, CNPS number, VAT number and postal code. Company-settings edits use existing version history; console identity edits also record a settings version and audit event. New metadata defaults blank, preserving old installations.

## Global authority and operator setup

Ordinary company `is_superuser` is scoped to its company. It does not grant the console. `PlatformOperatorGrant` is an explicit, instance-local OneToOne record; it is explicitly excluded from the actual synchronization membership deny-list, imports and user editing. The central commercial package/profile models are also excluded from tenant synchronization. `User.is_platform_operator` is a read-only property backed by that record, so a synchronized user payload cannot assign global authority.

After migrations, an authorized deployment administrator can opt in an existing active account:

```
python manage.py platform_operator USERNAME --grant
python manage.py platform_operator USERNAME --revoke
```

The local grant is bound to a fingerprint of the company, username, email and current password hash. Tenant or synchronized credential changes invalidate global authority; so resetting an operator password cannot let a company administrator take over the console. Tenant user-management services protect granted operator identities from edits/resets by non-operators. Verified self-service password changes preserve an already-valid grant; other credential changes or public password resets require explicit CLI regrant after the deployment administrator verifies the account. Blank grants upgraded from the initial schema also require CLI regrant.

The command records security audit events. No account receives the grant automatically, including existing company superusers. The operator's company must remain active. If another operator disables that institution, recovery is performed by an operator in another active institution; local deployment database administration remains available for exceptional recovery.

Root integration: operator-conditional navigation to `plateforme:institutions` and `plateforme:packages`. Routes are already included through existing `apps.plateforme.urls`; no global URL change is required. Do not add grants to profile privilege trees or tenant module manifests.

## Source-verified candidates and choices

Reference root inspected read-only: `/Users/zealot/Desktop/brainstore/new_erp/ERP-master`.

- `backend/apps/system_config/models/company.py`: Company identity fields and Subscription with plan, billing cycle, lifecycle/dates. `services/company_services.py` creates trial subscriptions and changes plans; `views.py` exposes subscription history. Reference `core/license_middleware.py` explicitly identifies a database licence row without a signature as authority. **Choice:** keep current signed module licensing and its expiry/read-only behavior; package assignment stores a commercial relationship only. Do not import the reference's unsigned subscription/licence enforcement as a competing entitlement authority. Recurring invoicing/payment collection is not implemented or advertised.
- `backend/apps/system_config/models/plan.py`: verified monthly/yearly prices, user/agency limits and `has_api_access`; adopted as explicit commercial fields. Reference plan fields also advertise SSO/reporting switches without establishing those product implementations here; they are not represented as working capabilities.
- `backend/apps/system_config/models/parameter.py`, `selectors/parameter_selectors.py`, `services/parameter_services.py`, `views.py`: verified FeatureFlag CRUD/toggle/set and a cached `is_enabled` selector. A backend search found only the selector's definition and no feature consumers. **Choice:** retain current explicit installed-module status, signed licensing and privileges; do not add disconnected toggles or substitute them for access checks.
- Reference Angular `features/pages/super-admin/domain/domain.component.ts` and `subscriptions/subscriptions.component.ts` both use `DataService.getSubscription()`. In `core/service/data/data.service.ts:921`, this method reads the static fixture `assets/JSON/subscription.json`, establishing that these displayed pages are sample-data views rather than live domain/subscription consoles. The backend subscription model/history noted above exists independently. No tenant-domain model, tenant domain resolver or domain management endpoint exists in reference `system_config`. Domain mentions inspected in backend deployment settings concern allowed hosts/CSRF. **Choice:** keep deployment-owned host/CSRF configuration; no pretend tenant-domain provisioning UI.

## Validation

Meaningful tests in `apps/plateforme/tests/test_institution_console.py` cover denied company-superuser access, persistent package prices/limits and unchanged licence material, actual institution creation/editing and versioning, atomic rejection of duplicate administrator identity, legal metadata fields, CLI grant/revoke, blocked inactive-company authentication/sessions, synchronized payload non-escalation, and own-institution deactivation guard. Tests run on isolated in-memory SQLite; no real licence, business database provisioning or external notification is performed.

Latest verification: focused console tests **14 passed**; final core + IAM + plateforme + sync regression **78 passed, 1 skipped** in 166.46 seconds (`--nomigrations`, isolated in-memory SQLite). Skip: independent PostgreSQL connection contention check in `test_background_jobs.py`. Django system check, core/plateforme migration drift and tracked-file whitespace checks passed. Root owns the full-project suite and browser integration checks.

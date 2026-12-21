# SaaS Company Isolation, Agency Deployment and Installer Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans inline, task by task; one fresh whole-branch review at the end. Preserve this run's ledger across compaction.

**Goal:** Deliver company-prefixed SaaS with separate databases and Cameroon onboarding, locally installable paired agencies, reliable synchronization and a Windows installer build/release pipeline.

**Architecture:** A central control database manages tenants; each customer has a physical database and private storage. Explicit request/task-local routing, transactions and cookies protect boundaries. Agency nodes have their own database, constrained authority, scoped pairing/bootstrap/files and durable synchronization; Windows packaging bundles the tested runtime.

**Tech Stack:** Existing Django/Python, PostgreSQL production and multi-database SQLite test rig, HTML/JavaScript, established cryptography/authentication libraries, Waitress/PyInstaller/NSIS on Windows CI.

**Spec:** `docs/superpowers/specs/2026-12-21-saas-company-isolation-design.md` and `docs/superpowers/specs/2026-12-21-agency-offline-installation-design.md`, plus the user's explicit21 December instruction to start through the installer. Use the discussed PyInstaller/NSIS native-Windows build approach. Treat previous draft labels as approved to implement by that instruction; ledger unresolved policy choices rather than pause.

## Global Constraints

- One General Administrator, exactly one designated active Company Administrator per company, normal users retain module/function/action/branch rights.
- Company login, reset/invitation, MFA, AJAX, document, download, redirect and sync paths retain `/<company-slug>/`; platform console uses `/platform/`.
- One physical production PostgreSQL database per company; no customer operational rows in control database and no cross-database foreign keys.
- Cameroon (`CM`) selected by default; `+237`, nine regular national digits, XAF, Africa/Douala, French initial/English selectable. Version/reference data must not masquerade as legally validated current tax rates.
- Protect posted financial originals, verified provider evidence, local outbox/drafts/audit and exactly-once source effects.
- One local server per agency; staff use LAN browsers. Pairing must bootstrap an empty install, not assume a Company row already exists.
- No credentials, real data, private issuer keys, shared default passwords or developer test settings in installers/releases.
- Existing shared databases/demos and unrelated working edits are untouched; migration first produces a dry-run/reconciliation report, cutover remains an explicitly reviewed external action.
- Commit and push tested significant checkpoints on `codex/saas-agency-installer-20261221`.
- General Administrator enters business area through an intentional time-bounded audited support session (recommended policy adopted on execution authorization unless corrected).
- Do not claim unsigned/unbuilt installer, Windows behavior, live provider acceptance, PostgreSQL contention or hardware/network measurements passed without actual evidence.

## Review Focus

- Mixed concurrent tenant requests, reused model instances, delayed callbacks, streaming responses and worker context must never select another tenant or unprotected transaction connection (Tasks1–2,6).
- Confused company URL/code/UUID, changed owner and copied/expired support/pairing/invite proof must not grant platform or foreign-company authority (Tasks4–5,9–10).
- Export/restore/migration, missing FK/media and pending offline records must preserve original evidence and report incomplete data honestly (Tasks6–8,10–11).
- Independent agency/online writers, clock skew, replayed batch/file/payment and interrupted bootstrap/update must not double-charge, oversell silently or acknowledge lost work (Tasks10–13).
- Native Windows clean install/reboot/upgrade/uninstall, existing services and offline runtime assets must remain usable without developer paths or destroying local unsynced data (Tasks13–16).

## Files and boundaries

New `erp/apps/tenancy/`: context/router/database transactions, central tenant/provisioning/invitation/support metadata, central views/services, country packs, tenant storage/export/migration. New `erp/apps/agency/`: installation/pair/bootstrap/file transfer, local setup/status/service loop/update. Existing app services use the tenant-aware transaction/connection helper; existing standalone mode stays compatible. New `erp/packaging/windows/` owns frozen runtime and NSIS scripts; root `.github/workflows/` owns actual CI. Tests live beside those two apps and packaging helpers; manuals/QA revisions live in `erp/docs/`.

### Task 1: Explicit database context, router and transactional safety

**Files:** create `erp/apps/tenancy/{apps,context,router,db}.py`, `models.py`, `migrations/0001_initial.py`, `tests/test_database_context.py`, `tests/test_database_transactions.py`; modify `config/settings/base.py`, `apps/core/context.py` and the67 service/model files importing transaction/direct connection.
**Interfaces:** immutable `TenantScope(tenant_id,slug,database,mode)`; `tenant_scope(scope)`/`current_scope()`/`database_alias()`; `TenantRouter`; transaction-compatible `atomic(using=None,savepoint=True,durable=False)`, `on_commit(func,using=None,robust=False)`, `connection` proxy. Tenant central metadata always uses control alias `default`; tenant ORM cannot fall back to it in SaaS mode.
- [ ] Write failures for reset/nesting/async context, A/B routing, old-A-object save while in B, default business access denied, actual tenant rollback/on-commit, standalone compatibility.
```python
def test_failed_tenant_write_rolls_back_tenant_not_control(tenant_a):
    with tenant_scope(tenant_a):
        with pytest.raises(RuntimeError):
            with db.atomic():
                Company.objects.create(code='ROLLBACK')
                raise RuntimeError('abort')
        assert not Company.objects.filter(code='ROLLBACK').exists()
```
- [ ] Run new test files `--no-migrations -p no:cacheprovider -q`; expected RED missing tenancy API. Implement explicit route/connection/atomic consistency and migrate existing runtime imports, leaving historical migrations unchanged.
- [ ] Run same focused files and IAM/accounting/sync regression selection; expected PASS. `makemigrations --check --dry-run` expected no drift. Commit/push.

### Task 2: Company-prefixed requests, isolated sessions and navigation

**Files:** `tenancy/{middleware,urls,views,cookies,cache}.py`, `tests/test_tenant_requests.py`; modify `config/{urls.py,settings/base.py}`, `ui/static/ui/ui.js`, `core/middleware.py`, `iam/middleware.py`, context processors and root-relative notification/template/JS paths.
**Interfaces:** tenant resolution happens before sessions/auth; trusted `register_database(tenant)` returns alias; request has scope and local path; Django reverse/script prefix remains company-specific. Control routes expose only platform/auth support; standalone routes remain separate.
- [ ] RED tests: A/B same-username login cookies do not collide; unknown/inactive slug has no default DB fallback; reverse/login/reset/AJAX/notification/download stay prefixed; exception/stream cleanup restores context.
- [ ] Implement tenant middleware and isolated session/CSRF/cache keys without mutating global settings per request. Replace hardcoded business-root URLs via generated route/context data.
- [ ] Run `tenancy/tests/test_tenant_requests.py` plus existing IAM/UI tests; PASS then commit/push.

### Task 3: Versioned Cameroon setup and telephone consistency

**Files:** `tenancy/countries/{__init__,cameroon}.py`, `tenancy/phones.py`, `tests/test_country_defaults.py`; core settings/forms, common CRUD form hooks, contacts/HR/ticket/courier/import validators, module seed entrypoints.
**Interfaces:** `country_profile('CM')`, `apply_country(company,'CM',actor,initial=False)` and `normalize_phone(value,country='CM')`. Store applied version and overrides; install only selected legitimate module references, no demo employees/funds.
- [ ] RED: national formatted9-digit→`+237...`; valid fixed line accepted;8/10-digit regular national rejected; explicit foreign contact preserved; Cameroon populates XAF/Douala/FR+EN/defaults once; rerun preserves custom values and historic payroll.
- [ ] Implement country preview/versioning and consistent validators. Keep sector/company choices distinct, unsupported country pack unavailable, old statutory seed review status explicit.
- [ ] Run country/core/HR form/import tests; PASS and commit/push.

### Task 4: General Administrator provisioning and company-owner handover

**Files:** `tenancy/{provisioning,ownership,invitations,forms,control_views}.py`, templates, management `saas_init`/`saas_worker`, central migrations and `tests/test_provisioning.py`/`test_handover.py`; existing institution console routes adapt in SaaS.
**Interfaces:** `provision_company(actor,data,request_key) -> ProvisioningJob`; `run_provisioning(job)` phases; `issue_owner_invite(tenant,actor)`/`accept_owner_invite(token,password)`; one active platform owner and one local designated company owner with atomic transfer.
- [ ] RED: only General Administrator creates; separate SQLite databases/production config contain distinct company rows; repeated/interrupted request one tenant/owner; URL reserved/duplicate rejected; one-use/expired invite denied; no shared default password; tenant actor cannot assign global authority.
- [ ] Implement durable staged database/schema/country/user creation, PostgreSQL least-authority worker and local SQLite equivalent; readiness only after validation. Existing licence issuance/verifiers retained.
- [ ] Run provisioning/handover plus institution/MFA tests and one migration-enabled case; PASS, commit/push.

### Task 5: Company administration and explicit support access

**Files:** `tenancy/support.py`, ownership guards and central/company templates, `tests/test_owner_support.py`; IAM forms/services, platform grants, privilege invalidation.
**Interfaces:** `open_support_session(actor,tenant,reason,expires_minutes=30)` and local audited authorization context; company administrator cannot create platform rights. Ownership transfer invalidates former privileged sessions.
- [ ] RED: normal role cannot promote self; second owner refused; replacement retains exactly one; expired/replayed/foreign support entry denied; support action attributed to real actor and visibly marked.
- [ ] Implement scoped role labels and support flow using established session/signing libraries; no silent employee impersonation. PASS focused ownership/MFA/RBAC tests, commit/push.

### Task 6: Private tenant files, backups and worker context

**Files:** `tenancy/{storage,media,workers}.py`, `tests/test_storage_scope.py`; core/UI attachment views, direct MEDIA/BACKUP/LOG_ROOT consumers, platform/sync worker and management entrypoints.
**Interfaces:** `media_root()`/`backup_root()`/`log_root()` and storage resolving current tenant; `for_each_tenant(handler)` enters explicit scope; file responses enforce object/role/branch authority.
- [ ] RED: same relative filename in A/B stores different bytes; cannot download foreign/private HR file; streaming response reads correct root after middleware returns; job callback/claim stays in originating DB; no missing-scope command writes control data.
- [ ] Implement per-tenant storage + explicit protected file rules, deny unknown file ownership, update raw connections and commands. Run storage/attachment/backup/sync tests; PASS, commit/push.

### Task 7: Full-company native database and file export

**Files:** `tenancy/{exports,restore_verify}.py`, owner/control export UI/commands, `tests/test_company_export.py`.
**Interfaces:** `export_company(tenant,actor) -> ExportJob`; native consistent dump/SQLite backup plus media/checksum/schema/country manifest; `verify_company_export(path,destination)` never restores over live data.
- [ ] RED: A export includes users/audit/attachments/posted evidence but no B/platform keys; denied actor/wrong tenant blocked; repeated job idempotent; cloud snapshot explicitly marks disconnected/pending branch completeness; clean restore IDs/bytes/balances match.
- [ ] Implement native PG dump using protected credentials and SQLite backup API; private authorized artifact download and key-recovery instructions. PASS export tests with actual SQLite restore and PG job where available; commit/push.

### Task 8: Existing-company inventory, migration dry run and cutover tooling

**Files:** `tenancy/migration.py`, commands `saas_inventory`, `saas_migrate_company`, `tests/test_company_migration.py`, migration runbook.
**Interfaces:** `inventory_company(source_alias,company_id)`; `migrate_company(...,dry_run=True)` explicit target and evidence; source remains unchanged, unknown ownership blocks activation.
- [ ] RED: preserve UUID/FK/M2M/file/audit/posted/provider/outbox/draft identity; foreign company excluded; unknown owner requires review; duplicate run safe; source checksum unchanged; no unapproved live cutover.
- [ ] Implement controlled copy/verification in isolated destination with reports and explicit activation; no generic destructive live restore. PASS migration roundtrip and source-protection tests; commit/push.

### Task 9: Company-approved agency pairing

**Files:** `agency/{apps,models,pairing,forms,views,urls}.py`, migrations/templates, `tests/test_pairing.py`; company installation management.
**Interfaces:** `issue_pairing(company,branch,actor,expires_minutes=15)`; `redeem_pairing(company_url,code,node_identity)` returns scoped device enrollment once; device management/revoke/rotate.
- [ ] RED: wrong/expired/used code, foreign company URL/branch/schema, unauthorized cashier and duplicated active branch writer denied; raw credentials never re-displayed/logged/exported. Approved code gives one scoped node, not platform authority.
- [ ] Implement hashed one-use proof and scoped existing SyncPeer provisioning; PASS pairing/peer tests and migration-enabled case, commit/push.

### Task 10: Bootstrap a truly empty agency plus scoped file transfer

**Files:** `agency/{bootstrap,files,enrollment}.py`, endpoints, `tests/test_bootstrap.py`; sync snapshot/export policies.
**Interfaces:** `prepare_bootstrap(peer)` snapshot watermark plus bounded pages/dependencies; `install_bootstrap(package,local_target)` verifies identity and stages atomically before READY; explicit authenticated content transfer.
- [ ] RED: no local Company required; assigned users/config/files arrive, foreign payroll/credentials do not; missing FKs/media block readiness; failure/catchup/replay preserves watermark/outbox; wrong install identity refused.
- [ ] Implement dependency-complete authorized snapshot, safe non-login actor metadata, resumable scoped file bytes, staged ready flag and after-snapshot catchup. PASS branch bootstrap/files/privacy tests, commit/push.

### Task 11: Durable sync loop and useful status

**Files:** `agency/{sync_loop,status}.py`, worker command/UI, `tests/test_sync_recovery.py`; existing `sync/services.py` and clients.
**Interfaces:** `sync_cycle(company)` bounded push/pull/files; worker survives retries and persists acknowledgements; UI pending records/files and last known reference refresh distinguish states.
- [ ] RED: lost response/reconnect twice does not duplicate source effects; cursor never skips failed/conflicted work; required file missing not marked complete; revoked/schema mismatch visible; A device cannot reach B DB.
- [ ] Implement configurable30–60s connected retry with backoff, leases and explicit context; no capture-loss false success. PASS record/file/cursor/retry tests and50 synthetic sales roundtrip; commit/push.

### Task 12: Agency business authority and collision-free references

**Files:** `agency/authority.py`, tests `test_offline_authority.py`; ticket/online booking, stock, refund/credit and numbering services.
**Interfaces:** local agency owns assigned trip/warehouse authority; cloud cannot confirm unavailable branch capacity without allocation; normal references include agency namespace; central/provider administration remains online-authoritative.
- [ ] RED: two LAN cashiers one final seat/available funds; disconnected separate nodes cannot silently sell same allocation; cloud reservation pending without owner ACK; stock attempts retained; paid/refund/global-credit effects cannot bypass origin/online authority; same numeric sequence different branches unambiguous.
- [ ] Implement explicit capability/ownership gates and transfer/reconciliation policy, preserving original business semantics. PASS authority/concurrency/idempotency tests; commit/push.

### Task 13: Agency setup, service lifecycle, backup and upgrade runtime

**Files:** `agency/{setup,runtime,health,updates}.py`, setup/status templates, `config/settings/agency.py`, commands, `tests/test_runtime.py`, operating guide.
**Interfaces:** installer entrypoint `python -m apps.agency.runtime` with modes web/sync/backup/health/setup; protected instance data root; readiness/state; explicit update backup/migration/fencing.
- [ ] RED: unpaired install opens setup only; setup loopback/local operator protection; boot/restart resumes queues; incompatible update preserves DB; no app replacement deletes media/keys; clone/replacement cannot create two writers.
- [ ] Implement production Waitress service, service/scheduler lifecycle, local health/tray/shortcut targets and scoped persistent configuration; full payload assets offline, logs no secrets. PASS portable runtime integration, commit/push.

### Task 14: Native Windows installer and reproducible release build

**Files:** `erp/packaging/windows/{agency.spec,installer.nsi,service.py,build.ps1}`, locked production requirements, packaging tests; root `.github/workflows/build-agency-windows.yml`.
**Interfaces:** release produces `BrainStore-Agency-Setup-<version>-win64.exe`, manifest/checksums and optional print connector, using approved source/runtime/PG binaries; no company data. Program Files code is separate from ProgramData data.
- [ ] RED package validator catches bundledvar/db/.env/private keys/test credentials, missing migrations/templates/assets/runtime/PG/service entries, bad installer path quoting and data-deleting uninstall.
- [ ] Implement PyInstaller one-folder + NSIS native Windows CI, checksummed official dependency downloads, privileged setup only and least-privilege app/DB services; protected signing secrets optional, unsigned internal test build explicitly named.
- [ ] Run portable package checks; dispatch authorized Windows workflow and collect actual build/install/reboot/upgrade/repair/uninstall evidence on Windows. A source script/ZIP is not reported as a tested Windows installer. Commit/push checkpoints and actual artifact reference.

### Task 15: All-module SaaS/agency journeys and QA/documentation

**Files:** multi-database journey tests, `erp/docs/saas-*`, model-field reference generators, QA handoff and install/operator manuals.
**Interfaces:** company creation→handover→five-module role use→agency initial pairing→offline50-source replay→company export/restore; configuration/history/file/accounting oracles.
- [ ] Run two companies with same login names, separate roles and real company URLs, complete module journeys; verify country defaults and live prefix/media endpoints in browser.
- [ ] Extend QA cases for tenants/cookies/admin/phone/provision/export/bootstrap/Windows install; update fields and bilingual end-user procedures for new behavior; validate all links/CSV statuses.
- [ ] Run full suite and migration checks, PostgreSQL/Windows tasks where supported; record measured/unrun distinctions honestly, commit/push.

### Task 16: One independent whole-branch review and final release evidence

**Files:** final review/evidence, implementation decisions and deployment handoff.
- [ ] Dispatch one read-only reviewer against `d320cda..HEAD` with both specs, this plan/Review Focus and ledger rulings. No implementer/per-task agents.
- [ ] Re-grade findings; one serious-fix pass, each reproduction RED→GREEN, then fresh complete suite. Retain unresolved external signing/provider/hardware gates explicitly; no untested installer claim.
- [ ] Commit/push all substantial checkpoints and artifacts; retain feature branch/managed worktree for user testing, no merge or live cutover without explicit authorization. Final report points to app preview, installer download/build evidence, QA and remaining concrete blockers.

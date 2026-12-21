# Agency installation, initial pairing and offline synchronization

21 December 2026 · Proposed solution; installer/pairing workflow not implemented yet

## User requirement

The SaaS platform must also run locally at agencies. Employees continue permitted work without internet; when connectivity returns, local changes synchronize with that company's online database. Installation and the first connection must be practical for an agency, not a collection of developer commands.

This extends the SaaS design. It does not replace the proposed separate online database for each company.

## 1. Recommended topology

One designated local server per agency runs the same application in Agency mode, its own local database, local file storage, a production web service and an automatic synchronization worker. Staff use ordinary browsers on that server or other PCs/phones connected to the agency LAN. They do not each need an independently writable database.

```mermaid
flowchart LR
    DPC[Douala staff PCs and phones] --> D[Douala local server and database]
    BPC[Bamenda staff PCs and phones] --> B[Bamenda local server and database]
    D <-->|HTTPS when connected| A[Amour Mezam online company service]
    B <-->|HTTPS when connected| A
    A --> ADB[(Amour Mezam cloud database)]
    M[MOGHAMO online company service] --> MDB[(MOGHAMO cloud database)]
```

The platform database registers companies; it is not the replication destination for customer sales. Douala pairs with Amour Mezam and its Douala branch UUID, never with MOGHAMO or a database name typed by a cashier.

Recommend PostgreSQL on multiuser branch servers as well as online, subject to representative-device qualification. Existing SQLite development support remains useful for isolated/single-user test rigs; it must not be assumed to satisfy concurrent agency workloads. The earlier company simulation observed SQLite write contention.

Staff use the same local shortcut/address during both connected and disconnected work; they do not switch to the public cloud URL whenever the internet returns. The LAN/router and local server must remain powered. Static assets, required document templates and file bytes must be present locally; essential screens cannot depend on an external CDN.

One local server reduces disconnected multiwriter conflicts within an agency. A backup machine is a protected standby, not a second independently active writer using a cloned node identity. Failover fences the old writer and preserves its pending queue before a new primary starts.

## 2. What the agency installs

Propose a Windows-first `BrainStore-Agency-Setup.exe`, with an equivalent supported Linux appliance/package for managed branch hardware. These are deliverables to build, not files currently supplied.

The installer bundles compatible application code, static assets and dependencies. It installs/configures the local database, private company file store, production application service, synchronization worker, backup/health functions, startup-on-boot and an **Open Agency App** shortcut. Staff should not install Python, run migrations, edit environment variables or keep a terminal window open.

Only the designated agency server needs the server installation. Other LAN devices open the URL displayed by the setup wizard. A production LAN deployment uses a configured local hostname/HTTPS trust arrangement; it must not silently depend on the cloud or on a mismatched self-signed certificate. The public cloud connection always uses verified HTTPS. Local services are restricted to the intended LAN, not exposed through router port forwarding.

The installer has separate application and data directories. Upgrading application files cannot overwrite the database, pending changes, keys or uploaded documents. It checks storage, service/port conflicts, backup configuration and supported runtime versions before activation.

Django's development `runserver` is unsuitable for a real deployment; the packaged service must use a supported production server. See [Django deployment guidance](https://docs.djangoproject.com/en/6.0/howto/deployment/).

## 3. Normal first-installation workflow

### Online preparation by the Company Administrator

1. Sign in at `https://domain/amour-mezam/`.
2. Create/select the Douala agency. Assign staff, roles, the local cash desks, warehouses, routes/trips and modules it may use. A country pack supplies Cameroon defaults; it does not fabricate the company's employees, routes, opening stock or cash.
3. Open the proposed **Agencies → Local installations → Add installation** action.
4. Choose Douala and a device name. Review the authorized offline data/functions and access-window policy.
5. Generate a short-lived, one-use activation code (proposed default: 15 minutes) and download the supported installer. This action requires an explicit company provisioning grant; an ordinary cashier cannot register a replica.

### On the agency server

6. Run the installer with the necessary local operating-system installation rights. Choose **Connect to an existing company**.
7. Enter the company address (`https://domain/amour-mezam/`) and activation code. The wizard may show a QR alternative to avoid typing errors.
8. The installer displays the verified company and agency name for confirmation. The server binds a new unique installation/node ID to the immutable company UUID and agency UUID; the code is consumed and exchanged for a scoped, expiring device credential stored privately.
9. Check schema/application compatibility, download a consistent authorized bootstrap snapshot plus required files and dependencies, and verify record/file integrity. Track a snapshot watermark and catch up subsequent changes so writes made during initialization are not lost.
10. Report **Ready for offline work** only after required records, files, local login and role checks succeed. A failed/interrupted bootstrap resumes or safely restarts staging; it must not expose a half-initialized business database.
11. Authorized agency staff sign in using the prepared account workflow and complete any required local MFA enrollment. Verify one test transaction, print, reconnect and cloud reconciliation before declaring the agency operational.

The bootstrap contains only the agency's permitted records, assigned users and necessary company reference data. It is not a full-company database export. Remote audit actors/dependencies must be represented without copying unnecessary login-capable accounts or platform/company secrets. Company Administrator credentials and payroll from other agencies are not distributed merely to satisfy a foreign key.

The existing console `sync_peer` provisioning and `bootstrap_from_master` commands provide parts of the technical foundation. The current bootstrap command expects a Company row already to exist; the new enrollment/bootstrap service must initialize verified company identity before invoking ordinary company-scoped synchronization. It cannot simply wrap today's command and pretend that first-use setup is solved.

## 4. If the agency cannot get internet during installation

Prefer either:

- Prepare and pair the actual branch server at headquarters while connected, complete its first download, then deliver it to the agency; or
- Temporarily connect the agency server through an approved hotspot for pairing and initial synchronization.

For permanently difficult sites, provide a separate offline enrollment workflow: the installer exports a registration request for that installation; an authorized administrator approves it online and produces an encrypted, installation-bound bootstrap package for protected transfer. Importing it must validate company/branch/installation/version and permitted offline access. Duplicate activation/clone handling must be reconciled at first contact. Do not claim that a generic copied ZIP or reusable shared token safely enrolls any unknown machine.

A never-connected, unprepared installation cannot invent the correct current employees, stock, roles or company authorization. Offline bootstrap must be prepared through an authorized channel before it can do business.

## 5. Daily synchronization

- Each accepted local transaction is committed to the local database together with durable change/outbox evidence. The user sees that it is saved locally even when internet is absent.
- A background service automatically attempts synchronization, proposed every 30–60 seconds while connected. The interval is configurable and is not a performance guarantee. A **Synchronize now** action remains available to authorized staff.
- The worker authenticates to `https://domain/amour-mezam/api/v1/sync/...`; tenant resolution and device scope agree before any read/write. It sends bounded batches and needed files, receives per-batch acknowledgements and pulls authorized updates from the company cloud database.
- Stable source UUIDs, event/node identity and idempotent application ensure that retrying after a lost response does not replay a sale, receipt or stock movement as a new business operation.
- Advance the appropriate cursor/acknowledgement only after successful transactional application. Retain failed/conflicting work with actionable status; do not mark an interrupted batch synced because a request was sent.
- Upload protected attachments through an explicit scoped, resumable file channel. Track missing/pending file bytes separately from record metadata. A stored path alone is not a successfully synchronized document.
- Backoff/retry follows network failure without freezing normal permitted local cash operations. Schema/credential/scope errors remain visible and are not retried as though they were ordinary network loss.

The operator screen should show connection state, last successful exchange, last reference/stock refresh, pending records, pending files, unresolved payments/conflicts, job progress and a bounded plain-language error. Online records must distinguish a last-known branch status from a current heartbeat; the cloud cannot know unreported offline changes exactly.

## 6. Authority and disconnected-work rules

| Data/action | Proposed authority and offline policy |
|---|---|
| Company identity, ownership, global roles, country pack and module availability | Managed online by the authorized administrator; agencies download approved versions. Branch staff cannot create platform authority offline. |
| Agency cash sales, local till activity, assigned physical stock and prepared deliveries | Saved locally under local role/branch rules, then uploaded. Required source/dependency data must already be present. |
| Corporate payroll approval/payment, cross-company or global administration | Online/central by default. Any additional offline financial authority requires a deliberate, tested policy; it is not inferred from installing the full codebase. |
| Mobile Money confirmation/refund | Needs provider connectivity/verified status. Offline intent/pending state is never presented as a confirmed payment. Cash can continue under the branch policy. |
| Online seat sales for a branch-owned trip | The operating agency owns that trip's capacity. The cloud requests confirmation from its authority; while unreachable, an online request remains pending unless a separate preallocated seat quota authorizes confirmation. |
| Stock shared across disconnected writers | Partition by agency/warehouse or use explicit allocations. Conflicts retain both attempts and require reconciliation; never silently merge financial/stock decisions by latest timestamp. |
| Cash refunds and customer-credit exposure | Origin-authority/assigned budget or online approval is required where a global duplicate/refund/credit limit cannot safely be checked offline. |
| Newly arriving parcel absent from local data | Use an explicitly designed authorized offline manifest/transfer process or record a controlled pending reception. Do not fabricate a duplicate parcel/charge merely because it has not synchronized. |

Unrestricted simultaneous offline sales of the same final seat/unit at several disconnected databases cannot guarantee that neither oversells. Ownership/allocation or a held review workflow is required; a later synchronization button alone cannot fix that promise.

Human-readable references include an agency namespace (for example `DLA-2026-000123`) in addition to immutable UUIDs. Independent counters must not produce ambiguous company-wide receipt numbers after reconnect.

## 7. Offline authentication and device management

Only preprovisioned/last-authorized agency users can authenticate offline. Their local roles and permitted data remain restricted. Password/MFA handling uses the existing established authentication components with an explicit local-enrollment/recovery policy; do not distribute plaintext passwords or all cloud MFA factors to branch devices.

Define a company-approved offline authorization window, long enough for the required offline shift, with advance warning before expiry. Account disabling or device revocation cannot instantly remove data/access from a machine with no connection. Enforce refreshed policy on reconnection or at the configured local authorization expiry, and document custody/remote-data-removal limits.

The Company Administrator sees each installation's agency, version, last contact, last reported pending count and credential state; can revoke/rotate it; and can authorize a replacement. Reinstallation uses a controlled restore/replacement flow preserving pending data and fencing the old installation. It must not silently create a second writer using the same node identity.

Local backups include the database, outbox, attachments and per-installation recovery material. Keep a protected second copy according to the branch continuity procedure. Cloud recovery cannot recover a sale that was never uploaded and whose only local disk was lost.

## 8. Export completeness and deployment updates

A company cloud database export contains what reached that cloud database as of the snapshot. While an agency is disconnected, the portal must identify its last contact/status and cannot label the export a guaranteed complete worldwide company position.

For an assured complete company export: reconcile and synchronize all agencies, or include separately captured agency backups/pending records through a controlled consolidation procedure. Preserve the cutover/capture timestamps and unresolved conflicts. Do not export another company's database or device keys.

Versioned agency updates are delivered through approved packages, with backups, migration checks, a compatible central rollout and preservation of pending work. Do not replace the app during an active checkout. An incompatible schema stops unsafe sync with a clear upgrade instruction; no permissive shared-token/schema fallback is introduced.

## 9. Acceptance before release

1. A non-developer installs the packaged service without Python/terminal setup and pairs through a Company Administrator-approved one-use code.
2. Wrong/expired/used code, wrong company URL, copied device identity and interrupted setup cannot create unauthorized/half-initialized access.
3. Only assigned agency records/users and required dependencies arrive; no other-company/private-branch payroll, general platform authority or unneeded credentials.
4. Prepared users and several LAN terminals operate for an actual 8-hour WAN outage, record at least 50 cash sales, print receipts and retain local backups.
5. Reconnect twice; all 50 source IDs reach the correct company database once within the agreed 5-minute target after stable connectivity; stock/cash/files reconcile.
6. Demonstrate last-seat/unit allocation/conflict policy, pending provider status, unavailable parcel data and offline role-revocation limits honestly.
7. Fail/restart the worker and local server during saves/exchange; recover acknowledged work and determine interrupted checkout results before retrying.
8. Revoke/replace/upgrade a test installation without mixing company contexts, losing pending records or enabling duplicate writers.
9. Export/restore the company and inspect its explicit offline-agency completeness status.

## 10. Proposed implementation order

1. Complete company URL/database context and agency-specific synchronization endpoints.
2. Add online installation management, approval/pairing and scoped durable bootstrap.
3. Package Agency mode as an installer/service with local database/storage, startup, health and backup controls.
4. Add reliable record/file synchronization, explicit authority/conflict rules and understandable status UI.
5. Add offline enrollment/replacement/update tooling and run real multi-terminal, power/network, provider and export drills.

The existing replication engine is a starting point. A finished installer, pairing wizard, complete per-module bootstrap graph, protected file transfer and witnessed offline acceptance remain work to implement and verify.

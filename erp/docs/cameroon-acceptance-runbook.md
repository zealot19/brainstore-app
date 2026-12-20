# Cameroon operational acceptance runbook

20 December 2026 · Execution record, not a certificate.

The automated regression suite checks particular software behaviors. It does not establish eight-hour availability, five-minute synchronization, recovery objectives, real merchant readiness or legal compliance. Run these trials on approved representative hardware with isolated, clearly labelled test companies. Do not cut power or shape networks on the shared demonstration server.

## Read timings and double peak

1. Record phone/PC model, browser, server CPU/RAM/disk, dataset size, site topology and expected peak concurrent users. Agree what "twice peak" means before testing.
2. On an isolated router/OS network shaper, apply 1 Mbps downstream and 300 ms round-trip latency. Record loss/jitter and the tool/configuration. Do not apply settings to a production/shared adapter.
3. Log in normally, including MFA. Choose a read-only product-search route and an authenticated visible result marker. Keep the temporary session cookie in a local secret environment variable, `ERP_ACCEPTANCE_COOKIE`; never put it in a command argument, report or Git.
4. Run the bounded HTTP helper, adapting the route and marker to actual test data:

```sh
python3 erp/scripts/acceptance/read_benchmark.py \
  --base-url http://TEST-SERVER:8783 \
  --path '/commerce/catalogue/articles/?q=FILTRE' \
  --expected-text 'Filtre' --requests 100 --workers 1 \
  --output /private/tmp/cameroon-read-probe.json
```

The example path must be replaced if your deployment uses another search route. A redirect/login response fails the probe. Use at most 32 workers, and only raise concurrency on the approved test server. Repeat at the agreed twice-peak concurrency. The helper reports HTTP response timings and bytes, not screen-render latency or radio usage. Its optional `--latency-ms 300 --kbps 1000` approximates delay/read pacing per worker only and is **not** a substitute for real network shaping.

5. On the physical phone, measure 100 product searches from input to visible usable result. Record all observations, not just averages; assess the requirement of 95/100 below three seconds separately from HTTP timings. Record network-transfer bytes using the browser/router, and all checkout errors at twice peak. Remove temporary shaping afterward.

## Eight-hour branch and reconnection trial

1. Provision an actual branch-local server, LAN, backup power, printers and a scoped peer matching the central schema. Record peer/model/branch scope without tokens. Start with matching inventory, accounting totals and cash balances. Record `recovery_inventory` output at both approved test nodes.
2. Disconnect only that branch's WAN for eight hours. Keep its server/LAN powered. Use distinct manager and cashier accounts; sell at least 50 labelled cash transactions, issue receipts, make deliveries and exercise each participating module with realistic roles. Record every UUID/reference and expected stock/cash effect.
3. In an isolated branch test, interrupt a checkout connection after submission. Reload with the same cashier and desk, recover its result and retry the same reference. Verify one invoice, one stock effect, one receipt and one counter increment. Repeat with an interrupted server process; for abrupt power loss obtain the hardware owner's authorization first.
4. Reconnect WAN and start a timer. Interrupt reconnection once. Verify all 50 transactions reach central exactly once, queues drain, and records remain branch-scoped. Assess the five-minute target from measured times. Record unresolved stock conflicts rather than acknowledging them as success.
5. With only one unit available, attempt simultaneous isolated branch sales, then reconnect. Retain both attempt records, inspect the conflict evidence, physically reconcile stock and record an authorized decision with a reason. Confirm the rejected attempt never silently reduces stock after retry; other queued records must still replay normally.

### Compare branch and central evidence without replaying transactions

Export every scoped portability page from the paused source and central test nodes into separate protected directories. Preserve their manifests and verify the complete continuation chain; the comparison cannot infer missing pages. Then run:

```sh
python3 erp/scripts/acceptance/compare_branch_bundles.py \
  --source /private/tmp/branch-pages --target /private/tmp/central-pages \
  --sale-model business.document --min-sales 50 \
  --output /private/tmp/branch-comparison.json
```

Use `--sale-model ticketing.ticket` for the passenger-sale trial. The helper checks original record identities/field values and attachment digests from supplied pages, requires the selected minimum sales count, and reports missing/changed evidence without importing anything. Central-only extra records are allowed. If legitimate concurrent changes affect stock/reference rows, stop and reconcile the differences; do not relabel them a pass. Audit remains instance-local and requires the separate audit-continuity comparison. The helper does not establish complete page delivery, physical stock/cash, role usage, elapsed synchronization time or power-loss durability.

## Recovery, hardware, provider and human trials

- Configure scheduler/worker, fifteen-minute policy, encrypted native database/media/key backups, off-host storage and database-appropriate point-in-time recovery. A module archive does not establish an instance recovery point.
- Restore into an isolated replacement host. Compare pre/post inventory digests, audit continuity, open balances, payroll snapshots, queued work and attachments. Record actual loss window and time to usable service. Run quarterly and retain signed evidence. Never demonstrate by overwriting the shared demo.
- Print 100 representative receipts on each supported physical printer/connection, including a disconnect/retry. Check barcode/QR legibility, content, duplicates, paper layout and 80 mm variants. Test the actual power backup and shutdown/restart procedure.
- Use an approved merchant test contract and credentials kept outside Git. Test provider success, decline, timeout, duplicate submission, delayed confirmation, full refund and daily settlement matching. Do not infer live success from a simulated provider response. Orange remains disabled until its approved API contract is implemented and tested.
- Give three real users role-specific tasks and the current manuals. Observe without assistance; retain completion times, mistakes and corrections. Update the manuals where users stop.
- Obtain written local support/SLA coverage, hosting/data-transfer/privacy approvals, retention/erasure decisions, and a three-year XAF cost estimate covering equipment, connectivity, power, maintenance, merchant fees and restore support. A developer checklist is not those approvals.

## Evidence form (copy per trial)

```text
Trial ID / requirement IDs:
Date / witness / approving owner:
Environment and software commit:
Devices / network configuration / dataset / roles:
Expected result and acceptance threshold:
Start / end / outage / reconnect times:
Observed UUIDs and counts (no credentials):
Before / after stock, cash and accounting totals:
Measured p95 / successes / bytes / queue completion time:
Evidence paths and SHA-256 digests:
Unexpected results / open defects:
PASS / FAIL / NOT RUN (with reason):
Business-owner sign-off:
```

Keep personal data, session cookies, provider keys and recovery codes out of published evidence. Link redacted reports to protected originals under the organization's retention policy.

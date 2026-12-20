# Reconcile a replicated stock conflict

Version 1 — 19 December 2026

## Before you start

Use an individual account with **Administration → Replication → Read / Reconcile conflicts**, MFA and access to the affected branch. The new review right is added to the catalogue but is not automatically granted to employee profiles.

A stock update now carries its predecessor version. An update with an unknown/different predecessor is held for review. Existing immutable stock movements cannot be rewritten. Exact retries remain idempotent. A batch containing conflicting stock rolls back together with its paired stock movements; the branch keeps the queued work. Both known-schema stock attempts remain available as evidence.

## Review and decide

1. Open **Pilotis → Monitoring → Replication**.
2. Under **Stock reconciliation**, find the affected item/reference.
3. Choose **Download both attempts**. Restrict this evidence to the people doing reconciliation.
4. Check the physical stock and the source branch's unsent records. Reconcile sales, returns, payments and related supporting records. Complete any necessary source cancellation/refund and approved inventory correction through their normal workflows.
5. If the verified decision is to keep this installation's state and reject the quarantined stock attempts, enter **Reconciliation reason and references**. Include the inventory check and relevant source transaction references.
6. Check **Physical stock and supporting records reconciled**.
7. Choose **Keep local state and reject these stock attempts**.
8. Retry replication and verify stock quantities, sales and treasury totals at both sites.

**Result:** the rejection is explicit, authorized and audited. The original conflict and stock attempts remain. The same rejected stock attempts cannot apply on retry. Other transaction types in the retried batch still use their normal processing; this decision does not cancel/refund them. Do not make this decision until their business consequences are reconciled.

There is no automatic overwrite, stock merge or automatic remote-acceptance button. If the physical/source reconciliation requires a different accepted result, preserve both queues and backups and use a supervised correction plan. Never clear a queue, delete evidence or bootstrap over unresolved work to make a dashboard look current.

**If something goes wrong:** a failed audit rolls the rejection back. An out-of-scope branch cannot download/review the conflict. Bootstrap and pull cannot advance past an unresolved stock conflict. Resolve the actual discrepancy before retrying; timestamps alone do not decide which quantity is correct.

## Upgrade and operational limits

Upgrade central/branch code and database schemas together. Schema mismatch is rejected. Apply `sync.0003` and `sync.0004`; provision exact per-peer entity grants and dependencies. Merchant credentials/payment intent authority and worker leases are explicitly instance-local and never replica entities. Peers cannot label upstream treasury writes as provider-verified Mobile Money.

New batch/conflict records include company/branch ownership. Replication history, targets and cursors are company scoped; legacy records with unknown ownership remain retained but hidden instead of being assigned to a guessed tenant. A new company cursor must be established through a controlled scoped bootstrap, not copied from another company's old instance cursor:

```sh
python manage.py bootstrap_from_master --company COMPANY_CODE
```

Bootstrap is for a prepared new/disposable branch environment with the correct company UUID and scoped peer token. It is not a way to erase an existing branch's unsent work. Preserve old outboxes and reconcile legacy stock updates lacking predecessor metadata; they may need review. Confirm the complete reference/FK graph before enabling additional replicated modules. New rule schedules are master-owned configuration and require explicit readable graph provisioning.

The checks demonstrate conflict retention/rollback, idempotent replay/rejection, scope enforcement and schema/membership boundaries. They do not certify an eight-hour power/network outage or the five-minute backlog target on production hardware.

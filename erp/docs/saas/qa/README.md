# SaaS and agency acceptance supplement

Execution state: **NOT RUN**. This packet defines work; it contains no browser, provider, PostgreSQL or Windows execution evidence. Source inspection is not an acceptance pass. Run against the final integrated commit.

Use alongside [the existing full QA plan](../../qa-handoff/TEST-PLAN.md), [roles and synthetic fixtures](../../qa-handoff/ROLES-AND-DATA.md) and [all existing cases](../../qa-handoff/test-cases.csv). This supplement does not replace their field/function/document coverage.

Record commit/build SHA, OS, database engine/version, migrations, schema/app version, licence mode, company/branch/node UUIDs, locale/timezone, actors/roles, clock offsets, WAN/LAN conditions and provider sandbox before execution. Never record passwords, codes, tokens, employee data or private keys. Redact screenshots and logs.

Create two fresh isolated companies A/B with the same synthetic usernames and different UUIDs, plus HQ/Douala/Bamenda branches each. Enable all five modules with valid test entitlements. Use independent preparer, approver, viewer, cashier and no-rights users. Freeze approved opening cash, stock, seats and accounting/payroll calculation oracles. Repeat every company-specific case in A and B, both FR and EN; record each execution separately.

[Acceptance cases](cases.csv) contain exact test actions and expected results, not invented UI labels. For existing business screens follow the linked full QA procedures. UI manuals: [English](../en/agency-tasks.md), [français](../fr/agency-taches.md).

Copy a case row for each run and populate actual_result, status, evidence, executor and executed_at. Status vocabulary: NOT_RUN, PASS, FAIL, BLOCKED, NOT_APPLICABLE. PASS requires observed results and evidence; BLOCKED records a concrete missing environment or implementation dependency; NOT_APPLICABLE requires an approved scope reason. Preserve failed executions when adding retests. Relative evidence paths must resolve to sanitized captured artifacts; no evidence is supplied here.

Release requires all mandatory cases passing on their real target environments. Portable checks cannot certify Windows installation/reboot, PostgreSQL contention, an actual eight-hour outage, hardware printing or live provider acceptance. A cloud export cannot prove that disconnected local work is included.

## Delegation signer recovery ruling

The per-tenant agency delegation private signer is platform authorization material: exclude it from every company-owner export/recovery package and agency package. Owner field/backup key recovery is unchanged. Platform operators preserve signers in separate protected platform backups. Cloud restart must retain the same public key; restoration without that signer requires controlled re-enrollment preserving pending work, never automatic replacement of a node’s pinned key. See the [schema upgrade and signer custody procedure](../schema-upgrade.md). Cases K01/K02 below are definitions only, not execution evidence.

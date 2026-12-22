# Model reference follow-up (pending final schema)

No generated reference was modified. Run only after agency migrations and model interfaces stabilize.

| Source | Review semantic descriptions and generated relationships |
|---|---|
| apps/tenancy/models.py | Tenant database/private-root identity and country/status; PlatformAuthority singleton; durable ProvisioningJob; one-use OwnerInvitation; scoped expiring SupportSession; ExportJob completeness/artifact lifecycle; MigrationActivation reconciliation and cutover |
| apps/agency/models.py | AgencyInstallation company/branch/peer, versions, state, offline_hours, contact/pending counts and revocation; PairingCode digest, purpose, expiry/consumption, branch/entity scope and rotation target; add every bootstrap/runtime model introduced subsequently |
| apps/core/models.py and country configuration | Actual added country-profile version/override fields, tenant-owned Company/CompanySettings and branch identity; distinguish legal review from configured default |
| apps/sync/models.py | Peer enrollment/scoped authority and every changed queue/cursor/file/ack field; no credential examples |
| apps/iam/models.py | Changed ownership/privilege/session semantics and local-only authentication policy where represented in model fields |

Inspect final migration diff for additional fields, indexes, constraints and relations; do not assume this list exhausts future changes. Update `erp/docs/model-reference/source/descriptions.py`, then run from repository root:

```sh
erp/.venv/bin/python erp/docs/model-reference/source/extract.py
erp/.venv/bin/python erp/docs/model-reference/source/build.py
erp/.venv/bin/python erp/docs/model-reference/source/validate.py
```

Use the extraction environment configured by that tool, which blocks database connections. Review schema/manifest/relationships/usage and generated field pages; rerun the usage generator only as required by its documented interface. Check new apps are included by extraction and descriptions cover expiry, nullable timestamps, UUID ownership, protected relations, uniqueness and private fields. Update counts and verification only from actual outputs. Do not read business records to create examples or publish digest/credential values.

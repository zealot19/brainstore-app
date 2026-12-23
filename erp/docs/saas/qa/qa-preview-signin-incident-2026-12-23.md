# QA preview sign-in outage — 23 December 2026

Status: preview service configuration corrected; targeted HTTP authentication retest passed.

## Report and impact

QA reported HTTP 500 after submitting General Administration sign-in and on all
three company addresses. The General sign-in GET could still render. QA must keep
these original failed executions and append a dated retest; this incident report
does not convert any broader manual QA case into PASS.

The central QA preview is `http://127.0.0.1:8794/`. It is loopback-only. This
incident and correction concern that isolated preview, not a production deployment
or the original application/database.

## Root cause

The licence-feature restart used the obsolete initial-bootstrap preview launcher
in `/private/tmp/brainstore-saas-preview-20261221-nhgmmc3g/`. Its private
configuration points to an older SQLite control/company dataset. That dataset
contains only one READY company and lacks existing schema updates including
`tenancy_tenant.cache_epoch` and `iam_user.is_replica_reference`. The newer web
code therefore failed during company routing and authenticated user lookup.

The surviving QA worker (PID 57547 at investigation time) still used the correct,
subsequently upgraded QA dataset. Its control directory contained the three READY
companies `amour-mezam`, `moghamo-qa` and `qa-activation`, and its schemas already
had the required columns. This web/worker configuration mismatch caused the outage.
A GET-only login/static smoke check after restart had missed it.

The earlier missing-column diagnosis was real for the incorrectly selected old
dataset. Investigation stopped before any migration: applying migrations there
would have upgraded the wrong dataset instead of restoring QA's existing records.

## Correction

1. Compared the surviving worker's non-secret configuration identity internally
   with the old launcher without printing environment/credential values.
2. Located the correct existing preview through
   `/private/tmp/brainstore-saas-export-preview-location.txt`.
3. Ran a read-only preflight through `run.py` beside that locator's target
   `environment.json`: the correct General Administrator/user records load, all
   three companies are READY, and the control plus all three company migration
   plans are empty.
4. Restarted only the preview web listener on port 8794 using that correct
   existing launcher. The worker remained running with its original configuration.
5. Preserved both datasets. No schema migration, data restore, account reset,
   credential change, licence reassignment or MFA-policy change was performed.
   Normal sign-in tests produce their normal session/audit/MFA-use metadata.

Application source was `df864a0`; no application code change was needed. The
replacement QA web process is managed by command session 99070. Private runtime
log: `/private/tmp/brainstore-qa-restored-web.log`. Do not publish raw logs,
configuration, passwords, authenticator secrets, cookies or fixture contents.

## Targeted retest

| Check | Observed result |
|---|---|
| `/platform/connexion/` GET | HTTP 200 |
| `/amour-mezam/connexion/` GET | HTTP 200 |
| `/moghamo-qa/connexion/` GET | HTTP 200 |
| `/qa-activation/connexion/` GET | HTTP 200 |
| General Admin correct password | Accepted; normal MFA challenge, HTTP 200 |
| General Admin normal MFA and authenticated destination | Completed, HTTP 200; test session then signed out normally |
| Amour owner correct password | Accepted; normal MFA challenge, HTTP 200 |
| Amour owner normal MFA and authenticated destination | Completed, HTTP 200; test session then signed out normally |
| Invalid/nonexistent-account POST to each of the three company sign-in forms | Ordinary validation response, HTTP 200; no unexpected authentication or 500 |
| Control and all three READY company migration plans | No pending migrations |
| Restored web log during these checks | No traceback or missing-column error |

Tests used private QA credentials and the existing QA authenticator configuration
without printing codes/secrets or bypassing MFA/replay protection. Actual valid
account/MFA completion for the other two companies remains for QA; the submitted
negative forms and routing were tested, not inferred to prove all their business
workflows. The targeted retest does not replace the complete local QA campaign.

## Required restart procedure from now on

- Identify the active preview from its surviving worker and protected deployment
  configuration; a familiar old launcher path is not enough.
- For the current 8794 preview, use `run.py` beside the environment identified by
  `/private/tmp/brainstore-saas-export-preview-location.txt`. Do not use the old
  bootstrap launcher named above for this preview.
- Before restart, verify the selected control/data root and company registry
  match the active worker, and check control plus every READY company migration
  plan through that same configuration. Do not dump the environment to a log.
- If an actual upgrade is needed, quiesce the designated deployment, verify its
  protected backups and use the established explicit control/company migration
  commands. Do not migrate an unrelated dataset or replace original data.
- After restart, test a real password submission through required MFA into an
  authenticated destination, plus every company sign-in route and ordinary
  invalid-credential validation. A login-page GET or static HTTP 200 is insufficient.
- Record the exact source, deployment identity and retest time. Keep QA's failure
  evidence and append the new result with its actual scope.

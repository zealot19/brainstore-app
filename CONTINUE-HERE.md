# Continue the Brainstore session

## Latest continuation checkpoint (supersedes earlier pending status)

Run 51053203373 failed at employee login. Private frame metadata identified
Django Argon2PasswordHasher.decode calling _load_library, with ModuleNotFoundError.
The Windows freeze now explicitly includes argon2, its native binding and CFFI
backend. The build exercises encoding, verification and must_update inside the
frozen executable before staging the installer. Source 2e42361 passed all 20 portable packaging tests and the source-mode
backend check. [Native run 51055635951](https://github.com/zealot19/brainstore-app/actions/runs/51055635951) is in progress. Native employee access and Task ACK are still pending.

Last updated: 2026-12-22, after the push of 2e42361. This is the live continuation entry; update it at every
substantial checkpoint and keep the original workspace copy synchronized.

Read [the complete handoff](SESSION-HANDOFF-SAAS-2026-12-22.md) for architecture,
prior checks, installer location and remaining release gates. The chat history
itself is account-specific; these files and Git preserve the project context.

## Work location and instructions

- Implementation worktree: `/Users/zealot/.codex/worktrees/4724/brainstore-app`.
- Branch: `codex/saas-agency-installer-20261221`.
- [GitHub branch](https://github.com/zealot19/brainstore-app/tree/codex/saas-agency-installer-20261221).
- Original workspace: `/Users/zealot/Desktop/brainstore-app`. Preserve its user
  changes, running application and database; do not reset or migrate it.
- Fixes and parallel agents are authorized. Continue autonomously, commit/push
  substantial checkpoints and update this document while continuing.
- Do not publish/merge/cut over original production data incidentally. Do not
  invent the missing approved production HTTPS upstream.

## Earlier work checkpoint (before the Argon2 fix)

Live continuation/discovery files were committed and pushed in `7559d86`.
Checkpoint `93e28c0` is committed and pushed. It adds private HTTP exception
diagnostics and filters Windows rebuilds on documentation-only pushes. Source
changes and the manual build trigger remain enabled; the workflow YAML has been
parsed and checked.

Implemented: `apps/agency/diagnostics.py`, the runtime signal hookup and a
strict qualification reader. The private atomic state file is
`state/last-http-error.json`; only bounded exception classes, cause/context chain
and frame basenames/functions/line numbers/timestamp are retained. No messages,
request data, secrets or full paths. Link/junction paths are refused; diagnostic
I/O failures do not replace the original error. The reader validates and
allowlists again before printing metadata on HTTP500.

Verification: 32 tests and 10 subtests passed in 0.68 seconds, including actual
signal hookup, privacy, causes/context cycles, failed writes, links, runtime and
packaging. A separate read-only review found no concrete issue. Evidence:
`/private/tmp/agency-private-runtime-diagnostics.xml`.

The active diagnostic native run is
[51053203373](https://github.com/zealot19/brainstore-app/actions/runs/51053203373),
source `93e28c0`. It was IN PROGRESS at this update.

The underlying login exception is STILL UNKNOWN until that native run emits
the metadata. Argon2/CFFI omission remains a hypothesis. No hash algorithm,
TLS, CSRF, MFA or licence guard has been weakened or bypassed.

## Current state

Application safety changes through `a7e0530` passed native Windows lifecycle
qualification. Its verified installer is in the original workspace under
`erp/var/installers/agency-win64-a7e0530/`, with READ-ME-FIRST.md, SHA256 and manifest.
It remains unsigned/internal/unconfigured; real company activation is blocked.

Code checkpoint `560a500` adds actual employee Task HTTP creation and verification
of matching cloud/local UUID, local change acknowledgement and fresh zero-pending
synchronization. Portable packaging checks passed 19/19; its native result is
still pending. Do not count portable checks as Windows business acceptance.

Latest observed baseline failure:
[run51047617705](https://github.com/zealot19/brainstore-app/actions/runs/51047617705),
source `6b68e8a`: actual TLS pairing/initial download reached READY, but employee
login POST returned HTTP500 at `/connexion/`. The following Booking request
redirected to login and therefore correctly failed qualification. An earlier
fixture had full Booking rights requiring MFA; changing it to read-only kept
production MFA enabled but did NOT resolve this separate server error.

[run51049084230](https://github.com/zealot19/brainstore-app/actions/runs/51049084230),
source `dc55a06`, completed with failure and includes Task qualification; this does not establish
a native Task pass. Check all newer runs before proceeding.

## Earlier action list (see latest checkpoint above)

1. Inspect run51053203373 and any newer native run after the diagnostic checkpoint; diagnose
   the frozen Windows app's HTTP500 at login. Inspect only sanitized
   exception type/frame metadata from private service logs; never publish raw
   request bodies, passwords, tokens, hashes, keys or HTML. Missing packaged
   Argon2/CFFI dependencies are a hypothesis, not a confirmed cause.
2. Fix the observed cause and add a meaningful regression. Preserve default TLS
   verification, CSRF, MFA, licence checks and company/agency boundaries.
3. Commit/push, complete native HTTPS pairing, employee read-access, background
   grant refresh and actual personal Task upload/ACK qualification.
4. Update measured QA and operator reports only after results are observed.
   Download/verify the new native-passing artifact and keep source-labelled hashes.
5. Update this file, the full handoff when material, and their local copies at
   each substantial checkpoint. Do not leave new work only in agent messages.

Offline Accounting/Commerce/Payroll financial writes remain restricted for
incomplete aggregate delivery; blocked historical queues retain their records.
Full offline financial coverage, actual reboot, LAN/TLS deployment and final
whole-project acceptance remain unfinished. See the full handoff for details.

## Prompt for another account/session

> Read CONTINUE-HERE.md and the complete handoff in this project. Continue from
> the current implementation branch, check the newest Windows CI results first,
> preserve user data and security guards, and keep CONTINUE-HERE.md updated.

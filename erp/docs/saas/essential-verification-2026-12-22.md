# SaaS and Windows agency candidate: measured verification

Date: 2026-12-22. Branch: `codex/saas-agency-installer-20261221`.

This is an internal candidate. No original company database was migrated or replaced.

| Check | Measured result |
| --- | --- |
| Initial full platform regression | 996 cases: 977 passed, 8 skipped, 9 failed, 2 setup errors; 2333.095 seconds |
| Follow-up covering all nine failures and both setup errors | 57 passed, zero failures/errors/skips; 50.223 seconds |
| Essential SaaS/agency gate before latest Windows and HTTP423 fixes | 101 passed, zero failures/errors/skips; 75.949 seconds |
| Latest runtime, restricted-token permissions, worker, node licensing and General Admin checks | 43 passed, zero failures/errors/skips; 14.850 seconds |
| Atomic delegation publication / node licensing / bootstrap | 19 passed; 17.077 seconds |
| Pairing / bootstrap including legacy branch replication site | 19 passed; 21.228 seconds |
| Latest complete essentials gate, including supervised restarts | 107 passed, zero failures/errors/skips; 77.926 seconds |
| Portable Windows package/controller checks | 10 passed |
| Migration/model drift check | No changes detected |
| Expanded native Windows installer | PASSED: [run 50954410009](https://github.com/zealot19/brainstore-app/actions/runs/50954410009), source `1051bdadc4b451fabadd502d81b1b82e802f29aa` |

The nine original failures expected normal access from company fixtures without
business licences. Those fixtures now receive authentic test-issued licences;
negative licence cases remain active. The two original printer setup errors were
sandbox socket restrictions; the authorized rerun passed. The initial full run
is recorded as failed, not retroactively labelled green. Its eight skips cover
four PostgreSQL concurrency cases and four opt-in native PostgreSQL cases.
Earlier explicitly configured native database journeys are recorded separately
in the implementation status and migration runbooks.

Native qualification must cover fresh installation, private database and app
service accounts, automatic service startup configuration, HTTP setup page,
desktop shortcut, service restart, silent refusal of reinstallation with identity
preserved, and uninstallation preserving the database and private configuration.

## Remaining release gates

- A trusted shared HTTPS upstream has not been configured. The installer is
  explicitly `unconfigured`, and activation is blocked.
- Actual Windows reboot, visual absence of console windows, clean machine
  prerequisites, and paired business journeys require separate evidence.
- LAN host/TLS/firewall provisioning and complete all-module offline financial
  reconciliation remain incomplete. Integer accounting child identities,
  global offline quotas, and physically cloned/replacement writer fencing are
  specifically unresolved. Do not treat this candidate as qualified for complete
  offline accounting or unrestricted production agency operation.
- A final independent review and the remaining QA manual cases are pending.

## Browser evidence

The owned disposable localhost:8794 preview was restarted with current source
on 2026-12-22. The owner unlocked the normal idle-session lock, received HTTP423
on the business dashboard, followed the real **Gérer les licences** link, and
reached the compact licence recovery page. With no business package installed,
the page gives an installation instruction and does not show an empty form.
The inspected screenshot is retained locally as
`.playwright-mcp/saas-owner-recovery-current-20261222.png`.
Repository homepage metadata is empty as well as the earlier upstream variable
check; no deployment origin has been inferred or invented.


## Qualified Windows artifact

`BrainStore-Agency-Setup-0.1.0-win64-unsigned-internal-unconfigured.exe` passed
fresh installation and the service lifecycle checks listed above on the
Windows 2025 GitHub-hosted runner. The expanded test also changed an isolated
synthetic configuration from UNPAIRED to READY and verified that both original
SCM host processes remained running, login returned HTTP200 and business access
without a licence returned HTTP423. The fixture created no employee credentials,
pairing approval or licence grant. It is not a paired business journey.
Earlier artifacts qualified only for the unpaired lifecycle are superseded by
this configuration-restart-qualified candidate. The report explicitly leaves actual reboot
and paired business journeys untested. The installer has no production upstream
configured and cannot activate a company. This qualification proves the tested
installation lifecycle; it does not satisfy the remaining release gates.

The workflow retains the executable, SHA256, dependency list, build manifest,
and `.windows-smoke.json` report under the `agency-win64-unsigned-internal`
artifact. The build manifest is marked `installed-service-lifecycle-passed` only after
all native lifecycle checks succeed. The separate smoke report identifies
`syntheticReadyRestart: true`, and explicitly keeps actual reboot and paired
business journeys marked `not-tested`.

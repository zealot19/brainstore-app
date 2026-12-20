# Replica credential cutover

The central HTTP replication endpoints require a locally provisioned **SyncPeer**. A former global `SYNC_TOKEN` is no longer accepted merely because it is configured on the server. The agency continues to send its individual credential using the same bearer header.

## Upgrade

1. Back up central and branch databases. Upgrade both sides to the same code and migration state, then run migrations through the normal deployment process.
2. On the central server, choose the branch UUID and a unique node ID. Create an explicit allowlist of models the replica needs. Only supported company/branch scopes are accepted; unknown scopes fail closed.
3. Provision on the central server, for example for a deliberately limited task replica:

```sh
python manage.py sync_peer --node douala-tasks-01 --branch BRANCH_UUID --read core.company core.branch iam.user espace.task --write espace.task --expires-days 90
```

4. Save the returned credential directly to the branch's protected configuration. Set the returned `NODE_ID`, `NODE_AGENCY_ID` and individual `SYNC_TOKEN`, plus `NODE_ROLE=agency`, `SYNC_ENABLED=1` and the HTTPS `SYNC_MASTER_URL`. Do not paste credentials into chat, screenshots, tickets or Git.
5. The example is intentionally limited; a transport, commercial or payroll installation must inventory its required model/FK/M2M graph and grant that explicit list. A model grant does not bypass the built-in scope or master-authority checks. Unclassified models remain blocked.
6. Bootstrap a clean, encrypted branch database from the scoped snapshot. A branch that previously held a complete multi-company replica must be rebuilt/sanitized under an approved migration procedure; new filters cannot erase an old disk copy automatically.
7. Test create/retry/receipt/stock reconciliation and check the queue before enabling normal operation. Unsupported legacy tombstones with no ownership evidence require controlled reconciliation; they are never guessed into another company's scope.

The token is generated randomly, printed once and stored centrally only as a digest. Credentials expire after the chosen 1–365 days. Only one non-revoked peer may own a branch, preventing two independent writers from claiming the same branch identity. Revoke even an expired identity before replacing it.

## Revoke or rotate

```sh
python manage.py sync_peer --node douala-tasks-01 --revoke
```

Revocation takes effect on the next request. Provision a new node identity/token and update the branch securely. Do not reuse another branch's token. Revoke lost or decommissioned branch devices promptly.

## Enforced boundaries

- Scope is checked against both existing and proposed records. Foreign company/branch changes and foreign related records are rejected.
- Master-owned configuration cannot be written upstream even if accidentally placed in a write allowlist.
- Mixed unauthorized batches roll back; denied rows are not acknowledged as successfully synchronized.
- Snapshot/pull links use scoped parent identities, and a client cannot choose another branch for heartbeats or booking jobs.
- Pull cursors advance across filtered changes, preventing an invisible row from blocking all later authorized work.
- Branch outboxes exclude other companies/branches and master-owned configuration. Deletes retain ownership evidence for scoped tombstones.
- Incoming file writes are blocked on this channel until a separate tenant-scoped attachment upload path is available. Do not enable arbitrary file paths through a peer grant.
- All peer models/credentials are instance-local and cannot be modified through replication.

Use TLS on the central endpoint and encrypted storage/host access controls on branch machines. Token scoping does not itself encrypt a local database. After network revocation, an already-offline device still possesses its old local copy; host encryption and device recovery remain necessary.

## Branch transfers and previously delivered data

Pull authorization checks both the current record and the historical snapshot's branch/FK ownership. Moving a record from A to B does not authorize B to receive its old A-only snapshots. Snapshots use the same check; unclassifiable or out-of-scope dependencies fail closed.

Treat a change of branch ownership or peer grants as a controlled replica migration. Pause the affected workflow, reconcile and preserve unsent work, revoke the affected peer credentials, prepare a clean scoped replica and explicitly sanitize the old copy under the retention policy before reprovisioning. Verify record/FK graphs before restarting. Filtering later responses cannot erase information already delivered while A legitimately owned it. The protocol does not manufacture destructive tombstones for transfers: doing so could erase financial/history evidence or unsent work. Historical deletions without enough ownership/FK evidence remain hidden and require operator reconciliation. Do not describe a normal incremental pull as automatic historical-data revocation.

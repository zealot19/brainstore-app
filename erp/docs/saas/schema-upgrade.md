# Upgrade an existing online SaaS deployment

Operator procedure for an initialized control database and existing READY companies. Use the dedicated online SaaS settings and established privileged provisioning configuration. This command does not initialize a new platform, activate non-ready companies or run on agency nodes. It does not give DDL rights to ordinary tenant application roles.

1. Stop web processes, provisioning/export workers, schedulers and other writers. Freeze the release and record the database engine/version, app commit and current migration state.
2. Capture and verify native control and tenant database backups, private uploaded files, existing field/backup recovery keys and deployment manifests. Keep credentials private. Record a tested rollback destination. The flag below is an operator attestation, not an automatic backup or proof of recoverability.
3. From the deployed `erp` directory, with the deployment's explicit SaaS settings selected, upgrade the control schema first:

   ```sh
   python manage.py saas_migrate --control
   ```

4. Upgrade one selected READY company or every READY company:

   ```sh
   python manage.py saas_migrate --tenant company-slug --backup-confirmed
   python manage.py saas_migrate --all-tenants --backup-confirmed
   ```

   Choose one command. Targets are mutually exclusive. The command reads the central directory and protected manifest, validates the physical company identity, takes an exclusive company gate and invokes the existing privileged schema migration service. It never uses the shared-gate tenant worker iterator. Application grants are restored by that service. Non-READY companies are excluded; inspect their state separately before claiming complete deployment coverage.

5. If any company fails, leave services stopped. Record the company UUID and sanitized error type. Earlier databases may already be upgraded; this is not one transaction across companies. Resolve the cause and rerun the explicit target, or use the verified rollback plan with the compatible app release. Do not change a manifest/company UUID to bypass identity rejection. Do not restore over live databases implicitly.
6. Verify migration state and login, ownership, licence recovery, agency tables, role permissions and a read-only business smoke check for every upgraded company. Restart services only after the selected deployment is consistent. Record commit, command outputs, backup identifiers and actual environment evidence.

Automated coverage uses isolated SQLite fixtures and mocks the privileged migration call. It verifies target selection guards, backup confirmation, initialized platform metadata, cleared actor/support/request context, physical company identity and the control-only path. **Actual PostgreSQL schema migration and least-authority grant proof remain required Task 15 deployment evidence.** No original shared/demo database was upgraded while preparing this command.

## Agency delegation signer custody and cloud recovery

Each tenant's `*.agency-delegation.pem` private signer is **platform authorization material**. Never include it in a company-owner export/recovery package or an agency package. Existing owner recovery of field-encryption/backup keys remains unchanged. An agency receives only its signed grant and public key pinned during verified HTTPS enrollment.

The General Administrator/platform operator must preserve the private signer separately in protected platform backups. A restarted cloud with that same key must retain the same public key. Restoring a company onto a cloud without its matching signer must not silently rotate a node's pinned public key or accept the replacement public key from an incoming document. Use controlled re-enrollment, fence the previous writer and preserve/reconcile pending local work before replacement. A missing signer is not authority to bypass pin validation.

Acceptance: [QA supplement](qa/README.md), including signer restart and missing-signer recovery cases in [cases.csv](qa/cases.csv).

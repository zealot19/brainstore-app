# Recycle-bin verification — 15 December 2026

Implementation checkpoint: `18f7af8`.

## Automated checks

- Recovery suite: **24 passed**, including a run with migrations enabled. Covers restoration/audit, company and branch isolation, partner ownership, contact privacy, role escalation, user/profile retention, read-only modules, stale versions, duplicate references, dependency ordering, closed payroll, token revocation, synchronization, CSRF/POST enforcement and audit-failure rollback.
- `pytest apps/core/tests apps/iam/tests apps/payroll/tests -q --no-migrations`: **85 passed** at the implementation checkpoint.
- `pytest apps/core/tests/test_recycle_bin.py apps/ui/tests/test_i18n.py --no-migrations -rA`: **66 passed** after the interface changes.
- Additional end-to-end pay-item removal/recovery regression: **1 passed**. Verifies the removed assignment is retained and can return with its original identifier and amount.
- `manage.py check --settings=config.settings.test`: no issues.
- `manage.py makemigrations --check --dry-run --settings=config.settings.test`: no model changes missing migrations.
- `iam.0003_recycle_bin_privileges` applied successfully to the isolated Amour Mezam demo database.

The groups overlap; these counts must not be added together as distinct tests. Most regression runs used schema creation without historical migrations for speed; the focused recovery suite also passed with migrations enabled.

## Browser walkthrough

Target: isolated Amour Mezam demo, `http://127.0.0.1:8781`.

1. Signed in as the demo administrator.
2. Created a disposable currency: **Recovery browser test**, code **TST**, rate **100**.
3. Deleted it through the normal **Actions → Supprimer** confirmation.
4. Opened **Sécurité → Corbeille**, selected **Devises**, then **Examiner**.
5. Checked retained identity and deletion date, entered a recovery reason and clicked **Restaurer**.
6. Verified the record left the recycle bin and returned to the ordinary currency list with the same name, code and rate.
7. Repeated deletion/restoration after the final interface changes. The deletion confirmation now describes the recycle bin and its recovery checks.
8. Checked the French inspection page and the English recycle-bin interface.
9. At a 390-pixel mobile viewport, verified the selector fits (334 pixels, right edge 362) and the document width remains 390 pixels. Long selector clipping found during testing was fixed before completion.

Evidence: [French recovery preview](preview-fr.png), [English mobile page](mobile-en.png).

Financial/tenant/role rejection paths were verified in isolated automated tests. This walkthrough does not claim a complete new simulation of every business workflow.

## Recovery instructions

- [English guide](../recycle-bin.md)
- [Guide français](../recycle-bin-fr.md)

Physically erased data and historical anonymized account identities/cleared grants require a verified backup. The new retention rules apply going forward.

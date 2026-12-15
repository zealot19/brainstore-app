# Recover a deleted record

Version 1 — 15 December 2026

## Goal

Recover a record deleted by mistake, retaining its original identifier and remaining data. This guide applies to Pilotis, Transvia, Talencia, Equilibra and Mercantis.

## Before you start

- Sign in to the company that owns the record.
- Your profile needs **Corbeille → Consulter** (`ADMIN.corbeille.read`).
- To recover it, you also need **Corbeille → Restaurer** (`ADMIN.corbeille.restore`), plus **Consulter** and **Supprimer** for its original screen. Special cases appear below.
- The relevant modules must be active. A module in read-only mode permits inspection, but recovery stays disabled.
- Company, branch, partner-manager and private-contact restrictions still apply.

Super administrators receive the catalog privileges. Other profiles receive no automatic access after upgrading. An authorized administrator assigns these rights through **Sécurité → Profils → Éditer les privilèges**.

## Recover a record deleted by mistake

Example: you deleted a currency named **Dollar US (USD)**.

1. Open **Pilotis → Sécurité → Corbeille**.
2. In **Type de fiche**, choose **Pilotis · Administration · Configuration · Devises**. The label includes the module and section to distinguish purchases from sales and other similar screens.
3. Optionally enter **USD** in **Rechercher**.
4. Click **Afficher**.
5. Find the correct record and check its deletion date. Use **Suivant** if needed.
6. Click **Examiner**.
7. Check the name, identifier, retained status and any recovery blocker.
8. Enter a **Motif de restauration**, for example: **Deleted by mistake while entering the USD exchange rate**.
9. Click **Restaurer**.
10. Return to the original **Devises** list and verify the recovered record.

**Result:** the record disappears from the recycle bin and returns to the ordinary list. Its original identifier is retained. The audit history records the operator and recovery reason. Where synchronization is enabled, the normal change-capture mechanism records the restored state.

Recovery does not replay a payment, delivery, payroll calculation or stock movement. Review any linked records separately.

## Recover an account or role

1. Follow the recovery steps and choose **Utilisateurs** or **Profils**.
2. Check the recovered account's agencies and profiles, or the recovered profile's privileges.
3. Use the existing **Réactiver** action only after that review.
4. For an account, arrange a password reset/activation through the existing account-management flow when needed.

**Result:** accounts and profiles return **inactive**. Newly deleted accounts retain their username, email and profile/agency assignments. Newly deleted profiles retain their privilege assignments. Old sessions and password-reset/activation links are invalidated; recovered accounts require a password change.

Account recovery additionally needs `ADMIN.utilisateurs.edit`. Only a super administrator may recover a super-administrator account. Platform operator accounts keep their existing operator protection.

Profile recovery additionally needs `ADMIN.profils.edit_privileges`. An ordinary administrator cannot restore privileges they do not possess or recover the reserved `ADMINISTRATEUR` profile.

## Recover a removed pay item

Choose **Talencia · RH & Paie · Attributions de paie**. You need `HRPAYROLL.elements_de_paie.read` and `.attrib`, plus the recycle-bin privileges. Items removed through the pay-item removal service are now retained. A variable item belonging to a closed payroll period stays blocked.

Personal tasks and preferences remain restricted to their owner. Accounting mappings require the accounting configuration read/edit rights.

## Understand a blocked recovery

| Message or situation | Action |
| --- | --- |
| A linked record is deleted | Recover the linked record first, then reload this record. Recovery does not cascade. |
| A unique reference is already in use | Ask the responsible administrator to reconcile the replacement record. Do not create a second business transaction to bypass this check. |
| This record changed | Reload the inspection page and review the latest version. |
| Missing recovery rights | Ask an administrator to check both recycle-bin and original-screen privileges. |
| Closed payroll period or accounting year | Ask the payroll/accounting manager to follow the normal controlled period workflow. |
| Financial operation requires business review | Contact the responsible manager. Validated or otherwise restricted operations cannot be recovered through this generic form. |
| Installed module | Use **Sécurité → Modules** and its installation/licence workflow. |
| Configuration is owned by the master node | Recover it on the master and synchronize to the agency. |
| Audit recording failed | Nothing was restored. Ask an administrator to resolve the audit issue, then retry. |
| Legacy account identity was erased | Use a verified backup. The recycle bin cannot invent the original username or email. |

## Limits

The recycle bin recovers **retained records marked deleted**. It cannot recreate physically erased records, erased attachments, or child records that an older deletion workflow removed permanently. New account/profile deletion preserves recovery data going forward; historical anonymized accounts and historical cleared role privileges cannot be reconstructed automatically. A recovered historical role contains only its remaining grants: review it carefully before activation.

Mercantis also has a separate **Corbeille** status filter for archived customers/suppliers. Use its existing **Restaurer** action for those archived records. The shared recycle bin lists records marked `is_deleted`, which is a separate mechanism.

Full database backup recovery remains a separate operation. The shared recycle bin has no permanent-purge or bulk-restore action.

## Deployment

Run the normal Django migrations. `iam.0003_recycle_bin_privileges` adds the two catalog rights on existing installations. The module manifest also contains them for fresh installations and future catalog synchronization. No new database table is required.

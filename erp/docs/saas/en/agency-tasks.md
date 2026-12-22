# Company and agency tasks — English

Goal: create an isolated company and prepare an authorized local agency. Prerequisites: a permitted General Administrator session, company contact details, synthetic QA environment for drills, selected valid module entitlements and a running provisioning worker. Source-confirmed labels below remain French in the current platform templates.

## Create a company (implemented UI)

1. Open `/platform/` and click **Créer une entreprise**.
2. Fill **Nom de l'entreprise**, **Code de l'entreprise**, **Adresse de l'entreprise**, **Ville du siège**, **Identifiant de l'administrateur**, **E-mail de l'administrateur** and **Nom de l'administrateur**. Use the intended unique company slug, never a database name.
3. Review **Configuration du pays** (Cameroun), **Langue initiale** and **Modules demandés**. Administration is included; commercial modules still require activation by licence. Review XAF, +237, nine digits and Africa/Douala shown above the form.
4. Click **Créer l'entreprise**. In the company list click **Détails** for its provisioning state. Do not declare readiness from form submission alone.

Result: a provisioning job prepares the separate company database and initial owner; only successful validation permits activation. If a slug/code is rejected, correct the displayed field error. If provisioning fails or stalls, have the authorized operator inspect the same job; do not create an unrelated duplicate to bypass it. Payroll references require validation before real payroll.

## Activate the company administrator (implemented UI)

Prerequisites: the private unexpired company-prefixed invitation supplied through the approved handover process.

1. Open that invitation and check the company name shown on **Activer mon compte**.
2. Enter **Nouveau mot de passe** and **Confirmer le mot de passe**.
3. Click **Activer mon compte**. Follow the resulting authentication requirements, including MFA where requested.

Result: one designated owner sets their own password. If the company is wrong, stop using that link. For an expired/used invitation ask the authorized administrator for a replacement; do not share another employee's account.

## Local installation and daily agency work (planned procedure; not an implemented UI contract)

The following is an acceptance checklist, not executable button instructions. Pairing, empty bootstrap, automatic synchronization and Windows operations must be checked against their final delivered UI before publication of a release-specific operator guide. No installer artifact or Windows pass is certified by this document.

Prerequisites: supported tested installer, Company Administrator approval for the correct agency, assigned staff/roles/data, initial internet connection and protected backup location. Prepare one active local server per agency; staff use its approved LAN address.

1. Have the Company Administrator authorize the company/agency and provide one-use enrollment through the delivered management interface.
2. Install the actual supported build. Verify the company URL/identity, agency and device scope before enrollment. Never enter cloud credentials into an unrelated installer.
3. Complete authorized initial download and required file verification. Do not start business while initialization is incomplete. If interrupted, use the delivered recovery procedure without deleting local data.
4. Sign in using an assigned local account. Keep using the local address during WAN loss. Perform only actions within local authority; provider payments remain pending until verified.
5. Inspect delivered sync status for pending records/files, last success and conflicts. On reconnect reconcile source IDs, cash, stock and file bytes; retry does not authorize re-entering a sale.
6. Before update/repair/replacement, capture a verified protected backup including unsynced work. Preserve data on uninstall and fence the old writer during replacement.

Troubleshooting: unavailable local app requires checking LAN/server power and service health; missing records/files require completing authorized bootstrap; rejected or revoked enrollment requires Company Administrator action; incompatible versions require a supported update; retained conflicts need authorized reconciliation. A cloud export cannot recover a local-only sale lost with the local disk.

Acceptance and evidence: [QA packet](../qa/README.md). Existing detailed daily business procedures and role journeys: [full QA plan](../../qa-handoff/TEST-PLAN.md). Export, migration and support procedures remain in their separate manuals.

Source baseline: `apps/tenancy/templates/tenancy/{companies,company_new,activate}.html` and `apps/tenancy/forms.py`; inspected 21 December 2026. Recheck against final integrated commit.

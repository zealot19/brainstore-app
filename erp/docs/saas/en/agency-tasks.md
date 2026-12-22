# Company and agency tasks — English

Internal Windows candidate 2e42361 passed employee access and personal Task synchronization. Production activation requires an approved HTTPS origin.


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

## Check the current Windows candidate before installation

The current executable is **UNSIGNED INTERNAL UNCONFIGURED**, not a qualified production release. Source `1051bda`, [Windows run 50954410009](https://github.com/zealot19/brainstore-app/actions/runs/50954410009), passed installed-service lifecycle checks and a synthetic READY configuration restart. That fixture did not pair a real company. The distributed candidate has no production service origin configured, so **company activation is blocked**. A real TLS-paired Windows journey and an actual Windows reboot remain unverified.

Use this candidate only for an authorized technical drill with synthetic data. Its lifecycle result does not qualify offline business operation. See [measured release evidence](../essential-verification-2026-12-22.md) and [Windows packaging notes](../../windows-agency-packaging.md). The procedures below describe the implemented UI; they are not permission or proof that this candidate can activate an agency.

## Approve an agency installation online

Goal: give one approved agency server a short-lived synchronization token. Prerequisites: sign in at the correct company URL as its owner or an employee with installation-provisioning rights for that branch; complete MFA when required. Configure the agency, assigned staff and valid commercial module licences first. Keep one active server per agency.

1. Open **Configuration → Installations locales**, or the company-prefixed `/configuration/installations/` address.
2. Under **Ajouter une installation**, choose **Agence**, review **Validité du code (minutes)** and **Autorisation hors ligne (heures)**, and enter **Votre mot de passe**.
3. Click **Générer le code**. On **Code d’appairage**, check the displayed company and agency, **Adresse de l’entreprise**, and expiry.
4. Click **Copier le code** to copy the full **Jeton de synchronisation à usage unique**. Deliver it privately to the authorized server operator. Obtain the separate authentic software licence code through the company’s approved licence handover.
5. Click **Installations locales** to return to the installation list.

Result: an expiring approval exists. The token is not redisplayed after leaving its page. **Appairée · initialisation requise** means enrollment occurred but initial download is still required; it does not mean READY. If a token expires or is refused, have the authorized administrator resolve its state. A cashier cannot authorize a server by copying another account’s password.

## Verify the blocked candidate on its Windows server — technical drill only

Prerequisites: authorized internal test machine, supported candidate and its recorded checksums, synthetic fixtures and the Windows installation rights required by setup. Preserve existing private data before repair or replacement; do not install a second active writer.

1. Install the approved internal candidate using the supplied installer. Open the desktop **Brainstore** shortcut or Start menu **BrainStore Agency → Open Brainstore** on the agency server.
2. At **Connecter votre agence**, inspect the notice. The current unconfigured candidate says its company service address is absent and activation is blocked; no configuration form is offered.
3. Record the notice and candidate version as technical evidence. Ask the deployment owner for a configured, qualified build. Do not change private configuration or invent an upstream address to bypass this block.

Result: the current candidate can be checked for its installation/setup behavior, but cannot activate a company. Windows install/restart evidence is distinct from a real reboot, LAN qualification or paired business acceptance.

## Connect a configured build — controlled qualification procedure

This procedure is for a future administrator-supplied build with an approved verified HTTPS origin. It is executable UI guidance for a controlled test, not a claim that the distributed unconfigured candidate supports activation. Prerequisites: authorized agency approval, unexpired full synchronization token, authentic company licence code, initial internet access, assigned users and a protected backup destination. Open setup on the server itself; setup refuses remote LAN access.

1. Open **Connecter votre agence**. If the activation-blocked notice appears, stop and follow the preceding task.
2. Enter **Code de licence du logiciel** and the full **Jeton de synchronisation** supplied privately. The local form has two code fields; the service origin is supplied by the configured build.
3. Click **Configurer l’agence** and keep the window open during initial download and checks.
4. Continue only when **Votre agence est prête** appears. The service restarts automatically; click **Ouvrir Brainstore** and sign in with an assigned employee account.
5. Verify the company, agency and permitted modules before recording an authorized synthetic transaction. Confirm its result and reconciliation before any retry.

Result: successful initialization creates the scoped local workspace. A READY screen proves neither complete offline financial functionality nor release qualification. If configuration fails, follow the displayed message and retry only through the supported setup flow. If approval was consumed, ask for a renewal code for the same installation; do not create a duplicate writer or delete pending data. Missing dependencies/files or an invalid licence must be resolved before work starts.

## Work within the local financial limits

Use the **online SaaS** for accounting and for commerce/payroll financial writes. Local accounting is blocked; local commerce/payroll financial writes are restricted. Do not treat a READY installation or valid licence as permission to bypass these limits. Complete all-module offline financial reconciliation remains unqualified.

New shared-customer creation and global loyalty changes are unavailable locally. A sale for an identified customer that would award loyalty points is refused and rolled back; complete that task in online SaaS. Do not assume every Booking workflow works offline.

Use the local application only for tasks explicitly permitted for the assigned employee and branch. Keep the same approved local address when connectivity changes. A provider payment is pending until verified. On the online **Installations locales** page, inspect **Dernier contact** and **Opérations en attente**; these are last reported values and cannot prove that a disconnected server has no pending work. Reconcile source IDs, cash, stock and file bytes after reconnect rather than re-entering a sale. A cloud export cannot recover a local-only sale lost with its only local disk.

## Renew or revoke access without losing pending work

Prerequisites: authorized company administrator/provisioner, current password and required MFA; a protected backup and reconciliation plan before replacement.

1. On **Installations locales**, find the correct server and agency.
2. To renew the same server, click **Renouveler l’accès**, fill **Votre mot de passe** and **Motif**, then click **Générer le code**. Deliver the resulting one-use token privately through the controlled recovery process.
3. To revoke, click **Révoquer**, review the pending-work warning, fill **Votre mot de passe** and **Motif**, then click **Révoquer**. **Annuler** returns without submitting the action.

Result: renewal targets the same server; the old access stops when the renewal code is used. Revocation is received at the next contact; a disconnected server can retain local access until its authorization expires. Preserve/reconcile pending work and fence the old writer before replacement. Do not replace a pinned public key to bypass a refused grant.

Troubleshooting: if the local app is unavailable, check server power, LAN and service health through the deployment operator. If a module is blocked, use its online company workflow and ask the administrator to check entitlement/allowed local operations. Incompatible versions, missing files and retained conflicts require the supported recovery process, not deletion of local records.

If pending work has status **BLOCKED**, it remains unsynchronized and must be reviewed by an authorized operator. Preserve the queue and its source IDs; do not clear it or re-enter the transactions. A pending legacy unsupported financial aggregate or related financial cash movement quarantines the node’s entire outbound queue for review. All queued records are retained without acknowledgement; unrelated new uploads also wait until that review. This work does not constitute native Windows business qualification.

Acceptance and evidence: [QA packet](../qa/README.md). Detailed business role journeys: [full QA plan](../../qa-handoff/TEST-PLAN.md). Export, migration and support have separate manuals.

UI sources checked 22 December 2026: `apps/agency/setup_views.py`, `apps/agency/templates/agency/{setup,installations,pairing_offer,installation_action}.html`, `apps/agency/{forms,views,enrollment}.py`, and the Windows installer shortcuts. Recheck this technical guide against the exact configured release before operator handover.

# Provision a company and hand it to its administrator

Version: 21 December 2026. Applies to the SaaS feature branch. Private storage,
export and agency installation are subsequent checkpoints; this is not yet a
production deployment guide for the complete platform.

## Prepare a dedicated installation (deployment operator)

Use a new control database and a private persistent data directory outside the
source/release folder. Do not run these commands against an existing company or
demonstration database. Initialization refuses existing company/user records.

Configure `DJANGO_SETTINGS_MODULE=config.settings.saas`, `BRAINSTORE_SAAS_DATA`,
private `DJANGO_SECRET_KEY` (at least 32 characters), `LICENCE_SECRET`, the normal
`POSTGRES_*` control connection variables and the deployment's existing trusted
publisher public key. Production PostgreSQL uses TLS by default.

The provisioning worker additionally requires `PROVISION_POSTGRES_USER`,
`PROVISION_POSTGRES_PASSWORD`, `PROVISION_POSTGRES_HOST`,
`PROVISION_POSTGRES_PORT` and optionally `PROVISION_POSTGRES_DB`. This separate
account creates databases/roles and migrates schemas. Keep it out of web-worker
environments. The control connection and each ordinary company connection must
not have superuser, database-creation or role-creation rights. Connection
manifests contain credentials and must remain private to the service account.

1. Run `python manage.py saas_init --username general.admin --email YOUR_EMAIL`.
2. Enter and confirm a unique private password at the secure prompt. Automation
   can supply an owner-only UTF-8 file with `--password-file`; do not use a command
   line password or publish the file.
3. Start the web service using the deployment's production WSGI configuration.
4. Start a separate supervised `python manage.py saas_worker` process. Use
   `--once` for a single bounded queue pass.
5. Open `/platform/connexion/`, sign in and complete the required MFA setup.
6. Store recovery codes privately before leaving the MFA page.

Result: the General Administrator can open the platform company directory.
No shared company password or demo business transaction is created.

For isolated local previews only, `BRAINSTORE_SAAS_SQLITE=1` explicitly enables
file-per-company SQLite. `BRAINSTORE_LOCAL_HTTP=1` relaxes secure cookies for that
preview. These switches do not describe the production PostgreSQL installation.

## Create a company (General Administrator)

Goal: prepare a separate company database with Cameroon settings and one
inactive designated administrator.

Before you start: sign in to the platform with the General Administrator account
and confirm the provisioning worker is running.

1. Open the company directory and choose **Créer une entreprise**.
2. Enter **Nom de l'entreprise**, for example `Amour Mezam`.
3. Enter a unique **Code de l'entreprise**, for example `AMOUR`.
4. Enter **Adresse de l'entreprise**, for example `amour-mezam`. This produces
   `/amour-mezam/`; it is a URL name, not a street address.
5. Keep **Configuration du pays** set to **Cameroun** and choose the initial
   language. Review XAF, +237, nine national digits and Africa/Douala.
6. Enter **Ville du siège**, for example `Bamenda`.
7. Enter the administrator's username, email and name. Confirm the recipient's
   identity before handing over the invitation.
8. Select **Modules demandés**. Administration is included; commercial modules
   still require their normal verified licence activation.
9. Choose **Créer l'entreprise** once. The status page refreshes while the
   worker prepares the database, schema, country references and owner account.
10. Wait for **READY** before handing the company over.

Result: the company has its own database and one owner account with no usable
password. The General Administrator remains a separate platform identity.
Country references do not certify payroll rates; review statutory settings
before running the first payroll.

If preparation fails: retain the displayed job reference and phase, ask the
deployment operator to correct the server configuration, then choose
**Relancer**. The resumable job keeps its company/user identity. Do not delete
its database or private manifest to retry.

## Hand over the company (General Administrator)

1. Open the ready company's preparation page.
2. Choose **Créer l'invitation**.
3. Copy the private activation link and deliver it to the verified recipient
   through your approved private channel. The application does not send email.
4. Treat the whole link as a secret. It is displayed only at issuance and
   expires after 24 hours. Creating a replacement invalidates the previous link.

Result: the recipient can set the initial password. An activated owner's
password cannot be reset by reusing or reissuing this initial invitation.

## Activate your company account (Company Administrator)

Before you start: obtain the private invitation from the General Administrator.
JavaScript must be enabled to receive the proof from the link's fragment.

1. Open the entire activation link, including its final `#...` section.
2. Enter and confirm your own private password.
3. Submit the activation form.
4. Sign in on your company's `/<company-name>/connexion/` page.
5. Complete MFA setup and save your recovery codes privately.

Result: your account is active in your company's database. Continue company
configuration and licence activation using the existing Administration tasks.

If the invitation is expired or replaced, request a new invitation. If the
account was already activated, use the normal sign-in/password recovery flow.
Do not share your password or MFA recovery codes with the General Administrator.


## Transfer your Company Administrator role

Goal: hand responsibility to a colleague while keeping exactly one designated
Company Administrator. Ordinary account forms cannot create a second holder or
demote the current holder.

Before you start: the recipient must have an active account in your company and
have set their own password. Sign in as the current Company Administrator and
complete MFA.

1. Open **Mon compte** and choose **Transférer l'administration**.
2. Choose **Nouvel administrateur**.
3. Enter **Votre mot de passe actuel**.
4. Enter **Motif du transfert**. Check the selected recipient carefully.
5. Choose **Transférer l'administration**.
6. Ask the new holder to sign in and satisfy the MFA requirements.

Result: one recipient becomes the Company Administrator. Both users' existing
sessions close. Your former administrator account stays active, loses its
administrator flag and assigned profiles, and requires deliberate role
assignment before it can resume ordinary work. The handover and reason remain
in the company audit/history. A later directory acknowledgement cannot restore
an earlier owner.

If the password is wrong, correct the field. If the recipient is inactive or has
not activated their account, complete that step first. If audit recording fails,
no ownership change is committed. A temporary control-directory outage leaves
a local receipt for reconciliation; it does not undo an already committed local
handover or reopen the former administrator's sessions.

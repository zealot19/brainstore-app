# Investigate a company through temporary support

Version: 21 December 2026. SaaS feature branch. The default interface labels below
are French, matching the Cameroon setup.

## Open a support visit (General Administrator)

Goal: inspect a company's configuration or reported issue without signing in as
an employee. Support is read-only. Company administrators retain responsibility
for business, account and permission changes.

Before you start: sign in on `/platform/connexion/`, complete MFA, and obtain a
clear reason for the investigation. The company must be ready.

1. Open the company's preparation page from the platform directory.
2. Choose **Ouvrir une assistance**.
3. Enter **Motif de l'assistance**, for example `Investigate document layout`.
4. Set **Durée (minutes)**. The default is 30; the maximum is 60.
5. Choose **Autoriser l'assistance**.
6. Copy the private link. Open it in your own browser; do not send it to staff.
7. Read the company name and confirmation text. Entering support closes any
   existing session for this company in that browser.
8. Choose **Commencer l'assistance**.
9. Verify the **Assistance temporaire · Lecture seule** banner, your operator
   name, the reason and expiry before inspecting the relevant screens.

Result: a separate technical identity reads data permitted by installed modules
and their current licence status. It has no password, is not the company owner,
and cannot sign in through the normal login form. The private entry link works
once. Each support request is attributed to the real General Administrator in
the platform and company audit records.

Account/permission changes, password/reset proof creation and business writes
are refused during support. Ask the Company Administrator to perform approved
changes using their own account. Support rights are not stored in a reusable
employee profile and do not consume an employee licence seat.

## End or revoke support

1. In the company, choose **Terminer l'assistance** in the banner; or sign out.
2. To revoke centrally, return to **Ouvrir une assistance** in the platform.
3. Find the visit in **Autorisations récentes** and choose **Révoquer**.

Result: the next company request is refused after central revocation. Every
request checks expiry, local visit/session binding, company identity, platform
operator authority and the originating MFA generation. Disabling or replacing
the General Administrator's authority/MFA invalidates the visit. A control
connection failure fails closed.

## If something goes wrong

- **Invalid, expired or already used link:** return to the platform and issue a
  new short visit. Do not reuse another person's link.
- **MFA required:** complete General Administrator MFA first. Support cannot be
  used to bypass that requirement.
- **Read-only refusal:** ask the Company Administrator to perform the change.
- **Audit unavailable:** retry after the operator restores audit availability.
  Company data is not returned as a successful support response without audit.
- **Locked support browser:** sign out and open a new authorized visit. The
  technical identity has no password to share or recover.

The technical support identities and authority records are local administrative
metadata. Agency bootstrap must exclude them; they must never grant agency or
platform authority through replication.

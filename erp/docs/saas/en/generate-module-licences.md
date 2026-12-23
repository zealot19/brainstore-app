# Create a company and issue its module licences

Version 1 · 23 December 2026

## Create the company

Goal: prepare a separate company workspace and designate its administrator.

Before you start: sign in as the **General Administrator** at `/platform/`. Complete any required security checks. The company preparation worker must be running.

1. Click **Créer une entreprise**.
2. Enter the company name, company code, address and head-office city. Choose its unique URL name.
3. Enter the designated administrator's username, e-mail and name.
4. Check the country settings and initial language. Cameroon defaults include XAF, +237, nine national phone digits and Africa/Douala.
5. Select the requested business modules. Administration is included without a paid licence.
6. Click **Créer l’entreprise** and wait for **Prêt**. If preparation fails, use the existing job's retry process after the operator corrects the cause.
7. Return to **Entreprises** and open **Agences et licences** for that company.

Result: the company exists with its own database. Module selection alone does not activate paid access. The administrator invitation remains a separate handover task; see [company and agency tasks](agency-tasks.md).

## Generate a dated licence

Goal: activate one business module with its own expiration date.

Before you start: the company must be **Prêt**. Only the General Administrator can generate and retrieve these codes. A licence enables a module; each employee still needs the appropriate role and permissions.

1. In **Agences et licences**, find **Générer et retrouver les licences**.
2. Under **Entreprise ou agence**, choose **Entreprise (SaaS)** for online company access. To licence a particular agency, choose that agency instead. Click **Afficher** and check **Destination**.
3. Choose **Module**, for example Transvia for Transport or Equilibra for Accounting.
4. Enter **Date d’expiration**, for example 31 December 2027. Today or a future date is required.
5. Set **Utilisateurs maximum** and **Agences maximum**. `0` means unlimited. For example, enter `25` and `2` for twenty-five users and two agencies.
6. Click **Générer et activer la licence**.
7. Under **Licences actuelles**, check the module, expiry and limits.
8. Repeat for every required business module. Each module can have a different expiration date.

Result: the code is generated, stored and activated for the selected destination. Administration shows **Gratuit · accès permanent · aucune licence requise**. It is excluded from the paid-module form. Business access remains locked when no valid business-module licence exists; Administration and authorized recovery remain available. Agency assignments are received by an existing installation on synchronization.

If something goes wrong: correct the field error for an invalid date or limit. If activation is refused, check the selected company, agency and module. A company licence and an agency assignment are separate destinations: generating one does not automatically activate the other.

## Retrieve and resend a lost code

Goal: give the recipient the same current code again.

1. Open the company's **Agences et licences** page.
2. Select the original company or agency destination and click **Afficher**.
3. Find the module under **Licences actuelles** and click **Copier** beside its code.
4. To share all currently saved codes, open **Copier toutes les licences pour les transmettre** and click **Copier toutes les licences**.
5. Paste the result into your approved private communication channel and send it to the intended recipient. The application does not send a message automatically.

Result: the saved code is copied. If clipboard permission is refused, use the selected text and press Ctrl+C or Cmd+C. Reopening the page retrieves the current saved code; do not generate a new licence just because the recipient lost their copy.

## Renew a module

1. Select the same company or agency destination.
2. Choose the module and its new expiration date; review its limits.
3. Click **Générer et activer la licence**, then copy the resulting current code.

Result: the saved licence for that destination and module is replaced. This page lists current licences, not an issuance history. An expired code remains retrievable, marked **Expirée**; copying it does not extend its validity.

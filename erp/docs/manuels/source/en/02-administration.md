---
titre: Pilotis · Manage workspaces and access
sous-titre: Task guide
accroche: Your daily, period-end and occasional jobs, step by step.
roles: Authorized users and managers
version: 2.0
date: 15 December 2026
task_pages: true
---

# Choose your job

Choose your job in the contents first. Each task gives prerequisites, actions and an outcome to check. Examples use Amour Mezam and XAF amounts. Use dates from your actual period. Setup tasks are at the end: use them when a reference is missing.

# Daily work

## PIL-04 — Diagnose a missing action or branch

**For :** Authorized administrator

**Goal :** Find the missing access layer without granting every permission.

**Before you start :** Ask for user, job, branch, reference and exact message. Do not ask for the password.

1. Open **Security › Users** and find the person.
2. Open **See effective rights**.
3. Check requested module, function and command.
4. Open **Edit › Access** to check assigned profiles and branches.
5. For a counter, check its **Managers** on the cash-desk record; for a journal, its authorized users.
6. Check record state and task prerequisites: an action may be hidden in an incompatible state.
7. Correct only the approved assignment and retry the same job.


**Result :** The cause is identified: permission, branch, resource, state or unavailable module.

**If something goes wrong :** A company administrator does not necessarily have Institutions console authority. Escalate persistent technical errors with reference and time rather than bypassing them with universal permissions.

## PIL-V01 — Review: Preview — Document templates

**For :** Authorized administrator

**Goal :** Find the document or history linked to the correct record without re-entering its data.

**Before you start :** You can view the record in its branch and open this document. Have its exact reference ready.

1. Open **Configuration › Document templates**.
2. Search for the relevant record's name or number.
3. Open the **•••** menu on its row.
4. Click **Preview**.
5. Check the document reference, name and dates before using its figures.
6. Click **Print** within the document when paper/PDF output is required.
7. Check the produced document and file it with the original reference.


**Result :** The opened document matches the chosen record. Viewing or printing does not change its state or settlement.

**If something goes wrong :** If empty, check reference and dates. If the action is missing, check permission and record state. For printing problems, check the PDF or queue before retrying.

# When needed

## PIL-01 — Prepare roles for a new team

**For :** Authorized administrator

**Goal :** Create job profiles before issuing login accounts.

**Before you start :** Required modules are installed. You can create profiles and edit their privileges. The responsibility list is approved.

1. Open **Security › Profiles**.
2. Click **Profile templates**.
3. Expand **Rights preview** for the role to create.
4. Select only needed roles; example: counter clerk, HR officer, accountant.
5. If the profile exists with missing rights, review **Missing rights**, then select **Compléter** only if approved.
6. Click **Create / complete selected profiles**.
7. Find the created profiles and check their **Privileges**.


**Result :** Profiles are available for users. An existing profile is not overwritten; Complete adds missing rights without removing custom grants.

**If something goes wrong :** No template: check installed modules and permissions. Do not select every role to bypass access problems.

## PIL-02 — Grant one specific permission to a profile

**For :** Authorized administrator

**Goal :** Authorize the requested job within the approved scope.

**Before you start :** The access request is approved. You can edit profile privileges. Consider every user assigned to that profile.

1. In **Security › Profiles**, find the exact profile.
2. Open **••• › Privileges**.
3. Enable the required module in **Modules**.
4. Click the required function and select it in **Functions**.
5. In **Privileges**, click the permission to grant, for example **Create** or **Validate**.
6. Review other grants before clicking **Save**.
7. On a user with that profile, open **See effective rights** to verify the result.


**Result :** The grant applies only when module and function are enabled too. Branches and resources still need separate assignment.

**If something goes wrong :** An inactive permission button often means its module or function is not selected. Avoid **All** for a narrow request; it grants more than the requested command.

## PIL-03 — Create an employee login and assign the role

**For :** Authorized administrator

**Goal :** Allow a person to work under their own identity and branch assignments.

**Before you start :** The [PIL-01](#pil-01-prepare-roles-for-a-new-team) profile exists and branches are active. For HR self-service, employee number/email must match the employee record.

1. Open **Security › Users** and search for the name to avoid duplication.
2. Click **New**.
3. In **Identity**, choose **Title**, then enter **Name** and **First name**.
4. In **Employee no.**, use the HR record number if it exists; do not keep a different automatic number for matching.
5. Click **Next** to open **Contacts**.
6. Enter the verified actual **Work e-mail**, then the work phone if available.
7. Click **Next** to open **Access**.
8. Enter **Sign-in username**; example: a.nana.
9. Leave **Super administrator** off for an ordinary employee.
10. Choose the **Profiles** matching the job.
11. Choose **Main branch** and **Authorised branches**.
12. Leave **Password** blank for an activation link when email works, or set an individual password delivered separately.
13. Click **Create**, then check **See effective rights** on this account.


**Result :** The account exists with profiles and branches. The user must complete first sign-in; a cash desk or journal still needs its own assignments.

**If something goes wrong :** Email/username already used: find the existing account. Self-service missing: check employee number, email and active contract without inventing a second employee.

## PIL-HTML — Choose an HTML document’s content and layout

**For :** Authorized administrator

**Goal :** Choose printed properties and their presentation; example: a ticket showing name and seat.

**Before you start :** You can create/edit templates. Choose a supported document type and prepare the intended layout.

1. Open **Configuration › Mise en page HTML**.
2. Find the type’s card, for example **Billet voyageur**.
3. Click **Créer le modèle HTML**, or **Éditer HTML** if one exists.
4. In **HTML et CSS du document**, enter a simple HTML structure; use headings, paragraphs or a table as needed.
5. Place the caret where needed, then click a property in **Propriétés disponibles** to insert its exact expression.
6. Remove expressions for information you do not want printed.
7. Remove **{{ contenu }}** when replacing the complete standard body; otherwise that body may be inserted again.
8. Use CSS in a style tag to set font, internal spacing, columns and borders.
9. Review **Preview** and correct reported errors.
10. Click **Save**.
11. Open a real document of the same type and check paper/PDF output with its actual data.


**Result :** A new template version controls content and presentation. Preview data is illustrative; real output uses the record’s data.

**If something goes wrong :** Empty variable: check document type and its available properties. Invoice fields are not automatically available on a ticket. Scripts and external resources are blocked.

## PIL-COPY-one — Copy one document property

**For :** Authorized administrator

**Goal :** Copy exact expressions without retyping them.

**Before you start :** The correct document type’s editor is open and its properties are available.

1. Open the document type’s HTML editor using [PIL-HTML](#pil-html-choose-an-html-documents-content-and-layout).
2. Find the property and click its right-hand copy icon, rather than its name.
3. Paste the text where required and preserve expression and loop syntax.


**Result :** The selected expressions are on the clipboard. Clicking a property name inserts it into code; its icon only copies.

**If something goes wrong :** Automatic copying refused: open **List to copy**, select the text and use Ctrl+C or ⌘C. To copy everything, select the entire list.

## PIL-COPY-selected — Copy selected document properties

**For :** Authorized administrator

**Goal :** Copy exact expressions without retyping them.

**Before you start :** The correct document type’s editor is open and its properties are available.

1. Open the document type’s HTML editor using [PIL-HTML](#pil-html-choose-an-html-documents-content-and-layout).
2. Tick the checkboxes for two required properties across the groups.
3. Click **Copier la sélection (2)**. The number in parentheses follows your selection.
4. Paste the text where required and preserve expression and loop syntax.


**Result :** The selected expressions are on the clipboard. Clicking a property name inserts it into code; its icon only copies.

**If something goes wrong :** Automatic copying refused: open **List to copy**, select the text and use Ctrl+C or ⌘C. To copy everything, select the entire list.

## PIL-COPY-all — Copy the complete property list

**For :** Authorized administrator

**Goal :** Copy exact expressions without retyping them.

**Before you start :** The correct document type’s editor is open and its properties are available.

1. Open the document type’s HTML editor using [PIL-HTML](#pil-html-choose-an-html-documents-content-and-layout).
2. Click **Copier toutes les variables**. Collapsed groups are included.
3. Paste the text where required and preserve expression and loop syntax.


**Result :** The selected expressions are on the clipboard. Clicking a property name inserts it into code; its icon only copies.

**If something goes wrong :** Automatic copying refused: open **List to copy**, select the text and use Ctrl+C or ⌘C. To copy everything, select the entire list.

## PIL-HTML-RESTORE — Restore a saved layout version

**For :** Authorized administrator

**Goal :** Recover an earlier layout while retaining a restoration trace.

**Before you start :** The template has multiple versions and you can edit it. Choose the approved version.

1. Open the editor using [PIL-HTML](#pil-html-choose-an-html-documents-content-and-layout).
2. Click **Versions**.
3. Choose the version number and date to restore.
4. Click **Restore** in the confirmation.
5. Check the preview, then a real document.


**Result :** Restoration creates a new version from the older one.

**If something goes wrong :** **Restore saved version** only discards unsaved editor changes; it is not version history.

## PIL-BACKUP — Create a backup and verify completion

**For :** Authorized administrator

**Goal :** Obtain a completed archive for the required module and type.

**Before you start :** You can create backups. Storage and the background-job executor are available.

1. Open **Security › Backups**.
2. Click **New backup**.
3. Choose **Module**.
4. Choose **Type: Data** or **Files** as required.
5. Click **Create**.
6. Open **Background jobs** and track the request.
7. Wait for **Finished**; a queued request is not a successful backup.
8. Return to Backups and check type, date, version and size.
9. Use **Télécharger** on the completed archive if required by your procedure.


**Result :** A Completed archive can be downloaded. Restoration must be tested separately in a designated environment.

**If something goes wrong :** Stuck queued: check the executor. Failed: open details, record the message and check space before rerunning an identified job.

## PIL-RESTORE — Restore an approved backup

**For :** Authorized administrator

**Goal :** Restore archive data after an explicit recovery decision.

**Before you start :** The manager has approved recovery and its scope. The archive is Completed, its version is compatible and users have been warned of downtime.

1. Open **Security › Backups**.
2. Check the chosen archive’s module, date, type and version.
3. Open **Actions › Restore**.
4. Read the replacement warning and safety-backup information.
5. Enter the exact displayed public module name, for example **Equilibra · Accounting**.
6. Click **Restore**.
7. Wait for the result and check expected data and references with the business owner.


**Result :** Restoration is logged. Check workstations before resuming work; downloading an archive does not prove restoration.

**If something goes wrong :** Name refused: copy the public name displayed in your language. Incompatible version or invalid archive: stop recovery and have the archive reviewed; do not choose another at random.

## PIL-PRINTER — Assign a workstation printer to document types

**For :** Authorized administrator

**Goal :** Print tickets and documents on the intended device for this browser.

**Before you start :** IT has installed the local agent and supplied its address/pairing code. A physical printer is available.

1. On that workstation, open **Imprimantes de ce poste**.
2. In **Agent local**, enter the supplied address.
3. Enter **Code de jumelage**.
4. Click **Tester / rafraîchir les imprimantes**.
5. Under **Affectation des documents**, choose the printer for each required type.
6. Open a real document of that type and use its **Print** button.
7. Check paper, margins, readability and clipping.


**Result :** Selections are kept in this browser. Without an agent/selected printer, the browser’s print dialog may open.

**If something goes wrong :** Agent disconnected: check address, local service and pairing with IT. After an uncertain send, check the queue and paper before reprinting.

## PIL-CSV — Import a data file using a routine

**For :** Authorized administrator

**Goal :** Load reviewed rows without retyping them.

**Before you start :** The routine exists and targets a deployed table. You can import its data. Prepare the source file and review expected duplicates.

1. Open **Security › Import / Export**.
2. On the required routine, use **Download the CSV template**.
3. Fill the template columns in a CSV or XLSX without changing the expected headers.
4. Return to the routine and use **Import a file**.
5. Choose the file and click **Continuer**.
6. In **Check**, review valid rows, errors and warnings.
7. Correct the file and repeat checks while it is rejected.
8. Choose **Mode d'import** according to the approved duplicate policy.
9. Click **Import**.
10. Download the report and check created records before **Finish**.


**Result :** The result separates imported and rejected rows; the report identifies errors.

**If something goes wrong :** An undeployed target allows preview but blocks import. Do not change the target table merely to bypass the block.

## PIL-EXPORT — Export a routine’s data

**For :** Authorized administrator

**Goal :** Produce a file of data authorized by the routine.

**Before you start :** The routine and target exist; you can export and protect the resulting file.

1. Open **Security › Import / Export**.
2. Check the routine’s module, target table and columns.
3. Open its **••• › Export** menu.
4. Save the file in an approved location.
5. Open it to check headers and a few known references.


**Result :** An export file exists; it is not a complete restorable backup.

**If something goes wrong :** If nothing downloads, check browser downloads and export permission before retrying.

## PIL-IMPORT-BACKUP — Import a received backup archive

**For :** Authorized administrator

**Goal :** Register an acceptable archive before any restoration.

**Before you start :** Origin, module and archive have been checked. You can import backups. Importing does not restore them.

1. Open **Security › Backups**.
2. Click **Import**.
3. Choose the supplied backup archive.
4. Click **Import** in the form.
5. Check the added archive’s module, version, date and status.
6. Use [PIL-RESTORE](#pil-restore-restore-an-approved-backup) only when recovery is approved.


**Result :** The archive is registered; importing alone does not replace working data.

**If something goes wrong :** Invalid archive: keep the message and request a verified copy. Do not rename a CSV as a backup archive.

## PIL-A01 — Close the branch: Branches

**For :** Authorized administrator

**Goal :** Apply the “Close the branch” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Active. Announced effect: Attached users will no longer be able to work there.

1. Open **Configuration › Branches**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Close the branch**.
6. Read the confirmation, then confirm with **Close the branch**.
7. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## PIL-A02 — Reopen: Branches

**For :** Authorized administrator

**Goal :** Apply the “Reopen” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Inactive.

1. Open **Configuration › Branches**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Reopen**.
6. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## PIL-A03 — Deactivate: Profiles

**For :** Authorized administrator

**Goal :** Apply the “Deactivate” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Active. Announced effect: Users immediately lose this profile's rights.

1. Open **Security › Profiles**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Deactivate**.
6. Read the confirmation, then confirm with **Deactivate**.
7. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## PIL-A04 — Reactivate: Profiles

**For :** Authorized administrator

**Goal :** Apply the “Reactivate” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Inactive.

1. Open **Security › Profiles**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Reactivate**.
6. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## PIL-A05 — Lock the account: Users

**For :** Authorized administrator

**Goal :** Apply the “Lock the account” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Active.

1. Open **Security › Users**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Lock the account**.
6. In **Lock reason**, enter the exact information requested, describing the facts and their verifiable reference.
7. Read the confirmation, then confirm with **Lock the account**.
8. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## PIL-A06 — Unlock: Users

**For :** Authorized administrator

**Goal :** Apply the “Unlock” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Locked.

1. Open **Security › Users**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Unlock**.
6. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## PIL-A07 — Deactivate: Users

**For :** Authorized administrator

**Goal :** Apply the “Deactivate” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Active, Locked. Announced effect: The user will no longer be able to sign in. Their open sessions are closed.

1. Open **Security › Users**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Deactivate**.
6. Read the confirmation, then confirm with **Deactivate**.
7. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## PIL-A08 — Reactivate: Users

**For :** Authorized administrator

**Goal :** Apply the “Reactivate” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Inactive.

1. Open **Security › Users**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Reactivate**.
6. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## PIL-A09 — Reset the password: Users

**For :** Authorized administrator

**Goal :** Apply the “Reset the password” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Announced effect: A reset link valid for 24 h will be sent. Open sessions will be closed.

1. Open **Security › Users**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Reset the password**.
6. Read the confirmation, then confirm with **Reset the password**.
7. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## PIL-A10 — Test the connection: Servers

**For :** Authorized administrator

**Goal :** Apply the “Test the connection” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action.

1. Open **Mail client › Servers**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Test the connection**.
6. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## PIL-A11 — Deactivate: E-mail accounts

**For :** Authorized administrator

**Goal :** Apply the “Deactivate” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: ACTIVE.

1. Open **Mail client › E-mail accounts**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Deactivate**.
6. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## PIL-A12 — Activate: E-mail accounts

**For :** Authorized administrator

**Goal :** Apply the “Activate” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: INACTIVE.

1. Open **Mail client › E-mail accounts**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Activate**.
6. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## PIL-A13 — Test the account: E-mail accounts

**For :** Authorized administrator

**Goal :** Apply the “Test the account” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action.

1. Open **Mail client › E-mail accounts**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Test the account**.
6. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## PIL-A14 — Deactivate: Triggers

**For :** Authorized administrator

**Goal :** Apply the “Deactivate” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Active.

1. Open **Monitoring › Triggers**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Deactivate**.
6. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## PIL-A15 — Activate: Triggers

**For :** Authorized administrator

**Goal :** Apply the “Activate” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Inactive.

1. Open **Monitoring › Triggers**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Activate**.
6. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

# Prepare the required data

## PIL-S01 — Set up: Company settings

**For :** Authorized module manager

**Goal :** Apply approved settings for this section. Printed in the headers and footers of all documents.

**Before you start :** You can edit module settings. Have approved values ready and record current values; change only the required section.

1. Open **Configuration › Settings** in the module.
2. Click the **Company settings** section.
3. Complete the fields below using approved values. Keep other settings.
4. For a numbering format, check the proposed example and keep the counter at least as high as the greatest number already used.
5. Click **Save** at the top of the page.
6. Reload, reopen the same section and review the persisted values.

### Entry table

| Field | Entry and check |
|---|---|
| **Company name** * | Enter the description from the approved source or decision; it must distinguish this record from others. |
| **Acronym** | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Company name** * | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Activity** | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Capital (XAF)** | Enter the approved number. Minimum: 0. |
| **Trade register** | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Taxpayer number (NIU)** | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Local currency** * | Choose : XAF. |
| **Slogan** | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Forme juridique** | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Numéro CNPS** | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Numéro TVA** | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Logo** | Copy the value from the source document or approved setup sheet; do not invent missing data. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** Values persist for future operations. A setting does not automatically rewrite documents already produced.

**If something goes wrong :** Save disabled: no change, read-only access or invalid field. Correct the displayed error. Transport/accounting numbering needs %n; HR employee numbers need a {0000} block. Do not lower counters to reuse numbers.

## PIL-S02 — Set up: Contact details

**For :** Authorized module manager

**Goal :** Apply approved settings for this section. 

**Before you start :** You can edit module settings. Have approved values ready and record current values; change only the required section.

1. Open **Configuration › Settings** in the module.
2. Click the **Contact details** section.
3. Complete the fields below using approved values. Keep other settings.
4. For a numbering format, check the proposed example and keep the counter at least as high as the greatest number already used.
5. Click **Save** at the top of the page.
6. Reload, reopen the same section and review the persisted values.

### Entry table

| Field | Entry and check |
|---|---|
| **Phone** | Enter 8 to 15 digits; example: 699000001. |
| **Fax** | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **E-mail** | Enter the work address used; example: aline.nana@amour-mezam.example. |
| **Website** | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **PO box** | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Code postal** | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Address** | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **City** | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Country** * | Choose : Cameroon, Chad, Central African Republic, Gabon, Congo, Equatorial Guinea, Nigeria, France. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** Values persist for future operations. A setting does not automatically rewrite documents already produced.

**If something goes wrong :** Save disabled: no change, read-only access or invalid field. Correct the displayed error. Transport/accounting numbering needs %n; HR employee numbers need a {0000} block. Do not lower counters to reuse numbers.

## PIL-S03 — Set up: Session security

**For :** Authorized module manager

**Goal :** Apply approved settings for this section. Replaces the hard-coded “Lock the screen” countdown.

**Before you start :** You can edit module settings. Have approved values ready and record current values; change only the required section.

1. Open **Configuration › Settings** in the module.
2. Click the **Session security** section.
3. Complete the fields below using approved values. Keep other settings.
4. For a numbering format, check the proposed example and keep the counter at least as high as the greatest number already used.
5. Click **Save** at the top of the page.
6. Reload, reopen the same section and review the persisted values.

### Entry table

| Field | Entry and check |
|---|---|
| **Lock after inactivity (min)** * | Enter the approved number. Minimum: 0. |
| **Minimum password length** * | Enter an individual password that meets policy; do not reuse a shared password. |
| **Password expiry (days)** * | Enter an individual password that meets policy; do not reuse a shared password. |
| **Failures before account lock** * | Enter the approved number. Minimum: 0. |
| **Concurrent sessions per user** * | Enter the approved number. Minimum: 0. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** Values persist for future operations. A setting does not automatically rewrite documents already produced.

**If something goes wrong :** Save disabled: no change, read-only access or invalid field. Correct the displayed error. Transport/accounting numbering needs %n; HR employee numbers need a {0000} block. Do not lower counters to reuse numbers.

## PIL-S04 — Set up: Regionalisation

**For :** Authorized module manager

**Goal :** Apply approved settings for this section. 

**Before you start :** You can edit module settings. Have approved values ready and record current values; change only the required section.

1. Open **Configuration › Settings** in the module.
2. Click the **Regionalisation** section.
3. Complete the fields below using approved values. Keep other settings.
4. For a numbering format, check the proposed example and keep the counter at least as high as the greatest number already used.
5. Click **Save** at the top of the page.
6. Reload, reopen the same section and review the persisted values.

### Entry table

| Field | Entry and check |
|---|---|
| **Language of printed documents** * | Choose : Français, English. Invoices, payslips, receipts, tickets and printed reports use this language, regardless of the user's interface language. |
| **Time zone** * | Choose : Africa/Douala (UTC+1), Africa/Lagos (UTC+1), Africa/Ndjamena (UTC+1), Africa/Abidjan (UTC+0), Europe/Paris. |
| **Date format** * | Choose : DD/MM/YYYY, YYYY-MM-DD. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** Values persist for future operations. A setting does not automatically rewrite documents already produced.

**If something goes wrong :** Save disabled: no change, read-only access or invalid field. Correct the displayed error. Transport/accounting numbering needs %n; HR employee numbers need a {0000} block. Do not lower counters to reuse numbers.

## PIL-S05 — Set up: Replication server

**For :** Authorized module manager

**Goal :** Apply approved settings for this section. Identifies this site to the central server. Manage exchanges in Monitoring › Replication.

**Before you start :** You can edit module settings. Have approved values ready and record current values; change only the required section.

1. Open **Configuration › Settings** in the module.
2. Click the **Replication server** section.
3. Complete the fields below using approved values. Keep other settings.
4. For a numbering format, check the proposed example and keep the counter at least as high as the greatest number already used.
5. Click **Save** at the top of the page.
6. Reload, reopen the same section and review the persisted values.

### Entry table

| Field | Entry and check |
|---|---|
| **Server name** | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Address** | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Site identifier** | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Synchronisation token** | Copy the value from the source document or approved setup sheet; do not invent missing data. Encrypted; left empty = unchanged. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** Values persist for future operations. A setting does not automatically rewrite documents already produced.

**If something goes wrong :** Save disabled: no change, read-only access or invalid field. Correct the displayed error. Transport/accounting numbering needs %n; HR employee numbers need a {0000} block. Do not lower counters to reuse numbers.

## PIL-PAPER — Choose a document’s paper format

**For :** Authorized administrator

**Goal :** Match a ticket, receipt or report to the paper actually used.

**Before you start :** You can edit document configuration. Have printer-supported dimensions ready and record existing settings.

1. Open **Configuration › Configuration des documents**.
2. Go to **Formats papier**.
3. On the required document row, enter **Largeur (mm)**. Enter 80 for an 80 mm roll.
4. Enter **Hauteur (mm)**; 0 means a thermal roll. A4 portrait uses 210 by 297 mm.
5. Click **Save**.
6. Reopen the page to check persisted dimensions.
7. Open an existing example of the document and check preview/PDF.
8. Use [PIL-PRINTER](#pil-printer-assign-a-workstation-printer-to-document-types) on the workstation to choose a printer, then check one physical copy.


**Result :** The size is saved for that document type. Property arrangement is configured separately in the HTML layout.

**If something goes wrong :** Clipped text: compare paper size, layout margins and printer-driver settings. Do not change amounts to fit. A correct PDF does not guarantee physical printer configuration.

## PIL-R01 — Add: Currencies

**For :** Authorized administrator

**Goal :** Register a new Currencies record for your operations.

**Before you start :** Your profile can view and create Currencies. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **Configuration › Currencies**.
2. Search for the name or code to check that the record does not exist.
3. Click **New**.
4. Complete the fields in step using the entry table below.
5. Click **Create** once.
6. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Currency name** * | Enter the description from the approved source or decision; it must distinguish this record from others. |
| **Symbol / ISO code** * | Use a unique code following your numbering scheme; search for a duplicate first. |
| **Exchange rate** | Enter the approved number (XAF). Minimum: 0. Value of one unit in local currency. Shown when Local currency = . |
| **Local currency** | Switch on only when this rule applies; otherwise leave it off. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## PIL-R02 — Add: Branches

**For :** Authorized administrator

**Goal :** Register a new Branches record for your operations.

**Before you start :** Your profile can view and create Branches. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **Configuration › Branches**.
2. Search for the name or code to check that the record does not exist.
3. Click **New**.
4. Complete the fields in step using the entry table below.
5. Click **Create** once.
6. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Branch acronym** * | Use a unique code following your numbering scheme; search for a duplicate first. |
| **Branch name** * | Enter the description from the approved source or decision; it must distinguish this record from others. |
| **Country** * | Choose : Cameroon, Chad, Central African Republic, Gabon, Congo, Equatorial Guinea, Nigeria, France. |
| **City** * | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Phone** | Enter 8 to 15 digits; example: 699000001. |
| **E-mail** | Enter the work address used; example: aline.nana@amour-mezam.example. |
| **Address** | Copy the value from the source document or approved setup sheet; do not invent missing data. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## PIL-R03 — Add: Document templates

**For :** Authorized administrator

**Goal :** Register a new Document templates record for your operations.

**Before you start :** Your profile can view and create Document templates. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **Configuration › Document templates**.
2. Search for the name or code to check that the record does not exist.
3. Click **New**.
4. Complete the fields in step **Document** using the entry table below.
5. Click **Next**.
6. Complete the fields in step **Layout** using the entry table below.
7. Click **Next**.
8. Complete the fields in step **Access** using the entry table below.
9. Click **Create** once.
10. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Branch** | Select the existing record matching your source. |
| **Module** * | Choose : Equilibra · Accounting, Pilotis · Administration, Transvia · Transport, Mercantis · Commerce & Inventory, Talencia · HR & Payroll. |
| **Document type** * | Choose : HEADER, FOOTER, HTML_USER_RIGHTS. |
| **Label** * | Enter the description from the approved source or decision; it must distinguish this record from others. |
| **Create from** | Select the existing record matching your source. |
| **Page header** | Select the existing record matching your source. |
| **Footer** | Select the existing record matching your source. |
| **Parameters (key=value;…)** | Copy the value from the source document or approved setup sheet; do not invent missing data. orientation, margins, font, copies… |
| **Width** * | Enter the approved number (px). Suggested value: 750. Minimum: 0. |
| **Length** * | Enter the approved number (px). Suggested value: 1060. Minimum: 0. |
| **Authorised users (empty = all)** | Select the existing records matching your source; multiple selections are allowed. |
| **Is active** | Switch on only when this rule applies; otherwise leave it off. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## PIL-R04 — Add: Profiles

**For :** Authorized administrator

**Goal :** Register a new Profiles record for your operations.

**Before you start :** Your profile can view and create Profiles. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **Security › Profiles**.
2. Search for the name or code to check that the record does not exist.
3. Click **New**.
4. Complete the fields in step using the entry table below.
5. Click **Create** once.
6. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Profile name** * | Enter the description from the approved source or decision; it must distinguish this record from others. |
| **Status** * | Choose : Active, Inactive. |
| **Description** | Copy the value from the source document or approved setup sheet; do not invent missing data. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## PIL-R05 — Add: Import / Export

**For :** Authorized administrator

**Goal :** Register a new Import / Export record for your operations.

**Before you start :** Your profile can view and create Import / Export. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **Security › Import / Export**.
2. Search for the name or code to check that the record does not exist.
3. Click **New**.
4. Complete the fields in step **Routine** using the entry table below.
5. Click **Next**.
6. Complete the fields in step **Mapping** using the entry table below.
7. Click **Create** once.
8. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Module** * | Choose : Equilibra · Accounting, Pilotis · Administration, Transvia · Transport, Mercantis · Commerce & Inventory, Talencia · HR & Payroll. |
| **Label** * | Enter the description from the approved source or decision; it must distinguish this record from others. |
| **Main table** * | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Parent tables** | Copy the value from the source document or approved setup sheet; do not invent missing data. Comma-separated; keys resolved by natural code |
| **Child tables** | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **File headers (column order)** * | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Column → field mapping** | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Default values (table.field=value,…)** | Copy the value from the source document or approved setup sheet; do not invent missing data. Constants, now(), current_user, current_branch |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## PIL-R06 — Add: Servers

**For :** Authorized administrator

**Goal :** Register a new Servers record for your operations.

**Before you start :** Your profile can view and create Servers. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **Mail client › Servers**.
2. Search for the name or code to check that the record does not exist.
3. Click **New**.
4. Complete the fields in step **Receipt** using the entry table below.
5. Click **Next**.
6. Complete the fields in step **Sending** using the entry table below.
7. Click **Create** once.
8. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Description** * | Enter the description from the approved source or decision; it must distinguish this record from others. |
| **Protocol** * | Choose : IMAP, POP. |
| **Server** * | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Carriage** * | Enter the approved number. Suggested value: 993. Minimum: 0. IMAP 993 / 143 · POP 995 / 110 |
| **Certificate** * | Choose : Valid certificate, Certificate not validated, No certificate. |
| **Server type** * | Choose : SMTP server, Mail function, Sendmail. |
| **Server** | Copy the value from the source document or approved setup sheet; do not invent missing data. Shown when Server type = SMTP server. |
| **Carriage** | Enter the approved number. Suggested value: 465. Minimum: 0. 465 (SSL) · 587 (STARTTLS) · 25 Shown when Server type = SMTP server. |
| **Secure sign-in** * | Choose : Enabled, Deactivated. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## PIL-R07 — Add: E-mail accounts

**For :** Authorized administrator

**Goal :** Register a new E-mail accounts record for your operations.

**Before you start :** Your profile can view and create E-mail accounts. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **Mail client › E-mail accounts**.
2. Search for the name or code to check that the record does not exist.
3. Click **New**.
4. Complete the fields in step using the entry table below.
5. Click **Create** once.
6. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **User** | Select the existing record matching your source. |
| **Server** * | Select the existing record matching your source. |
| **E-mail** * | Enter the work address used; example: aline.nana@amour-mezam.example. |
| **Username** | Copy the value from the source document or approved setup sheet; do not invent missing data. Default: the e-mail. |
| **Password** | Enter an individual password that meets policy; do not reuse a shared password. Encrypted; left empty = unchanged. |
| **System account (automatic sending)** | Switch on only when this rule applies; otherwise leave it off. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## PIL-R08 — Add: Triggers

**For :** Authorized administrator

**Goal :** Register a new Triggers record for your operations.

**Before you start :** Your profile can view and create Triggers. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **Monitoring › Triggers**.
2. Search for the name or code to check that the record does not exist.
3. Click **New**.
4. Complete the fields in step using the entry table below.
5. Click **Create** once.
6. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Module** * | Choose : Equilibra · Accounting, Pilotis · Administration, Transvia · Transport, Mercantis · Commerce & Inventory, Talencia · HR & Payroll. |
| **Action (screen / controller)** * | Copy the value from the source document or approved setup sheet; do not invent missing data. e.g. salaries, payments, parcels |
| **Tracked functions** * | Choose : create, edit, delete, valid, invalid, lock, unlock, attrib, simulation, open, close, update, deliver, cancel, login, restore, suspend, stop. |
| **Label** * | Enter the description from the approved source or decision; it must distinguish this record from others. |
| **Status** * | Choose : Active, Inactive. |
| **Replication** * | Choose : No, Sending, Receipt, Send/Receive. |
| **Message template** | Copy the value from the source document or approved setup sheet; do not invent missing data. Variables: {utilisateur} {fonction} {action} {id} {date} |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

# Solve common problems

### The documented button is missing
Check your active module, branch and record status. Read the task prerequisites. Give the administrator your username, record reference and button name; never give your password. An action reserved for another role is unavailable to your account.

### A field stays red or rejects a value
Read the message below it. Check the date format, digits, list selection and fields made required by another choice. Correct the value and save once. An already-used reference calls for finding the existing record.

### A list or report is empty
Clear search and filters, check branch and dates, then reload. For a report, apply its parameters with the generation button. An empty list does not mean records were deleted.

### An error appears after payment or validation
Record the reference and exact message. Review the detail, history and relevant journal before retrying. Concurrent writes can fail on a SQLite installation. An on-screen error does not prove no movement occurred: never repeat a payment without checking.

### A document does not print or a message does not arrive
Check preview/PDF, downloads and the print queue. For email or SMS, inspect status and error. “Queued” or “sent” alone does not certify actual delivery. Ask the recipient or service owner to check.

# Understand the terms

### Branch
A work site that limits visible data and operations. One company can have several branches.

### Profile and privilege
A profile groups permissions. A privilege permits a specific action. Module access does not automatically grant every permission within it.

### Draft, validation and closure
A draft prepares work. Validation applies the effects described by its task. Closing locks a period or session; it does not replace payment.

### History
The record’s action trail: author, date and operation. Also check the financial journal when money is involved.

### XAF
Central African CFA franc. Enter a number in monetary fields without adding “XAF” to the value.

### An HTML document change is not visible
Check document type, company/branch scope, active layout and preview. Each type supplies its own properties. A variable missing from that type’s list does not become available by typing it into HTML. Keep a copy before editing a layout.

### Backup, import and restore
A backup preserves a restorable state. Importing an archive adds it to the list; restoring replaces data in the announced scope. A CSV export extracts data and is not a full backup.

### Document property
A value supplied to the layout at rendering time, such as number, name or amount. The layout controls position and appearance; it must not invent missing data.

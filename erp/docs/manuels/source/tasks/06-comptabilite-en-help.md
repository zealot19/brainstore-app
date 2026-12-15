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

### A payroll import batch stays Partial
Open its operations and record errors. A known case conflicts between PAIE journal prefixes (42, 43, 44, 66) and an operation from 6412 to 5711. Have mapping/journal corrections approved; do not pay employees a second time. Retry only affected operations after correction.

### A monthly import is missing from a weekly report
The import may be dated at month-end. Check operation accounting dates and report boundaries; an earlier cutoff excludes them.

### Financial year and closed period
The financial year is the reference accounting year. A closed period is locked for affected operations. Reopening requires the permission and checks in its procedure; do not change a date to bypass the lock.

### Reversal
A new inverse entry corrects a validated entry while preserving its trail. Review and separately validate the inverse draft.

### Journal, account and supporting document
A journal groups a category of entries. An account classifies their nature. A supporting document substantiates the operation. Journal/template rules can restrict permitted accounts.

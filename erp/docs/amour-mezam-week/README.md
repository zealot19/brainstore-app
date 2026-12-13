# Amour Mezam — simulated business week

Status: execution in progress. This report will be replaced with verified results at close.

The company was created in the browser on an isolated local SQLite clone at http://127.0.0.1:8780/. The original database remains unchanged. Two branches (Douala and Bamenda), 19 fictional staff accounts and HR contracts, five installed modules, two buses/drivers, 14 planned trips, 100 filters and synthetic opening funds were prepared. Only the IT account is a superuser. Role presets are the app’s existing operational profiles; branch/treasury assignments remain explicit. No product fixes are part of this exercise.

The simulated week is 14–20 December 2026, compressed using a clock in the isolated QA settings. It is not seven days of elapsed observation. Browser sessions will verify each role’s visible workflows; authenticated HTTP requests with CSRF checks will exercise repeated daily transactions. Records will distinguish the methods.

Daily scenarios: logins and personal tasks; sales counters, tickets/reservations/baggage, departure checks, dispatch, destination parcel receipt and partial handovers, shop purchasing/POS/stock, counter counting and independent settlement. Midweek: employee leave request and HR approval. Friday/Saturday: monthly December payroll preparation, separate approval and payment, employee payslip access. Sunday: management reporting, accounting imports, permission boundaries, backups, reconciliation and closing assessment.

External email, SMS providers, remote synchronization, physical printers and real bank transfers are not exercised. Test-only accounts use `AmourWeek2026!` following the administrator’s required first-login password change.

See [staff roster](staff-roster.json) for exact fictional people, jobs, roles, branches and effective privileges. Setup script prepares references only; `run_day.py` records daily requests. Database and detailed local runtime files remain under `erp/var/amour-mezam-week/`.

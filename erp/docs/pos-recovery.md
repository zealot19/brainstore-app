# Resume a counter sale after an interruption

Version 1 · 20 December 2026

Goal: recover your saved cart and determine whether an interrupted checkout already completed.

Before you start: use your own cashier account with **BUSINESS.point_de_vente.sell**, an assigned branch and an authorized cash desk. The branch server and LAN must be powered. This is server-side recovery, not an offline browser application.

1. Open **Commerce → Point de vente** and choose your cash desk.
2. Add articles, customer and payment details. Wait for the saved-cart status before leaving the page. Changes save after approximately half a second while connected.
3. Click **Encaisser** once. Keep the same sale reference while the result is uncertain.
4. If the connection or PC stops, reopen the same cash desk using the same account. Your saved cart returns. Values edited immediately before a failure may not yet be saved; the status reports unsuccessful saves.
5. If checkout completed, the page displays its original number and **Ouvrir le ticket**. Print the existing ticket. The completed cart is locked.
6. If the saved cart is still open, check its details and submit the same sale. An unchanged retry returns the original document if it already completed. It does not create another invoice, stock exit, receipt or daily counter increment.
7. Click **Nouvelle vente** only after resolving the previous sale. For an open cart, confirm its abandonment. **Vider** clears the current cart; it does not cancel a completed sale.

Result: the server retains one checkout receipt for each request reference. Reusing that reference with changed details is rejected. After a real business correction, use the normal cancellation/refund procedure; never start a new sale merely to obtain another copy of a receipt.

If the draft is reported changed or completed, reload and review the result. Do not use several tabs for the same account and cash desk. Another cashier cannot see your private recovery reference, although normal authorized daily sales remain visible. Draft recovery does not survive loss of the branch database unless the database and keys were backed up. Checkout receipts stay local to that branch database; they are not an independent payment authorization or cloud failover service.

Checkout identities are excluded from module restore and replication so a routine restore cannot replace their recovery references. Include the entire database in the native disaster-recovery backup.

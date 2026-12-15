---
titre: Mercantis · Buy, sell and manage stock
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

## MER-achat-demande — Enter a purchases price request

**For :** Buyer

**Goal :** Record a standalone purchases document when there is no source document to convert.

**Before you start :** You can create documents in Purchases. The supplier, items, units and any warehouse exist. If a source document exists, use the corresponding conversion task to preserve the document chain.

1. Open **Purchases › Price requests**.
2. Click **New request**.
3. Choose **Branch**.
4. Choose **Supplier**; example: Central Supplies.
5. Enter the actual document **Date**.
6. In **Item**, enter an existing reference and select its suggestion.
7. Check **Description**; example: Engine filter.
8. Enter **Qty**; example: 4 units.
9. Click **Add an item** for each additional line.
10. Review quantities and totals before clicking **Create**.
11. Keep the generated number and open **Detail**.


**Result :** The request exists; it neither delivers goods nor pays money.

**If something goes wrong :** A missing item or partner must first be created or made accessible. A price below minimum or credit limit can block a sale. Correct the selection or obtain an authorized decision; do not create another partner to bypass the control.

## MER-achat-devis — Enter a purchases quotation

**For :** Buyer

**Goal :** Record a standalone purchases document when there is no source document to convert.

**Before you start :** You can create documents in Purchases. The supplier, items, units and any warehouse exist. If a source document exists, use the corresponding conversion task to preserve the document chain.

1. Open **Purchases › Quote**.
2. Click **New quote**.
3. Choose **Branch**.
4. Choose **Supplier**; example: Central Supplies.
5. Enter the actual document **Date**.
6. Copy **Supplier no.** from the received document.
7. Enter **Validity (days)**; example: 30 days.
8. In **Item**, enter an existing reference and select its suggestion.
9. Check **Description**; example: Engine filter.
10. Enter **Qty**; example: 4 units.
11. Enter **Unit price excl. tax**; example: XAF 10000, then **Disc. %** if a line discount is approved.
12. Check **VAT**, **Withholding tax**, **Excise duty** and discounts against the source document; do not blindly reuse example values.
13. Click **Add an item** for each additional line.
14. Review quantities and totals before clicking **Create**.
15. Keep the generated number and open **Detail**.


**Result :** The quotation exists as a draft for review, printing and conversion.

**If something goes wrong :** A missing item or partner must first be created or made accessible. A price below minimum or credit limit can block a sale. Correct the selection or obtain an authorized decision; do not create another partner to bypass the control.

## MER-achat-commande — Enter a purchases order

**For :** Buyer

**Goal :** Record a standalone purchases document when there is no source document to convert.

**Before you start :** You can create documents in Purchases. The supplier, items, units and any warehouse exist. If a source document exists, use the corresponding conversion task to preserve the document chain.

1. Open **Purchases › Orders**.
2. Click **New order**.
3. Choose **Branch**.
4. Choose **Supplier**; example: Central Supplies.
5. Enter the actual document **Date**.
6. Copy **Supplier no.** from the received document.
7. In **Item**, enter an existing reference and select its suggestion.
8. Check **Description**; example: Engine filter.
9. Enter **Qty**; example: 4 units.
10. Enter **Unit price excl. tax**; example: XAF 10000, then **Disc. %** if a line discount is approved.
11. Check **VAT**, **Withholding tax**, **Excise duty** and discounts against the source document; do not blindly reuse example values.
12. Click **Add an item** for each additional line.
13. Review quantities and totals before clicking **Create**.
14. Keep the generated number and open **Detail**.


**Result :** The order exists; deliveries and payments still need to be completed.

**If something goes wrong :** A missing item or partner must first be created or made accessible. A price below minimum or credit limit can block a sale. Correct the selection or obtain an authorized decision; do not create another partner to bypass the control.

## MER-achat-livraison — Enter a purchases delivery note

**For :** Buyer

**Goal :** Record a standalone purchases document when there is no source document to convert.

**Before you start :** You can create documents in Purchases. The supplier, items, units and any warehouse exist. If a source document exists, use the corresponding conversion task to preserve the document chain.

1. Open **Purchases › Deliveries**.
2. Click **New delivery**.
3. Choose **Branch**.
4. Choose **Supplier**; example: Central Supplies.
5. Enter the actual document **Date**.
6. Copy **Supplier no.** from the received document.
7. Choose the relevant **Warehouse** before entering lines.
8. In **Item**, enter an existing reference and select its suggestion.
9. Check **Description**; example: Engine filter.
10. Enter **Qty**; example: 4 units.
11. Enter **Unit price excl. tax**; example: XAF 10000, then **Disc. %** if a line discount is approved.
12. Check **VAT**, **Withholding tax**, **Excise duty** and discounts against the source document; do not blindly reuse example values.
13. Click **Add an item** for each additional line.
14. Review quantities and totals before clicking **Create**.
15. Keep the generated number and open **Detail**.


**Result :** The note exists; use the delivery-validation task after physically checking the goods.

**If something goes wrong :** A missing item or partner must first be created or made accessible. A price below minimum or credit limit can block a sale. Correct the selection or obtain an authorized decision; do not create another partner to bypass the control.

## MER-achat-retour — Enter a purchases return note

**For :** Buyer

**Goal :** Record a standalone purchases document when there is no source document to convert.

**Before you start :** You can create documents in Purchases. The supplier, items, units and any warehouse exist. If a source document exists, use the corresponding conversion task to preserve the document chain.

1. Open **Purchases › Returns**.
2. Click **New return**.
3. Choose **Branch**.
4. Choose **Supplier**; example: Central Supplies.
5. Enter the actual document **Date**.
6. Copy **Supplier no.** from the received document.
7. Choose the relevant **Warehouse** before entering lines.
8. In **Item**, enter an existing reference and select its suggestion.
9. Check **Description**; example: Engine filter.
10. Enter **Qty**; example: 4 units.
11. Enter **Unit price excl. tax**; example: XAF 10000, then **Disc. %** if a line discount is approved.
12. Check **VAT**, **Withholding tax**, **Excise duty** and discounts against the source document; do not blindly reuse example values.
13. Click **Add an item** for each additional line.
14. Review quantities and totals before clicking **Create**.
15. Keep the generated number and open **Detail**.


**Result :** The note exists; validate the physical return before creating its linked credit note.

**If something goes wrong :** A missing item or partner must first be created or made accessible. A price below minimum or credit limit can block a sale. Correct the selection or obtain an authorized decision; do not create another partner to bypass the control.

## MER-achat-facture — Enter a purchases invoice

**For :** Buyer

**Goal :** Record a standalone purchases document when there is no source document to convert.

**Before you start :** You can create documents in Purchases. The supplier, items, units and any warehouse exist. If a source document exists, use the corresponding conversion task to preserve the document chain.

1. Open **Purchases › Invoices**.
2. Click **New invoice**.
3. Choose **Branch**.
4. Choose **Supplier**; example: Central Supplies.
5. Enter the actual document **Date**.
6. Copy **Supplier no.** from the received document.
7. Choose the relevant **Warehouse** before entering lines.
8. In **Item**, enter an existing reference and select its suggestion.
9. Check **Description**; example: Engine filter.
10. Enter **Qty**; example: 4 units.
11. Enter **Unit price excl. tax**; example: XAF 10000, then **Disc. %** if a line discount is approved.
12. Check **VAT**, **Withholding tax**, **Excise duty** and discounts against the source document; do not blindly reuse example values.
13. Click **Add an item** for each additional line.
14. Choose **Payment method** and **Payment term (d)**.
15. Leave **Advance (XAF)** at zero unless an actual advance is received or paid. An authorized advance requires **Advance treasury account**.
16. Review quantities and totals before clicking **Create**.
17. Keep the generated number and open **Detail**.


**Result :** The numbered invoice shows the outstanding amount; review linked stock movements and settlements.

**If something goes wrong :** A missing item or partner must first be created or made accessible. A price below minimum or credit limit can block a sale. Correct the selection or obtain an authorized decision; do not create another partner to bypass the control.

## MER-achat-avoir — Enter a purchases credit note

**For :** Buyer

**Goal :** Record a standalone purchases document when there is no source document to convert.

**Before you start :** You can create documents in Purchases. The supplier, items, units and any warehouse exist. If a source document exists, use the corresponding conversion task to preserve the document chain.

1. Open **Purchases › Credit notes**.
2. Click **New credit note**.
3. Choose **Branch**.
4. Choose **Supplier**; example: Central Supplies.
5. Enter the actual document **Date**.
6. Copy **Supplier no.** from the received document.
7. Choose the **Reason** matching the supporting document: returned goods, returned packaging or off-invoice reduction.
8. In **Item**, enter an existing reference and select its suggestion.
9. Check **Description**; example: Engine filter.
10. Enter **Qty**; example: 4 units.
11. Enter **Unit price excl. tax**; example: XAF 10000, then **Disc. %** if a line discount is approved.
12. Check **VAT**, **Withholding tax**, **Excise duty** and discounts against the source document; do not blindly reuse example values.
13. Click **Add an item** for each additional line.
14. Review quantities and totals before clicking **Create**.
15. Keep the generated number and open **Detail**.


**Result :** The credit note exists; refunding or offsetting it is a separate job.

**If something goes wrong :** A missing item or partner must first be created or made accessible. A price below minimum or credit limit can block a sale. Correct the selection or obtain an authorized decision; do not create another partner to bypass the control.

## MER-achat-demande-devis — Prepare a quotation from a request — purchases

**For :** Buyer

**Goal :** Keep the source and new document linked to track quantities, stock and outstanding amounts.

**Before you start :** The source exists and is not cancelled. Your profile permits conversion. Also check quotation validity where relevant.

1. Open **Purchases › Price requests**.
2. Search for the original document number.
3. Open **Detail** and check the partner and existing linked documents.
4. Open **Actions**.
5. Click **Transformer en devis**.
6. In the new editor, check the **depuis** reference to the source document.
7. Check branch, partner and the new document date.
8. Check copied **Qty**, **Unit price excl. tax** and taxes; do not exceed remaining convertible quantities.
9. Click **Create**.
10. Open the new document detail and check its **Document chain**.


**Result :** The new document is numbered and linked to the source. Check its state and amounts without entering a second independent document.

**If something goes wrong :** Conversion refused: check state, expiry and quantities already converted. Review the document chain before creating again; a child document may already exist.

## MER-achat-devis-commande — Turn an accepted quotation into an order — purchases

**For :** Buyer

**Goal :** Keep the source and new document linked to track quantities, stock and outstanding amounts.

**Before you start :** The source exists and is not cancelled. Your profile permits conversion. Also check quotation validity where relevant.

1. Open **Purchases › Quote**.
2. Search for the original document number.
3. Open **Detail** and check the partner and existing linked documents.
4. Open **Actions**.
5. Click **Convert to order**.
6. In the new editor, check the **depuis** reference to the source document.
7. Check branch, partner and the new document date.
8. Check copied **Qty**, **Unit price excl. tax** and taxes; do not exceed remaining convertible quantities.
9. Click **Create**.
10. Open the new document detail and check its **Document chain**.


**Result :** The new document is numbered and linked to the source. Check its state and amounts without entering a second independent document.

**If something goes wrong :** Conversion refused: check state, expiry and quantities already converted. Review the document chain before creating again; a child document may already exist.

## MER-achat-devis-facture — Invoice an accepted quotation — purchases

**For :** Buyer

**Goal :** Keep the source and new document linked to track quantities, stock and outstanding amounts.

**Before you start :** The source exists and is not cancelled. Your profile permits conversion. Also check quotation validity where relevant.

1. Open **Purchases › Quote**.
2. Search for the original document number.
3. Open **Detail** and check the partner and existing linked documents.
4. Open **Actions**.
5. Click **Create the invoice**.
6. In the new editor, check the **depuis** reference to the source document.
7. Check branch, partner and the new document date.
8. Check copied **Qty**, **Unit price excl. tax** and taxes; do not exceed remaining convertible quantities.
9. Click **Create**.
10. Open the new document detail and check its **Document chain**.


**Result :** The new document is numbered and linked to the source. Check its state and amounts without entering a second independent document.

**If something goes wrong :** Conversion refused: check state, expiry and quantities already converted. Review the document chain before creating again; a child document may already exist.

## MER-achat-commande-livraison — Receive part of an order — purchases

**For :** Buyer

**Goal :** Keep the source and new document linked to track quantities, stock and outstanding amounts.

**Before you start :** The source exists and is not cancelled. Your profile permits conversion. Also check quotation validity where relevant.

1. Open **Purchases › Orders**.
2. Search for the original document number.
3. Open **Detail** and check the partner and existing linked documents.
4. Open **Actions**.
5. Click **Create the delivery**.
6. In the new editor, check the **depuis** reference to the source document.
7. Check branch, partner and the new document date.
8. Choose the **Warehouse** for the physical movement.
9. In **Qty**, enter only what is actually received, delivered or returned; example: 4 out of 10 expected.
10. Click **Create**.
11. Open the new document detail and check its **Document chain**.


**Result :** The linked note is created, but you must still use Validate delivery after physical checks.

**If something goes wrong :** Conversion refused: check state, expiry and quantities already converted. Review the document chain before creating again; a child document may already exist.

## MER-achat-commande-facture — Invoice an order — purchases

**For :** Buyer

**Goal :** Keep the source and new document linked to track quantities, stock and outstanding amounts.

**Before you start :** The source exists and is not cancelled. Your profile permits conversion. Also check quotation validity where relevant.

1. Open **Purchases › Orders**.
2. Search for the original document number.
3. Open **Detail** and check the partner and existing linked documents.
4. Open **Actions**.
5. Click **Create the invoice**.
6. In the new editor, check the **depuis** reference to the source document.
7. Check branch, partner and the new document date.
8. Check copied **Qty**, **Unit price excl. tax** and taxes; do not exceed remaining convertible quantities.
9. Click **Create**.
10. Open the new document detail and check its **Document chain**.


**Result :** The new document is numbered and linked to the source. Check its state and amounts without entering a second independent document.

**If something goes wrong :** Conversion refused: check state, expiry and quantities already converted. Review the document chain before creating again; a child document may already exist.

## MER-achat-livraison-facture — Invoice an existing delivery — purchases

**For :** Buyer

**Goal :** Keep the source and new document linked to track quantities, stock and outstanding amounts.

**Before you start :** The source exists and is not cancelled. Your profile permits conversion. Also check quotation validity where relevant.

1. Open **Purchases › Deliveries**.
2. Search for the original document number.
3. Open **Detail** and check the partner and existing linked documents.
4. Open **Actions**.
5. Click **Create the invoice**.
6. In the new editor, check the **depuis** reference to the source document.
7. Check branch, partner and the new document date.
8. Check copied **Qty**, **Unit price excl. tax** and taxes; do not exceed remaining convertible quantities.
9. Click **Create**.
10. Open the new document detail and check its **Document chain**.


**Result :** The new document is numbered and linked to the source. Check its state and amounts without entering a second independent document.

**If something goes wrong :** Conversion refused: check state, expiry and quantities already converted. Review the document chain before creating again; a child document may already exist.

## MER-achat-livraison-retour — Prepare a return from a delivery — purchases

**For :** Buyer

**Goal :** Keep the source and new document linked to track quantities, stock and outstanding amounts.

**Before you start :** The source exists and is not cancelled. Your profile permits conversion. Also check quotation validity where relevant.

1. Open **Purchases › Deliveries**.
2. Search for the original document number.
3. Open **Detail** and check the partner and existing linked documents.
4. Open **Actions**.
5. Click **Créer un retour**.
6. In the new editor, check the **depuis** reference to the source document.
7. Check branch, partner and the new document date.
8. Choose the **Warehouse** for the physical movement.
9. In **Qty**, enter only what is actually received, delivered or returned; example: 4 out of 10 expected.
10. Click **Create**.
11. Open the new document detail and check its **Document chain**.


**Result :** The linked return is created; validate the return before creating its credit note.

**If something goes wrong :** Conversion refused: check state, expiry and quantities already converted. Review the document chain before creating again; a child document may already exist.

## MER-achat-retour-avoir — Issue a credit note for a return — purchases

**For :** Buyer

**Goal :** Keep the source and new document linked to track quantities, stock and outstanding amounts.

**Before you start :** The source exists and is not cancelled. Your profile permits conversion. Also check quotation validity where relevant.

1. Open **Purchases › Returns**.
2. Search for the original document number.
3. Open **Detail** and check the partner and existing linked documents.
4. Open **Actions**.
5. Click **Create the credit note**.
6. In the new editor, check the **depuis** reference to the source document.
7. Check branch, partner and the new document date.
8. Check copied **Qty**, **Unit price excl. tax** and taxes; do not exceed remaining convertible quantities.
9. Choose the **Reason** matching the actual correction.
10. Click **Create**.
11. Open the new document detail and check its **Document chain**.


**Result :** The credit note stays linked to the source; use Refund / offset for financial settlement.

**If something goes wrong :** Conversion refused: check state, expiry and quantities already converted. Review the document chain before creating again; a child document may already exist.

## MER-achat-facture-avoir — Correct an invoice value with a credit note — purchases

**For :** Buyer

**Goal :** Keep the source and new document linked to track quantities, stock and outstanding amounts.

**Before you start :** The source exists and is not cancelled. Your profile permits conversion. Also check quotation validity where relevant.

1. Open **Purchases › Invoices**.
2. Search for the original document number.
3. Open **Detail** and check the partner and existing linked documents.
4. Open **Actions**.
5. Click **Create the credit note**.
6. In the new editor, check the **depuis** reference to the source document.
7. Check branch, partner and the new document date.
8. Check copied **Qty**, **Unit price excl. tax** and taxes; do not exceed remaining convertible quantities.
9. Choose the **Reason** matching the actual correction.
10. Click **Create**.
11. Open the new document detail and check its **Document chain**.


**Result :** The credit note stays linked to the source; use Refund / offset for financial settlement.

**If something goes wrong :** Conversion refused: check state, expiry and quantities already converted. Review the document chain before creating again; a child document may already exist.

## MER-achat-livraison-validate — Validate delivery — purchases

**For :** Authorized stock clerk

**Goal :** Record the actual goods movement after counting.

**Before you start :** The linked note exists, its warehouse is set and the physical movement has been checked. You can validate deliveries/returns.

1. Open **Purchases › Deliveries**.
2. Open the note and compare each quantity with the physical count.
3. Use **Edit** to correct a draft before validating it.
4. Click **Validate the delivery**.
5. Confirm with **Validate the delivery**.
6. Check state and lines in **Stock management › History**.
7. Return to the source to check delivered or returned quantities.


**Result :** The physical movement is recorded once with its document reference. An additional manual stock entry/exit would duplicate it.

**If something goes wrong :** Insufficient stock, expired lot or quantity above the remaining amount: correct the note or have stock checked; do not force a negative quantity.

## MER-achat-retour-validate — Validate return — purchases

**For :** Authorized stock clerk

**Goal :** Record the actual goods movement after counting.

**Before you start :** The linked note exists, its warehouse is set and the physical movement has been checked. You can validate deliveries/returns.

1. Open **Purchases › Returns**.
2. Open the note and compare each quantity with the physical count.
3. Use **Edit** to correct a draft before validating it.
4. Click **Validate the return**.
5. Confirm with **Validate the return**.
6. Check state and lines in **Stock management › History**.
7. Return to the source to check delivered or returned quantities.


**Result :** The physical movement is recorded once with its document reference. An additional manual stock entry/exit would duplicate it.

**If something goes wrong :** Insufficient stock, expired lot or quantity above the remaining amount: correct the note or have stock checked; do not force a negative quantity.

## MER-vente-demande — Enter a sales price request

**For :** Sales clerk

**Goal :** Record a standalone sales document when there is no source document to convert.

**Before you start :** You can create documents in Sales. The customer, items, units and any warehouse exist. If a source document exists, use the corresponding conversion task to preserve the document chain.

1. Open **Sales › Price requests**.
2. Click **New request**.
3. Choose **Branch**.
4. Choose **Customer**; example: Horizon School.
5. Enter the actual document **Date**.
6. In **Item**, enter an existing reference and select its suggestion.
7. Check **Description**; example: Engine filter.
8. Enter **Qty**; example: 4 units.
9. Click **Add an item** for each additional line.
10. Review quantities and totals before clicking **Create**.
11. Keep the generated number and open **Detail**.


**Result :** The request exists; it neither delivers goods nor pays money.

**If something goes wrong :** A missing item or partner must first be created or made accessible. A price below minimum or credit limit can block a sale. Correct the selection or obtain an authorized decision; do not create another partner to bypass the control.

## MER-vente-devis — Enter a sales quotation

**For :** Sales clerk

**Goal :** Record a standalone sales document when there is no source document to convert.

**Before you start :** You can create documents in Sales. The customer, items, units and any warehouse exist. If a source document exists, use the corresponding conversion task to preserve the document chain.

1. Open **Sales › Quote**.
2. Click **New quote**.
3. Choose **Branch**.
4. Choose **Customer**; example: Horizon School.
5. Enter the actual document **Date**.
6. Enter **Validity (days)**; example: 30 days.
7. In **Item**, enter an existing reference and select its suggestion.
8. Check **Description**; example: Engine filter.
9. Enter **Qty**; example: 4 units.
10. Enter **Unit price excl. tax**; example: XAF 10000, then **Disc. %** if a line discount is approved.
11. Check **VAT**, **Withholding tax**, **Excise duty** and discounts against the source document; do not blindly reuse example values.
12. Click **Add an item** for each additional line.
13. Review quantities and totals before clicking **Create**.
14. Keep the generated number and open **Detail**.


**Result :** The quotation exists as a draft for review, printing and conversion.

**If something goes wrong :** A missing item or partner must first be created or made accessible. A price below minimum or credit limit can block a sale. Correct the selection or obtain an authorized decision; do not create another partner to bypass the control.

## MER-vente-commande — Enter a sales order

**For :** Sales clerk

**Goal :** Record a standalone sales document when there is no source document to convert.

**Before you start :** You can create documents in Sales. The customer, items, units and any warehouse exist. If a source document exists, use the corresponding conversion task to preserve the document chain.

1. Open **Sales › Orders**.
2. Click **New order**.
3. Choose **Branch**.
4. Choose **Customer**; example: Horizon School.
5. Enter the actual document **Date**.
6. In **Item**, enter an existing reference and select its suggestion.
7. Check **Description**; example: Engine filter.
8. Enter **Qty**; example: 4 units.
9. Enter **Unit price excl. tax**; example: XAF 10000, then **Disc. %** if a line discount is approved.
10. Check **VAT**, **Withholding tax**, **Excise duty** and discounts against the source document; do not blindly reuse example values.
11. Click **Add an item** for each additional line.
12. Review quantities and totals before clicking **Create**.
13. Keep the generated number and open **Detail**.


**Result :** The order exists; deliveries and payments still need to be completed.

**If something goes wrong :** A missing item or partner must first be created or made accessible. A price below minimum or credit limit can block a sale. Correct the selection or obtain an authorized decision; do not create another partner to bypass the control.

## MER-vente-livraison — Enter a sales delivery note

**For :** Sales clerk

**Goal :** Record a standalone sales document when there is no source document to convert.

**Before you start :** You can create documents in Sales. The customer, items, units and any warehouse exist. If a source document exists, use the corresponding conversion task to preserve the document chain.

1. Open **Sales › Deliveries**.
2. Click **New delivery**.
3. Choose **Branch**.
4. Choose **Customer**; example: Horizon School.
5. Enter the actual document **Date**.
6. Choose the relevant **Warehouse** before entering lines.
7. In **Item**, enter an existing reference and select its suggestion.
8. Check **Description**; example: Engine filter.
9. Enter **Qty**; example: 4 units.
10. Enter **Unit price excl. tax**; example: XAF 10000, then **Disc. %** if a line discount is approved.
11. Check **VAT**, **Withholding tax**, **Excise duty** and discounts against the source document; do not blindly reuse example values.
12. Click **Add an item** for each additional line.
13. Review quantities and totals before clicking **Create**.
14. Keep the generated number and open **Detail**.


**Result :** The note exists; use the delivery-validation task after physically checking the goods.

**If something goes wrong :** A missing item or partner must first be created or made accessible. A price below minimum or credit limit can block a sale. Correct the selection or obtain an authorized decision; do not create another partner to bypass the control.

## MER-vente-retour — Enter a sales return note

**For :** Sales clerk

**Goal :** Record a standalone sales document when there is no source document to convert.

**Before you start :** You can create documents in Sales. The customer, items, units and any warehouse exist. If a source document exists, use the corresponding conversion task to preserve the document chain.

1. Open **Sales › Returns**.
2. Click **New return**.
3. Choose **Branch**.
4. Choose **Customer**; example: Horizon School.
5. Enter the actual document **Date**.
6. Choose the relevant **Warehouse** before entering lines.
7. In **Item**, enter an existing reference and select its suggestion.
8. Check **Description**; example: Engine filter.
9. Enter **Qty**; example: 4 units.
10. Enter **Unit price excl. tax**; example: XAF 10000, then **Disc. %** if a line discount is approved.
11. Check **VAT**, **Withholding tax**, **Excise duty** and discounts against the source document; do not blindly reuse example values.
12. Click **Add an item** for each additional line.
13. Review quantities and totals before clicking **Create**.
14. Keep the generated number and open **Detail**.


**Result :** The note exists; validate the physical return before creating its linked credit note.

**If something goes wrong :** A missing item or partner must first be created or made accessible. A price below minimum or credit limit can block a sale. Correct the selection or obtain an authorized decision; do not create another partner to bypass the control.

## MER-vente-facture — Enter a sales invoice

**For :** Sales clerk

**Goal :** Record a standalone sales document when there is no source document to convert.

**Before you start :** You can create documents in Sales. The customer, items, units and any warehouse exist. If a source document exists, use the corresponding conversion task to preserve the document chain.

1. Open **Sales › Invoices**.
2. Click **New invoice**.
3. Choose **Branch**.
4. Choose **Customer**; example: Horizon School.
5. Enter the actual document **Date**.
6. In **Item**, enter an existing reference and select its suggestion.
7. Check **Description**; example: Engine filter.
8. Enter **Qty**; example: 4 units.
9. Enter **Unit price excl. tax**; example: XAF 10000, then **Disc. %** if a line discount is approved.
10. Check **VAT**, **Withholding tax**, **Excise duty** and discounts against the source document; do not blindly reuse example values.
11. Click **Add an item** for each additional line.
12. Choose **Payment method** and **Payment term (d)**.
13. Leave **Advance (XAF)** at zero unless an actual advance is received or paid. An authorized advance requires **Advance treasury account**.
14. Review quantities and totals before clicking **Create**.
15. Keep the generated number and open **Detail**.


**Result :** The numbered invoice shows the outstanding amount; review linked stock movements and settlements.

**If something goes wrong :** A missing item or partner must first be created or made accessible. A price below minimum or credit limit can block a sale. Correct the selection or obtain an authorized decision; do not create another partner to bypass the control.

## MER-vente-avoir — Enter a sales credit note

**For :** Sales clerk

**Goal :** Record a standalone sales document when there is no source document to convert.

**Before you start :** You can create documents in Sales. The customer, items, units and any warehouse exist. If a source document exists, use the corresponding conversion task to preserve the document chain.

1. Open **Sales › Credit notes**.
2. Click **New credit note**.
3. Choose **Branch**.
4. Choose **Customer**; example: Horizon School.
5. Enter the actual document **Date**.
6. Choose the **Reason** matching the supporting document: returned goods, returned packaging or off-invoice reduction.
7. In **Item**, enter an existing reference and select its suggestion.
8. Check **Description**; example: Engine filter.
9. Enter **Qty**; example: 4 units.
10. Enter **Unit price excl. tax**; example: XAF 10000, then **Disc. %** if a line discount is approved.
11. Check **VAT**, **Withholding tax**, **Excise duty** and discounts against the source document; do not blindly reuse example values.
12. Click **Add an item** for each additional line.
13. Review quantities and totals before clicking **Create**.
14. Keep the generated number and open **Detail**.


**Result :** The credit note exists; refunding or offsetting it is a separate job.

**If something goes wrong :** A missing item or partner must first be created or made accessible. A price below minimum or credit limit can block a sale. Correct the selection or obtain an authorized decision; do not create another partner to bypass the control.

## MER-vente-demande-devis — Prepare a quotation from a request — sales

**For :** Sales clerk

**Goal :** Keep the source and new document linked to track quantities, stock and outstanding amounts.

**Before you start :** The source exists and is not cancelled. Your profile permits conversion. Also check quotation validity where relevant.

1. Open **Sales › Price requests**.
2. Search for the original document number.
3. Open **Detail** and check the partner and existing linked documents.
4. Open **Actions**.
5. Click **Transformer en devis**.
6. In the new editor, check the **depuis** reference to the source document.
7. Check branch, partner and the new document date.
8. Check copied **Qty**, **Unit price excl. tax** and taxes; do not exceed remaining convertible quantities.
9. Click **Create**.
10. Open the new document detail and check its **Document chain**.


**Result :** The new document is numbered and linked to the source. Check its state and amounts without entering a second independent document.

**If something goes wrong :** Conversion refused: check state, expiry and quantities already converted. Review the document chain before creating again; a child document may already exist.

## MER-vente-devis-commande — Turn an accepted quotation into an order — sales

**For :** Sales clerk

**Goal :** Keep the source and new document linked to track quantities, stock and outstanding amounts.

**Before you start :** The source exists and is not cancelled. Your profile permits conversion. Also check quotation validity where relevant.

1. Open **Sales › Quote**.
2. Search for the original document number.
3. Open **Detail** and check the partner and existing linked documents.
4. Open **Actions**.
5. Click **Convert to order**.
6. In the new editor, check the **depuis** reference to the source document.
7. Check branch, partner and the new document date.
8. Check copied **Qty**, **Unit price excl. tax** and taxes; do not exceed remaining convertible quantities.
9. Click **Create**.
10. Open the new document detail and check its **Document chain**.


**Result :** The new document is numbered and linked to the source. Check its state and amounts without entering a second independent document.

**If something goes wrong :** Conversion refused: check state, expiry and quantities already converted. Review the document chain before creating again; a child document may already exist.

## MER-vente-devis-facture — Invoice an accepted quotation — sales

**For :** Sales clerk

**Goal :** Keep the source and new document linked to track quantities, stock and outstanding amounts.

**Before you start :** The source exists and is not cancelled. Your profile permits conversion. Also check quotation validity where relevant.

1. Open **Sales › Quote**.
2. Search for the original document number.
3. Open **Detail** and check the partner and existing linked documents.
4. Open **Actions**.
5. Click **Create the invoice**.
6. In the new editor, check the **depuis** reference to the source document.
7. Check branch, partner and the new document date.
8. Check copied **Qty**, **Unit price excl. tax** and taxes; do not exceed remaining convertible quantities.
9. Click **Create**.
10. Open the new document detail and check its **Document chain**.


**Result :** The new document is numbered and linked to the source. Check its state and amounts without entering a second independent document.

**If something goes wrong :** Conversion refused: check state, expiry and quantities already converted. Review the document chain before creating again; a child document may already exist.

## MER-vente-commande-livraison — Prepare a partial order delivery — sales

**For :** Sales clerk

**Goal :** Keep the source and new document linked to track quantities, stock and outstanding amounts.

**Before you start :** The source exists and is not cancelled. Your profile permits conversion. Also check quotation validity where relevant.

1. Open **Sales › Orders**.
2. Search for the original document number.
3. Open **Detail** and check the partner and existing linked documents.
4. Open **Actions**.
5. Click **Create the delivery**.
6. In the new editor, check the **depuis** reference to the source document.
7. Check branch, partner and the new document date.
8. Choose the **Warehouse** for the physical movement.
9. In **Qty**, enter only what is actually received, delivered or returned; example: 4 out of 10 expected.
10. Click **Create**.
11. Open the new document detail and check its **Document chain**.


**Result :** The linked note is created, but you must still use Validate delivery after physical checks.

**If something goes wrong :** Conversion refused: check state, expiry and quantities already converted. Review the document chain before creating again; a child document may already exist.

## MER-vente-commande-facture — Invoice an order — sales

**For :** Sales clerk

**Goal :** Keep the source and new document linked to track quantities, stock and outstanding amounts.

**Before you start :** The source exists and is not cancelled. Your profile permits conversion. Also check quotation validity where relevant.

1. Open **Sales › Orders**.
2. Search for the original document number.
3. Open **Detail** and check the partner and existing linked documents.
4. Open **Actions**.
5. Click **Create the invoice**.
6. In the new editor, check the **depuis** reference to the source document.
7. Check branch, partner and the new document date.
8. Check copied **Qty**, **Unit price excl. tax** and taxes; do not exceed remaining convertible quantities.
9. Click **Create**.
10. Open the new document detail and check its **Document chain**.


**Result :** The new document is numbered and linked to the source. Check its state and amounts without entering a second independent document.

**If something goes wrong :** Conversion refused: check state, expiry and quantities already converted. Review the document chain before creating again; a child document may already exist.

## MER-vente-livraison-facture — Invoice an existing delivery — sales

**For :** Sales clerk

**Goal :** Keep the source and new document linked to track quantities, stock and outstanding amounts.

**Before you start :** The source exists and is not cancelled. Your profile permits conversion. Also check quotation validity where relevant.

1. Open **Sales › Deliveries**.
2. Search for the original document number.
3. Open **Detail** and check the partner and existing linked documents.
4. Open **Actions**.
5. Click **Create the invoice**.
6. In the new editor, check the **depuis** reference to the source document.
7. Check branch, partner and the new document date.
8. Check copied **Qty**, **Unit price excl. tax** and taxes; do not exceed remaining convertible quantities.
9. Click **Create**.
10. Open the new document detail and check its **Document chain**.


**Result :** The new document is numbered and linked to the source. Check its state and amounts without entering a second independent document.

**If something goes wrong :** Conversion refused: check state, expiry and quantities already converted. Review the document chain before creating again; a child document may already exist.

## MER-vente-livraison-retour — Prepare a return from a delivery — sales

**For :** Sales clerk

**Goal :** Keep the source and new document linked to track quantities, stock and outstanding amounts.

**Before you start :** The source exists and is not cancelled. Your profile permits conversion. Also check quotation validity where relevant.

1. Open **Sales › Deliveries**.
2. Search for the original document number.
3. Open **Detail** and check the partner and existing linked documents.
4. Open **Actions**.
5. Click **Créer un retour**.
6. In the new editor, check the **depuis** reference to the source document.
7. Check branch, partner and the new document date.
8. Choose the **Warehouse** for the physical movement.
9. In **Qty**, enter only what is actually received, delivered or returned; example: 4 out of 10 expected.
10. Click **Create**.
11. Open the new document detail and check its **Document chain**.


**Result :** The linked return is created; validate the return before creating its credit note.

**If something goes wrong :** Conversion refused: check state, expiry and quantities already converted. Review the document chain before creating again; a child document may already exist.

## MER-vente-retour-avoir — Issue a credit note for a return — sales

**For :** Sales clerk

**Goal :** Keep the source and new document linked to track quantities, stock and outstanding amounts.

**Before you start :** The source exists and is not cancelled. Your profile permits conversion. Also check quotation validity where relevant.

1. Open **Sales › Returns**.
2. Search for the original document number.
3. Open **Detail** and check the partner and existing linked documents.
4. Open **Actions**.
5. Click **Create the credit note**.
6. In the new editor, check the **depuis** reference to the source document.
7. Check branch, partner and the new document date.
8. Check copied **Qty**, **Unit price excl. tax** and taxes; do not exceed remaining convertible quantities.
9. Choose the **Reason** matching the actual correction.
10. Click **Create**.
11. Open the new document detail and check its **Document chain**.


**Result :** The credit note stays linked to the source; use Refund / offset for financial settlement.

**If something goes wrong :** Conversion refused: check state, expiry and quantities already converted. Review the document chain before creating again; a child document may already exist.

## MER-vente-facture-avoir — Correct an invoice value with a credit note — sales

**For :** Sales clerk

**Goal :** Keep the source and new document linked to track quantities, stock and outstanding amounts.

**Before you start :** The source exists and is not cancelled. Your profile permits conversion. Also check quotation validity where relevant.

1. Open **Sales › Invoices**.
2. Search for the original document number.
3. Open **Detail** and check the partner and existing linked documents.
4. Open **Actions**.
5. Click **Create the credit note**.
6. In the new editor, check the **depuis** reference to the source document.
7. Check branch, partner and the new document date.
8. Check copied **Qty**, **Unit price excl. tax** and taxes; do not exceed remaining convertible quantities.
9. Choose the **Reason** matching the actual correction.
10. Click **Create**.
11. Open the new document detail and check its **Document chain**.


**Result :** The credit note stays linked to the source; use Refund / offset for financial settlement.

**If something goes wrong :** Conversion refused: check state, expiry and quantities already converted. Review the document chain before creating again; a child document may already exist.

## MER-vente-livraison-validate — Validate delivery — sales

**For :** Authorized stock clerk

**Goal :** Record the actual goods movement after counting.

**Before you start :** The linked note exists, its warehouse is set and the physical movement has been checked. You can validate deliveries/returns.

1. Open **Sales › Deliveries**.
2. Open the note and compare each quantity with the physical count.
3. Use **Edit** to correct a draft before validating it.
4. Click **Validate the delivery**.
5. Confirm with **Validate the delivery**.
6. Check state and lines in **Stock management › History**.
7. Return to the source to check delivered or returned quantities.


**Result :** The physical movement is recorded once with its document reference. An additional manual stock entry/exit would duplicate it.

**If something goes wrong :** Insufficient stock, expired lot or quantity above the remaining amount: correct the note or have stock checked; do not force a negative quantity.

## MER-vente-retour-validate — Validate return — sales

**For :** Authorized stock clerk

**Goal :** Record the actual goods movement after counting.

**Before you start :** The linked note exists, its warehouse is set and the physical movement has been checked. You can validate deliveries/returns.

1. Open **Sales › Returns**.
2. Open the note and compare each quantity with the physical count.
3. Use **Edit** to correct a draft before validating it.
4. Click **Validate the return**.
5. Confirm with **Validate the return**.
6. Check state and lines in **Stock management › History**.
7. Return to the source to check delivered or returned quantities.


**Result :** The physical movement is recorded once with its document reference. An additional manual stock entry/exit would duplicate it.

**If something goes wrong :** Insufficient stock, expired lot or quantity above the remaining amount: correct the note or have stock checked; do not force a negative quantity.

## MER-POS-CASH — Make a counter sale: cash

**For :** Shop salesperson

**Goal :** Record the goods handed to the customer and the amount actually received.

**Before you start :** The cash desk is authorized, open and its day is not closed. Items are sellable and stock is sufficient. Partial/Credit requires the corresponding permission.

1. Open Mercantis **Point of sale**.
2. Choose your **Cash desk**.
3. In **Search for an item**, enter a reference and press Enter, or click its tile.
4. Set the quantity using the basket’s + and − buttons.
5. Choose the real **Customer**; do not use the walk-in customer for named credit.
6. Click **Cash**.
7. Enter **Amount received**; example: XAF 10000 for an 8000 cash total, or 3000 towards an 8000 partial sale.
8. Check the displayed total and change or outstanding amount.
9. Click **Collect** once.
10. Find the sale in **Today's sales** and open its **Ticket**.


**Result :** The numbered sale appears in Today’s sales; its ticket shows payment and outstanding amount.

**If something goes wrong :** Blocked item: check stock and price. After a technical error, check recorded sales before clicking again. A second collection can create a duplicate.

## MER-POS-PARTIAL — Make a counter sale: partial

**For :** Shop salesperson

**Goal :** Record the goods handed to the customer and the amount actually received.

**Before you start :** The cash desk is authorized, open and its day is not closed. Items are sellable and stock is sufficient. Partial/Credit requires the corresponding permission.

1. Open Mercantis **Point of sale**.
2. Choose your **Cash desk**.
3. In **Search for an item**, enter a reference and press Enter, or click its tile.
4. Set the quantity using the basket’s + and − buttons.
5. Choose the real **Customer**; do not use the walk-in customer for named credit.
6. Click **Partial**.
7. Enter **Amount received**; example: XAF 10000 for an 8000 cash total, or 3000 towards an 8000 partial sale.
8. Check the displayed total and change or outstanding amount.
9. Click **Collect** once.
10. Find the sale in **Today's sales** and open its **Ticket**.


**Result :** The numbered sale appears in Today’s sales; its ticket shows payment and outstanding amount.

**If something goes wrong :** Blocked item: check stock and price. After a technical error, check recorded sales before clicking again. A second collection can create a duplicate.

## MER-POS-CREDIT — Make a counter sale: credit

**For :** Shop salesperson

**Goal :** Record the goods handed to the customer and the amount actually received.

**Before you start :** The cash desk is authorized, open and its day is not closed. Items are sellable and stock is sufficient. Partial/Credit requires the corresponding permission.

1. Open Mercantis **Point of sale**.
2. Choose your **Cash desk**.
3. In **Search for an item**, enter a reference and press Enter, or click its tile.
4. Set the quantity using the basket’s + and − buttons.
5. Choose the real **Customer**; do not use the walk-in customer for named credit.
6. Click **Credit**.
7. Check the displayed total and change or outstanding amount.
8. Click **Collect** once.
9. Find the sale in **Today's sales** and open its **Ticket**.


**Result :** The numbered sale appears in Today’s sales; its ticket shows payment and outstanding amount.

**If something goes wrong :** Blocked item: check stock and price. After a technical error, check recorded sales before clicking again. A second collection can create a duplicate.

## MER-STOCK-IN — Record opening stock or an entry outside a delivery

**For :** Stock clerk

**Goal :** Record only the real movement not already covered by a linked document.

**Before you start :** You can perform this movement; items, units and warehouse exist. For an exit/transformation, usable stock is available.

1. Open **Stock management › Inventory**.
2. Click **Stock entry**.
3. Choose **Article ou emballage**.
4. Enter **Quantity**; example: 5 units.
5. Choose the actual **Warehouse**.
6. Enter **Location**; example: R1.
7. Enter **Prix unitaire (coût)** and **Expiry date** where applicable.
8. In **Si un lot identique existe**, choose adding to that lot or **Créer un nouveau lot** according to the count.
9. Enter a precise **Reason**; example: breakage recorded on ST-15.
10. Click **Save**.
11. Check quantity and reference in **Stock management › History**.


**Result :** Stock and its history are updated. A transformation creates consumption and an entry with carried cost, not a simple rename.

**If something goes wrong :** Do not duplicate an already validated delivery here. Insufficient or expired stock: check the lot and obtain an authorized decision; do not force negative stock.

## MER-STOCK-OUT — Record an exit for breakage or consumption

**For :** Stock clerk

**Goal :** Record only the real movement not already covered by a linked document.

**Before you start :** You can perform this movement; items, units and warehouse exist. For an exit/transformation, usable stock is available.

1. Open **Stock management › Inventory**.
2. Click **Stock exit**.
3. Choose **Article ou emballage**.
4. Enter **Quantity**; example: 5 units.
5. Choose the actual **Warehouse**.
6. Enter a precise **Reason**; example: breakage recorded on ST-15.
7. Click **Save**.
8. Check quantity and reference in **Stock management › History**.


**Result :** Stock and its history are updated. A transformation creates consumption and an entry with carried cost, not a simple rename.

**If something goes wrong :** Do not duplicate an already validated delivery here. Insufficient or expired stock: check the lot and obtain an authorized decision; do not force negative stock.

## MER-STOCK-TRANSFORM — Transform one item into another

**For :** Stock clerk

**Goal :** Record only the real movement not already covered by a linked document.

**Before you start :** You can perform this movement; items, units and warehouse exist. For an exit/transformation, usable stock is available.

1. Open **Stock management › Inventory**.
2. Click **Transformation**.
3. Choose **Article utilisé** and **Quantité utilisée**; example: 2 units.
4. Choose **Article produit** and **Quantité produite**; example: 1 kit.
5. Choose the actual **Warehouse**.
6. Enter **Location**; example: R1.
7. Click **Save**.
8. Check quantity and reference in **Stock management › History**.


**Result :** Stock and its history are updated. A transformation creates consumption and an entry with carried cost, not a simple rename.

**If something goes wrong :** Do not duplicate an already validated delivery here. Insufficient or expired stock: check the lot and obtain an authorized decision; do not force negative stock.

## MER-PAY-vente — Collect a customer invoice

**For :** Finance clerk

**Goal :** Allocate money actually received or paid to the correct partner’s invoices.

**Before you start :** The invoice exists and is outstanding. You can create settlements and manage the selected account. An outflow requires available funds.

1. Open **Customer payments**.
2. Click **New receipt**.
3. Choose **Customer** and wait for its invoices to reload.
4. Choose **Payment type: Invoice payment**.
5. Check **Date**, then choose **Mode** and **Treasury**.
6. Enter **Amount**; example: XAF 20000.
7. Copy **Receipt / cheque / transfer no.** when available; enter fees and withholding only when supported.
8. In **Allocated**, enter the amount for each invoice; use **Split automatically** only after checking the allocation.
9. Check total Allocated and any **Deposit to account**.
10. Click **Save**.
11. Open **Print the receipt** and check the invoices’ outstanding amounts.


**Result :** Cash/transfer settlement follows its collected state; a cheque/bill remains In portfolio until processed. An unallocated excess becomes a deposit on the partner account.

**If something goes wrong :** No open invoices: check partner, state and outstanding amount. Entering a cheque is not collecting it; follow the deposit/collection task.

## MER-PAY-achat — Pay a supplier invoice

**For :** Finance clerk

**Goal :** Allocate money actually received or paid to the correct partner’s invoices.

**Before you start :** The invoice exists and is outstanding. You can create settlements and manage the selected account. An outflow requires available funds.

1. Open **Supplier payments**.
2. Click **New payment**.
3. Choose **Supplier** and wait for its invoices to reload.
4. Choose **Payment type: Invoice payment**.
5. Check **Date**, then choose **Mode** and **Treasury**.
6. Enter **Amount**; example: XAF 20000.
7. Copy **Receipt / cheque / transfer no.** when available; enter fees and withholding only when supported.
8. In **Allocated**, enter the amount for each invoice; use **Split automatically** only after checking the allocation.
9. Check total Allocated and any **Deposit to account**.
10. Click **Save**.
11. Open **Print the receipt** and check the invoices’ outstanding amounts.


**Result :** Cash/transfer settlement follows its collected state; a cheque/bill remains In portfolio until processed. An unallocated excess becomes a deposit on the partner account.

**If something goes wrong :** No open invoices: check partner, state and outstanding amount. Entering a cheque is not collecting it; follow the deposit/collection task.

## MER-CHEQUE — Deposit and collect a customer cheque

**For :** Finance clerk

**Goal :** Track a cheque settlement through actual collection.

**Before you start :** The cheque is recorded with number, due date and bank. You can deposit and collect settlements.

1. Open **Customer payments**.
2. Search for the cheque number and open its detail.
3. Check **In portfolio** status.
4. Use **Actions › Remit for collection** after physically depositing it with the bank.
5. Confirm the deposit when prompted.
6. After the bank confirms collection, find the same settlement.
7. Click **Actions › Collect**.
8. Check **Collected** status and the account statement.


**Result :** The cheque follows one settlement chain without a new payment for the same invoice.

**If something goes wrong :** Missing action: check the previous status and permission. For a rejected cheque, have invalidation and linked invoices reviewed; do not mark it collected for convenience.

## MER-V01 — Review: Customer statement — Customers

**For :** Business manager or authorized clerk

**Goal :** Find the document or history linked to the correct record without re-entering its data.

**Before you start :** You can view the record in its branch and open this document. Have its exact reference ready.

1. Open **Partners › Customers**.
2. Search for the relevant record's name or number.
3. Open the **•••** menu on its row.
4. Click **Customer statement**.
5. Check the document reference, name and dates before using its figures.
6. Click **Print** within the document when paper/PDF output is required.
7. Check the produced document and file it with the original reference.


**Result :** The opened document matches the chosen record. Viewing or printing does not change its state or settlement.

**If something goes wrong :** If empty, check reference and dates. If the action is missing, check permission and record state. For printing problems, check the PDF or queue before retrying.

## MER-V02 — Review: Supplier statement — Suppliers

**For :** Business manager or authorized clerk

**Goal :** Find the document or history linked to the correct record without re-entering its data.

**Before you start :** You can view the record in its branch and open this document. Have its exact reference ready.

1. Open **Partners › Suppliers**.
2. Search for the relevant record's name or number.
3. Open the **•••** menu on its row.
4. Click **Supplier statement**.
5. Check the document reference, name and dates before using its figures.
6. Click **Print** within the document when paper/PDF output is required.
7. Check the produced document and file it with the original reference.


**Result :** The opened document matches the chosen record. Viewing or printing does not change its state or settlement.

**If something goes wrong :** If empty, check reference and dates. If the action is missing, check permission and record state. For printing problems, check the PDF or queue before retrying.

## MER-V03 — Review: Statement — Banks

**For :** Business manager or authorized clerk

**Goal :** Find the document or history linked to the correct record without re-entering its data.

**Before you start :** You can view the record in its branch and open this document. Have its exact reference ready.

1. Open **Treasury › Banks**.
2. Search for the relevant record's name or number.
3. Open the **•••** menu on its row.
4. Click **Statement**.
5. Check the document reference, name and dates before using its figures.
6. Click **Print** within the document when paper/PDF output is required.
7. Check the produced document and file it with the original reference.


**Result :** The opened document matches the chosen record. Viewing or printing does not change its state or settlement.

**If something goes wrong :** If empty, check reference and dates. If the action is missing, check permission and record state. For printing problems, check the PDF or queue before retrying.

## MER-V04 — Review: Statement — Cash desks

**For :** Business manager or authorized clerk

**Goal :** Find the document or history linked to the correct record without re-entering its data.

**Before you start :** You can view the record in its branch and open this document. Have its exact reference ready.

1. Open **Treasury › Cash desks**.
2. Search for the relevant record's name or number.
3. Open the **•••** menu on its row.
4. Click **Statement**.
5. Check the document reference, name and dates before using its figures.
6. Click **Print** within the document when paper/PDF output is required.
7. Check the produced document and file it with the original reference.


**Result :** The opened document matches the chosen record. Viewing or printing does not change its state or settlement.

**If something goes wrong :** If empty, check reference and dates. If the action is missing, check permission and record state. For printing problems, check the PDF or queue before retrying.

## MER-V05 — Review: Item sheet preview — Items

**For :** Business manager or authorized clerk

**Goal :** Find the document or history linked to the correct record without re-entering its data.

**Before you start :** You can view the record in its branch and open this document. Have its exact reference ready.

1. Open **Items › Items**.
2. Search for the relevant record's name or number.
3. Open the **•••** menu on its row.
4. Click **Item sheet preview**.
5. Check the document reference, name and dates before using its figures.
6. Click **Print** within the document when paper/PDF output is required.
7. Check the produced document and file it with the original reference.


**Result :** The opened document matches the chosen record. Viewing or printing does not change its state or settlement.

**If something goes wrong :** If empty, check reference and dates. If the action is missing, check permission and record state. For printing problems, check the PDF or queue before retrying.

## MER-V06 — Review: Print — Price requests

**For :** Business manager or authorized clerk

**Goal :** Find the document or history linked to the correct record without re-entering its data.

**Before you start :** You can view the record in its branch and open this document. Have its exact reference ready.

1. Open **Purchases › Price requests**.
2. Search for the relevant record's name or number.
3. Open the **•••** menu on its row.
4. Click **Print**.
5. Check the document reference, name and dates before using its figures.
6. Click **Print** within the document when paper/PDF output is required.
7. Check the produced document and file it with the original reference.


**Result :** The opened document matches the chosen record. Viewing or printing does not change its state or settlement.

**If something goes wrong :** If empty, check reference and dates. If the action is missing, check permission and record state. For printing problems, check the PDF or queue before retrying.

## MER-V07 — Review: Print — Quote

**For :** Business manager or authorized clerk

**Goal :** Find the document or history linked to the correct record without re-entering its data.

**Before you start :** You can view the record in its branch and open this document. Have its exact reference ready.

1. Open **Purchases › Quote**.
2. Search for the relevant record's name or number.
3. Open the **•••** menu on its row.
4. Click **Print**.
5. Check the document reference, name and dates before using its figures.
6. Click **Print** within the document when paper/PDF output is required.
7. Check the produced document and file it with the original reference.


**Result :** The opened document matches the chosen record. Viewing or printing does not change its state or settlement.

**If something goes wrong :** If empty, check reference and dates. If the action is missing, check permission and record state. For printing problems, check the PDF or queue before retrying.

## MER-V08 — Review: Print — Orders

**For :** Business manager or authorized clerk

**Goal :** Find the document or history linked to the correct record without re-entering its data.

**Before you start :** You can view the record in its branch and open this document. Have its exact reference ready.

1. Open **Purchases › Orders**.
2. Search for the relevant record's name or number.
3. Open the **•••** menu on its row.
4. Click **Print**.
5. Check the document reference, name and dates before using its figures.
6. Click **Print** within the document when paper/PDF output is required.
7. Check the produced document and file it with the original reference.


**Result :** The opened document matches the chosen record. Viewing or printing does not change its state or settlement.

**If something goes wrong :** If empty, check reference and dates. If the action is missing, check permission and record state. For printing problems, check the PDF or queue before retrying.

## MER-V09 — Review: Print — Deliveries

**For :** Business manager or authorized clerk

**Goal :** Find the document or history linked to the correct record without re-entering its data.

**Before you start :** You can view the record in its branch and open this document. Have its exact reference ready.

1. Open **Purchases › Deliveries**.
2. Search for the relevant record's name or number.
3. Open the **•••** menu on its row.
4. Click **Print**.
5. Check the document reference, name and dates before using its figures.
6. Click **Print** within the document when paper/PDF output is required.
7. Check the produced document and file it with the original reference.


**Result :** The opened document matches the chosen record. Viewing or printing does not change its state or settlement.

**If something goes wrong :** If empty, check reference and dates. If the action is missing, check permission and record state. For printing problems, check the PDF or queue before retrying.

## MER-V10 — Review: Print — Returns

**For :** Business manager or authorized clerk

**Goal :** Find the document or history linked to the correct record without re-entering its data.

**Before you start :** You can view the record in its branch and open this document. Have its exact reference ready.

1. Open **Purchases › Returns**.
2. Search for the relevant record's name or number.
3. Open the **•••** menu on its row.
4. Click **Print**.
5. Check the document reference, name and dates before using its figures.
6. Click **Print** within the document when paper/PDF output is required.
7. Check the produced document and file it with the original reference.


**Result :** The opened document matches the chosen record. Viewing or printing does not change its state or settlement.

**If something goes wrong :** If empty, check reference and dates. If the action is missing, check permission and record state. For printing problems, check the PDF or queue before retrying.

## MER-V11 — Review: Print — Invoices

**For :** Business manager or authorized clerk

**Goal :** Find the document or history linked to the correct record without re-entering its data.

**Before you start :** You can view the record in its branch and open this document. Have its exact reference ready.

1. Open **Purchases › Invoices**.
2. Search for the relevant record's name or number.
3. Open the **•••** menu on its row.
4. Click **Print**.
5. Check the document reference, name and dates before using its figures.
6. Click **Print** within the document when paper/PDF output is required.
7. Check the produced document and file it with the original reference.


**Result :** The opened document matches the chosen record. Viewing or printing does not change its state or settlement.

**If something goes wrong :** If empty, check reference and dates. If the action is missing, check permission and record state. For printing problems, check the PDF or queue before retrying.

## MER-V12 — Review: Print — Credit notes

**For :** Business manager or authorized clerk

**Goal :** Find the document or history linked to the correct record without re-entering its data.

**Before you start :** You can view the record in its branch and open this document. Have its exact reference ready.

1. Open **Purchases › Credit notes**.
2. Search for the relevant record's name or number.
3. Open the **•••** menu on its row.
4. Click **Print**.
5. Check the document reference, name and dates before using its figures.
6. Click **Print** within the document when paper/PDF output is required.
7. Check the produced document and file it with the original reference.


**Result :** The opened document matches the chosen record. Viewing or printing does not change its state or settlement.

**If something goes wrong :** If empty, check reference and dates. If the action is missing, check permission and record state. For printing problems, check the PDF or queue before retrying.

## MER-V13 — Review: Print — Price requests

**For :** Business manager or authorized clerk

**Goal :** Find the document or history linked to the correct record without re-entering its data.

**Before you start :** You can view the record in its branch and open this document. Have its exact reference ready.

1. Open **Sales › Price requests**.
2. Search for the relevant record's name or number.
3. Open the **•••** menu on its row.
4. Click **Print**.
5. Check the document reference, name and dates before using its figures.
6. Click **Print** within the document when paper/PDF output is required.
7. Check the produced document and file it with the original reference.


**Result :** The opened document matches the chosen record. Viewing or printing does not change its state or settlement.

**If something goes wrong :** If empty, check reference and dates. If the action is missing, check permission and record state. For printing problems, check the PDF or queue before retrying.

## MER-V14 — Review: Print — Quote

**For :** Business manager or authorized clerk

**Goal :** Find the document or history linked to the correct record without re-entering its data.

**Before you start :** You can view the record in its branch and open this document. Have its exact reference ready.

1. Open **Sales › Quote**.
2. Search for the relevant record's name or number.
3. Open the **•••** menu on its row.
4. Click **Print**.
5. Check the document reference, name and dates before using its figures.
6. Click **Print** within the document when paper/PDF output is required.
7. Check the produced document and file it with the original reference.


**Result :** The opened document matches the chosen record. Viewing or printing does not change its state or settlement.

**If something goes wrong :** If empty, check reference and dates. If the action is missing, check permission and record state. For printing problems, check the PDF or queue before retrying.

## MER-V15 — Review: Print — Orders

**For :** Business manager or authorized clerk

**Goal :** Find the document or history linked to the correct record without re-entering its data.

**Before you start :** You can view the record in its branch and open this document. Have its exact reference ready.

1. Open **Sales › Orders**.
2. Search for the relevant record's name or number.
3. Open the **•••** menu on its row.
4. Click **Print**.
5. Check the document reference, name and dates before using its figures.
6. Click **Print** within the document when paper/PDF output is required.
7. Check the produced document and file it with the original reference.


**Result :** The opened document matches the chosen record. Viewing or printing does not change its state or settlement.

**If something goes wrong :** If empty, check reference and dates. If the action is missing, check permission and record state. For printing problems, check the PDF or queue before retrying.

## MER-V16 — Review: Print — Deliveries

**For :** Business manager or authorized clerk

**Goal :** Find the document or history linked to the correct record without re-entering its data.

**Before you start :** You can view the record in its branch and open this document. Have its exact reference ready.

1. Open **Sales › Deliveries**.
2. Search for the relevant record's name or number.
3. Open the **•••** menu on its row.
4. Click **Print**.
5. Check the document reference, name and dates before using its figures.
6. Click **Print** within the document when paper/PDF output is required.
7. Check the produced document and file it with the original reference.


**Result :** The opened document matches the chosen record. Viewing or printing does not change its state or settlement.

**If something goes wrong :** If empty, check reference and dates. If the action is missing, check permission and record state. For printing problems, check the PDF or queue before retrying.

## MER-V17 — Review: Print — Returns

**For :** Business manager or authorized clerk

**Goal :** Find the document or history linked to the correct record without re-entering its data.

**Before you start :** You can view the record in its branch and open this document. Have its exact reference ready.

1. Open **Sales › Returns**.
2. Search for the relevant record's name or number.
3. Open the **•••** menu on its row.
4. Click **Print**.
5. Check the document reference, name and dates before using its figures.
6. Click **Print** within the document when paper/PDF output is required.
7. Check the produced document and file it with the original reference.


**Result :** The opened document matches the chosen record. Viewing or printing does not change its state or settlement.

**If something goes wrong :** If empty, check reference and dates. If the action is missing, check permission and record state. For printing problems, check the PDF or queue before retrying.

## MER-V18 — Review: Print — Invoices

**For :** Business manager or authorized clerk

**Goal :** Find the document or history linked to the correct record without re-entering its data.

**Before you start :** You can view the record in its branch and open this document. Have its exact reference ready.

1. Open **Sales › Invoices**.
2. Search for the relevant record's name or number.
3. Open the **•••** menu on its row.
4. Click **Print**.
5. Check the document reference, name and dates before using its figures.
6. Click **Print** within the document when paper/PDF output is required.
7. Check the produced document and file it with the original reference.


**Result :** The opened document matches the chosen record. Viewing or printing does not change its state or settlement.

**If something goes wrong :** If empty, check reference and dates. If the action is missing, check permission and record state. For printing problems, check the PDF or queue before retrying.

## MER-V19 — Review: Print — Credit notes

**For :** Business manager or authorized clerk

**Goal :** Find the document or history linked to the correct record without re-entering its data.

**Before you start :** You can view the record in its branch and open this document. Have its exact reference ready.

1. Open **Sales › Credit notes**.
2. Search for the relevant record's name or number.
3. Open the **•••** menu on its row.
4. Click **Print**.
5. Check the document reference, name and dates before using its figures.
6. Click **Print** within the document when paper/PDF output is required.
7. Check the produced document and file it with the original reference.


**Result :** The opened document matches the chosen record. Viewing or printing does not change its state or settlement.

**If something goes wrong :** If empty, check reference and dates. If the action is missing, check permission and record state. For printing problems, check the PDF or queue before retrying.

## MER-V20 — Review: Print — Subscription contracts

**For :** Business manager or authorized clerk

**Goal :** Find the document or history linked to the correct record without re-entering its data.

**Before you start :** You can view the record in its branch and open this document. Have its exact reference ready.

1. Open **Subscriptions › Subscription contracts**.
2. Search for the relevant record's name or number.
3. Open the **•••** menu on its row.
4. Click **Print**.
5. Check the document reference, name and dates before using its figures.
6. Click **Print** within the document when paper/PDF output is required.
7. Check the produced document and file it with the original reference.


**Result :** The opened document matches the chosen record. Viewing or printing does not change its state or settlement.

**If something goes wrong :** If empty, check reference and dates. If the action is missing, check permission and record state. For printing problems, check the PDF or queue before retrying.

## MER-V21 — Review: Contract invoices — Subscription contracts

**For :** Business manager or authorized clerk

**Goal :** Find the document or history linked to the correct record without re-entering its data.

**Before you start :** You can view the record in its branch and open this document. Have its exact reference ready.

1. Open **Subscriptions › Subscription contracts**.
2. Search for the relevant record's name or number.
3. Open the **•••** menu on its row.
4. Click **Contract invoices**.
5. Check the document reference, name and dates before using its figures.


**Result :** The opened document matches the chosen record. Viewing or printing does not change its state or settlement.

**If something goes wrong :** If empty, check reference and dates. If the action is missing, check permission and record state. For printing problems, check the PDF or queue before retrying.

## MER-V22 — Review: Print — Temporary invoices

**For :** Business manager or authorized clerk

**Goal :** Find the document or history linked to the correct record without re-entering its data.

**Before you start :** You can view the record in its branch and open this document. Have its exact reference ready.

1. Open **Subscriptions › Temporary invoices**.
2. Search for the relevant record's name or number.
3. Open the **•••** menu on its row.
4. Click **Print**.
5. Check the document reference, name and dates before using its figures.
6. Click **Print** within the document when paper/PDF output is required.
7. Check the produced document and file it with the original reference.


**Result :** The opened document matches the chosen record. Viewing or printing does not change its state or settlement.

**If something goes wrong :** If empty, check reference and dates. If the action is missing, check permission and record state. For printing problems, check the PDF or queue before retrying.

## MER-V23 — Review: Print — Final invoices

**For :** Business manager or authorized clerk

**Goal :** Find the document or history linked to the correct record without re-entering its data.

**Before you start :** You can view the record in its branch and open this document. Have its exact reference ready.

1. Open **Subscriptions › Final invoices**.
2. Search for the relevant record's name or number.
3. Open the **•••** menu on its row.
4. Click **Print**.
5. Check the document reference, name and dates before using its figures.
6. Click **Print** within the document when paper/PDF output is required.
7. Check the produced document and file it with the original reference.


**Result :** The opened document matches the chosen record. Viewing or printing does not change its state or settlement.

**If something goes wrong :** If empty, check reference and dates. If the action is missing, check permission and record state. For printing problems, check the PDF or queue before retrying.

# End of day or period

## MER-POS-CLOSE — Close the shop’s sales day

**For :** Shop salesperson

**Goal :** End today’s sales for one cash desk.

**Before you start :** All daily sales have been reviewed and you can close the day. This action does not transfer funds.

1. Open **Point of sale**.
2. Choose the **Cash desk** to close.
3. Compare **Today's sales**, tickets and actual receipts.
4. Click **Close the day**.
5. Check the cash-desk code in the confirmation.
6. Confirm with **Close the day**.
7. Check the **day closed** indicator.


**Result :** No further sales should be entered for that cash desk and day. Then count and transfer cash according to company procedure.

**If something goes wrong :** If a sale needs correction after closing, ask the manager to review its invoice and settlements. Do not change the workstation date.

## MER-RECON-IMPORT — Import a bank statement for reconciliation

**For :** Finance clerk

**Goal :** Load statement lines without creating extra entries or payments.

**Before you start :** You can edit reconciliation and manage the bank. Prepare a UTF-8 CSV with date,amount,reference columns, ISO dates and signed XAF amounts.

1. Open **Treasury › Bank reconciliation**.
2. Choose **Bank**.
3. Enter **Statement date**.
4. Enter **Opening balance** from the statement.
5. Choose your file in **Statement CSV**.
6. Click **Preview**.
7. Compare each date, reference and amount sign with the file.
8. Click **Confirm import** if the preview is correct.


**Result :** The statement appears in Imported statements with lines awaiting matching.

**If something goes wrong :** Correct invalid formats or dates in the CSV and preview again. Check existing statements before importing a file again.

## MER-RECON-MATCH — Match bank-statement lines

**For :** Finance clerk

**Goal :** Link each external line to its corresponding recorded movement.

**Before you start :** The [MER-RECON-IMPORT](#mer-recon-import-import-a-bank-statement-for-reconciliation) statement exists. The actual payment or movement has already been recorded.

1. Open **Treasury › Bank reconciliation**.
2. Choose it in **Imported statements**.
3. Click **Show**.
4. Identify a line by date, reference and amount.
5. Choose the matching candidate in its **Movement** field.
6. Click **Match** on that row.
7. Repeat for confirmed lines.
8. Check **Matched** and **Unmatched** totals.


**Result :** Each matched line shows its internal reference and actor. No additional payment is created.

**If something goes wrong :** Wrong choice: click **Reopen** on that row and select the correct movement. No candidate: investigate the missing movement or amount difference first; do not create a fictitious entry to balance it.

## MER-REPORT-partenaires — Check a customer or supplier balance

**For :** Finance clerk

**Goal :** Produce a report with explicit scope and investigate differences.

**Before you start :** You can access this report and its data. Have the period and references ready; export needs its own permission.

1. Open **Statistics › Partners** in Mercantis.
2. Choose **Statement**: customer, supplier or sales representative statement.
3. Choose **Partner**; select it again after changing the report type.
4. Enter the period’s **Start date** and **End date**; example: 01/12/2026 to 31/12/2026.
5. Click **Generate**.
6. Compare subtitle, references and totals with original records.
7. To keep the result, click **Export (CSV)** or **Print** as permitted.


**Result :** The result matches displayed parameters. Viewing does not validate a delivery or settlement.

**If something goes wrong :** No data: check filters and document states. End date must follow start date. Treasury requires a selected bank/desk. Generate again after changing parameters.

## MER-REPORT-tresorerie — Review a cash or bank statement

**For :** Finance clerk

**Goal :** Produce a report with explicit scope and investigate differences.

**Before you start :** You can access this report and its data. Have the period and references ready; export needs its own permission.

1. Open **Statistics › Treasury** in Mercantis.
2. Choose the **Bank or cash desk** being reviewed.
3. Enter the period’s **Start date** and **End date**; example: 01/12/2026 to 31/12/2026.
4. Click **Generate**.
5. Compare subtitle, references and totals with original records.
6. To keep the result, click **Export (CSV)** or **Print** as permitted.


**Result :** The result matches displayed parameters. Viewing does not validate a delivery or settlement.

**If something goes wrong :** No data: check filters and document states. End date must follow start date. Treasury requires a selected bank/desk. Generate again after changing parameters.

## MER-REPORT-articles — Produce an item or price list

**For :** Finance clerk

**Goal :** Produce a report with explicit scope and investigate differences.

**Before you start :** You can access this report and its data. Have the period and references ready; export needs its own permission.

1. Open **Statistics › Items** in Mercantis.
2. Choose **Statement**: item list, price sheet or packaging list.
3. Choose **Family**, or All for the full permitted list.
4. Click **Generate**.
5. Compare subtitle, references and totals with original records.
6. To keep the result, click **Export (CSV)** or **Print** as permitted.


**Result :** The result matches displayed parameters. Viewing does not validate a delivery or settlement.

**If something goes wrong :** No data: check filters and document states. End date must follow start date. Treasury requires a selected bank/desk. Generate again after changing parameters.

## MER-REPORT-stock — Review stock value and movements

**For :** Finance clerk

**Goal :** Produce a report with explicit scope and investigate differences.

**Before you start :** You can access this report and its data. Have the period and references ready; export needs its own permission.

1. Open **Statistics › Stock** in Mercantis.
2. Choose **Statement**: valued inventory or movement history.
3. Choose **Warehouse**, or All for the summary.
4. Enter the period’s **Start date** and **End date**; example: 01/12/2026 to 31/12/2026.
5. Click **Generate**.
6. Compare subtitle, references and totals with original records.
7. To keep the result, click **Export (CSV)** or **Print** as permitted.


**Result :** The result matches displayed parameters. Viewing does not validate a delivery or settlement.

**If something goes wrong :** No data: check filters and document states. End date must follow start date. Treasury requires a selected bank/desk. Generate again after changing parameters.

## MER-REPORT-achats — Analyze purchases and unpaid invoices

**For :** Finance clerk

**Goal :** Produce a report with explicit scope and investigate differences.

**Before you start :** You can access this report and its data. Have the period and references ready; export needs its own permission.

1. Open **Statistics › Purchases** in Mercantis.
2. Choose **Statement**: purchases, invoice list or item analysis.
3. Choose **Invoices**: all, settled or unpaid.
4. Enter the period’s **Start date** and **End date**; example: 01/12/2026 to 31/12/2026.
5. Click **Generate**.
6. Compare subtitle, references and totals with original records.
7. To keep the result, click **Export (CSV)** or **Print** as permitted.


**Result :** The result matches displayed parameters. Viewing does not validate a delivery or settlement.

**If something goes wrong :** No data: check filters and document states. End date must follow start date. Treasury requires a selected bank/desk. Generate again after changing parameters.

## MER-REPORT-ventes — Analyze sales and margins

**For :** Finance clerk

**Goal :** Produce a report with explicit scope and investigate differences.

**Before you start :** You can access this report and its data. Have the period and references ready; export needs its own permission.

1. Open **Statistics › Sales** in Mercantis.
2. Choose **Statement**: sales, invoice list or item analysis (margin).
3. Choose **Invoices**: all, settled or unpaid.
4. Enter the period’s **Start date** and **End date**; example: 01/12/2026 to 31/12/2026.
5. Click **Generate**.
6. Compare subtitle, references and totals with original records.
7. To keep the result, click **Export (CSV)** or **Print** as permitted.


**Result :** The result matches displayed parameters. Viewing does not validate a delivery or settlement.

**If something goes wrong :** No data: check filters and document states. End date must follow start date. Treasury requires a selected bank/desk. Generate again after changing parameters.

## MER-REPORT-reglements — Review a period’s settlements

**For :** Finance clerk

**Goal :** Produce a report with explicit scope and investigate differences.

**Before you start :** You can access this report and its data. Have the period and references ready; export needs its own permission.

1. Open **Statistics › Payments** in Mercantis.
2. Choose **Statement**: customer or supplier settlements.
3. Choose **Mode**, or All to include every payment method.
4. Enter the period’s **Start date** and **End date**; example: 01/12/2026 to 31/12/2026.
5. Click **Generate**.
6. Compare subtitle, references and totals with original records.
7. To keep the result, click **Export (CSV)** or **Print** as permitted.


**Result :** The result matches displayed parameters. Viewing does not validate a delivery or settlement.

**If something goes wrong :** No data: check filters and document states. End date must follow start date. Treasury requires a selected bank/desk. Generate again after changing parameters.

## MER-REPORT-od — Review other treasury movements

**For :** Finance clerk

**Goal :** Produce a report with explicit scope and investigate differences.

**Before you start :** You can access this report and its data. Have the period and references ready; export needs its own permission.

1. Open **Statistics › Miscellaneous operations** in Mercantis.
2. Choose **Type**, or All for all permitted categories.
3. Enter the period’s **Start date** and **End date**; example: 01/12/2026 to 31/12/2026.
4. Click **Generate**.
5. Compare subtitle, references and totals with original records.
6. To keep the result, click **Export (CSV)** or **Print** as permitted.


**Result :** The result matches displayed parameters. Viewing does not validate a delivery or settlement.

**If something goes wrong :** No data: check filters and document states. End date must follow start date. Treasury requires a selected bank/desk. Generate again after changing parameters.

## MER-AGED — Prioritize follow-ups with the aged balance

**For :** Finance clerk

**Goal :** Split receivables or payables by age at a selected date.

**Before you start :** You can view partner statistics. Due dates and settlements are entered.

1. Open the Mercantis **Dashboard**, then **Aged balances**.
2. Enter the review date in **As of**.
3. Choose **Direction: Trade receivables** or **Trade payables**.
4. Click **Generate**.
5. Check **Invoice**, **Partner**, **Due date** and aging bucket: not due, 1–30, 31–60, 61–90 or 90+.
6. Match the oldest balances to invoices and settlements before follow-up.
7. If permitted, click **Export (CSV)** to keep the list.


**Result :** Balances are grouped by due date. Settlements use the selected cutoff; cancellations and reallocations use their current state.

**If something goes wrong :** For unexpected amounts, check due date, allocations and cancellations. This is not an immutable historical snapshot when reallocations changed after the selected date.

# When needed

## MER-COUNT — Adjust stock after a physical count

**For :** Stock clerk

**Goal :** Match recorded quantities to the approved physical count, lot by lot.

**Before you start :** Counting is complete and reviewed. You can perform a physical inventory. Keep the signed count sheet.

1. Open **Stock management › Inventory**.
2. Click **Physical inventory**.
3. Identify the lot by **Warehouse**, **Empl.** and **Ref.**.
4. In **Counted**, replace the theoretical count with the actual count; example: 8 instead of 10.
5. Check **Discrepancy**: −2 in this example.
6. Review all changed lines and the discrepancy count.
7. Click **Régulariser** once.
8. Check Inventory movements in **History**.


**Result :** Each recorded discrepancy produces an adjustment movement. Unchanged rows do not prove a new physical count.

**If something goes wrong :** Do not apply the same difference again after an uncertain response. Check updated stock and history before retrying.

## MER-CASH-COUNT — Count cash and record a discrepancy

**For :** Finance clerk

**Goal :** Compare cash on hand with the recorded balance.

**Before you start :** You manage the cash desk and can count cash. Any treasury adjustment needs approval.

1. Open **Treasury › Cash desks** and find the desk.
2. Open **Actions › Cash count**.
3. Enter the number of each denomination, not its total value.
4. Check **Counted** and **Discrepancy**.
5. Enter **Commentaire** with the count reference.
6. Select **Régulariser l'écart** only when the shortage/surplus operation is approved; otherwise leave it off.
7. Click **Save**.
8. Check the count and, if requested, its adjustment operation in the statement.


**Result :** The count is kept; adjustment is separate from merely recording a discrepancy.

**If something goes wrong :** Do not change denomination counts to force zero discrepancy. After an error, check the latest count and operation before repeating it.

## MER-PRICES — Set a sales price by quantity

**For :** Sales manager

**Goal :** Prepare price/discount brackets instead of entering them for every sale.

**Before you start :** The item and reference price exist. Its grid is approved and you can manage price ranges.

1. In **Items › Items**, find the reference.
2. Open **Price range**.
3. Enter **Qté min** and **Qté max**; example: 5 to 9.
4. Choose **Type: Discount (%)** or **Prix fixe**.
5. Enter the approved discount or price in the matching column.
6. Click **Ajouter une tranche** for another non-overlapping bracket.
7. Click **Save**.
8. Check a draft sale at a quantity in each bracket without collecting payment merely for this test.


**Result :** The bracket containing the quantity is used during entry. Also check any promotion effect.

**If something goes wrong :** Inconsistent brackets or below-minimum price: correct the approved grid. Do not use an override permission to hide a pricing mistake.

## MER-CREDIT-refund — Refund a credit note

**For :** Finance clerk

**Goal :** Handle the credit note value without repeating the physical return.

**Before you start :** The credit note is valid and has an available balance. You can handle settlements. Any outflow requires an authorized funded account.

1. Open **Purchases › Credit notes** or **Sales › Credit notes** according to the partner.
2. Open the credit note and check its available balance.
3. Open **Actions › Rembourser / compenser**.
4. In **Action**, choose refund.
5. Choose **Mode**, **Treasury**, **Date** and enter the actually refunded **Amount**.
6. Enter the receipt/transfer reference and supported fees where applicable.
7. Click **Save**.
8. Check the created settlement, credit balance and linked invoices.


**Result :** A refund creates its real movement; an offset reduces invoices without another cash outflow.

**If something goes wrong :** No invoices offered: check the same partner and outstanding balances. Do not create a fictitious refund to offset an invoice.

## MER-CREDIT-offset — Offset a credit note against invoices

**For :** Finance clerk

**Goal :** Handle the credit note value without repeating the physical return.

**Before you start :** The credit note is valid and has an available balance. You can handle settlements. Any outflow requires an authorized funded account.

1. Open **Purchases › Credit notes** or **Sales › Credit notes** according to the partner.
2. Open the credit note and check its available balance.
3. Open **Actions › Rembourser / compenser**.
4. In **Action**, choose **Compenser sur des factures**.
5. In **Allocated**, enter the amount to reduce on each invoice of the same partner.
6. Check the total against both available credit and invoice balances.
7. Click **Save**.
8. Check the created settlement, credit balance and linked invoices.


**Result :** A refund creates its real movement; an offset reduces invoices without another cash outflow.

**If something goes wrong :** No invoices offered: check the same partner and outstanding balances. Do not create a fictitious refund to offset an invoice.

## MER-DEPOSIT — Allocate an existing deposit to invoices

**For :** Finance clerk

**Goal :** Use money already received or paid without a second collection.

**Before you start :** A settlement has an available deposit and invoices for the same partner are open. You can allocate it.

1. Open **Customer payments** or **Supplier payments**.
2. Find the settlement holding the available deposit.
3. Open **Actions › Affecter le dépôt**.
4. Check available amount and partner name.
5. In **Affecter**, enter the amount to use on each invoice.
6. Check that totals exceed neither deposit nor outstanding invoice amounts.
7. Click **Affecter**.
8. Check new invoice balances and remaining deposit.


**Result :** Invoices are reduced by allocating the existing deposit; no additional money is declared.

**If something goes wrong :** No open invoices: check partner and state. If the deposit is unavailable, check the original cheque/settlement state.

## MER-SUB-CONTRACT — Create a recurring-billing subscription

**For :** Subscription clerk

**Goal :** Prepare billable periods for a customer contract.

**Before you start :** Customer and items/services exist. Dates, prices, frequency and terms are approved. You can create subscriptions.

1. Open **Subscriptions › Subscription contracts**.
2. Click **New contract**.
3. Choose **Branch**, **Customer** and **Signature date**.
4. Enter **Contract start** and any planned **End of contract**.
5. Choose **Contract type: Prepaid** or **Postpaid** according to the signed contract.
6. Choose **Frequency**, **Reference date** and **Billing offset (d)**.
7. Add each **Item**, **Qty**, **Unit price excl. tax** and approved discount.
8. Check taxes, transport and payment terms.
9. Click **Create**.
10. Reopen the contract and check dates, frequency and lines before generation.


**Result :** The contract is recorded. Do not enter an independent invoice for each due period; use linked temporary invoices.

**If something goes wrong :** Wrong dates/frequency produce wrong billing periods. Correct the contract before generation and review already linked invoices before changes.

## MER-SUB-GENERATE — Generate and review temporary invoices

**For :** Subscription clerk

**Goal :** Prepare due periods without billing one period twice.

**Before you start :** Contracts are active with correct periods. You can generate temporary invoices.

1. Open **Subscriptions › Temporary invoices**.
2. Click **Generate**.
3. Enter the check date in **Périodes commençant avant le**.
4. Choose **Contrats**, or all active contracts for the approved scope.
5. Click **Generate**.
6. Open each temporary invoice and check contract, period, customer, lines and amount.
7. When approved, click **Make final**.
8. Find it in **Final invoices** and check number and outstanding amount.


**Result :** Only one invoice is generated per contract/period; suspended periods are excluded. A final invoice then follows customer settlement processing.

**If something goes wrong :** No due period: check dates, prepaid/postpaid type, suspension and existing generated invoices. Do not use a standalone invoice to bypass duplicate checks.

## MER-A01 — Move to trash: Customers

**For :** Business manager or authorized clerk

**Goal :** Apply the “Move to trash” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Active. Announced effect: The partner disappears from lists and entry screens; their documents and balance are kept.

1. Open **Partners › Customers**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Move to trash**.
6. Read the confirmation, then confirm with **Move to trash**.
7. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## MER-A02 — Restore: Customers

**For :** Business manager or authorized clerk

**Goal :** Apply the “Restore” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Trash.

1. Open **Partners › Customers**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Restore**.
6. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## MER-A03 — Move to trash: Suppliers

**For :** Business manager or authorized clerk

**Goal :** Apply the “Move to trash” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Active. Announced effect: The partner disappears from lists and entry screens; their documents and balance are kept.

1. Open **Partners › Suppliers**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Move to trash**.
6. Read the confirmation, then confirm with **Move to trash**.
7. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## MER-A04 — Restore: Suppliers

**For :** Business manager or authorized clerk

**Goal :** Apply the “Restore” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Trash.

1. Open **Partners › Suppliers**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Restore**.
6. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## MER-A05 — Close the cash desk: Cash desks

**For :** Business manager or authorized clerk

**Goal :** Apply the “Close the cash desk” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Inactive. Announced effect: The cash desk no longer accepts sales or payments.

1. Open **Treasury › Cash desks**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Close the cash desk**.
6. Read the confirmation, then confirm with **Close the cash desk**.
7. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## MER-A06 — Open the cash desk: Cash desks

**For :** Business manager or authorized clerk

**Goal :** Apply the “Open the cash desk” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Active.

1. Open **Treasury › Cash desks**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Open the cash desk**.
6. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## MER-A07 — Validate: Expenses

**For :** Business manager or authorized clerk

**Goal :** Apply the “Validate” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Draft. Announced effect: The treasury movement (and the partner account movement) is recorded.

1. Open **Miscellaneous operations › Expenses**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Validate**.
6. Read the confirmation, then confirm with **Validate**.
7. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## MER-A08 — Invalidate: Expenses

**For :** Business manager or authorized clerk

**Goal :** Apply the “Invalidate” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Validated.

1. Open **Miscellaneous operations › Expenses**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Invalidate**.
6. In **Invalidation reason**, enter the exact information requested, describing the facts and their verifiable reference.
7. Read the confirmation, then confirm with **Invalidate**.
8. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## MER-A09 — Validate: Revenue

**For :** Business manager or authorized clerk

**Goal :** Apply the “Validate” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Draft. Announced effect: The treasury movement (and the partner account movement) is recorded.

1. Open **Miscellaneous operations › Revenue**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Validate**.
6. Read the confirmation, then confirm with **Validate**.
7. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## MER-A10 — Invalidate: Revenue

**For :** Business manager or authorized clerk

**Goal :** Apply the “Invalidate” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Validated.

1. Open **Miscellaneous operations › Revenue**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Invalidate**.
6. In **Invalidation reason**, enter the exact information requested, describing the facts and their verifiable reference.
7. Read the confirmation, then confirm with **Invalidate**.
8. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## MER-A11 — Validate: Transfers

**For :** Business manager or authorized clerk

**Goal :** Apply the “Validate” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Draft. Announced effect: The treasury movement (and the partner account movement) is recorded.

1. Open **Miscellaneous operations › Transfers**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Validate**.
6. Read the confirmation, then confirm with **Validate**.
7. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## MER-A12 — Invalidate: Transfers

**For :** Business manager or authorized clerk

**Goal :** Apply the “Invalidate” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Validated.

1. Open **Miscellaneous operations › Transfers**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Invalidate**.
6. In **Invalidation reason**, enter the exact information requested, describing the facts and their verifiable reference.
7. Read the confirmation, then confirm with **Invalidate**.
8. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## MER-A13 — Validate: Customer operations

**For :** Business manager or authorized clerk

**Goal :** Apply the “Validate” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Draft. Announced effect: The treasury movement (and the partner account movement) is recorded.

1. Open **Miscellaneous operations › Customer operations**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Validate**.
6. Read the confirmation, then confirm with **Validate**.
7. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## MER-A14 — Invalidate: Customer operations

**For :** Business manager or authorized clerk

**Goal :** Apply the “Invalidate” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Validated.

1. Open **Miscellaneous operations › Customer operations**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Invalidate**.
6. In **Invalidation reason**, enter the exact information requested, describing the facts and their verifiable reference.
7. Read the confirmation, then confirm with **Invalidate**.
8. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## MER-A15 — Validate: Supplier operations

**For :** Business manager or authorized clerk

**Goal :** Apply the “Validate” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Draft. Announced effect: The treasury movement (and the partner account movement) is recorded.

1. Open **Miscellaneous operations › Supplier operations**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Validate**.
6. Read the confirmation, then confirm with **Validate**.
7. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## MER-A16 — Invalidate: Supplier operations

**For :** Business manager or authorized clerk

**Goal :** Apply the “Invalidate” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Validated.

1. Open **Miscellaneous operations › Supplier operations**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Invalidate**.
6. In **Invalidation reason**, enter the exact information requested, describing the facts and their verifiable reference.
7. Read the confirmation, then confirm with **Invalidate**.
8. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## MER-A17 — Mark as handled: Price requests

**For :** Business manager or authorized clerk

**Goal :** Apply the “Mark as handled” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Not handled.

1. Open **Purchases › Price requests**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Mark as handled**.
6. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## MER-A18 — Cancel: Price requests

**For :** Business manager or authorized clerk

**Goal :** Apply the “Cancel” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Not handled.

1. Open **Purchases › Price requests**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Cancel**.
6. In **Reason**, enter the exact information requested, describing the facts and their verifiable reference.
7. Read the confirmation, then confirm with **Cancel**.
8. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## MER-A19 — Invalidate: Price requests

**For :** Business manager or authorized clerk

**Goal :** Apply the “Invalidate” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Handled, Cancelled.

1. Open **Purchases › Price requests**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Invalidate**.
6. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## MER-A20 — Validate: Quote

**For :** Business manager or authorized clerk

**Goal :** Apply the “Validate” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Not validated.

1. Open **Purchases › Quote**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Validate**.
6. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## MER-A21 — Invalidate: Quote

**For :** Business manager or authorized clerk

**Goal :** Apply the “Invalidate” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Validated.

1. Open **Purchases › Quote**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Invalidate**.
6. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## MER-A22 — Cancel: Quote

**For :** Business manager or authorized clerk

**Goal :** Apply the “Cancel” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Not validated, Validated.

1. Open **Purchases › Quote**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Cancel**.
6. In **Reason**, enter the exact information requested, describing the facts and their verifiable reference.
7. Read the confirmation, then confirm with **Cancel**.
8. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## MER-A23 — Cancel: Orders

**For :** Business manager or authorized clerk

**Goal :** Apply the “Cancel” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Not delivered.

1. Open **Purchases › Orders**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Cancel**.
6. In **Reason**, enter the exact information requested, describing the facts and their verifiable reference.
7. Read the confirmation, then confirm with **Cancel**.
8. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## MER-A24 — Validate the delivery: Deliveries

**For :** Business manager or authorized clerk

**Goal :** Apply the “Validate the delivery” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Not delivered. Announced effect: The stock is updated (entry for a purchase, exit for a sale).

1. Open **Purchases › Deliveries**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Validate the delivery**.
6. Read the confirmation, then confirm with **Validate the delivery**.
7. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## MER-A25 — Invalidate: Deliveries

**For :** Business manager or authorized clerk

**Goal :** Apply the “Invalidate” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Delivered.

1. Open **Purchases › Deliveries**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Invalidate**.
6. In **Reason**, enter the exact information requested, describing the facts and their verifiable reference.
7. Read the confirmation, then confirm with **Invalidate**.
8. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## MER-A26 — Cancel: Deliveries

**For :** Business manager or authorized clerk

**Goal :** Apply the “Cancel” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Not delivered.

1. Open **Purchases › Deliveries**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Cancel**.
6. In **Reason**, enter the exact information requested, describing the facts and their verifiable reference.
7. Read the confirmation, then confirm with **Cancel**.
8. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## MER-A27 — Validate the return: Returns

**For :** Business manager or authorized clerk

**Goal :** Apply the “Validate the return” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Not returned. Announced effect: The stock is corrected (exit for a supplier return, entry for a customer return).

1. Open **Purchases › Returns**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Validate the return**.
6. Read the confirmation, then confirm with **Validate the return**.
7. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## MER-A28 — Cancel: Returns

**For :** Business manager or authorized clerk

**Goal :** Apply the “Cancel” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Not returned.

1. Open **Purchases › Returns**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Cancel**.
6. In **Reason**, enter the exact information requested, describing the facts and their verifiable reference.
7. Read the confirmation, then confirm with **Cancel**.
8. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## MER-A29 — Cancel the invoice: Invoices

**For :** Business manager or authorized clerk

**Goal :** Apply the “Cancel the invoice” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Unpaid.

1. Open **Purchases › Invoices**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Cancel the invoice**.
6. In **Reason (a credit note is preferable for an invoice already sent)**, enter the exact information requested, describing the facts and their verifiable reference.
7. Read the confirmation, then confirm with **Cancel the invoice**.
8. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## MER-A30 — Lock: Invoices

**For :** Business manager or authorized clerk

**Goal :** Apply the “Lock” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Announced effect: It can no longer be edited, cancelled or deleted; any correction will go through a credit note.

1. Open **Purchases › Invoices**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Lock**.
6. Read the confirmation, then confirm with **Lock**.
7. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## MER-A31 — Unlock: Invoices

**For :** Business manager or authorized clerk

**Goal :** Apply the “Unlock” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Announced effect: Requires a specific permission and leaves an audit trace.

1. Open **Purchases › Invoices**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Unlock**.
6. In **Motif du déverrouillage**, enter the exact information requested, describing the facts and their verifiable reference.
7. Read the confirmation, then confirm with **Unlock**.
8. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## MER-A32 — Cancel: Credit notes

**For :** Business manager or authorized clerk

**Goal :** Apply the “Cancel” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Unpaid.

1. Open **Purchases › Credit notes**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Cancel**.
6. In **Reason**, enter the exact information requested, describing the facts and their verifiable reference.
7. Read the confirmation, then confirm with **Cancel**.
8. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## MER-A33 — Mark as handled: Price requests

**For :** Business manager or authorized clerk

**Goal :** Apply the “Mark as handled” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Not handled.

1. Open **Sales › Price requests**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Mark as handled**.
6. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## MER-A34 — Cancel: Price requests

**For :** Business manager or authorized clerk

**Goal :** Apply the “Cancel” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Not handled.

1. Open **Sales › Price requests**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Cancel**.
6. In **Reason**, enter the exact information requested, describing the facts and their verifiable reference.
7. Read the confirmation, then confirm with **Cancel**.
8. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## MER-A35 — Invalidate: Price requests

**For :** Business manager or authorized clerk

**Goal :** Apply the “Invalidate” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Handled, Cancelled.

1. Open **Sales › Price requests**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Invalidate**.
6. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## MER-A36 — Validate: Quote

**For :** Business manager or authorized clerk

**Goal :** Apply the “Validate” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Not validated.

1. Open **Sales › Quote**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Validate**.
6. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## MER-A37 — Invalidate: Quote

**For :** Business manager or authorized clerk

**Goal :** Apply the “Invalidate” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Validated.

1. Open **Sales › Quote**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Invalidate**.
6. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## MER-A38 — Cancel: Quote

**For :** Business manager or authorized clerk

**Goal :** Apply the “Cancel” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Not validated, Validated.

1. Open **Sales › Quote**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Cancel**.
6. In **Reason**, enter the exact information requested, describing the facts and their verifiable reference.
7. Read the confirmation, then confirm with **Cancel**.
8. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## MER-A39 — Cancel: Orders

**For :** Business manager or authorized clerk

**Goal :** Apply the “Cancel” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Not delivered.

1. Open **Sales › Orders**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Cancel**.
6. In **Reason**, enter the exact information requested, describing the facts and their verifiable reference.
7. Read the confirmation, then confirm with **Cancel**.
8. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## MER-A40 — Validate the delivery: Deliveries

**For :** Business manager or authorized clerk

**Goal :** Apply the “Validate the delivery” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Not delivered. Announced effect: The stock is updated (entry for a purchase, exit for a sale).

1. Open **Sales › Deliveries**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Validate the delivery**.
6. Read the confirmation, then confirm with **Validate the delivery**.
7. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## MER-A41 — Invalidate: Deliveries

**For :** Business manager or authorized clerk

**Goal :** Apply the “Invalidate” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Delivered.

1. Open **Sales › Deliveries**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Invalidate**.
6. In **Reason**, enter the exact information requested, describing the facts and their verifiable reference.
7. Read the confirmation, then confirm with **Invalidate**.
8. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## MER-A42 — Cancel: Deliveries

**For :** Business manager or authorized clerk

**Goal :** Apply the “Cancel” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Not delivered.

1. Open **Sales › Deliveries**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Cancel**.
6. In **Reason**, enter the exact information requested, describing the facts and their verifiable reference.
7. Read the confirmation, then confirm with **Cancel**.
8. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## MER-A43 — Validate the return: Returns

**For :** Business manager or authorized clerk

**Goal :** Apply the “Validate the return” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Not returned. Announced effect: The stock is corrected (exit for a supplier return, entry for a customer return).

1. Open **Sales › Returns**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Validate the return**.
6. Read the confirmation, then confirm with **Validate the return**.
7. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## MER-A44 — Cancel: Returns

**For :** Business manager or authorized clerk

**Goal :** Apply the “Cancel” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Not returned.

1. Open **Sales › Returns**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Cancel**.
6. In **Reason**, enter the exact information requested, describing the facts and their verifiable reference.
7. Read the confirmation, then confirm with **Cancel**.
8. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## MER-A45 — Cancel the invoice: Invoices

**For :** Business manager or authorized clerk

**Goal :** Apply the “Cancel the invoice” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Unpaid.

1. Open **Sales › Invoices**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Cancel the invoice**.
6. In **Reason (a credit note is preferable for an invoice already sent)**, enter the exact information requested, describing the facts and their verifiable reference.
7. Read the confirmation, then confirm with **Cancel the invoice**.
8. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## MER-A46 — Lock: Invoices

**For :** Business manager or authorized clerk

**Goal :** Apply the “Lock” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Announced effect: It can no longer be edited, cancelled or deleted; any correction will go through a credit note.

1. Open **Sales › Invoices**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Lock**.
6. Read the confirmation, then confirm with **Lock**.
7. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## MER-A47 — Unlock: Invoices

**For :** Business manager or authorized clerk

**Goal :** Apply the “Unlock” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Announced effect: Requires a specific permission and leaves an audit trace.

1. Open **Sales › Invoices**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Unlock**.
6. In **Motif du déverrouillage**, enter the exact information requested, describing the facts and their verifiable reference.
7. Read the confirmation, then confirm with **Unlock**.
8. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## MER-A48 — Cancel: Credit notes

**For :** Business manager or authorized clerk

**Goal :** Apply the “Cancel” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Unpaid.

1. Open **Sales › Credit notes**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Cancel**.
6. In **Reason**, enter the exact information requested, describing the facts and their verifiable reference.
7. Read the confirmation, then confirm with **Cancel**.
8. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## MER-A49 — Suspend: Subscription contracts

**For :** Business manager or authorized clerk

**Goal :** Apply the “Suspend” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: In progress.

1. Open **Subscriptions › Subscription contracts**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Suspend**.
6. In **Suspension reason (date = today)**, enter the exact information requested, describing the facts and their verifiable reference.
7. Read the confirmation, then confirm with **Suspend**.
8. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## MER-A50 — Reprendre: Subscription contracts

**For :** Business manager or authorized clerk

**Goal :** Apply the “Reprendre” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Suspended.

1. Open **Subscriptions › Subscription contracts**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Reprendre**.
6. In **Motif de la reprise**, enter the exact information requested, describing the facts and their verifiable reference.
7. Read the confirmation, then confirm with **Reprendre**.
8. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## MER-A51 — End the contract: Subscription contracts

**For :** Business manager or authorized clerk

**Goal :** Apply the “End the contract” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: In progress, Suspended.

1. Open **Subscriptions › Subscription contracts**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **End the contract**.
6. In **Termination reason**, enter the exact information requested, describing the facts and their verifiable reference.
7. Read the confirmation, then confirm with **End the contract**.
8. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## MER-A52 — Cancel the invoice: Final invoices

**For :** Business manager or authorized clerk

**Goal :** Apply the “Cancel the invoice” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Unpaid.

1. Open **Subscriptions › Final invoices**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Cancel the invoice**.
6. In **Reason (a credit note is preferable for an invoice already sent)**, enter the exact information requested, describing the facts and their verifiable reference.
7. Read the confirmation, then confirm with **Cancel the invoice**.
8. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## MER-A53 — Create the credit note: Final invoices

**For :** Business manager or authorized clerk

**Goal :** Apply the “Create the credit note” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action.

1. Open **Subscriptions › Final invoices**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Create the credit note**.
6. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## MER-A54 — Lock: Final invoices

**For :** Business manager or authorized clerk

**Goal :** Apply the “Lock” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Announced effect: It can no longer be edited, cancelled or deleted; any correction will go through a credit note.

1. Open **Subscriptions › Final invoices**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Lock**.
6. Read the confirmation, then confirm with **Lock**.
7. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## MER-A55 — Unlock: Final invoices

**For :** Business manager or authorized clerk

**Goal :** Apply the “Unlock” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Announced effect: Requires a specific permission and leaves an audit trace.

1. Open **Subscriptions › Final invoices**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Unlock**.
6. In **Motif du déverrouillage**, enter the exact information requested, describing the facts and their verifiable reference.
7. Read the confirmation, then confirm with **Unlock**.
8. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## MER-A56 — Invalidate: Customer payments

**For :** Business manager or authorized clerk

**Goal :** Apply the “Invalidate” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: In portfolio, Remitted for collection, Collected.

1. Open **Payments › Customer payments**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Invalidate**.
6. In **Reason**, enter the exact information requested, describing the facts and their verifiable reference.
7. Read the confirmation, then confirm with **Invalidate**.
8. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## MER-A57 — Remit for collection: Supplier payments

**For :** Business manager or authorized clerk

**Goal :** Apply the “Remit for collection” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: In portfolio.

1. Open **Payments › Supplier payments**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Remit for collection**.
6. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## MER-A58 — Collect: Supplier payments

**For :** Business manager or authorized clerk

**Goal :** Apply the “Collect” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: In portfolio, Remitted for collection.

1. Open **Payments › Supplier payments**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Collect**.
6. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## MER-A59 — Invalidate: Supplier payments

**For :** Business manager or authorized clerk

**Goal :** Apply the “Invalidate” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: In portfolio, Remitted for collection, Collected.

1. Open **Payments › Supplier payments**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Invalidate**.
6. In **Reason**, enter the exact information requested, describing the facts and their verifiable reference.
7. Read the confirmation, then confirm with **Invalidate**.
8. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

# Prepare the required data

## MER-S01 — Set up: Taxation

**For :** Authorized module manager

**Goal :** Apply approved settings for this section. Rates applied by default to documents, editable per document. To be confirmed with the tax adviser.

**Before you start :** You can edit module settings. Have approved values ready and record current values; change only the required section.

1. Open **Settings › Settings** in the module.
2. Click the **Taxation** section.
3. Complete the fields below using approved values. Keep other settings.
4. For a numbering format, check the proposed example and keep the counter at least as high as the greatest number already used.
5. Click **Save** at the top of the page.
6. Reload, reopen the same section and review the persisted values.

### Entry table

| Field | Entry and check |
|---|---|
| **VAT (%)** * | Enter the approved number. Minimum: 0. |
| **Withholding, registered partner (%)** * | Enter the approved number. Minimum: 0. |
| **Withholding, unregistered partner (%)** * | Enter the approved number. Minimum: 0. |
| **Excise duty (%)** * | Enter the approved number. Minimum: 0. |
| **Default payment term (days)** * | Enter the approved number. Minimum: 0. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** Values persist for future operations. A setting does not automatically rewrite documents already produced.

**If something goes wrong :** Save disabled: no change, read-only access or invalid field. Correct the displayed error. Transport/accounting numbering needs %n; HR employee numbers need a {0000} block. Do not lower counters to reuse numbers.

## MER-S02 — Set up: Credit and stock

**For :** Authorized module manager

**Goal :** Apply approved settings for this section. 

**Before you start :** You can edit module settings. Have approved values ready and record current values; change only the required section.

1. Open **Settings › Settings** in the module.
2. Click the **Credit and stock** section.
3. Complete the fields below using approved values. Keep other settings.
4. For a numbering format, check the proposed example and keep the counter at least as high as the greatest number already used.
5. Click **Save** at the top of the page.
6. Reload, reopen the same section and review the persisted values.

### Entry table

| Field | Entry and check |
|---|---|
| **Default customer credit limit (XAF)** * | Enter the approved number. |
| **Allow a sale beyond the limit** | Switch on only when this rule applies; otherwise leave it off. |
| **Allow negative stock** | Switch on only when this rule applies; otherwise leave it off. |
| **Stock alerts** | Switch on only when this rule applies; otherwise leave it off. |
| **Default location** * | Copy the value from the source document or approved setup sheet; do not invent missing data. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** Values persist for future operations. A setting does not automatically rewrite documents already produced.

**If something goes wrong :** Save disabled: no change, read-only access or invalid field. Correct the displayed error. Transport/accounting numbering needs %n; HR employee numbers need a {0000} block. Do not lower counters to reuse numbers.

## MER-S03 — Set up: Archiving

**For :** Authorized module manager

**Goal :** Apply approved settings for this section. Documents dated up to these dates leave the lists (filter “Archives”) and become read-only.

**Before you start :** You can edit module settings. Have approved values ready and record current values; change only the required section.

1. Open **Settings › Settings** in the module.
2. Click the **Archiving** section.
3. Complete the fields below using approved values. Keep other settings.
4. For a numbering format, check the proposed example and keep the counter at least as high as the greatest number already used.
5. Click **Save** at the top of the page.
6. Reload, reopen the same section and review the persisted values.

### Entry table

| Field | Entry and check |
|---|---|
| **Requests** | Use the calendar for the source document date; example: 15/12/2026. |
| **Quote** | Use the calendar for the source document date; example: 15/12/2026. |
| **Orders** | Use the calendar for the source document date; example: 15/12/2026. |
| **Deliveries** | Use the calendar for the source document date; example: 15/12/2026. |
| **Returns** | Use the calendar for the source document date; example: 15/12/2026. |
| **DEBIT invoices** | Use the calendar for the source document date; example: 15/12/2026. |
| **CREDIT invoices** | Use the calendar for the source document date; example: 15/12/2026. |
| **Payments** | Use the calendar for the source document date; example: 15/12/2026. |
| **Miscellaneous operations** | Use the calendar for the source document date; example: 15/12/2026. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** Values persist for future operations. A setting does not automatically rewrite documents already produced.

**If something goes wrong :** Save disabled: no change, read-only access or invalid field. Correct the displayed error. Transport/accounting numbering needs %n; HR employee numbers need a {0000} block. Do not lower counters to reuse numbers.

## MER-R01 — Add: Customers

**For :** Business manager or authorized clerk

**Goal :** Register a new Customers record for your operations.

**Before you start :** Your profile can view and create Customers. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **Partners › Customers**.
2. Search for the name or code to check that the record does not exist.
3. Click **New customer**.
4. Complete the fields in step **Identity** using the entry table below.
5. Click **Next**.
6. Complete the fields in step **Payment** using the entry table below.
7. Click **Next**.
8. Complete the fields in step **Delivery** using the entry table below.
9. Click **Create** once.
10. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Branch** | Select the existing record matching your source. |
| **Code** | Use a unique code following your numbering scheme; search for a duplicate first. Auto if empty (per the Settings). |
| **Description** * | Enter the description from the approved source or decision; it must distinguish this record from others. |
| **Person type** * | Choose : Legal entity, Natural person. |
| **Credit limit** * | Enter the approved number (XAF). Suggested value: 0. 0 = no ceiling. |
| **Ledger account** | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Phone** | Enter 8 to 15 digits; example: 699000001. |
| **E-mail** | Enter the work address used; example: aline.nana@amour-mezam.example. |
| **PO box** | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Taxpayer no.** | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Trade register** | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Registered in the taxpayer file** | Switch on only when this rule applies; otherwise leave it off. Determines the withholding rate. |
| **Address** | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Sales rep** | Select the existing record matching your source. |
| **Payment method** * | Choose : Cash, Cheque, Transfer, Deposit, Mobile Money, Bill of exchange. |
| **Payment term** * | Enter the approved number (j). Suggested value: 30. Minimum: 0. |
| **Currency** * | Choose : XAF, USD, EUR, GBP. |
| **Bank** | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Account no.** | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Delivery method** | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Delivery time** | Enter the approved number (j). Minimum: 0. |
| **Recipient** | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Delivery address** | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Delivery phone** | Enter 8 to 15 digits; example: 699000001. |
| **Managers** | Select the existing records matching your source; multiple selections are allowed. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## MER-R02 — Add: Suppliers

**For :** Business manager or authorized clerk

**Goal :** Register a new Suppliers record for your operations.

**Before you start :** Your profile can view and create Suppliers. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **Partners › Suppliers**.
2. Search for the name or code to check that the record does not exist.
3. Click **New supplier**.
4. Complete the fields in step **Identity** using the entry table below.
5. Click **Next**.
6. Complete the fields in step **Payment** using the entry table below.
7. Click **Next**.
8. Complete the fields in step **Delivery** using the entry table below.
9. Click **Create** once.
10. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Branch** | Select the existing record matching your source. |
| **Code** | Use a unique code following your numbering scheme; search for a duplicate first. Auto if empty (per the Settings). |
| **Description** * | Enter the description from the approved source or decision; it must distinguish this record from others. |
| **Person type** * | Choose : Legal entity, Natural person. |
| **Ledger account** | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Phone** | Enter 8 to 15 digits; example: 699000001. |
| **E-mail** | Enter the work address used; example: aline.nana@amour-mezam.example. |
| **PO box** | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Taxpayer no.** | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Trade register** | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Registered in the taxpayer file** | Switch on only when this rule applies; otherwise leave it off. Determines the withholding rate. |
| **Address** | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Payment method** * | Choose : Cash, Cheque, Transfer, Deposit, Mobile Money, Bill of exchange. |
| **Payment term** * | Enter the approved number (j). Suggested value: 30. Minimum: 0. |
| **Currency** * | Choose : XAF, USD, EUR, GBP. |
| **Bank** | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Account no.** | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Delivery method** | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Delivery time** | Enter the approved number (j). Minimum: 0. |
| **Recipient** | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Delivery address** | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Delivery phone** | Enter 8 to 15 digits; example: 699000001. |
| **Managers** | Select the existing records matching your source; multiple selections are allowed. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## MER-R03 — Add: Sales reps

**For :** Business manager or authorized clerk

**Goal :** Register a new Sales reps record for your operations.

**Before you start :** Your profile can view and create Sales reps. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **Partners › Sales reps**.
2. Search for the name or code to check that the record does not exist.
3. Click **New sales rep**.
4. Complete the fields in step using the entry table below.
5. Click **Create** once.
6. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Branch** | Select the existing record matching your source. |
| **Code** | Use a unique code following your numbering scheme; search for a duplicate first. Auto if empty. |
| **Name** * | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **First name** | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Phone** | Enter 8 to 15 digits; example: 699000001. |
| **E-mail** | Enter the work address used; example: aline.nana@amour-mezam.example. |
| **Address** | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **User account** | Select the existing record matching your source. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## MER-R04 — Add: Banks

**For :** Business manager or authorized clerk

**Goal :** Register a new Banks record for your operations.

**Before you start :** Your profile can view and create Banks. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **Treasury › Banks**.
2. Search for the name or code to check that the record does not exist.
3. Click **New bank**.
4. Complete the fields in step using the entry table below.
5. Click **Create** once.
6. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Branch** | Select the existing record matching your source. |
| **Code** * | Use a unique code following your numbering scheme; search for a duplicate first. |
| **Description** * | Enter the description from the approved source or decision; it must distinguish this record from others. |
| **Type** * | Choose : Bank, Mobile Money. |
| **Account type** * | Choose : Current, Savings. Shown when Type = Bank. |
| **Account** | Enter the approved ledger account; cash accounts use class 57, bank accounts class 52. |
| **Opening balance** * | Enter the approved number (XAF). Suggested value: 0. |
| **Minimum balance** * | Enter the approved number (XAF). Suggested value: 0. |
| **Currency** * | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Deposits** | Switch on only when this rule applies; otherwise leave it off. |
| **Sales** | Switch on only when this rule applies; otherwise leave it off. |
| **Purchases** | Switch on only when this rule applies; otherwise leave it off. |
| **Miscellaneous operations** | Switch on only when this rule applies; otherwise leave it off. |
| **Bank code** | Copy the value from the source document or approved setup sheet; do not invent missing data. Shown when Type = Bank. |
| **Branch code** | Copy the value from the source document or approved setup sheet; do not invent missing data. Shown when Type = Bank. |
| **Account no.** | Copy the value from the source document or approved setup sheet; do not invent missing data. Shown when Type = Bank. |
| **RIB key** | Copy the value from the source document or approved setup sheet; do not invent missing data. Shown when Type = Bank. |
| **SWIFT** | Copy the value from the source document or approved setup sheet; do not invent missing data. Shown when Type = Bank. |
| **IBAN** | Copy the value from the source document or approved setup sheet; do not invent missing data. Shown when Type = Bank. |
| **Merchant no.** | Copy the value from the source document or approved setup sheet; do not invent missing data. Shown when Type = Mobile Money. |
| **Phone** | Enter 8 to 15 digits; example: 699000001. |
| **E-mail** | Enter the work address used; example: aline.nana@amour-mezam.example. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## MER-R05 — Add: Cash desks

**For :** Business manager or authorized clerk

**Goal :** Register a new Cash desks record for your operations.

**Before you start :** Your profile can view and create Cash desks. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **Treasury › Cash desks**.
2. Search for the name or code to check that the record does not exist.
3. Click **New cash desk**.
4. Complete the fields in step using the entry table below.
5. Click **Create** once.
6. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Branch** | Select the existing record matching your source. |
| **Code** | Use a unique code following your numbering scheme; search for a duplicate first. Proposed per the Settings. |
| **Description** * | Enter the description from the approved source or decision; it must distinguish this record from others. |
| **Account** | Enter the approved ledger account; cash accounts use class 57, bank accounts class 52. |
| **Opening balance** * | Enter the approved number (XAF). Suggested value: 0. |
| **Minimum balance** * | Enter the approved number (XAF). Suggested value: 0. |
| **Currency** * | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Deposits** | Switch on only when this rule applies; otherwise leave it off. |
| **Sales** | Switch on only when this rule applies; otherwise leave it off. |
| **Purchases** | Switch on only when this rule applies; otherwise leave it off. |
| **Miscellaneous operations** | Switch on only when this rule applies; otherwise leave it off. |
| **Managers** | Select the existing records matching your source; multiple selections are allowed. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## MER-R06 — Add: Families

**For :** Business manager or authorized clerk

**Goal :** Register a new Families record for your operations.

**Before you start :** Your profile can view and create Families. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **Items › Families**.
2. Search for the name or code to check that the record does not exist.
3. Click **New family**.
4. Complete the fields in step using the entry table below.
5. Click **Create** once.
6. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Code** * | Use a unique code following your numbering scheme; search for a duplicate first. |
| **Description** * | Enter the description from the approved source or decision; it must distinguish this record from others. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## MER-R07 — Add: Units

**For :** Business manager or authorized clerk

**Goal :** Register a new Units record for your operations.

**Before you start :** Your profile can view and create Units. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **Items › Units**.
2. Search for the name or code to check that the record does not exist.
3. Click **New unit**.
4. Complete the fields in step using the entry table below.
5. Click **Create** once.
6. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Code** * | Use a unique code following your numbering scheme; search for a duplicate first. |
| **Description** * | Enter the description from the approved source or decision; it must distinguish this record from others. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## MER-R08 — Add: Promotions and sales

**For :** Business manager or authorized clerk

**Goal :** Register a new Promotions and sales record for your operations.

**Before you start :** Your profile can view and create Promotions and sales. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **Items › Promotions and sales**.
2. Search for the name or code to check that the record does not exist.
3. Click **New promotion**.
4. Complete the fields in step using the entry table below.
5. Click **Create** once.
6. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Type** * | Choose : Promotion, Clearance sale. |
| **Code** * | Use a unique code following your numbering scheme; search for a duplicate first. |
| **Discount** * | Enter the approved number (%). Minimum: 0. |
| **Start date** * | Use the calendar for the source document date; example: 15/12/2026. |
| **End date** * | Use the calendar for the source document date; example: 15/12/2026. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## MER-R09 — Add: Items

**For :** Business manager or authorized clerk

**Goal :** Register a new Items record for your operations.

**Before you start :** Your profile can view and create Items. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **Items › Items**.
2. Search for the name or code to check that the record does not exist.
3. Click **New item**.
4. Complete the fields in step **Identification** using the entry table below.
5. Click **Next**.
6. Complete the fields in step **Price** using the entry table below.
7. Click **Next**.
8. Complete the fields in step **Stock and subscription** using the entry table below.
9. Click **Next**.
10. Complete the fields in step **Accounting** using the entry table below.
11. Click **Create** once.
12. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Item type** * | Choose : Goods, Raw material, Product, Service. |
| **Family** | Select the existing record matching your source. |
| **Reference** | Use a unique code following your numbering scheme; search for a duplicate first. Auto if empty. |
| **Replacement reference** | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Symbol** | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Description** * | Enter the description from the approved source or decision; it must distinguish this record from others. |
| **Unit** | Select the existing record matching your source. |
| **Dimensions (cm)** | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Weight (kg)** | Enter the approved number. Minimum: 0. |
| **Manufacturer** | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Usual supplier** | Select the existing record matching your source. |
| **Warranty (months)** | Enter the approved number (mois). Minimum: 0. |
| **Unit purchase price** * | Enter the approved number (XAF). Suggested value: 0. Minimum: 0. |
| **Unit sale price** * | Enter the approved number (XAF). Suggested value: 0. Minimum: 0. |
| **Minimum sale price** | Enter the approved number (XAF). Minimum: 0. |
| **Maximum sale price** | Enter the approved number (XAF). Minimum: 0. |
| **Promotion / sale** | Select the existing record matching your source. |
| **Subject to excise duty** | Switch on only when this rule applies; otherwise leave it off. |
| **Alert stock** * | Enter the approved number. Suggested value: 0. Minimum: 0. |
| **Perishable** | Switch on only when this rule applies; otherwise leave it off. |
| **Storage duration (months)** | Enter the approved number (mois). Minimum: 0. Shown when Perishable = on. |
| **Recurring (subscription)** | Switch on only when this rule applies; otherwise leave it off. |
| **Frequency** | Choose : Day, Week, Month, Year. Shown when Recurring (subscription) = on. |
| **Number of periods** | Enter the approved number. Minimum: 0. Shown when Recurring (subscription) = on. |
| **Prorata** | Switch on only when this rule applies; otherwise leave it off. Shown when Recurring (subscription) = on. |
| **Stock account** | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Variation account** | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Sales account** | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Purchase account** | Copy the value from the source document or approved setup sheet; do not invent missing data. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## MER-R10 — Add: Packaging

**For :** Business manager or authorized clerk

**Goal :** Register a new Packaging record for your operations.

**Before you start :** Your profile can view and create Packaging. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **Items › Packaging**.
2. Search for the name or code to check that the record does not exist.
3. Click **New packaging**.
4. Complete the fields in step using the entry table below.
5. Click **Create** once.
6. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Packaging type** * | Choose : Returnable, Non-returnable. |
| **Family** | Select the existing record matching your source. |
| **Reference** | Use a unique code following your numbering scheme; search for a duplicate first. Auto if empty. |
| **Description** * | Enter the description from the approved source or decision; it must distinguish this record from others. |
| **Unit** | Select the existing record matching your source. |
| **Unit price (deposit)** * | Enter the approved number (XAF). Suggested value: 0. Minimum: 0. |
| **Alert stock** * | Enter the approved number. Suggested value: 0. Minimum: 0. |
| **Manufacturer** | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Stock account** | Copy the value from the source document or approved setup sheet; do not invent missing data. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## MER-R11 — Add: Warehouses

**For :** Business manager or authorized clerk

**Goal :** Register a new Warehouses record for your operations.

**Before you start :** Your profile can view and create Warehouses. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **Stock management › Warehouses**.
2. Search for the name or code to check that the record does not exist.
3. Click **New warehouse**.
4. Complete the fields in step using the entry table below.
5. Click **Create** once.
6. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Branch** | Select the existing record matching your source. |
| **Code** | Use a unique code following your numbering scheme; search for a duplicate first. Auto if empty. |
| **Name** * | Enter the description from the approved source or decision; it must distinguish this record from others. |
| **Manager** | Select the existing record matching your source. |
| **Address** | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Managers** | Select the existing records matching your source; multiple selections are allowed. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## MER-R12 — Add: Operation configuration

**For :** Business manager or authorized clerk

**Goal :** Register a new Operation configuration record for your operations.

**Before you start :** Your profile can view and create Operation configuration. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **Miscellaneous operations › Operation configuration**.
2. Search for the name or code to check that the record does not exist.
3. Click **New nature**.
4. Complete the fields in step using the entry table below.
5. Click **Create** once.
6. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Type** * | Choose : Expense, Revenue. |
| **Group** * | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Label** * | Enter the description from the approved source or decision; it must distinguish this record from others. |
| **Ledger account** | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Default amount** * | Enter the approved number (XAF). Suggested value: 0. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## MER-R13 — Add: Expenses

**For :** Business manager or authorized clerk

**Goal :** Register a new Expenses record for your operations.

**Before you start :** Your profile can view and create Expenses. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **Miscellaneous operations › Expenses**.
2. Search for the name or code to check that the record does not exist.
3. Click **New operation**.
4. Complete the fields in step using the entry table below.
5. Click **Create** once.
6. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Branch** | Select the existing record matching your source. |
| **Voucher no.** | Use a unique code following your numbering scheme; search for a duplicate first. Auto if empty. |
| **Date** * | Use the calendar for the source document date; example: 15/12/2026. |
| **Treasury** * | Select the existing record matching your source. |
| **Expense type** | Select the existing record matching your source. |
| **Label** * | Enter the description from the approved source or decision; it must distinguish this record from others. |
| **Amount** * | Enter the approved number (XAF). |
| **VAT** | Choose : 0%, 19.25%. |
| **Currency** * | Choose : XAF, USD, EUR, GBP. |
| **Detail** | Copy the value from the source document or approved setup sheet; do not invent missing data. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## MER-R14 — Add: Revenue

**For :** Business manager or authorized clerk

**Goal :** Register a new Revenue record for your operations.

**Before you start :** Your profile can view and create Revenue. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **Miscellaneous operations › Revenue**.
2. Search for the name or code to check that the record does not exist.
3. Click **New operation**.
4. Complete the fields in step using the entry table below.
5. Click **Create** once.
6. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Branch** | Select the existing record matching your source. |
| **Voucher no.** | Use a unique code following your numbering scheme; search for a duplicate first. Auto if empty. |
| **Date** * | Use the calendar for the source document date; example: 15/12/2026. |
| **Treasury** * | Select the existing record matching your source. |
| **Receipt type** | Select the existing record matching your source. |
| **Label** * | Enter the description from the approved source or decision; it must distinguish this record from others. |
| **Amount** * | Enter the approved number (XAF). |
| **VAT** | Choose : 0%, 19.25%. |
| **Currency** * | Choose : XAF, USD, EUR, GBP. |
| **Detail** | Copy the value from the source document or approved setup sheet; do not invent missing data. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## MER-R15 — Add: Transfers

**For :** Business manager or authorized clerk

**Goal :** Register a new Transfers record for your operations.

**Before you start :** Your profile can view and create Transfers. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **Miscellaneous operations › Transfers**.
2. Search for the name or code to check that the record does not exist.
3. Click **New operation**.
4. Complete the fields in step using the entry table below.
5. Click **Create** once.
6. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Branch** | Select the existing record matching your source. |
| **Voucher no.** | Use a unique code following your numbering scheme; search for a duplicate first. Auto if empty. |
| **Date** * | Use the calendar for the source document date; example: 15/12/2026. |
| **Treasury (−)** * | Select the existing record matching your source. |
| **Treasury (+)** * | Select the existing record matching your source. |
| **Label** * | Enter the description from the approved source or decision; it must distinguish this record from others. |
| **Amount** * | Enter the approved number (XAF). |
| **VAT** | Choose : 0%, 19.25%. |
| **Currency** * | Choose : XAF, USD, EUR, GBP. |
| **Detail** | Copy the value from the source document or approved setup sheet; do not invent missing data. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## MER-R16 — Add: Customer operations

**For :** Business manager or authorized clerk

**Goal :** Register a new Customer operations record for your operations.

**Before you start :** Your profile can view and create Customer operations. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **Miscellaneous operations › Customer operations**.
2. Search for the name or code to check that the record does not exist.
3. Click **New operation**.
4. Complete the fields in step using the entry table below.
5. Click **Create** once.
6. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Branch** | Select the existing record matching your source. |
| **Voucher no.** | Use a unique code following your numbering scheme; search for a duplicate first. Auto if empty. |
| **Date** * | Use the calendar for the source document date; example: 15/12/2026. |
| **Customer** * | Select the existing record matching your source. |
| **Offset** | Select the existing record matching your source. |
| **Direction** | Choose : Debit (increases the receivable), Credit (decreases the receivable). |
| **Label** * | Enter the description from the approved source or decision; it must distinguish this record from others. |
| **Amount** * | Enter the approved number (XAF). |
| **VAT** | Choose : 0%, 19.25%. |
| **Currency** * | Choose : XAF, USD, EUR, GBP. |
| **Detail** | Copy the value from the source document or approved setup sheet; do not invent missing data. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## MER-R17 — Add: Supplier operations

**For :** Business manager or authorized clerk

**Goal :** Register a new Supplier operations record for your operations.

**Before you start :** Your profile can view and create Supplier operations. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **Miscellaneous operations › Supplier operations**.
2. Search for the name or code to check that the record does not exist.
3. Click **New operation**.
4. Complete the fields in step using the entry table below.
5. Click **Create** once.
6. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Branch** | Select the existing record matching your source. |
| **Voucher no.** | Use a unique code following your numbering scheme; search for a duplicate first. Auto if empty. |
| **Date** * | Use the calendar for the source document date; example: 15/12/2026. |
| **Supplier** * | Select the existing record matching your source. |
| **Offset** | Select the existing record matching your source. |
| **Direction** | Choose : Credit (increases the liability), Debit (decreases the liability). |
| **Label** * | Enter the description from the approved source or decision; it must distinguish this record from others. |
| **Amount** * | Enter the approved number (XAF). |
| **VAT** | Choose : 0%, 19.25%. |
| **Currency** * | Choose : XAF, USD, EUR, GBP. |
| **Detail** | Copy the value from the source document or approved setup sheet; do not invent missing data. |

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

### An invoice exists but stock has not moved
Check linked delivery/receipt documents and their validation. Orders, invoices and settlements have different effects. Do not create a manual movement that duplicates a validated delivery.

### Order, delivery and invoice
An order records the agreement. A delivery or receipt records physical quantities. An invoice records a receivable or payable. Use conversions to retain links and outstanding quantities.

### Credit note, refund and offset
A credit note reduces a receivable or payable. A refund moves money. An offset allocates credit to invoices without an additional outflow. Handle the physical return separately.

### Deposit and outstanding balance
A deposit is money already received or paid but not allocated. Outstanding balance is the amount still payable on an invoice. Allocating a deposit does not collect money again.

### Stock count and transformation
A count compares physical and theoretical stock. A transformation consumes some items to produce others. Do not replace either job by arbitrarily changing a quantity.

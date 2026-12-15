---
titre: Transvia · Run a transport branch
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

## TRA-01 — Open your cash-desk session

**For :** Counter clerk

**Goal :** Start collecting payments with the counter’s actual opening float.

**Before you start :** Your account manages this counter. No other session is active for this desk. You have counted the received float.

1. Open **Treasury › My cash desk**.
2. In **Titre de session**, enter Douala morning.
3. In **Cash desk**, choose your counter.
4. In **Opening float**, enter the amount actually received; example: XAF 20000.
5. Click **Ouvrir la session**.
6. Check the displayed session number and opening float.


**Result :** The desk is open; sales must use this session and counter.

**If something goes wrong :** No cash desk: ask for the counter to be assigned to your account. Expired session: count and close it before opening another.

## TRA-02 — Sell and collect a one-way ticket

**For :** Counter clerk

**Goal :** Assign a seat to the correct passenger and record the amount received.

**Before you start :** [TRA-01](#tra-01-open-your-cash-desk-session) is complete. A waiting trip, fare class and sellable seats exist. Your profile allows sales.

1. Open **Ticketing › Ticket sales**.
2. Choose **Type de billet: One way**.
3. Choose **Route**, then **Destination**.
4. Choose **Catégorie tarifaire**.
5. In **Jour du voyage**, choose the date requested by the customer.
6. Choose **Départ / véhicule / code** after trips reload.
7. Choose **N° de siège** from the free seats.
8. Enter **Nom du client**; example: Aline NANA.
9. Enter **Phone**, then **Document type** and **N° de pièce** from the presented document.
10. Choose **Payment method** and check **Cash desk**.
11. For cash, enter **Amount received**; example: XAF 10000 for a 7000 total.
12. For a method requiring proof, enter **Référence de transaction**.
13. Check total, change and **Imprimer après l'enregistrement**.
14. Click **Encaisser & créer le billet** once.
15. Find the ticket in **Tickets** and check trip, seat and payment.


**Result :** A numbered ticket is created with its seat and payment. Give the passenger the stated change and document.

**If something goes wrong :** Seat taken meanwhile: refresh and choose another free seat. No departure: check date, route and class. After an error, search for the ticket before collecting again.

## TRA-03 — Reserve a seat without full payment

**For :** Counter clerk

**Goal :** Hold a passenger seat according to reservation policy.

**Before you start :** Reservations are enabled for the trip and allowed by your profile. Have the passenger’s name and phone ready.

1. Prepare route, date, departure and seat as in [TRA-02](#tra-02-sell-and-collect-a-one-way-ticket).
2. Enter **Nom du client** and **Phone**.
3. Check the total and any amount actually received.
4. Click **Reserve without payment** for an unpaid reservation.
5. Find it in **Ticketing › Tickets**.
6. Check **Reserved** status and explain your branch’s deadline to the customer.


**Result :** The seat is reserved; the ticket is not a fully collected receipt.

**If something goes wrong :** Button unavailable: check permission and trip reservation settings. An expired or released reservation needs an availability check; do not promise a seat without checking.

## TRA-04 — Collect a reserved ticket’s balance

**For :** Counter clerk

**Goal :** Complete payment on the existing ticket without selling a second ticket.

**Before you start :** The ticket is not cancelled and has an outstanding balance. Your cash desk is open. You can collect the balance.

1. Open **Ticketing › Tickets**.
2. Search for the reserved ticket number.
3. Open **Detail** and check passenger, trip, fare and amount already paid.
4. Calculate the fare minus paid amount and count the money actually handed over.
5. When the full balance is received, click **Actions › Collect the balance** once.
6. Reopen the ticket to check Paid status and collection in your session.


**Result :** Payment is added to the existing ticket and the balance is updated.

**If something goes wrong :** Cancel if the balance has not actually been paid. A closed session or zero balance prevents collection. Check history before retrying after an error.

## TRA-TICKET-board — Board a present passenger

**For :** Counter clerk

**Goal :** Update actual attendance for the correct trip.

**Before you start :** The ticket and trip are identified. You can update attendance. Physically confirm presence or absence.

1. Open **Ticketing › Tickets**.
2. Search for the passenger ticket.
3. Check number, date, trip and seat in **Detail**.
4. Open **Actions › Board**.
5. Confirm if the confirmation dialog is shown.
6. Check the new attendance state in the ticket or manifest.


**Result :** Recorded attendance matches the actual situation; this action does not automatically refund payment.

**If something goes wrong :** Missing action: check ticket and trip states. A no-show must not automatically be treated as refunded.

## TRA-TICKET-absent — Mark a passenger as a no-show

**For :** Counter clerk

**Goal :** Update actual attendance for the correct trip.

**Before you start :** The ticket and trip are identified. You can update attendance. Physically confirm presence or absence.

1. Open **Ticketing › Tickets**.
2. Search for the passenger ticket.
3. Check number, date, trip and seat in **Detail**.
4. Open **Actions › Mark as no-show**.
5. Confirm if the confirmation dialog is shown.
6. Check the new attendance state in the ticket or manifest.


**Result :** Recorded attendance matches the actual situation; this action does not automatically refund payment.

**If something goes wrong :** Missing action: check ticket and trip states. A no-show must not automatically be treated as refunded.

## TRA-CHECK — Check a vehicle before authorizing departure

**For :** Operations manager

**Goal :** Record the actual checks and start only a compliant trip.

**Before you start :** The trip has a vehicle and crew. Vehicle documents are recorded. You can perform checks and start the trip.

1. Open **Trips › Pre-departure check**.
2. Choose **Day**.
3. Click the correct trip under **Today's departures**.
4. For each item, choose the actual observed state; check registered and physical documents.
5. Click **Enregistrer le contrôle**.
6. Read **Conforme** or **Non conforme**, blocking points and warnings.
7. Correct the actual problems and save the check again.
8. When the trip is compliant and ready, click **Autoriser et démarrer**.
9. Check Started status in **Trips**.


**Result :** The check is logged; departure starts only after authorization. The server can retain a block for an expired document.

**If something goes wrong :** Do not mark an absent or expired document compliant to bypass it. Update the registry and repeat checks after physically resolving the issue.

## TRA-BAG — Register and collect payment for baggage

**For :** Counter clerk

**Goal :** Identify baggage, passenger and trip before loading.

**Before you start :** The trip exists, a baggage type is configured and your cash desk is open. You can create baggage.

1. Open **Baggage › Baggage**.
2. Click **New baggage**.
3. Choose **Trip**.
4. Choose **Passenger ticket**, or **No ticket** if permitted.
5. Without a ticket, enter **Passenger** and **Phone**.
6. Choose **Type**, then enter **Number**, **Weight (kg)** and **Declared value**.
7. Describe it in **Description**; example: sealed blue bag, 1 piece.
8. Check **Amount**, **Payment method** and **Cash desk**.
9. Click **Enregistrer & encaisser**.
10. Find the baggage number and open **Imprimer l'étiquette**.
11. After physically loading it, use **Actions › Load**.


**Result :** The baggage is recorded and then Loaded on its trip. Its receipt should appear in the corresponding cash session.

**If something goes wrong :** Owner details remain required without a ticket. If collection returns an error, search for the number and receipt before repeating it.

## TRA-BAG-WITHDRAW — Release arrived baggage to its owner

**For :** Baggage collection clerk

**Goal :** Record release of arrived baggage to the verified person.

**Before you start :** The trip and baggage are Arrived. You can release the baggage and access it within your scope. Check the recipient’s identity.

1. Open **Baggage › Baggage collection**.
2. In **Search**, enter the baggage or ticket number.
3. Press **Entry**.
4. Compare number, owner, trip and piece count.
5. Enter **N° pièce de la personne** from the checked document.
6. Click **Remettre**.
7. Check Collected status before handing over the items.


**Result :** Release and the entered identity reference are recorded for this baggage.

**If something goes wrong :** Known limitation: a destination-only clerk may not see baggage owned by the origin branch. Ask an already authorized manager to handle release; do not recreate the baggage or arbitrarily widen permissions.

## TRA-PARCEL — Register a parcel for dispatch

**For :** Parcel clerk

**Goal :** Create the shipment with sender, recipient, pieces and payment.

**Before you start :** Route, destination and parcel type exist. Identities have been checked. Your account can create parcels and use the open cash desk.

1. Open **Parcels › Parcels**.
2. Click **New parcel**.
3. Choose **Route** and **Destination**.
4. Enter **Sender phone** and **Sender**.
5. Enter the sender’s ID type and number when required by your procedure.
6. Enter **Recipient phone** and **Recipient**.
7. Enter **Recipient's ID card** when known and verified.
8. Choose **Type** and **Nature**, then enter **Number**, **Declared value**, **Weight** and **Unit**.
9. Enter **Description** and **Content**; example: 3 boxes of filters.
10. Check **Amount** and choose **Payment method**, including immediate or on-arrival payment as actually agreed.
11. Choose **Cash desk** and click **Enregistrer & encaisser**.
12. Find the number and open **Print the receipt**.


**Result :** The parcel is Registered. It still needs dispatch on a trip; on-arrival payment does not mean it has already been collected.

**If something goes wrong :** A closed cash desk blocks immediate collection. If the amount seems wrong, check type, weight, unit and destination before saving, without creating another shipment.

## TRA-SHIP — Load parcels onto a departure

**For :** Parcel clerk

**Goal :** Link physically loaded parcels to the correct trip before departure.

**Before you start :** Parcels are Registered. The trip is waiting and serves their destinations. You can dispatch parcels.

1. Open **Parcels › Shipment**.
2. In **Trip**, choose the departure and check its number.
3. In **To ship**, compare references with the physical parcels.
4. Select only the parcels actually loaded.
5. Click **Load the selection**.
6. Check that they appear in **Chargés sur** the selected trip number.


**Result :** Parcels are linked to the trip; they are not yet received at destination.

**If something goes wrong :** Wrong loading before departure: select the parcel in Loaded on and use **Unload**. No trip: check that a departure has not yet started.

## TRA-RECEIVE — Receive arrived parcels

**For :** Parcel clerk

**Goal :** Record the actual destination count, including loss and damage.

**Before you start :** The trip is finished. You can receive in the correct branch. Compare parcels with transport records.

1. Open **Parcels › Receipt**.
2. Search for the trip or parcel number.
3. Enter the actual **Reçus** count on the parcel row.
4. Enter **Perdus** and **Endom.** from the inspection; zero if none.
5. Click **Réceptionner** on that row.
6. Then find the parcel in **Delivery** to check availability.


**Result :** Reception records received pieces and incidents; the parcel becomes available for release according to its state.

**If something goes wrong :** Nothing to receive: check trip arrival and branch. Do not mark physically missing pieces received to unlock delivery.

## TRA-DELIVER — Release all or part of a parcel to its recipient

**For :** Parcel clerk

**Goal :** Record actual release, its quantity and any on-arrival payment.

**Before you start :** The parcel is Received. Partial release is enabled if less than the remaining count is handed over. An open destination cash desk is required for collection.

1. Open **Parcels › Delivery**.
2. Search for recipient number, name or phone.
3. Check handed-over and received piece counts.
4. In **Retiré par**, enter the verified recipient name.
5. In **Voucher no.**, enter the identity-document reference.
6. In **Quantité à remettre (vide = solde)**, enter 1 for one piece, or leave blank for the full balance.
7. Check the remaining amount to collect when payment is On arrival.
8. Choose the open **Cash desk**.
9. Click **Remettre le colis** once.
10. Check the new handover record and updated counter.


**Result :** Each handover has a separate record. The parcel becomes fully Delivered only after all received pieces are handed over. In the tested flow, freight is collected on the first handover.

**If something goes wrong :** Excess quantity: check the balance. Partial release refused: check the partial-release setting. Closed cash desk: open the authorized session before continuing. Do not repeat the first collection on a second handover.

## TRA-HOME-PLAN — Schedule a parcel home delivery

**For :** Operations manager

**Goal :** Put a received parcel on the home-delivery list.

**Before you start :** The parcel is received at your branch. You can manage home deliveries and have the confirmed address.

1. Open **Parcels › Livraison à domicile**.
2. Enter the exact number in **Référence du colis reçu**.
3. Enter **Delivery address**, including useful district and landmark.
4. Click **Planifier la livraison**.
5. Find it under **À livrer** and check address and phone.


**Result :** The parcel appears as pending delivery; it has not been handed over.

**If something goes wrong :** Missing/rejected parcel: check receipt, branch and reference. Do not create a second shipment to schedule delivery.

## TRA-HOME-HANDOVER — Confirm a home handover

**For :** Operations manager

**Goal :** Record pieces actually handed over and fees collected.

**Before you start :** Delivery is scheduled, identity checked and the authorized cash desk open. Partial release requires its option.

1. Open **Parcels › Livraison à domicile › À livrer**.
2. Find the parcel and check remaining pieces.
3. Fill **Nom du réceptionnaire** and **ID document**.
4. Enter actual **Quantity** handed over; blank means all remaining pieces.
5. Enter **Frais de cette livraison** and choose **Cash desk**.
6. After handover and collection of the amount due, click **Confirmer la livraison** once.
7. Check handover history, remaining count and cash movement.


**Result :** The handover is recorded; fully released parcels appear under Delivered.

**If something goes wrong :** An error does not prove collection failed. Review history and cash before retrying. Freight may be due on the first release in addition to delivery fees.

## TRA-V01 — Review: Partner statement — Partners

**For :** Operations manager or authorized agent

**Goal :** Find the document or history linked to the correct record without re-entering its data.

**Before you start :** You can view the record in its branch and open this document. Have its exact reference ready.

1. Open **Configuration › Partners**.
2. Search for the relevant record's name or number.
3. Open the **•••** menu on its row.
4. Click **Partner statement**.
5. Check the document reference, name and dates before using its figures.
6. Click **Print** within the document when paper/PDF output is required.
7. Check the produced document and file it with the original reference.


**Result :** The opened document matches the chosen record. Viewing or printing does not change its state or settlement.

**If something goes wrong :** If empty, check reference and dates. If the action is missing, check permission and record state. For printing problems, check the PDF or queue before retrying.

## TRA-V02 — Review: Trip report — Trips

**For :** Operations manager or authorized agent

**Goal :** Find the document or history linked to the correct record without re-entering its data.

**Before you start :** You can view the record in its branch and open this document. Have its exact reference ready.

1. Open **Trips › Trips**.
2. Search for the relevant record's name or number.
3. Open the **•••** menu on its row.
4. Click **Trip report**.
5. Check the document reference, name and dates before using its figures.
6. Click **Print** within the document when paper/PDF output is required.
7. Check the produced document and file it with the original reference.


**Result :** The opened document matches the chosen record. Viewing or printing does not change its state or settlement.

**If something goes wrong :** If empty, check reference and dates. If the action is missing, check permission and record state. For printing problems, check the PDF or queue before retrying.

## TRA-V03 — Review: Passenger manifest — Trips

**For :** Operations manager or authorized agent

**Goal :** Find the document or history linked to the correct record without re-entering its data.

**Before you start :** You can view the record in its branch and open this document. Have its exact reference ready.

1. Open **Trips › Trips**.
2. Search for the relevant record's name or number.
3. Open the **•••** menu on its row.
4. Click **Passenger manifest**.
5. Check the document reference, name and dates before using its figures.
6. Click **Print** within the document when paper/PDF output is required.
7. Check the produced document and file it with the original reference.


**Result :** The opened document matches the chosen record. Viewing or printing does not change its state or settlement.

**If something goes wrong :** If empty, check reference and dates. If the action is missing, check permission and record state. For printing problems, check the PDF or queue before retrying.

## TRA-V04 — Review: Seating plan — Trips

**For :** Operations manager or authorized agent

**Goal :** Find the document or history linked to the correct record without re-entering its data.

**Before you start :** You can view the record in its branch and open this document. Have its exact reference ready.

1. Open **Trips › Trips**.
2. Search for the relevant record's name or number.
3. Open the **•••** menu on its row.
4. Click **Seating plan**.
5. Check the document reference, name and dates before using its figures.


**Result :** The opened document matches the chosen record. Viewing or printing does not change its state or settlement.

**If something goes wrong :** If empty, check reference and dates. If the action is missing, check permission and record state. For printing problems, check the PDF or queue before retrying.

## TRA-V05 — Review: See tickets — Trips

**For :** Operations manager or authorized agent

**Goal :** Find the document or history linked to the correct record without re-entering its data.

**Before you start :** You can view the record in its branch and open this document. Have its exact reference ready.

1. Open **Trips › Trips**.
2. Search for the relevant record's name or number.
3. Open the **•••** menu on its row.
4. Click **See tickets**.
5. Check the document reference, name and dates before using its figures.


**Result :** The opened document matches the chosen record. Viewing or printing does not change its state or settlement.

**If something goes wrong :** If empty, check reference and dates. If the action is missing, check permission and record state. For printing problems, check the PDF or queue before retrying.

## TRA-V06 — Review: Historique des voyages — Loyalty

**For :** Operations manager or authorized agent

**Goal :** Find the document or history linked to the correct record without re-entering its data.

**Before you start :** You can view the record in its branch and open this document. Have its exact reference ready.

1. Open **Ticketing › Loyalty**.
2. Search for the relevant record's name or number.
3. Open the **•••** menu on its row.
4. Click **Historique des voyages**.
5. Check the document reference, name and dates before using its figures.


**Result :** The opened document matches the chosen record. Viewing or printing does not change its state or settlement.

**If something goes wrong :** If empty, check reference and dates. If the action is missing, check permission and record state. For printing problems, check the PDF or queue before retrying.

## TRA-V07 — Review: Suivi du colis — Parcels

**For :** Operations manager or authorized agent

**Goal :** Find the document or history linked to the correct record without re-entering its data.

**Before you start :** You can view the record in its branch and open this document. Have its exact reference ready.

1. Open **Parcels › Parcels**.
2. Search for the relevant record's name or number.
3. Open the **•••** menu on its row.
4. Click **Suivi du colis**.
5. Check the document reference, name and dates before using its figures.


**Result :** The opened document matches the chosen record. Viewing or printing does not change its state or settlement.

**If something goes wrong :** If empty, check reference and dates. If the action is missing, check permission and record state. For printing problems, check the PDF or queue before retrying.

## TRA-V08 — Review: Session log — Sales journals

**For :** Operations manager or authorized agent

**Goal :** Find the document or history linked to the correct record without re-entering its data.

**Before you start :** You can view the record in its branch and open this document. Have its exact reference ready.

1. Open **Treasury › Sales journals**.
2. Search for the relevant record's name or number.
3. Open the **•••** menu on its row.
4. Click **Session log**.
5. Check the document reference, name and dates before using its figures.
6. Click **Print** within the document when paper/PDF output is required.
7. Check the produced document and file it with the original reference.


**Result :** The opened document matches the chosen record. Viewing or printing does not change its state or settlement.

**If something goes wrong :** If empty, check reference and dates. If the action is missing, check permission and record state. For printing problems, check the PDF or queue before retrying.

# End of day or period

## TRA-CLOSE — Count cash and close your session

**For :** Counter clerk

**Goal :** Record the physical count, discrepancy and selected transfer.

**Before you start :** Collections for the session are finished. You have cash and evidence. Know the destination account if a transfer is required.

1. Open **Treasury › My cash desk**.
2. Check the session number and **Theoretical balance**.
3. In **Cash count**, enter the physical count for each denomination; example: 2 notes of 10000, not 20000 in the quantity field.
4. Enter other values as amounts when the field specifies it.
5. Check **Counted** and **Discrepancy**.
6. Choose **Transfer the counted amount to**, or **Keep in cash desk**, according to the actual handover.
7. Enter an **Remark** explaining any discrepancy.
8. Click **Close the session**.
9. Check the number in the confirmation and click **Close**.
10. Check Closed state and the saved count.


**Result :** The session is closed. Transfer and discrepancy are processed according to selection and settings. A manager’s journal settlement is a separate step.

**If something goes wrong :** Explain a discrepancy rather than changing denomination counts artificially. After an uncertain response, review the journal and movements before closing again.

## TRA-REPORT-voyages — Review period trips

**For :** Operations manager

**Goal :** Produce a dated report and compare figures with operations.

**Before you start :** You can view this report and, for downloads, export statistics. Have the review period ready.

1. Open **Statistics › Trips**.
2. Enter **From** and **To** as start/end dates.
3. If **By** is present, choose the grouping axis.
4. Click **Refresh**.
5. Check title, boundaries, rows and total against original journals or documents.
6. To keep the reviewed version, click **CSV**, **Excel (.xlsx)**, **PDF** or **Print**.


**Result :** The report matches the selected period. Producing it does not close a period or submit an external return.

**If something goes wrong :** No data: check dates and branch scope. Compare totals for the same period and operation states. Have tax figures approved before external use.

## TRA-REPORT-billets — Review ticket sales

**For :** Operations manager

**Goal :** Produce a dated report and compare figures with operations.

**Before you start :** You can view this report and, for downloads, export statistics. Have the review period ready.

1. Open **Statistics › Tickets**.
2. Enter **From** and **To** as start/end dates.
3. If **By** is present, choose the grouping axis.
4. Click **Refresh**.
5. Check title, boundaries, rows and total against original journals or documents.
6. To keep the reviewed version, click **CSV**, **Excel (.xlsx)**, **PDF** or **Print**.


**Result :** The report matches the selected period. Producing it does not close a period or submit an external return.

**If something goes wrong :** No data: check dates and branch scope. Compare totals for the same period and operation states. Have tax figures approved before external use.

## TRA-REPORT-bagages — Review registered baggage

**For :** Operations manager

**Goal :** Produce a dated report and compare figures with operations.

**Before you start :** You can view this report and, for downloads, export statistics. Have the review period ready.

1. Open **Statistics › Baggage**.
2. Enter **From** and **To** as start/end dates.
3. If **By** is present, choose the grouping axis.
4. Click **Refresh**.
5. Check title, boundaries, rows and total against original journals or documents.
6. To keep the reviewed version, click **CSV**, **Excel (.xlsx)**, **PDF** or **Print**.


**Result :** The report matches the selected period. Producing it does not close a period or submit an external return.

**If something goes wrong :** No data: check dates and branch scope. Compare totals for the same period and operation states. Have tax figures approved before external use.

## TRA-REPORT-colis — Review parcel activity

**For :** Operations manager

**Goal :** Produce a dated report and compare figures with operations.

**Before you start :** You can view this report and, for downloads, export statistics. Have the review period ready.

1. Open **Statistics › Parcels**.
2. Enter **From** and **To** as start/end dates.
3. If **By** is present, choose the grouping axis.
4. Click **Refresh**.
5. Check title, boundaries, rows and total against original journals or documents.
6. To keep the reviewed version, click **CSV**, **Excel (.xlsx)**, **PDF** or **Print**.


**Result :** The report matches the selected period. Producing it does not close a period or submit an external return.

**If something goes wrong :** No data: check dates and branch scope. Compare totals for the same period and operation states. Have tax figures approved before external use.

## TRA-REPORT-recettes — Analyze transport receipts

**For :** Operations manager

**Goal :** Produce a dated report and compare figures with operations.

**Before you start :** You can view this report and, for downloads, export statistics. Have the review period ready.

1. Open **Statistics › Revenue**.
2. Enter **From** and **To** as start/end dates.
3. If **By** is present, choose the grouping axis.
4. Click **Refresh**.
5. Check title, boundaries, rows and total against original journals or documents.
6. To keep the reviewed version, click **CSV**, **Excel (.xlsx)**, **PDF** or **Print**.


**Result :** The report matches the selected period. Producing it does not close a period or submit an external return.

**If something goes wrong :** No data: check dates and branch scope. Compare totals for the same period and operation states. Have tax figures approved before external use.

## TRA-REPORT-depenses — Analyze transport expenses

**For :** Operations manager

**Goal :** Produce a dated report and compare figures with operations.

**Before you start :** You can view this report and, for downloads, export statistics. Have the review period ready.

1. Open **Statistics › Expenses**.
2. Enter **From** and **To** as start/end dates.
3. If **By** is present, choose the grouping axis.
4. Click **Refresh**.
5. Check title, boundaries, rows and total against original journals or documents.
6. To keep the reviewed version, click **CSV**, **Excel (.xlsx)**, **PDF** or **Print**.


**Result :** The report matches the selected period. Producing it does not close a period or submit an external return.

**If something goes wrong :** No data: check dates and branch scope. Compare totals for the same period and operation states. Have tax figures approved before external use.

## TRA-REPORT-flux — Review transport cash flows

**For :** Operations manager

**Goal :** Produce a dated report and compare figures with operations.

**Before you start :** You can view this report and, for downloads, export statistics. Have the review period ready.

1. Open **Statistics › Cash flow**.
2. Enter **From** and **To** as start/end dates.
3. If **By** is present, choose the grouping axis.
4. Click **Refresh**.
5. Check title, boundaries, rows and total against original journals or documents.
6. To keep the reviewed version, click **CSV**, **Excel (.xlsx)**, **PDF** or **Print**.


**Result :** The report matches the selected period. Producing it does not close a period or submit an external return.

**If something goes wrong :** No data: check dates and branch scope. Compare totals for the same period and operation states. Have tax figures approved before external use.

## TRA-REPORT-sessions — Reconcile sales journals

**For :** Operations manager

**Goal :** Produce a dated report and compare figures with operations.

**Before you start :** You can view this report and, for downloads, export statistics. Have the review period ready.

1. Open **Statistics › Sales journals**.
2. Enter **From** and **To** as start/end dates.
3. If **By** is present, choose the grouping axis.
4. Click **Refresh**.
5. Check title, boundaries, rows and total against original journals or documents.
6. To keep the reviewed version, click **CSV**, **Excel (.xlsx)**, **PDF** or **Print**.


**Result :** The report matches the selected period. Producing it does not close a period or submit an external return.

**If something goes wrong :** No data: check dates and branch scope. Compare totals for the same period and operation states. Have tax figures approved before external use.

## TRA-REPORT-recap — Prepare the operations summary

**For :** Operations manager

**Goal :** Produce a dated report and compare figures with operations.

**Before you start :** You can view this report and, for downloads, export statistics. Have the review period ready.

1. Open **Statistics › Summary statement**.
2. Enter **From** and **To** as start/end dates.
3. If **By** is present, choose the grouping axis.
4. Click **Refresh**.
5. Check title, boundaries, rows and total against original journals or documents.
6. To keep the reviewed version, click **CSV**, **Excel (.xlsx)**, **PDF** or **Print**.


**Result :** The report matches the selected period. Producing it does not close a period or submit an external return.

**If something goes wrong :** No data: check dates and branch scope. Compare totals for the same period and operation states. Have tax figures approved before external use.

## TRA-REPORT-analyse — Prepare transport financial analysis

**For :** Operations manager

**Goal :** Produce a dated report and compare figures with operations.

**Before you start :** You can view this report and, for downloads, export statistics. Have the review period ready.

1. Open **Statistics › Financial analysis**.
2. Enter **From** and **To** as start/end dates.
3. If **By** is present, choose the grouping axis.
4. Click **Refresh**.
5. Check title, boundaries, rows and total against original journals or documents.
6. To keep the reviewed version, click **CSV**, **Excel (.xlsx)**, **PDF** or **Print**.


**Result :** The report matches the selected period. Producing it does not close a period or submit an external return.

**If something goes wrong :** No data: check dates and branch scope. Compare totals for the same period and operation states. Have tax figures approved before external use.

## TRA-REPORT-fiscal — Prepare the transport tax report

**For :** Operations manager

**Goal :** Produce a dated report and compare figures with operations.

**Before you start :** You can view this report and, for downloads, export statistics. Have the review period ready.

1. Open **Statistics › Tax statement**.
2. Enter **From** and **To** as start/end dates.
3. If **By** is present, choose the grouping axis.
4. Click **Refresh**.
5. Check title, boundaries, rows and total against original journals or documents.
6. To keep the reviewed version, click **CSV**, **Excel (.xlsx)**, **PDF** or **Print**.


**Result :** The report matches the selected period. Producing it does not close a period or submit an external return.

**If something goes wrong :** No data: check dates and branch scope. Compare totals for the same period and operation states. Have tax figures approved before external use.

## TRA-ANNUAL — Compare monthly activity across a year

**For :** Operations manager

**Goal :** Review ticket, baggage, parcel and distinct-customer volumes.

**Before you start :** You can view annual activity and know the year to review.

1. Open **Statistics › Activité annuelle**.
2. Enter **Year**; example: 2026.
3. Click **Show**.
4. Compare charts and **Détail mensuel**, month by month.
5. Reconcile unusual months with [TRA-REPORT-billets](#tra-report-billets-review-ticket-sales), [TRA-REPORT-bagages](#tra-report-bagages-review-registered-baggage) or [TRA-REPORT-colis](#tra-report-colis-review-parcel-activity).
6. Click **Print** to keep the reviewed analysis.


**Result :** The analysis shows twelve months for the selected year. Distinct customers are not a sum of sales.

**If something goes wrong :** Reconcile volume differences with detailed-report filters, dates and states. Do not directly compare a quantity with receipt amounts.

# When needed

## TRA-CHANGE — Move a ticket to another departure

**For :** Counter clerk

**Goal :** Change a ticket’s trip under the allowed conditions.

**Before you start :** The ticket remains eligible for change. A waiting trip of the same route and class with a free seat exists.

1. Open **Ticketing › Tickets** and find the ticket.
2. Check the passenger’s request and open **Actions › Changer de voyage**.
3. In **Nouveau voyage**, choose the departure accepted by the passenger.
4. Check date and vehicle; the first free seat will be assigned automatically.
5. Click **Confirmer**.
6. Reopen the ticket to check the new trip and seat.
7. Use **Réimprimer le billet** to give the updated document to the passenger.


**Result :** The ticket is linked to the new departure and the old seat is released by the operation.

**If something goes wrong :** No available trip: check the same route, class, waiting state and free seats. Do not create an independent ticket to bypass the change.

## TRA-RETURN — Assign an open-return departure

**For :** Counter clerk

**Goal :** Assign a return departure to an existing open-return ticket.

**Before you start :** The ticket is an open return. A compatible return trip with a free seat exists.

1. Open **Ticketing › Tickets** and find the open return.
2. Open **Actions › Affecter le retour**.
3. In **Voyage retour**, choose the required departure.
4. Click **Confirmer**.
5. Check the departure and seat assigned to the ticket.
6. Use **Réimprimer le billet** for the updated document.


**Result :** The return now has a departure and its trip and seat can be reviewed.

**If something goes wrong :** If the list is empty, arrange a compatible departure or check scope. Search for the already paid return before selling another.

## TRA-GENERATE — Prepare the week’s dated departures

**For :** Operations manager

**Goal :** Create trips from recurring schedule slots.

**Before you start :** Planning and its references exist; you can generate trips.

1. Open **Trips › Scheduling**.
2. Click **Generate the trips**.
3. Choose **Route** and **Category**, or their all-values options when approved.
4. Choose **Status** for trips to create.
5. Enter the week’s **Start date** and **End date**.
6. Wait for **Voyages à créer** and **Déjà existants (ignorés)** counts.
7. Click **Generate**.
8. In **Trips**, check generated dates, routes, vehicles and crews.


**Result :** Dated trips exist for valid schedule days; duplicates are skipped.

**If something goes wrong :** No trips: check selected weekdays, validity dates and filters. Editing recurring planning does not automatically update existing trips.

## TRA-SEATMAP — Draw a bus seating plan

**For :** Operations manager

**Goal :** Define seats, aisle, driver and door before using the plan in trips.

**Before you start :** The plan record exists. Layout and capacity are approved by operations. You can edit seating plans.

1. Open **Configuration › Bus layouts**.
2. On the selected plan, open **Draw the layout**.
3. Use **Rangée** and **Colonne** to add needed dimensions.
4. Use **Retirer une rangée** or **Retirer une colonne** to remove an unnecessary dimension.
5. Click a cell repeatedly to cycle through seat, aisle, driver, door and empty.
6. Check the seat count and automatic front-to-back numbering.
7. Click **Enregistrer le plan**.
8. Reopen the plan to verify its layout.


**Result :** The saved plan can be selected for future planning/trips. Check existing prepared trips separately.

**If something goes wrong :** Correct capacity before sales. Do not renumber seats on a sold trip without reviewing its tickets.

## TRA-TRANSFER — Transfer passengers to another trip

**For :** Operations manager

**Goal :** Move authorized passengers and optionally baggage/parcels while preserving links.

**Before you start :** A waiting trip of the same route has free seats. The decision is approved and you can transfer passengers.

1. Open **Trips › Trips** and find the original departure.
2. Open **Actions › Transhipment**.
3. Choose **Voyage de destination**.
4. Select affected tickets; check seat, name and destination.
5. Choose whether **Déplacer aussi bagages et colis** matches the planned physical transfer.
6. Click **Transborder**.
7. Check tickets on the new trip and the moved items.


**Result :** Selected passengers are linked to the destination departure; check new seats before reprinting.

**If something goes wrong :** No available trip or insufficient seats: choose a compatible departure with real capacity. Do not transfer only in software while baggage stays on the first bus.

## TRA-LATE-late — Keep the seat of an expected late passenger

**For :** Operations manager

**Goal :** Update only passengers whose attendance has been checked.

**Before you start :** Unboarded tickets on the correct trip are identified; you can handle late passengers.

1. In **Trips**, open the correct departure.
2. Open **Latecomers / no-shows**.
3. Select only affected tickets.
4. Click **Mark as late**.
5. Check tickets and their states after the action.


**Result :** Mark late keeps the seat; Mark no-shows releases the travel entitlement and permits subsequent authorized ticket handling.

**If something goes wrong :** Do not confuse lateness, no-show and refund. Absence does not prove a cash outflow.

## TRA-LATE-no_show — Mark several passengers as no-shows

**For :** Operations manager

**Goal :** Update only passengers whose attendance has been checked.

**Before you start :** Unboarded tickets on the correct trip are identified; you can handle late passengers.

1. In **Trips**, open the correct departure.
2. Open **Latecomers / no-shows**.
3. Select only affected tickets.
4. Click **Déclarer non-partants**.
5. Check tickets and their states after the action.


**Result :** Mark late keeps the seat; Mark no-shows releases the travel entitlement and permits subsequent authorized ticket handling.

**If something goes wrong :** Do not confuse lateness, no-show and refund. Absence does not prove a cash outflow.

## TRA-SMS — Send an SMS update to a passenger or list

**For :** Operations manager

**Goal :** Prepare and track an authorized send without confusing queueing and delivery.

**Before you start :** The SMS provider/account is configured and funded; recipients are authorized. You can send messages.

1. Open **Communication › SMS sending**.
2. Choose a list in **Recipients**, or **Free entry**.
3. For free entry, fill **Contacts**, one per line as Name ; phone.
4. Choose a **Template** if needed and check its text.
5. Enter **Shipment name** and **Message**.
6. Check SMS segments and recipients before clicking **Send**.
7. In **SMS history**, check send status and errors.


**Result :** History distinguishes queued, sent and failed messages according to the provider.

**If something goes wrong :** Without a provider, the send remains Queued. Special characters can increase segment count. Check status before Resend to avoid duplicates.

## TRA-PLAN-CASH — Schedule your next cash shift

**For :** Authorized cashier

**Goal :** Prepare a session without immediately opening it.

**Before you start :** Your cash desk is active and assigned. You know your shift times.

1. Open **Treasury › Planification des caisses**.
2. Enter **Title**: Morning shift.
3. Choose **Cash desk**.
4. Enter **Début prévu** and, if known, **Fin prévue**.
5. Click **Planifier ma session**.
6. Check its row under **Sessions planifiées**.


**Result :** The session is planned. At shift start, its Open button activates it; then check My cash desk.

**If something goes wrong :** An existing open session may block activation. Check your current session before opening another.

## TRA-REFUND-SEARCH — Refund an operation from its reference

**For :** Finance clerk

**Goal :** Find a ticket, bag or parcel and apply refund policy.

**Before you start :** The refund is approved. You can refund that category and have the original reference.

1. Open **Treasury › Remboursements**.
2. Enter **Référence billet, bagage ou colis**.
3. Click **Search**.
4. Check category, number, state and operation identity.
5. Enter **Reason** with the approval reference.
6. Click **Annuler et rembourser selon la politique** once.
7. Check status, any penalty and the actual cash-journal outflow.


**Result :** The operation is cancelled and the refund calculated under applicable policy.

**If something goes wrong :** Departed/delivered or already refunded operations may be rejected. Do not enter a manual expense to bypass that control. After an error, check the journal first.

## TRA-SMS-TOPUP — Record received SMS credit

**For :** Finance clerk

**Goal :** Update application credit from a supported top-up.

**Before you start :** You can top up and have quantity/payment evidence. Recording credit in the ERP does not automatically buy provider credit.

1. Open **Communication › SMS account**.
2. Under **Top up the credit**, enter **Quantity (SMS)**, for example 500 from the receipt.
3. Enter **Amount paid** and supporting-document **Reference**.
4. Click **Reload** once.
5. Check total credit and the **Before**, **Added**, **After** row in top-up history.


**Result :** The top-up is recorded with its author; application credit increases by the entered quantity.

**If something goes wrong :** Before repeating after an error, check history. Sufficient application credit does not prove provider funds are available.

## TRA-A01 — Take out of service: Vehicles

**For :** Operations manager or authorized agent

**Goal :** Apply the “Take out of service” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: In service.

1. Open **Configuration › Vehicles**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Take out of service**.
6. In **Reason**, enter the exact information requested, describing the facts and their verifiable reference.
7. Read the confirmation, then confirm with **Take out of service**.
8. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## TRA-A02 — Put back into service: Vehicles

**For :** Operations manager or authorized agent

**Goal :** Apply the “Put back into service” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Out of service.

1. Open **Configuration › Vehicles**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Put back into service**.
6. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## TRA-A03 — Mark as handled: Breakdowns

**For :** Operations manager or authorized agent

**Goal :** Apply the “Mark as handled” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Not handled.

1. Open **Configuration › Breakdowns**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Mark as handled**.
6. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## TRA-A04 — Invalidate: Breakdowns

**For :** Operations manager or authorized agent

**Goal :** Apply the “Invalidate” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Handled.

1. Open **Configuration › Breakdowns**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Invalidate**.
6. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## TRA-A05 — Put on hold: Trips

**For :** Operations manager or authorized agent

**Goal :** Apply the “Put on hold” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: LATE, SUSPENDED.

1. Open **Trips › Trips**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Put on hold**.
6. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## TRA-A06 — Mark as late: Trips

**For :** Operations manager or authorized agent

**Goal :** Apply the “Mark as late” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: SCHEDULED.

1. Open **Trips › Trips**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Mark as late**.
6. In **Estimated delay and reason (e.g. 30 min, breakdown)**, enter the exact information requested, describing the facts and their verifiable reference.
7. Read the confirmation, then confirm with **Mark as late**.
8. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## TRA-A07 — Suspend: Trips

**For :** Operations manager or authorized agent

**Goal :** Apply the “Suspend” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: SCHEDULED, LATE, DEPARTED.

1. Open **Trips › Trips**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Suspend**.
6. In **Suspension reason**, enter the exact information requested, describing the facts and their verifiable reference.
7. Read the confirmation, then confirm with **Suspend**.
8. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## TRA-A08 — Finish (arrived): Trips

**For :** Operations manager or authorized agent

**Goal :** Apply the “Finish (arrived)” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: DEPARTED. Announced effect: Baggage goes “Arrived” and parcels appear for receipt at the destination.

1. Open **Trips › Trips**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Finish (arrived)**.
6. Read the confirmation, then confirm with **Finish (arrived)**.
7. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## TRA-A09 — Cancel: Trips

**For :** Operations manager or authorized agent

**Goal :** Apply the “Cancel” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: SCHEDULED, LATE, SUSPENDED.

1. Open **Trips › Trips**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Cancel**.
6. In **Cancellation reason**, enter the exact information requested, describing the facts and their verifiable reference.
7. Read the confirmation, then confirm with **Cancel**.
8. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## TRA-A10 — Release unpaid seats: Trips

**For :** Operations manager or authorized agent

**Goal :** Apply the “Release unpaid seats” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Announced effect: Unpaid reservations are cancelled. Any advances remain to be refunded.

1. Open **Trips › Trips**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Release unpaid seats**.
6. Read the confirmation, then confirm with **Release unpaid seats**.
7. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## TRA-A11 — Annuler le billet: Tickets

**For :** Operations manager or authorized agent

**Goal :** Apply the “Annuler le billet” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Reserved, Paid, No-show.

1. Open **Ticketing › Tickets**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Annuler le billet**.
6. In **Motif (Demande du voyageur, Erreur de saisie, Double vente…)**, enter the exact information requested, describing the facts and their verifiable reference.
7. Read the confirmation, then confirm with **Annuler le billet**.
8. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## TRA-A12 — Refund: Tickets

**For :** Operations manager or authorized agent

**Goal :** Apply the “Refund” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Cancelled. Announced effect: The amount paid minus the penalty is disbursed from your open session.

1. Open **Ticketing › Tickets**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Refund**.
6. Read the confirmation, then confirm with **Refund**.
7. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## TRA-A13 — Offrir le cadeau: Loyalty

**For :** Operations manager or authorized agent

**Goal :** Apply the “Offrir le cadeau” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Announced effect: The required points will be deducted; then sell the ticket in Free mode.

1. Open **Ticketing › Loyalty**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Offrir le cadeau**.
6. Read the confirmation, then confirm with **Offrir le cadeau**.
7. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## TRA-A14 — Réinitialiser les points: Loyalty

**For :** Operations manager or authorized agent

**Goal :** Apply the “Réinitialiser les points” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Announced effect: Reset points?

1. Open **Ticketing › Loyalty**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Réinitialiser les points**.
6. In **Reason**, enter the exact information requested, describing the facts and their verifiable reference.
7. Read the confirmation, then confirm with **Réinitialiser les points**.
8. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## TRA-A15 — Mark as arrived: Baggage

**For :** Operations manager or authorized agent

**Goal :** Apply the “Mark as arrived” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Loaded.

1. Open **Baggage › Baggage**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Mark as arrived**.
6. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## TRA-A16 — Cancel: Baggage

**For :** Operations manager or authorized agent

**Goal :** Apply the “Cancel” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Saved. Announced effect: The baggage is cancelled and its amount refunded from your open session.

1. Open **Baggage › Baggage**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Cancel**.
6. Read the confirmation, then confirm with **Cancel**.
7. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## TRA-A17 — Cancel: Parcels

**For :** Operations manager or authorized agent

**Goal :** Apply the “Cancel” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Saved. Announced effect: The parcel is cancelled and refunded (except “payé à l'arrivée”).

1. Open **Parcels › Parcels**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Cancel**.
6. Read the confirmation, then confirm with **Cancel**.
7. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## TRA-A18 — Déclarer perdu: Parcels

**For :** Operations manager or authorized agent

**Goal :** Apply the “Déclarer perdu” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Shipped, Receipt.

1. Open **Parcels › Parcels**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Déclarer perdu**.
6. In **Constat**, enter the exact information requested, describing the facts and their verifiable reference.
7. Read the confirmation, then confirm with **Déclarer perdu**.
8. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## TRA-A19 — Déclarer endommagé: Parcels

**For :** Operations manager or authorized agent

**Goal :** Apply the “Déclarer endommagé” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Receipt.

1. Open **Parcels › Parcels**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Déclarer endommagé**.
6. In **Constat**, enter the exact information requested, describing the facts and their verifiable reference.
7. Read the confirmation, then confirm with **Déclarer endommagé**.
8. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## TRA-A20 — Close: Sales journals

**For :** Operations manager or authorized agent

**Goal :** Apply the “Close” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Closed. Announced effect: The closed session can no longer be edited (unless reopened).

1. Open **Treasury › Sales journals**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Close**.
6. Read the confirmation, then confirm with **Close**.
7. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## TRA-A21 — Reopen: Sales journals

**For :** Operations manager or authorized agent

**Goal :** Apply the “Reopen” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Closed, Closed.

1. Open **Treasury › Sales journals**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Reopen**.
6. In **Motif de la réouverture**, enter the exact information requested, describing the facts and their verifiable reference.
7. Read the confirmation, then confirm with **Reopen**.
8. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## TRA-A22 — Reply: Explanation requests

**For :** Operations manager or authorized agent

**Goal :** Apply the “Reply” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Pending.

1. Open **Treasury › Explanation requests**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Reply**.
6. In **Votre explication**, enter the exact information requested, describing the facts and their verifiable reference.
7. Read the confirmation, then confirm with **Reply**.
8. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## TRA-A23 — File: Explanation requests

**For :** Operations manager or authorized agent

**Goal :** Apply the “File” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Answered.

1. Open **Treasury › Explanation requests**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **File**.
6. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## TRA-A24 — Invalidate the answer: Explanation requests

**For :** Operations manager or authorized agent

**Goal :** Apply the “Invalidate the answer” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Answered, Filed.

1. Open **Treasury › Explanation requests**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Invalidate the answer**.
6. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## TRA-A25 — Validate: Operations

**For :** Operations manager or authorized agent

**Goal :** Apply the “Validate” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Draft.

1. Open **Treasury › Operations**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Validate**.
6. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## TRA-A26 — Invalidate: Operations

**For :** Operations manager or authorized agent

**Goal :** Apply the “Invalidate” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Validated.

1. Open **Treasury › Operations**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Invalidate**.
6. In **Reason (a reversal is posted)**, enter the exact information requested, describing the facts and their verifiable reference.
7. Read the confirmation, then confirm with **Invalidate**.
8. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

## TRA-A27 — Resend: SMS history

**For :** Operations manager or authorized agent

**Goal :** Apply the “Resend” decision to the correct record and check its audit trace.

**Before you start :** The decision is approved and your profile permits the action. Allowed starting status: Failure.

1. Open **Communication › SMS history**.
2. Search for the exact reference of the affected record.
3. Open **Detail** and check identity, branch and status.
4. Open **Actions**.
5. Click **Resend**.
6. Reopen the detail to check the new state and latest **History** entry.


**Result :** The action is recorded in history and the detail is refreshed. Check effects on linked documents, payroll or treasury separately before continuing the next job.

**If something goes wrong :** Action missing: check the starting states above and your permissions. If a dependency, closed period or settlement blocks the operation, record the reference and exact message; do not delete linked records to bypass the control. After a technical error, first look for the action's audit entry.

# Prepare the required data

## TRA-S01 — Set up: Numbering

**For :** Authorized module manager

**Goal :** Apply approved settings for this section. %a = branch code, %n = sequence number padded to the size, %y = 2-digit year. “Last no.” resumes the numbering after an outage (forward only).

**Before you start :** You can edit module settings. Have approved values ready and record current values; change only the required section.

1. Open **Configuration › Settings** in the module.
2. Click the **Numbering** section.
3. Complete the fields below using approved values. Keep other settings.
4. For a numbering format, check the proposed example and keep the counter at least as high as the greatest number already used.
5. Click **Save** at the top of the page.
6. Reload, reopen the same section and review the persisted values.

### Entry table

| Field | Entry and check |
|---|---|
| **Ticket no. format** * | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Ticket no. size** * | Enter the approved number. Minimum: 0. |
| **Last ticket no.** | Enter the approved number. Minimum: 0. |
| **Baggage no. format** * | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Baggage no. size** * | Enter the approved number. Minimum: 0. |
| **Last baggage no.** | Enter the approved number. Minimum: 0. |
| **Parcel no. format** * | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Parcel no. size** * | Enter the approved number. Minimum: 0. |
| **Last parcel no.** | Enter the approved number. Minimum: 0. |
| **Trip no. format** * | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Trip no. size** * | Enter the approved number. Minimum: 0. |
| **Last trip no.** | Enter the approved number. Minimum: 0. |
| **Customer no. format** * | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Customer no. size** * | Enter the approved number. Minimum: 0. |
| **Session no. format** * | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Session no. size** * | Enter the approved number. Minimum: 0. |
| **Explanation request no. format** * | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Request no. size** * | Enter the approved number. Minimum: 0. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** Values persist for future operations. A setting does not automatically rewrite documents already produced.

**If something goes wrong :** Save disabled: no change, read-only access or invalid field. Correct the displayed error. Transport/accounting numbering needs %n; HR employee numbers need a {0000} block. Do not lower counters to reuse numbers.

## TRA-S02 — Set up: Loyalty

**For :** Authorized module manager

**Goal :** Apply approved settings for this section. 

**Before you start :** You can edit module settings. Have approved values ready and record current values; change only the required section.

1. Open **Configuration › Settings** in the module.
2. Click the **Loyalty** section.
3. Complete the fields below using approved values. Keep other settings.
4. For a numbering format, check the proposed example and keep the counter at least as high as the greatest number already used.
5. Click **Save** at the top of the page.
6. Reload, reopen the same section and review the persisted values.

### Entry table

| Field | Entry and check |
|---|---|
| **Loyalty programme** | Switch on only when this rule applies; otherwise leave it off. |
| **Points per one-way trip** * | Enter the approved number. Minimum: 0. |
| **Points per return trip** * | Enter the approved number. Minimum: 0. |
| **Points for a gift** * | Enter the approved number. Minimum: 0. |
| **Gift given** * | Copy the value from the source document or approved setup sheet; do not invent missing data. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** Values persist for future operations. A setting does not automatically rewrite documents already produced.

**If something goes wrong :** Save disabled: no change, read-only access or invalid field. Correct the displayed error. Transport/accounting numbering needs %n; HR employee numbers need a {0000} block. Do not lower counters to reuse numbers.

## TRA-S03 — Set up: Archiving

**For :** Authorized module manager

**Goal :** Apply approved settings for this section. After the delay, completed items leave the lists (“Archives”).

**Before you start :** You can edit module settings. Have approved values ready and record current values; change only the required section.

1. Open **Configuration › Settings** in the module.
2. Click the **Archiving** section.
3. Complete the fields below using approved values. Keep other settings.
4. For a numbering format, check the proposed example and keep the counter at least as high as the greatest number already used.
5. Click **Save** at the top of the page.
6. Reload, reopen the same section and review the persisted values.

### Entry table

| Field | Entry and check |
|---|---|
| **Automatic archiving** | Switch on only when this rule applies; otherwise leave it off. |
| **Trip delay (days)** * | Enter the approved number. Minimum: 0. |
| **Ticket delay (days)** * | Enter the approved number. Minimum: 0. |
| **Baggage delay (days)** * | Enter the approved number. Minimum: 0. |
| **Parcel delay (days)** * | Enter the approved number. Minimum: 0. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** Values persist for future operations. A setting does not automatically rewrite documents already produced.

**If something goes wrong :** Save disabled: no change, read-only access or invalid field. Correct the displayed error. Transport/accounting numbering needs %n; HR employee numbers need a {0000} block. Do not lower counters to reuse numbers.

## TRA-S04 — Set up: Ledger accounts (Equilibra)

**For :** Authorized module manager

**Goal :** Apply approved settings for this section. 

**Before you start :** You can edit module settings. Have approved values ready and record current values; change only the required section.

1. Open **Configuration › Settings** in the module.
2. Click the **Ledger accounts (Equilibra)** section.
3. Complete the fields below using approved values. Keep other settings.
4. For a numbering format, check the proposed example and keep the counter at least as high as the greatest number already used.
5. Click **Save** at the top of the page.
6. Reload, reopen the same section and review the persisted values.

### Entry table

| Field | Entry and check |
|---|---|
| **Ticket revenue** * | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Baggage revenue** * | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Parcel revenue** * | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Partner gross revenue** * | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Commission** * | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Deduction** * | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Cash surplus** * | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Cash shortage** * | Copy the value from the source document or approved setup sheet; do not invent missing data. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** Values persist for future operations. A setting does not automatically rewrite documents already produced.

**If something goes wrong :** Save disabled: no change, read-only access or invalid field. Correct the displayed error. Transport/accounting numbering needs %n; HR employee numbers need a {0000} block. Do not lower counters to reuse numbers.

## TRA-S05 — Set up: Cash desk

**For :** Authorized module manager

**Goal :** Apply approved settings for this section. Beyond the thresholds, an explanation request is created at closing.

**Before you start :** You can edit module settings. Have approved values ready and record current values; change only the required section.

1. Open **Configuration › Settings** in the module.
2. Click the **Cash desk** section.
3. Complete the fields below using approved values. Keep other settings.
4. For a numbering format, check the proposed example and keep the counter at least as high as the greatest number already used.
5. Click **Save** at the top of the page.
6. Reload, reopen the same section and review the persisted values.

### Entry table

| Field | Entry and check |
|---|---|
| **Opening label** * | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Closing label** * | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Tolerated surplus (XAF)** * | Enter the approved number. Minimum: 0. |
| **Tolerated shortage (XAF)** * | Enter the approved number. Minimum: 0. |
| **Response time (h)** * | Enter the approved number. Minimum: 0. |
| **Max requests before the cash desk is blocked** * | Enter the approved number. Minimum: 0. |
| **Surplus item** * | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Missing item** * | Copy the value from the source document or approved setup sheet; do not invent missing data. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** Values persist for future operations. A setting does not automatically rewrite documents already produced.

**If something goes wrong :** Save disabled: no change, read-only access or invalid field. Correct the displayed error. Transport/accounting numbering needs %n; HR employee numbers need a {0000} block. Do not lower counters to reuse numbers.

## TRA-S06 — Set up: Sale

**For :** Authorized module manager

**Goal :** Apply approved settings for this section. 

**Before you start :** You can edit module settings. Have approved values ready and record current values; change only the required section.

1. Open **Configuration › Settings** in the module.
2. Click the **Sale** section.
3. Complete the fields below using approved values. Keep other settings.
4. For a numbering format, check the proposed example and keep the counter at least as high as the greatest number already used.
5. Click **Save** at the top of the page.
6. Reload, reopen the same section and review the persisted values.

### Entry table

| Field | Entry and check |
|---|---|
| **Automatic ticket printing** | Switch on only when this rule applies; otherwise leave it off. |
| **Automatic SMS to the customer** | Switch on only when this rule applies; otherwise leave it off. |
| **Validité du billet (jours, 0 = illimitée)** * | Enter the approved number. Minimum: 0. |
| **Délai de démarrage automatique (h)** | Enter the approved number. Minimum: 0. Blank: use the tolerated delay in minutes. |
| **Délai d'arrêt automatique (h)** * | Enter the approved number. Minimum: 0. |
| **Tolerated delay (min)** * | Enter the approved number. Minimum: 0. |
| **Release of unpaid seats (min before departure)** * | Enter the approved number. Minimum: 0. |
| **Unpaid reservations per trip** * | Enter the approved number. Minimum: 0. |
| **Default transit fees (XAF)** * | Enter the approved number. Minimum: 0. |
| **Baggage allowance (kg)** * | Enter the approved number. Minimum: 0. |
| **Pre-departure check required** | Switch on only when this rule applies; otherwise leave it off. |
| **Assigned driver required for departure** | Switch on only when this rule applies; otherwise leave it off. |
| **Courier VAT rate (%)** * | Enter the approved number. Minimum: 0. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** Values persist for future operations. A setting does not automatically rewrite documents already produced.

**If something goes wrong :** Save disabled: no change, read-only access or invalid field. Correct the displayed error. Transport/accounting numbering needs %n; HR employee numbers need a {0000} block. Do not lower counters to reuse numbers.

## TRA-S07 — Set up: Ticket cancellation

**For :** Authorized module manager

**Goal :** Apply approved settings for this section. Penalty withheld from the amount paid; a trip cancelled by the company is refunded without penalty.

**Before you start :** You can edit module settings. Have approved values ready and record current values; change only the required section.

1. Open **Configuration › Settings** in the module.
2. Click the **Ticket cancellation** section.
3. Complete the fields below using approved values. Keep other settings.
4. For a numbering format, check the proposed example and keep the counter at least as high as the greatest number already used.
5. Click **Save** at the top of the page.
6. Reload, reopen the same section and review the persisted values.

### Entry table

| Field | Entry and check |
|---|---|
| **Cancellation penalty ≥ 24 h before departure (%)** * | Enter the approved number. Minimum: 0. |
| **Cancellation penalty < 24 h before departure (%)** * | Enter the approved number. Minimum: 0. |
| **Penalty after departure / no-show (%)** * | Enter the approved number. Minimum: 0. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** Values persist for future operations. A setting does not automatically rewrite documents already produced.

**If something goes wrong :** Save disabled: no change, read-only access or invalid field. Correct the displayed error. Transport/accounting numbering needs %n; HR employee numbers need a {0000} block. Do not lower counters to reuse numbers.

## TRA-S08 — Set up: Parcel and baggage pricing

**For :** Authorized module manager

**Goal :** Apply approved settings for this section. Suggested price = the type's minimum charge + extra kilograms + a share of the declared value, × the coefficient beyond the distance threshold, rounded to 500 and kept within the type's limits.

**Before you start :** You can edit module settings. Have approved values ready and record current values; change only the required section.

1. Open **Configuration › Settings** in the module.
2. Click the **Parcel and baggage pricing** section.
3. Complete the fields below using approved values. Keep other settings.
4. For a numbering format, check the proposed example and keep the counter at least as high as the greatest number already used.
5. Click **Save** at the top of the page.
6. Reload, reopen the same section and review the persisted values.

### Entry table

| Field | Entry and check |
|---|---|
| **Parcels: price per kg beyond the 1st (XAF)** * | Enter the approved number. Minimum: 0. |
| **Parcels: share of declared value (%)** * | Enter the approved number. Minimum: 0. |
| **Parcels: long-distance threshold (km)** * | Enter the approved number. Minimum: 0. |
| **Parcels: long-distance coefficient** * | Enter the approved number. Minimum: 0. |
| **Baggage: price per extra piece (XAF)** * | Enter the approved number. Minimum: 0. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** Values persist for future operations. A setting does not automatically rewrite documents already produced.

**If something goes wrong :** Save disabled: no change, read-only access or invalid field. Correct the displayed error. Transport/accounting numbering needs %n; HR employee numbers need a {0000} block. Do not lower counters to reuse numbers.

## TRA-SMS-PROVIDER — Connect the approved SMS gateway

**For :** Authorized administrator

**Goal :** Enable SMS dispatch through the selected provider.

**Before you start :** You can configure/top up SMS. The provider and IT team supplied a compatible gateway and authorized sender. Review the queue: saving HTTP triggers dispatch attempts for queued SMS.

1. Open **Communication › SMS history** and review queued messages before enabling dispatch.
2. Open **Communication › SMS account**.
3. Under **Supplier**, choose **Mode: HTTP gateway**.
4. Enter the supplied **Gateway address**. It must accept the JSON POST to, from, text and Bearer token described below the field.
5. Enter the authorized **Sender**, up to 11 characters, and service **API token**. A blank token keeps the old one.
6. Click **Save** in the Provider panel.
7. Check **Queued**, **Failures** and **SMS history**; confirm actual receipt on an authorized test number.


**Result :** Configuration persists and queued messages are submitted for dispatch. An application status alone does not certify delivery.

**If something goes wrong :** Incompatible gateway or rejection: send the error to the provider owner without exposing the token. Do not resend a campaign while prior-message states are uncertain.

## TRA-R01 — Add: Bus layouts

**For :** Operations manager or authorized agent

**Goal :** Register a new Bus layouts record for your operations.

**Before you start :** Your profile can view and create Bus layouts. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **Configuration › Bus layouts**.
2. Search for the name or code to check that the record does not exist.
3. Click **New**.
4. Complete the fields in step using the entry table below.
5. Click **Create** once.
6. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Code** * | Use a unique code following your numbering scheme; search for a duplicate first. |
| **Label** * | Enter the description from the approved source or decision; it must distinguish this record from others. |
| **Number of seats (initial layout)** | Enter the approved number. Minimum: 1. Layout 2 + 2 generated; refine it with “Draw the layout”. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## TRA-R02 — Add: Stations

**For :** Operations manager or authorized agent

**Goal :** Register a new Stations record for your operations.

**Before you start :** Your profile can view and create Stations. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **Configuration › Stations**.
2. Search for the name or code to check that the record does not exist.
3. Click **New**.
4. Complete the fields in step using the entry table below.
5. Click **Create** once.
6. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Branch** | Select the existing record matching your source. |
| **Code** * | Use a unique code following your numbering scheme; search for a duplicate first. |
| **Label** * | Enter the description from the approved source or decision; it must distinguish this record from others. |
| **Latitude** | Enter the approved number. Minimum: 0. |
| **Longitude** | Enter the approved number. Minimum: 0. |
| **Address** | Copy the value from the source document or approved setup sheet; do not invent missing data. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## TRA-R03 — Add: Fare classes

**For :** Operations manager or authorized agent

**Goal :** Register a new Fare classes record for your operations.

**Before you start :** Your profile can view and create Fare classes. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **Configuration › Fare classes**.
2. Search for the name or code to check that the record does not exist.
3. Click **New**.
4. Complete the fields in step using the entry table below.
5. Click **Create** once.
6. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Code** * | Use a unique code following your numbering scheme; search for a duplicate first. |
| **Label** * | Enter the description from the approved source or decision; it must distinguish this record from others. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## TRA-R04 — Add: Parcel types

**For :** Operations manager or authorized agent

**Goal :** Register a new Parcel types record for your operations.

**Before you start :** Your profile can view and create Parcel types. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **Configuration › Parcel types**.
2. Search for the name or code to check that the record does not exist.
3. Click **New**.
4. Complete the fields in step using the entry table below.
5. Click **Create** once.
6. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Code** * | Use a unique code following your numbering scheme; search for a duplicate first. |
| **Label** * | Enter the description from the approved source or decision; it must distinguish this record from others. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## TRA-R05 — Add: Parcel and baggage types

**For :** Operations manager or authorized agent

**Goal :** Register a new Parcel and baggage types record for your operations.

**Before you start :** Your profile can view and create Parcel and baggage types. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **Configuration › Parcel and baggage types**.
2. Search for the name or code to check that the record does not exist.
3. Click **New**.
4. Complete the fields in step using the entry table below.
5. Click **Create** once.
6. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Code** * | Use a unique code following your numbering scheme; search for a duplicate first. |
| **Label** * | Enter the description from the approved source or decision; it must distinguish this record from others. |
| **Libellé anglais** | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Poids maximal (kg)** | Enter the approved number. Minimum: 0. |
| **Volume maximal (m³)** | Enter the approved number. Minimum: 0. |
| **Applies to** * | Choose : All, Parcels, Baggage. |
| **Minimum price** * | Enter the approved number (XAF). Suggested value: 0. Minimum: 0. |
| **Maximum price** * | Enter the approved number (XAF). Suggested value: 0. Minimum: 0. |
| **Default** | Switch on only when this rule applies; otherwise leave it off. |
| **Price editable within the range** | Switch on only when this rule applies; otherwise leave it off. |
| **Description** | Copy the value from the source document or approved setup sheet; do not invent missing data. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## TRA-R06 — Add: Routes

**For :** Operations manager or authorized agent

**Goal :** Register a new Routes record for your operations.

**Before you start :** Your profile can view and create Routes. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **Configuration › Routes**.
2. Search for the name or code to check that the record does not exist.
3. Click **New**.
4. Complete the fields in step using the entry table below.
5. Click **Create** once.
6. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Code** * | Use a unique code following your numbering scheme; search for a duplicate first. |
| **Label** * | Enter the description from the approved source or decision; it must distinguish this record from others. |
| **Mileage** * | Enter the approved number (km). Suggested value: 0. Minimum: 0. |
| **Departure** * | Select the existing record matching your source. |
| **Arrival** * | Select the existing record matching your source. |
| **Stops** | Select the existing records matching your source; multiple selections are allowed. Click the stops in route order. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## TRA-R07 — Add: Pricing

**For :** Operations manager or authorized agent

**Goal :** Register a new Pricing record for your operations.

**Before you start :** Your profile can view and create Pricing. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **Configuration › Pricing**.
2. Search for the name or code to check that the record does not exist.
3. Click **New**.
4. Complete the fields in step using the entry table below.
5. Click **Create** once.
6. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Route** * | Select the existing record matching your source. |
| **Departure** | Select the existing record matching your source. |
| **Destination** * | Select the existing record matching your source. |
| **Category** * | Select the existing record matching your source. |
| **Trip type** * | Choose : One way, Return. |
| **Fare (incl. tax)** * | Enter the approved number. Minimum: 0. |
| **Currency** * | Choose : XAF. |
| **VAT (%)** * | Enter the approved number (%). Suggested value: 0. Minimum: 0. |
| **Transit fees** * | Enter the approved number (XAF). Suggested value: 0. Minimum: 0. |
| **Valid from** | Use the calendar for the source document date; example: 15/12/2026. |
| **Valid to** | Use the calendar for the source document date; example: 15/12/2026. |
| **Active** | Switch on only when this rule applies; otherwise leave it off. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## TRA-R08 — Add: Commissions

**For :** Operations manager or authorized agent

**Goal :** Register a new Commissions record for your operations.

**Before you start :** Your profile can view and create Commissions. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **Configuration › Commissions**.
2. Search for the name or code to check that the record does not exist.
3. Click **New**.
4. Complete the fields in step using the entry table below.
5. Click **Create** once.
6. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Route** | Select the existing record matching your source. |
| **Departure** | Select the existing record matching your source. |
| **Arrival** | Select the existing record matching your source. |
| **Category** | Select the existing record matching your source. |
| **Partner** | Select the existing record matching your source. |
| **Bus layout** | Select the existing record matching your source. |
| **Vehicle** | Select the existing record matching your source. |
| **Priority** * | Enter the approved number. Suggested value: 1. Minimum: 0. 1 = the highest. |
| **Rate** * | Enter the approved number (%). Minimum: 0. |
| **Active** | Switch on only when this rule applies; otherwise leave it off. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## TRA-R09 — Add: Road fees

**For :** Operations manager or authorized agent

**Goal :** Register a new Road fees record for your operations.

**Before you start :** Your profile can view and create Road fees. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **Configuration › Road fees**.
2. Search for the name or code to check that the record does not exist.
3. Click **New**.
4. Complete the fields in step using the entry table below.
5. Click **Create** once.
6. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Fee type** * | Select the existing record matching your source. |
| **Route** | Select the existing record matching your source. |
| **Departure** | Select the existing record matching your source. |
| **Arrival** | Select the existing record matching your source. |
| **Category** | Select the existing record matching your source. |
| **Partner** | Select the existing record matching your source. |
| **Bus layout** | Select the existing record matching your source. |
| **Vehicle** | Select the existing record matching your source. |
| **Priority** * | Enter the approved number. Suggested value: 1. Minimum: 0. 1 = the highest. |
| **Amount** * | Enter the approved number (XAF). Minimum: 0. |
| **Active** | Switch on only when this rule applies; otherwise leave it off. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## TRA-R10 — Add: Operation types

**For :** Operations manager or authorized agent

**Goal :** Register a new Operation types record for your operations.

**Before you start :** Your profile can view and create Operation types. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **Configuration › Operation types**.
2. Search for the name or code to check that the record does not exist.
3. Click **New**.
4. Complete the fields in step using the entry table below.
5. Click **Create** once.
6. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Type** * | Choose : Expense, Revenue. |
| **Group** * | Choose : Trip, Branch, Vehicle, Messaging, Refund. |
| **Code** * | Use a unique code following your numbering scheme; search for a duplicate first. |
| **Label** * | Enter the description from the approved source or decision; it must distinguish this record from others. |
| **Account** | Enter the approved ledger account; cash accounts use class 57, bank accounts class 52. |
| **Default amount** | Enter the approved number (XAF). Minimum: 0. |
| **Document required** | Switch on only when this rule applies; otherwise leave it off. |
| **Active** | Switch on only when this rule applies; otherwise leave it off. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## TRA-R11 — Add: Plages horaires

**For :** Operations manager or authorized agent

**Goal :** Register a new Plages horaires record for your operations.

**Before you start :** Your profile can view and create Plages horaires. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **Configuration › Plages horaires**.
2. Search for the name or code to check that the record does not exist.
3. Click **New**.
4. Complete the fields in step using the entry table below.
5. Click **Create** once.
6. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Code** * | Use a unique code following your numbering scheme; search for a duplicate first. |
| **Label** * | Enter the description from the approved source or decision; it must distinguish this record from others. |
| **Start** * | Enter the planned local time; example: 09:00. |
| **End** * | Enter the planned local time; example: 09:00. |
| **Order** * | Enter the approved number. Suggested value: 0. Minimum: 0. |
| **Active** | Switch on only when this rule applies; otherwise leave it off. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## TRA-R12 — Add: Types de voyage

**For :** Operations manager or authorized agent

**Goal :** Register a new Types de voyage record for your operations.

**Before you start :** Your profile can view and create Types de voyage. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **Configuration › Types de voyage**.
2. Search for the name or code to check that the record does not exist.
3. Click **New**.
4. Complete the fields in step using the entry table below.
5. Click **Create** once.
6. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Code** * | Use a unique code following your numbering scheme; search for a duplicate first. |
| **Label** * | Enter the description from the approved source or decision; it must distinguish this record from others. |
| **Default** | Switch on only when this rule applies; otherwise leave it off. |
| **Active** | Switch on only when this rule applies; otherwise leave it off. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## TRA-R13 — Add: Règles de fidélité

**For :** Operations manager or authorized agent

**Goal :** Register a new Règles de fidélité record for your operations.

**Before you start :** Your profile can view and create Règles de fidélité. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **Configuration › Règles de fidélité**.
2. Search for the name or code to check that the record does not exist.
3. Click **New**.
4. Complete the fields in step using the entry table below.
5. Click **Create** once.
6. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Label** * | Enter the description from the approved source or decision; it must distinguish this record from others. |
| **Points aller simple** * | Enter the approved number. Suggested value: 2. Minimum: 0. |
| **Points aller-retour** * | Enter the approved number. Suggested value: 5. Minimum: 0. |
| **Seuil cadeau** * | Enter the approved number. Suggested value: 100. Minimum: 0. |
| **Cadeau** * | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Valide à partir du** | Use the calendar for the source document date; example: 15/12/2026. |
| **Valide jusqu'au** | Use the calendar for the source document date; example: 15/12/2026. |
| **Priority** * | Enter the approved number. Suggested value: 1. Minimum: 0. The lowest priority number wins, then the most recent start date. |
| **Active** | Switch on only when this rule applies; otherwise leave it off. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## TRA-R14 — Add: Partners

**For :** Operations manager or authorized agent

**Goal :** Register a new Partners record for your operations.

**Before you start :** Your profile can view and create Partners. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **Configuration › Partners**.
2. Search for the name or code to check that the record does not exist.
3. Click **New**.
4. Complete the fields in step using the entry table below.
5. Click **Create** once.
6. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Branch** | Select the existing record matching your source. |
| **Code** * | Use a unique code following your numbering scheme; search for a duplicate first. |
| **Name** * | Enter the description from the approved source or decision; it must distinguish this record from others. |
| **Type** * | Choose : Natural person, Legal entity. |
| **Account** | Enter the approved ledger account; cash accounts use class 57, bank accounts class 52. |
| **Rate applied** * | Enter the approved number (%). Suggested value: 0. Minimum: 0. Share kept by the company on the revenue. |
| **Own fleet (the company)** | Switch on only when this rule applies; otherwise leave it off. |
| **PO box** | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Phone** | Enter 8 to 15 digits; example: 699000001. |
| **E-mail** | Enter the work address used; example: aline.nana@amour-mezam.example. |
| **NIU** | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **RCCM** | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Address** | Copy the value from the source document or approved setup sheet; do not invent missing data. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## TRA-R15 — Add: Vehicles

**For :** Operations manager or authorized agent

**Goal :** Register a new Vehicles record for your operations.

**Before you start :** Your profile can view and create Vehicles. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **Configuration › Vehicles**.
2. Search for the name or code to check that the record does not exist.
3. Click **New**.
4. Complete the fields in step using the entry table below.
5. Click **Create** once.
6. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Registration** * | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Description** | Enter the description from the approved source or decision; it must distinguish this record from others. |
| **Brand** | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Type** * | Choose : Standard, VIP, Minibus, Truck. |
| **Fuel** * | Choose : Diesel, Petrol. |
| **Tank** | Enter the approved number (L). Minimum: 0. |
| **Partner** * | Select the existing record matching your source. |
| **Layout** * | Select the existing record matching your source. |
| **Rate applied** | Enter the approved number (%). Minimum: 0. Replaces the partner's rate if set. |
| **Mileage** | Enter the approved number (km). Minimum: 0. |
| **Code véhicule** | Use a unique code following your numbering scheme; search for a duplicate first. |
| **Couleur** | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **N° de châssis** | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Année de fabrication** | Enter the approved number. Minimum: 0. |
| **Registration date** | Use the calendar for the source document date; example: 15/12/2026. |
| **Marque catalogue** | Select the existing record matching your source. |
| **Template** | Select the existing record matching your source. |
| **Category** | Select the existing record matching your source. |
| **Carburant catalogue** | Select the existing record matching your source. |
| **Transmission** | Select the existing record matching your source. |
| **Traction** | Select the existing record matching your source. |
| **Portes** | Enter the approved number. Minimum: 0. |
| **Puissance (ch)** | Enter the approved number. Minimum: 0. |
| **Charge utile (kg)** | Enter the approved number. Minimum: 0. |
| **Parking** | Select the existing record matching your source. |
| **Étiquettes** | Select the existing records matching your source; multiple selections are allowed. |
| **Valeur catalogue** | Enter the approved number. Minimum: 0. |
| **Valeur d'achat** | Enter the approved number. Minimum: 0. |
| **Valeur résiduelle** | Enter the approved number. Minimum: 0. |
| **Puissance fiscale** | Enter the approved number. Minimum: 0. |
| **Taux retenu billets** | Enter the approved number. Minimum: 0. |
| **Taux retenu colis** | Enter the approved number. Minimum: 0. |
| **Taux retenu bagages** | Enter the approved number. Minimum: 0. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## TRA-R16 — Add: Documents

**For :** Operations manager or authorized agent

**Goal :** Register a new Documents record for your operations.

**Before you start :** Your profile can view and create Documents. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **Configuration › Documents**.
2. Search for the name or code to check that the record does not exist.
3. Click **New**.
4. Complete the fields in step using the entry table below.
5. Click **Create** once.
6. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Vehicle** * | Select the existing record matching your source. |
| **Type configurable** | Select the existing record matching your source. |
| **Document historique** | Choose : Vehicle registration, Insurance, Technical inspection, Blue card, Business licence, Transport licence. |
| **N°** * | Use a unique code following your numbering scheme; search for a duplicate first. |
| **Issued on** | Use the calendar for the source document date; example: 15/12/2026. |
| **Expires on** | Use the calendar for the source document date; example: 15/12/2026. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## TRA-R17 — Add: Breakdowns

**For :** Operations manager or authorized agent

**Goal :** Register a new Breakdowns record for your operations.

**Before you start :** Your profile can view and create Breakdowns. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **Configuration › Breakdowns**.
2. Search for the name or code to check that the record does not exist.
3. Click **New**.
4. Complete the fields in step using the entry table below.
5. Click **Create** once.
6. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Vehicle** * | Select the existing record matching your source. |
| **Diagnosis** * | Use the calendar for the source document date; example: 15/12/2026. |
| **Repair** | Use the calendar for the source document date; example: 15/12/2026. |
| **Description** * | Copy the value from the source document or approved setup sheet; do not invent missing data. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## TRA-R18 — Add: Crew

**For :** Operations manager or authorized agent

**Goal :** Register a new Crew record for your operations.

**Before you start :** Your profile can view and create Crew. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **Configuration › Crew**.
2. Search for the name or code to check that the record does not exist.
3. Click **New**.
4. Complete the fields in step using the entry table below.
5. Click **Create** once.
6. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Name** * | Enter the description from the approved source or decision; it must distinguish this record from others. |
| **Sex** * | Choose : Male, Female. |
| **Type de personnel** | Select the existing record matching your source. |
| **Branch** | Select the existing record matching your source. |
| **Position** * | Choose : Driver, Bus attendant, Motorbike courier. |
| **Phone** * | Enter 8 to 15 digits; example: 699000001. |
| **ID document** | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Licence** | Copy the value from the source document or approved setup sheet; do not invent missing data. Required for a driver (type or legacy position). |
| **Status** * | Choose : Active, Inactive. |
| **Address** | Copy the value from the source document or approved setup sheet; do not invent missing data. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## TRA-R19 — Add: Scheduling

**For :** Operations manager or authorized agent

**Goal :** Register a new Scheduling record for your operations.

**Before you start :** Your profile can view and create Scheduling. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **Trips › Scheduling**.
2. Search for the name or code to check that the record does not exist.
3. Click **New**.
4. Complete the fields in step using the entry table below.
5. Click **Create** once.
6. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Route** * | Select the existing record matching your source. |
| **Category** * | Select the existing record matching your source. |
| **Layout** * | Select the existing record matching your source. |
| **Vehicle** | Select the existing record matching your source. |
| **Plage horaire** | Select the existing record matching your source. |
| **Type opérationnel** | Select the existing record matching your source. |
| **Valide à partir du** | Use the calendar for the source document date; example: 15/12/2026. |
| **Valide jusqu'au** | Use the calendar for the source document date; example: 15/12/2026. |
| **Days** * | Choose : Monday, Tuesday, Wednesday, Thursday, Friday, Saturday, Sunday. |
| **Departure** * | Enter the planned local time; example: 09:00. |
| **Arrival** * | Enter the planned local time; example: 09:00. |
| **Status** * | Choose : Active, Inactive. |
| **Staff** | Select the existing records matching your source; multiple selections are allowed. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## TRA-R20 — Add: Trips

**For :** Operations manager or authorized agent

**Goal :** Register a new Trips record for your operations.

**Before you start :** Your profile can view and create Trips. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **Trips › Trips**.
2. Search for the name or code to check that the record does not exist.
3. Click **New**.
4. Complete the fields in step using the entry table below.
5. Click **Create** once.
6. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Route** * | Select the existing record matching your source. |
| **Category** * | Select the existing record matching your source. |
| **Layout** * | Select the existing record matching your source. |
| **Vehicle** | Select the existing record matching your source. |
| **Plage horaire** | Select the existing record matching your source. |
| **Type opérationnel** | Select the existing record matching your source. |
| **Departure date** * | Use the calendar for the source document date; example: 15/12/2026. |
| **Departure time** * | Enter the planned local time; example: 09:00. |
| **Arrival date** | Use the calendar for the source document date; example: 15/12/2026. Empty = calculated from the distance. |
| **Arrival time** | Enter the planned local time; example: 09:00. |
| **Code** | Use a unique code following your numbering scheme; search for a duplicate first. Auto: 07H00YDE181126 |
| **Rate applied** | Enter the approved number (%). Minimum: 0. |
| **Status** * | Choose : Automatic, Manual. |
| **Road fees** * | Choose : Automatic, Manual. |
| **Road-fee cash desk** | Select the existing record matching your source. Shown when Road fees = Automatic. |
| **Seats on sale** | Enter the approved number. Suggested value: 0. Minimum: 0. Empty = all seats in the layout. |
| **Unpaid reservations** * | Enter the approved number. Suggested value: 5. Minimum: 0. |
| **Blocked seats** | Copy the value from the source document or approved setup sheet; do not invent missing data. Numbers separated by commas. |
| **Seat assignment** * | Choose : Manual, Automatic. |
| **Staff** | Select the existing records matching your source; multiple selections are allowed. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## TRA-R21 — Add: Loyalty

**For :** Operations manager or authorized agent

**Goal :** Register a new Loyalty record for your operations.

**Before you start :** Your profile can view and create Loyalty. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **Ticketing › Loyalty**.
2. Search for the name or code to check that the record does not exist.
3. Click **New**.
4. Complete the fields in step using the entry table below.
5. Click **Create** once.
6. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Name** * | Enter the description from the approved source or decision; it must distinguish this record from others. |
| **Phone** * | Enter 8 to 15 digits; example: 699000001. |
| **Title** * | Choose : Mr, Mrs. |
| **Document type** * | Choose : ID card, Passport, Residence permit, ID card receipt, Student card, Child, Loss certificate, No document. |
| **Voucher no.** | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Date of birth** | Use the calendar for the source document date; example: 15/12/2026. |
| **E-mail** | Enter the work address used; example: aline.nana@amour-mezam.example. |
| **Refuses promotional SMS** | Switch on only when this rule applies; otherwise leave it off. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## TRA-R22 — Add: Explanation requests

**For :** Operations manager or authorized agent

**Goal :** Register a new Explanation requests record for your operations.

**Before you start :** Your profile can view and create Explanation requests. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **Treasury › Explanation requests**.
2. Search for the name or code to check that the record does not exist.
3. Click **New**.
4. Complete the fields in step using the entry table below.
5. Click **Create** once.
6. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Cash desk** * | Select the existing record matching your source. |
| **Recipient** * | Select the existing record matching your source. |
| **Subject** * | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Delay (h)** * | Enter the approved number (h). Suggested value: 48. Minimum: 0. |
| **Content** | Copy the value from the source document or approved setup sheet; do not invent missing data. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## TRA-R23 — Add: Operations

**For :** Operations manager or authorized agent

**Goal :** Register a new Operations record for your operations.

**Before you start :** Your profile can view and create Operations. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **Treasury › Operations**.
2. Search for the name or code to check that the record does not exist.
3. Click **New**.
4. Complete the fields in step using the entry table below.
5. Click **Create** once.
6. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Nature** * | Choose : Expense, Revenue, Transfer. |
| **Group** * | Choose : Vehicle, Branch, Messaging, Trip, Transfer, Commercial management. |
| **Operation** | Select the existing record matching your source. |
| **Treasury** * | Select the existing record matching your source. |
| **Treasury (+)** | Select the existing record matching your source. Shown when Nature = Transfer. |
| **Date** * | Use the calendar for the source document date; example: 15/12/2026. |
| **Amount** * | Enter the approved number (XAF). |
| **Label** | Enter the description from the approved source or decision; it must distinguish this record from others. |
| **Vehicle** | Select the existing record matching your source. |
| **Trip** | Select the existing record matching your source. |
| **Partner** | Select the existing record matching your source. |
| **Detail** | Copy the value from the source document or approved setup sheet; do not invent missing data. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## TRA-R24 — Add: Cash desks and banks

**For :** Operations manager or authorized agent

**Goal :** Register a new Cash desks and banks record for your operations.

**Before you start :** Your profile can view and create Cash desks and banks. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **Treasury › Cash desks and banks**.
2. Search for the name or code to check that the record does not exist.
3. Click **New**.
4. Complete the fields in step using the entry table below.
5. Click **Create** once.
6. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Code** * | Use a unique code following your numbering scheme; search for a duplicate first. |
| **Description** * | Enter the description from the approved source or decision; it must distinguish this record from others. |
| **Nature** * | Choose : Main, Counter, Branch, Partner, Deposit. |
| **Branch** | Select the existing record matching your source. |
| **Account** | Enter the approved ledger account; cash accounts use class 57, bank accounts class 52. |
| **Journal comptable** | Select the existing record matching your source. |
| **Autoriser un solde négatif** | Switch on only when this rule applies; otherwise leave it off. |
| **Minimum balance** * | Enter the approved number (XAF). Suggested value: 0. |
| **Main** | Switch on only when this rule applies; otherwise leave it off. |
| **Managers** | Select the existing records matching your source; multiple selections are allowed. |
| **Active** | Switch on only when this rule applies; otherwise leave it off. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## TRA-R25 — Add: Banks

**For :** Operations manager or authorized agent

**Goal :** Register a new Banks record for your operations.

**Before you start :** Your profile can view and create Banks. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **Treasury › Banks**.
2. Search for the name or code to check that the record does not exist.
3. Click **New**.
4. Complete the fields in step using the entry table below.
5. Click **Create** once.
6. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Type** * | Choose : Bank, Mobile Money. |
| **Code** * | Use a unique code following your numbering scheme; search for a duplicate first. |
| **Description** * | Enter the description from the approved source or decision; it must distinguish this record from others. |
| **Branch** | Select the existing record matching your source. |
| **Account** | Enter the approved ledger account; cash accounts use class 57, bank accounts class 52. |
| **RIB** | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Merchant no.** | Copy the value from the source document or approved setup sheet; do not invent missing data. Shown when Type = Mobile Money. |
| **Minimum balance** * | Enter the approved number (XAF). Suggested value: 0. |
| **Managers** | Select the existing records matching your source; multiple selections are allowed. |
| **Active** | Switch on only when this rule applies; otherwise leave it off. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## TRA-R26 — Add: Coupures monétaires

**For :** Operations manager or authorized agent

**Goal :** Register a new Coupures monétaires record for your operations.

**Before you start :** Your profile can view and create Coupures monétaires. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **Treasury › Coupures monétaires**.
2. Search for the name or code to check that the record does not exist.
3. Click **New**.
4. Complete the fields in step using the entry table below.
5. Click **Create** once.
6. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Code** * | Use a unique code following your numbering scheme; search for a duplicate first. |
| **Label** * | Enter the description from the approved source or decision; it must distinguish this record from others. |
| **Value** * | Enter the approved number. Suggested value: 1. Minimum: 0. |
| **Active** | Switch on only when this rule applies; otherwise leave it off. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## TRA-R27 — Add: Other securities

**For :** Operations manager or authorized agent

**Goal :** Register a new Other securities record for your operations.

**Before you start :** Your profile can view and create Other securities. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **Treasury › Other securities**.
2. Search for the name or code to check that the record does not exist.
3. Click **New**.
4. Complete the fields in step using the entry table below.
5. Click **Create** once.
6. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Code** * | Use a unique code following your numbering scheme; search for a duplicate first. |
| **Label** * | Enter the description from the approved source or decision; it must distinguish this record from others. |
| **Active** | Switch on only when this rule applies; otherwise leave it off. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## TRA-R28 — Add: Modes de paiement

**For :** Operations manager or authorized agent

**Goal :** Register a new Modes de paiement record for your operations.

**Before you start :** Your profile can view and create Modes de paiement. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **Treasury › Modes de paiement**.
2. Search for the name or code to check that the record does not exist.
3. Click **New**.
4. Complete the fields in step using the entry table below.
5. Click **Create** once.
6. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Code** * | Use a unique code following your numbering scheme; search for a duplicate first. |
| **Label** * | Enter the description from the approved source or decision; it must distinguish this record from others. |
| **Mode trésorerie** * | Choose : Cash, Mobile Money, Transfer. |
| **Exige un paiement** | Switch on only when this rule applies; otherwise leave it off. |
| **Active** | Switch on only when this rule applies; otherwise leave it off. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## TRA-R29 — Add: Politiques de remboursement

**For :** Operations manager or authorized agent

**Goal :** Register a new Politiques de remboursement record for your operations.

**Before you start :** Your profile can view and create Politiques de remboursement. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **Treasury › Politiques de remboursement**.
2. Search for the name or code to check that the record does not exist.
3. Click **New**.
4. Complete the fields in step using the entry table below.
5. Click **Create** once.
6. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Category** * | Choose : Tickets, Baggage, Parcels. |
| **Calcul** * | Choose : Pourcentage remboursé, Montant remboursé. |
| **Value** * | Enter the approved number. Suggested value: 100. Minimum: 0. |
| **Active** | Switch on only when this rule applies; otherwise leave it off. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## TRA-R30 — Add: Règles de caisse et retrait

**For :** Operations manager or authorized agent

**Goal :** Register a new Règles de caisse et retrait record for your operations.

**Before you start :** Your profile can view and create Règles de caisse et retrait. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **Treasury › Règles de caisse et retrait**.
2. Search for the name or code to check that the record does not exist.
3. Click **New**.
4. Complete the fields in step using the entry table below.
5. Click **Create** once.
6. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Durée de session (heures)** * | Enter the approved number. Suggested value: 8. Minimum: 0. |
| **Retrait partiel des colis** | Switch on only when this rule applies; otherwise leave it off. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## TRA-R31 — Add: Predefined SMS

**For :** Operations manager or authorized agent

**Goal :** Register a new Predefined SMS record for your operations.

**Before you start :** Your profile can view and create Predefined SMS. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **Communication › Predefined SMS**.
2. Search for the name or code to check that the record does not exist.
3. Click **New**.
4. Complete the fields in step using the entry table below.
5. Click **Create** once.
6. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Code** * | Use a unique code following your numbering scheme; search for a duplicate first. |
| **Label** * | Enter the description from the approved source or decision; it must distinguish this record from others. |
| **Trigger** * | Choose : Deactivated, New reservation, New baggage, New parcel, Parcel received, Trip delay, Trip cancellation. |
| **Status** * | Choose : Active, Inactive. |
| **Message** * | Copy the value from the source document or approved setup sheet; do not invent missing data. Variables: {client} {ticket} {destination} {date} {heure} {siege} {voyage} {destinataire} {agence} {minutes} |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## TRA-R32 — Add: Mailing lists

**For :** Operations manager or authorized agent

**Goal :** Register a new Mailing lists record for your operations.

**Before you start :** Your profile can view and create Mailing lists. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **Communication › Mailing lists**.
2. Search for the name or code to check that the record does not exist.
3. Click **New**.
4. Complete the fields in step using the entry table below.
5. Click **Create** once.
6. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Code** * | Use a unique code following your numbering scheme; search for a duplicate first. |
| **Label** * | Enter the description from the approved source or decision; it must distinguish this record from others. |
| **Type** * | Choose : Staff, Customers, Reservations, Senders, Recipients, Manual. |
| **Status** * | Choose : Active, Inactive. |
| **Period** * | Choose : None, Creation date, Departure date, Arrival date. |
| **Start** | Use the calendar for the source document date; example: 15/12/2026. |
| **End** | Use the calendar for the source document date; example: 15/12/2026. |
| **Minimum points (customers)** * | Enter the approved number. Suggested value: 0. Minimum: 0. Shown when Type = Customers. |
| **Contacts (manual)** | Copy the value from the source document or approved setup sheet; do not invent missing data. One contact per line: Name; phone Shown when Type = Manual. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## TRA-R33 — Add: Brands

**For :** Operations manager or authorized agent

**Goal :** Register a new Brands record for your operations.

**Before you start :** Your profile can view and create Brands. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **Configuration › Brands**.
2. Search for the name or code to check that the record does not exist.
3. Click **New**.
4. Complete the fields in step using the entry table below.
5. Click **Create** once.
6. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Code** * | Use a unique code following your numbering scheme; search for a duplicate first. |
| **Label** * | Enter the description from the approved source or decision; it must distinguish this record from others. |
| **Active** | Switch on only when this rule applies; otherwise leave it off. |
| **Pays d'origine** | Copy the value from the source document or approved setup sheet; do not invent missing data. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## TRA-R34 — Add: Modèles de véhicules

**For :** Operations manager or authorized agent

**Goal :** Register a new Modèles de véhicules record for your operations.

**Before you start :** Your profile can view and create Modèles de véhicules. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **Configuration › Modèles de véhicules**.
2. Search for the name or code to check that the record does not exist.
3. Click **New**.
4. Complete the fields in step using the entry table below.
5. Click **Create** once.
6. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Code** * | Use a unique code following your numbering scheme; search for a duplicate first. |
| **Label** * | Enter the description from the approved source or decision; it must distinguish this record from others. |
| **Active** | Switch on only when this rule applies; otherwise leave it off. |
| **Brand** * | Select the existing record matching your source. |
| **Fuel** | Select the existing record matching your source. |
| **Transmission** | Select the existing record matching your source. |
| **Traction** | Select the existing record matching your source. |
| **Seats** | Enter the approved number. Minimum: 0. |
| **Portes** | Enter the approved number. Minimum: 0. |
| **Puissance (ch)** | Enter the approved number. Minimum: 0. |
| **Charge utile (kg)** | Enter the approved number. Minimum: 0. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## TRA-R35 — Add: Catégories de véhicules

**For :** Operations manager or authorized agent

**Goal :** Register a new Catégories de véhicules record for your operations.

**Before you start :** Your profile can view and create Catégories de véhicules. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **Configuration › Catégories de véhicules**.
2. Search for the name or code to check that the record does not exist.
3. Click **New**.
4. Complete the fields in step using the entry table below.
5. Click **Create** once.
6. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Code** * | Use a unique code following your numbering scheme; search for a duplicate first. |
| **Label** * | Enter the description from the approved source or decision; it must distinguish this record from others. |
| **Active** | Switch on only when this rule applies; otherwise leave it off. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## TRA-R36 — Add: Carburants

**For :** Operations manager or authorized agent

**Goal :** Register a new Carburants record for your operations.

**Before you start :** Your profile can view and create Carburants. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **Configuration › Carburants**.
2. Search for the name or code to check that the record does not exist.
3. Click **New**.
4. Complete the fields in step using the entry table below.
5. Click **Create** once.
6. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Code** * | Use a unique code following your numbering scheme; search for a duplicate first. |
| **Label** * | Enter the description from the approved source or decision; it must distinguish this record from others. |
| **Active** | Switch on only when this rule applies; otherwise leave it off. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## TRA-R37 — Add: Transmissions

**For :** Operations manager or authorized agent

**Goal :** Register a new Transmissions record for your operations.

**Before you start :** Your profile can view and create Transmissions. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **Configuration › Transmissions**.
2. Search for the name or code to check that the record does not exist.
3. Click **New**.
4. Complete the fields in step using the entry table below.
5. Click **Create** once.
6. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Code** * | Use a unique code following your numbering scheme; search for a duplicate first. |
| **Label** * | Enter the description from the approved source or decision; it must distinguish this record from others. |
| **Active** | Switch on only when this rule applies; otherwise leave it off. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## TRA-R38 — Add: Tractions

**For :** Operations manager or authorized agent

**Goal :** Register a new Tractions record for your operations.

**Before you start :** Your profile can view and create Tractions. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **Configuration › Tractions**.
2. Search for the name or code to check that the record does not exist.
3. Click **New**.
4. Complete the fields in step using the entry table below.
5. Click **Create** once.
6. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Code** * | Use a unique code following your numbering scheme; search for a duplicate first. |
| **Label** * | Enter the description from the approved source or decision; it must distinguish this record from others. |
| **Active** | Switch on only when this rule applies; otherwise leave it off. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## TRA-R39 — Add: Étiquettes de véhicules

**For :** Operations manager or authorized agent

**Goal :** Register a new Étiquettes de véhicules record for your operations.

**Before you start :** Your profile can view and create Étiquettes de véhicules. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **Configuration › Étiquettes de véhicules**.
2. Search for the name or code to check that the record does not exist.
3. Click **New**.
4. Complete the fields in step using the entry table below.
5. Click **Create** once.
6. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Code** * | Use a unique code following your numbering scheme; search for a duplicate first. |
| **Label** * | Enter the description from the approved source or decision; it must distinguish this record from others. |
| **Active** | Switch on only when this rule applies; otherwise leave it off. |
| **Couleur** | Copy the value from the source document or approved setup sheet; do not invent missing data. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## TRA-R40 — Add: Types de documents

**For :** Operations manager or authorized agent

**Goal :** Register a new Types de documents record for your operations.

**Before you start :** Your profile can view and create Types de documents. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **Configuration › Types de documents**.
2. Search for the name or code to check that the record does not exist.
3. Click **New**.
4. Complete the fields in step using the entry table below.
5. Click **Create** once.
6. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Code** * | Use a unique code following your numbering scheme; search for a duplicate first. |
| **Label** * | Enter the description from the approved source or decision; it must distinguish this record from others. |
| **Active** | Switch on only when this rule applies; otherwise leave it off. |
| **Obligatoire au départ** | Switch on only when this rule applies; otherwise leave it off. |
| **Expiration requise** | Switch on only when this rule applies; otherwise leave it off. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## TRA-R41 — Add: Types d'interventions

**For :** Operations manager or authorized agent

**Goal :** Register a new Types d'interventions record for your operations.

**Before you start :** Your profile can view and create Types d'interventions. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **Configuration › Types d'interventions**.
2. Search for the name or code to check that the record does not exist.
3. Click **New**.
4. Complete the fields in step using the entry table below.
5. Click **Create** once.
6. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Code** * | Use a unique code following your numbering scheme; search for a duplicate first. |
| **Label** * | Enter the description from the approved source or decision; it must distinguish this record from others. |
| **Active** | Switch on only when this rule applies; otherwise leave it off. |
| **Category** * | Choose : Entretien, Contract, Les deux. |
| **Intervalle (km)** | Enter the approved number. Minimum: 0. |
| **Intervalle (jours)** | Enter the approved number. Minimum: 0. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## TRA-R42 — Add: Parkings

**For :** Operations manager or authorized agent

**Goal :** Register a new Parkings record for your operations.

**Before you start :** Your profile can view and create Parkings. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **Configuration › Parkings**.
2. Search for the name or code to check that the record does not exist.
3. Click **New**.
4. Complete the fields in step using the entry table below.
5. Click **Create** once.
6. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Code** * | Use a unique code following your numbering scheme; search for a duplicate first. |
| **Label** * | Enter the description from the approved source or decision; it must distinguish this record from others. |
| **Active** | Switch on only when this rule applies; otherwise leave it off. |
| **Branch** | Select the existing record matching your source. |
| **Location** | Copy the value from the source document or approved setup sheet; do not invent missing data. |
| **Notes** | Copy the value from the source document or approved setup sheet; do not invent missing data. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## TRA-R43 — Add: Types de personnels

**For :** Operations manager or authorized agent

**Goal :** Register a new Types de personnels record for your operations.

**Before you start :** Your profile can view and create Types de personnels. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **Configuration › Types de personnels**.
2. Search for the name or code to check that the record does not exist.
3. Click **New**.
4. Complete the fields in step using the entry table below.
5. Click **Create** once.
6. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Code** * | Use a unique code following your numbering scheme; search for a duplicate first. |
| **Label** * | Enter the description from the approved source or decision; it must distinguish this record from others. |
| **Active** | Switch on only when this rule applies; otherwise leave it off. |
| **Driver** | Switch on only when this rule applies; otherwise leave it off. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## TRA-R44 — Add: Alertes de la flotte

**For :** Operations manager or authorized agent

**Goal :** Register a new Alertes de la flotte record for your operations.

**Before you start :** Your profile can view and create Alertes de la flotte. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **Configuration › Alertes de la flotte**.
2. Search for the name or code to check that the record does not exist.
3. Click **New**.
4. Complete the fields in step using the entry table below.
5. Click **Create** once.
6. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Alerte avant expiration (jours)** * | Enter the approved number. Suggested value: 30. Minimum: 0. |

\* = required when creating. A conditional field may become required after your selection. Leave an optional field blank when it does not apply; verify suggested values.


**Result :** The record is saved and appears within your scope. Creating it does not automatically perform validation or payment actions described in other tasks.

**If something goes wrong :** Correct highlighted fields before retrying. A value already in use may identify an existing record. For an empty list or denied access, check branch scope and request the required permission; do not use a colleague's account.

## TRA-R45 — Add: Interventions

**For :** Operations manager or authorized agent

**Goal :** Register a new Interventions record for your operations.

**Before you start :** Your profile can view and create Interventions. Have the approved source sheet and selection records ready; an empty list may require a reference record first.

1. Open **Configuration › Interventions**.
2. Search for the name or code to check that the record does not exist.
3. Click **New**.
4. Complete the fields in step using the entry table below.
5. Click **Create** once.
6. Find the record in the list and open **Detail** to review the saved values.

### Entry table

| Field | Entry and check |
|---|---|
| **Vehicle** * | Select the existing record matching your source. |
| **Type d'intervention** * | Select the existing record matching your source. |
| **Start** * | Use the calendar for the source document date; example: 15/12/2026. |
| **End** | Use the calendar for the source document date; example: 15/12/2026. |
| **Mileage** | Enter the approved number. Minimum: 0. |
| **Coût** * | Enter the approved number. Suggested value: 0. Minimum: 0. |
| **Description** | Copy the value from the source document or approved setup sheet; do not invent missing data. |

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

### Baggage cannot be found at the destination
A known limitation can prevent a destination-only clerk from opening baggage owned by the origin branch. Record its number and request an authorized manager’s handling. Do not recreate the baggage or broaden your own permissions.

### Reservation, balance and no-show
A reservation holds a seat under active rules. Balance is the unpaid part of the price. A no-show is a passenger marked absent; this status does not mean a refund.

### Cash session
A cashier’s activity period on a desk. Opening permits authorized operations; closing requires reconciling physical cash and the journal.

### Partial parcel release
Handover of some received pieces. It requires its option and retains the remaining quantity. In the checked flow, freight is due on the first release; home-delivery fees apply separately to that operation.

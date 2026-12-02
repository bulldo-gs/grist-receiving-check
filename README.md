# Check the delivery before closing a purchase order

Eight bin dividers were ordered. The carton holds five. On a receiving desk, those three missing units matter before someone sets the whole order to Received. This check gives each incoming line its own count.

## Hand a delivery's receipts to purchasing

Two receipts share the same filename. [Download the receiving trainer kit](https://github.com/bulldo-gs/grist-receiving-check/releases/download/delivery-receipts-v1/delivery-receipts-trainer.zip) to select one delivery, recover both slips in separate row folders, and check which line each file came from. [Read the exercise and editable source](delivery-receipts/README.md).

## Send two split deliveries to purchasing

Five dividers arrive on Tuesday and three on Thursday. [Open the UBL receipt-advice workshop](receipt-advice/README.md) to export both deliveries from Grist and let purchasing import them. A replay of Tuesday’s receipt keeps the order-line total at eight.

## Try it in a fresh Grist document

[Download the Grist worksheet (.grist)](https://bulldo.gs/downloads/grist-receiving/v1/receiving-check.grist) · [Download the partner kit (.zip)](https://bulldo.gs/downloads/grist-receiving/v1/source.zip)

Open the worksheet directly in Grist. For a workshop or client template, the version 1.0.0 kit includes the same worksheet, the standalone formula, the 15 expected results and the MIT license.

1. Choose Add New → Import document and open `receiving-check.grist`. The fifteen supply lines are fictitious.
2. Open Incoming Order Line Items. The Packing slips line shows 8 ordered and 5 counted. Change its Delivery Count to 8. Receipt Check changes from **Short by 3** to **Matched**.
3. Clear the count to see **Not counted**, then enter the character 0 to see **Short by 8**. The separate Text entry preserves that distinction.
4. Check the About page for the use limits and reusable code notice. The optional CSV lists expected results for all fifteen lines.

## Find a bin by scanning the shelf label

Two cartons read `000071` and `71`. The first belongs in Bin A2 and the other in Bin F9. [Open the printable labels and editable stockroom exercise](stockroom/README.md). The native Grist document and spreadsheet show both shelf locations when a code has two matches. Trainers can move one item and ask a second learner to find it again.


## Rearm a low-stock warning after a delivery

A shelf reading falls from 52 to 49 and then to 47. A receipt brings it back to 50 before it falls to 49 again. [Rehearse those two threshold crossings in Node-RED and Google Sheets](low-stock/README.md). The fixture separates exact SKUs, missing readings and the first observation of an already-low item.

## Run the exercise inside your own training site

[Download the self-hosted website kit](https://bulldo.gs/demos/receiving-check/host-the-worksheet.zip). It includes the original worksheet, an HTML wrapper, installation instructions and the MIT license. Upload the supplied folder to your static host and paste its iframe into a lesson. A trainer can put it under the docs folder in a MkDocs project and build the site normally. If the site lives under a path such as <code>/training/</code>, use the full published worksheet address in both the iframe and its full-size link.

Have two learners open the lesson. When one changes the Packing slips count from five to eight, that learner sees **Matched**. The other still sees **Short by 3**. The online exercise loads Grist’s static runtime, and the native worksheet can also be opened in Grist.

## Add to a copy of Inventory Manager

1. Open the maker's template and use **Save Copy**. Open the incoming order lines table and inspect the **Qty** column ID, `Qty`. [Inventory Manager](https://www.getgrist.com/templates/inventory-manager/)
2. In that table add a **Text data column** named **Delivery Count**. Confirm its column ID is `Delivery_Count`. Store the cumulative accepted pieces for this line, including deliveries on earlier days. Enter up to nine whole-number digits. Leave it blank until someone physically counts.
3. Add a **Text formula column** named **Receipt Check**. Paste the full contents of `receipt-check.gristformula` into its formula editor. [Formula editing](https://support.getgrist.com/formulas/)
4. Put the two fields beside Qty in the order's line-items view. Test a local sample line at 8 ordered and 5 counted. Have the receiver review every discrepancy and uncounted line before manually closing the order. A partner can add the two fields once to its master and copy the document for each customer. [Copying template structure and formulas](https://support.getgrist.com/creating-doc/)
5. For a split delivery of five pieces followed by three, edit 5 to 8 when the remaining pieces arrive. A dated per-shipment ledger or an accounting stock adjustment needs a separate design.

The check handles 1–999,999,999 ordered units and 0–999,999,999 counted units per line. Decimal units, negatives, grouped thousands or an invalid ordered quantity prompt a review. A discrepancy is an instruction to investigate. Staff retain control of the order status and any stock adjustments. A second person should run the exercise before adding it to a working template.

The original formula and sample carry the MIT notice in LICENSE.txt. Keep the notice with copies and substantial extracts. The fixture was built from an empty document with synthetic data. Obtain Grist's own Inventory Manager directly from its maker.

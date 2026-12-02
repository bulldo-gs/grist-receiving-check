# Hand two deliveries to purchasing as UBL receipt advice

Harbor Workshop ordered eight dividers on purchase order PO-18, line L-01. Juniper Supply delivered five on Tuesday and the remaining three on Thursday. This exercise gives each delivery a receipt ID so a buyer can import both and recognize a copy of Tuesday’s file.

[Download the partner workshop](https://github.com/bulldo-gs/grist-receiving-check/releases/download/receipt-advice-v1/receipt-advice-workshop.zip). It includes the fictional register, the exporter, a Java receiver, two example XML documents and the MIT license.

## On the receiving desk

1. In a new Grist document, import `Goods_Receipts.csv`. Each row records a single physical delivery of one SKU against one order line. Keep **Issue date** in `YYYY-MM-DD` format. **Pieces received** records the pieces counted in that delivery. A blank means the count is missing.
2. Open the table menu and download it as CSV. In a terminal with Python 3.9 or later, run `python3 export_receipts.py Goods_Receipts.csv first-batch.zip`. Choose a new output filename each time. Unzip the batch. `RC-71.xml` contains five pieces and `RC-74.xml` contains three.
3. To rehearse a second order line, duplicate the second row, give it a fresh receipt ID and change the order line to `L-02`. Download the CSV again and export a new batch. The receiver shows a separate total for L-02.

## In the buyer’s test system

From the unzipped workshop directory, use [JBang](https://www.jbang.dev/) with Java 21 or newer. The first run retrieves the open-source Java libraries. The two files under `examples/` let a buyer start without Grist or Python.

```sh
jbang Receive.java examples/RC-71.xml examples/RC-74.xml examples/RC-71.xml
```

Look for `5 pieces total`, then `8 pieces total`, then `already counted | 8 pieces total`. With the same buyer, supplier and receipt ID, a file with different bytes stops the run for review. The rehearsal keeps its receipt history in memory for one invocation. A production importer needs durable receipt IDs, a correction policy and the trading partner’s agreed identifiers and profile.

The files use the OASIS UBL 2.1 ReceiptAdvice document, the order and line references, the supplier’s SKU, and the H87 piece unit. The exercise covers one SKU per receipt, with no invoices, posting or live transport. The Java reader uses ph-ubl’s typed receipt parser. The sample documents were validated against the OASIS XSD. [OASIS UBL 2.1 specification and schemas](https://docs.oasis-open.org/ubl/os-UBL-2.1/UBL-2.1.html) · [ph-ubl](https://github.com/phax/ph-ubl)

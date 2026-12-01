# Pack one delivery's receiving slips

Delivery **D-401** came in on two lines. Each has its own attachment called `receipt.txt`. Line 001 says 16 cases of packing cartons. Line 002 says eight cases of glass jars. Another delivery, **D-402**, contains 24 cases of kraft bags. Prepare the first packet for a purchasing coordinator, then switch deliveries and check exactly what changes.

Extract this trainer kit into one folder. Open **receiving.grist** in Grist Desktop or import it in your own Grist workspace. On the **Receiving** table, compare the **Delivery**, **Line** and **Receipt** cells. Click the attachment cell to inspect a slip. The rows and receipts are fictional. Use a new downloaded copy for each class.

## Make and inspect a packet

From the extracted folder, run these commands with Python 3.11 or newer. They use its standard library and work offline.

```sh
python3 packet.py receiving.grist D-401 first-delivery.zip
python3 -m zipfile -l first-delivery.zip
python3 packet.py receiving.grist D-402 second-delivery.zip
```

On Windows, use `py -3.11` in place of `python3` if that is your Python launcher. Use a fresh output filename each time. Open either resulting ZIP in your usual archive viewer.

**First delivery.** Expand `rows/1/1/` and `rows/2/1/`. Both contain `receipt.txt`; the two files have different contents. Open `manifest.json` to find the original names, exact line labels, native Grist row and attachment IDs, byte counts and SHA-256 hashes. The second delivery’s receipt is absent.

**Second delivery.** The ZIP contains only line 003 and its kraft-bag receipt. An unknown delivery ID produces an error and leaves no packet.

## Change the handoff

In a copy of the Grist workbook, change the **Delivery** of line 002 to **D-402**. Download the edited document as a native `.grist` file with its attachments embedded. Re-run the commands with that file and new output names. Now D-401 should include only packing cartons. D-402 should include both glass jars and kraft bags.

The command selects the exact delivery value in the downloaded **Receiving** table. Its input is independent of any rows currently highlighted or hidden in the Grist interface. Keep the table and column IDs when adapting the template. The exporter reads only embedded attachment bytes and keeps the workbook unchanged. An attachment stored outside the download must first be included in a native copy. To keep archive paths portable the exporter can replace characters in a filename; the original name is always in the manifest. Keep private receiving files inside your organization.

The included `LICENSE.txt` covers the original worksheet, fixtures, instructions and exporter. Keep it when redistributing this kit.

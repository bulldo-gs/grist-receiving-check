# Find the bin from a stockroom label

A scan tells you what the label says. The catalog tells you where to look. This exercise uses four fictional products, a separate scan input and four printable Code 128 labels. You can run it offline in Grist Desktop or LibreOffice Calc.

1. Open stockroom-labels.png on another screen, or print the entire sheet on white paper. Scan one label at a time with a Code 128 reader such as Binary Eye. A keyboard scanner can type into the input. If using a phone, copy the decoded text. To rehearse without a scanner you can type the text printed under a label.
2. Open stockroom.grist in Grist. On the Scan page, put the exact text in the existing Scanned cell. Alternatively, open stockroom.xlsx and put the text in Scan cell A2. Keep that cell and the Catalog code column formatted as text. Enter the characters as printed, including any leading zeros.
3. Scan 000071. Look for Gummed labels at Bin A2. Scan 71. Look for Card sleeves at Bin F9. These are different products.
4. Scan SP-08. Two products share that code. The Grist result lists both. In the spreadsheet read the two marked rows in Catalog's Matches this scan column. The locations are Bin C1 and Bin D3. Check the shelf before deciding which item you have.
5. Scan XX-404. Release the scan input after reading Unknown code. The catalog still contains four rows, with quantities 18, 5, 9 and 3.
6. On Catalog move Gummed labels from Bin A2 to Bin E4. Scan 000071 again. The result now points to Bin E4 and the quantity still reads 18.

The Grist formula follows all catalog records. In the spreadsheet, rows 2 through 501 are prepared for catalog use. Keep the lookup input on the Scan tab and retain text codes on import. The exercise takes decoded text. It does not connect to a phone, run a camera or configure a device.

Created by bulldo.gs. You can teach, translate and adapt this exercise under the included MIT license. Device settings can change how UPC or EAN codes are transmitted. These four sample labels use Code 128.

- Grist community feature on phone scanning: https://support.getgrist.com/newsletters/2026-06/
- Wiktor Pyk's separate real-time scanning widget: https://github.com/wiktorpyk/grist-barcode-scanner-widget
- Retail Express scanner checks: https://www.cashregisterwarehouse.com.au/files/downloads/Retail-Express-Stocktake-App-User-Manual.pdf

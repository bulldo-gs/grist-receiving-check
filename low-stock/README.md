# When should the stockroom alert again?

A team has a reorder point of 50 units. One SKU reads 52, 49, 47, then briefly has no reading. It recovers to 50 and drops to 49 again. Those two downward crossings warrant separate alerts. A second SKU already starts low.

## Try the Node-RED flow

1. Open a private Node-RED editor. Choose the menu → Import → select **low-stock.json** → Import. Open **Low-stock rehearsal**, choose **Deploy**, and open the **Debug** sidebar. The flow uses built-in nodes. Its output stays in Debug.
2. Press **Reset practice state**, then **Replay the stock log**. Expand the Debug result. The **candidates** count is 3. SKU 71 is already low on its first reading. SKU 000071 crosses below 50 twice. Its 47 is still low, the blank is missing, and exactly 50 counts as recovered.
3. Press **Replay the stock log** again. All eight sequence/SKU combinations have already been processed. The candidate count is 0. Press **Next reading: 48 units**. SKU 000071 is still low and the count remains 0.
4. Double-click **Replay the stock log**. Edit the JSON payload. In its final row change 49 to 50. Click **Done**, then **Deploy**. Press **Reset practice state** and replay. Now there are two candidates. Change the threshold to 48, reset and replay the edited log: only the 47 crosses below.
5. Try another run after restarting a default Node-RED process. If the first subsequent reading is 48 with a threshold of 50, it is classified as **First observed low**. The default node context lives in process memory. A node’s context-storage configuration controls durability. Rehearse recovery before connecting an operational workflow.

## Try the same readings in Google Sheets

Import **stock-log.xlsx** into a private Google Sheet. In Extensions → Apps Script paste **stock-alerts.gs** into its bound editor and save. In G1 of the Readings tab enter:

    =STOCK_ALERTS(A2:C9,E2)

Some spreadsheet locales use a semicolon between arguments. The workbook keeps both SKU values as text. Put each new sequence number after that SKU’s previous observation. At threshold 50 the result has three “Yes” rows. Change C9 to 50 and it has two. Change E2 to 48 and it has one. Sheets recomputes the complete range when an input changes.

## Interpret the result

- **First observed low** means you started observing a low item. **Crossed below** requires a known preceding healthy state.
- A second low reading is suppressed until a count at or above the threshold rearms that SKU. A blank keeps the previous state. A counted zero is a genuine reading.
- Sequence numbers increase per SKU. Earlier or duplicate observations are ignored. Two different SKUs can use the same sequence number. A retrospective correction uses a reset and ordered replay. Price, lot and location are outside the fixture; the key here is the exact text SKU.
- Counts and thresholds are nonnegative whole numbers. A changed threshold requires a fresh replay in Node-RED.

[Node-RED import instructions](https://nodered.org/docs/user-guide/editor/workspace/import-export) and [context storage](https://nodered.org/docs/user-guide/context). The original exercise by bulldo.gs carries the included MIT license.

/**
 * Show each stock reading and its alert decision, in row order.
 * Use =STOCK_ALERTS(A2:C9,E2) with sequence, text SKU and whole units.
 * @customfunction
 */
function STOCK_ALERTS(rows, threshold) {
  if (!Array.isArray(rows) || !rows.length) throw new Error('Supply a three-column stock log.');
  stockThreshold_(threshold);
  const history = new Map();
  const output = [['Sequence', 'SKU', 'Observation', 'Alert candidate']];
  for (const row of rows) {
    if (!Array.isArray(row) || row.length !== 3) throw new Error('Supply sequence, SKU and units.');
    if (row.every(value => value === '')) continue;
    const [sequence, sku, units] = row;
    const result = stockStep_(history.get(sku), sequence, sku, units, threshold);
    if (result.next) history.set(sku, result.next);
    output.push([sequence, sku, result.label, result.alert ? 'Yes' : '']);
  }
  return output;
}

function stockThreshold_(threshold) {
  if (!Number.isSafeInteger(threshold) || threshold < 0) {
    throw new Error('Choose a nonnegative whole-number threshold.');
  }
}

function stockStep_(previous, sequence, sku, units, threshold) {
  stockThreshold_(threshold);
  if (typeof sku !== 'string' || !sku || sku.trim() !== sku) {
    throw new Error('Use an exact text SKU. Keep its leading zeros.');
  }
  if (!Number.isSafeInteger(sequence) || sequence < 1) throw new Error('Use a positive sequence number.');
  if (previous && previous.threshold !== threshold) throw new Error('Reset and replay the log for a new threshold.');
  if (previous && sequence <= previous.sequence) return {label: 'Earlier or repeated reading', alert: false};
  const prior = previous ? previous.state : 'unseen';
  let state = prior;
  let label;
  if (units === '' || units === null) {
    label = 'Missing reading';
  } else {
    if (!Number.isSafeInteger(units) || units < 0) throw new Error('Use nonnegative whole units or a blank.');
    state = units < threshold ? 'low' : 'ready';
    if (state === 'low') {
      label = prior === 'low' ? 'Still low' : prior === 'unseen' ? 'First observed low' : 'Crossed below';
    } else {
      label = prior === 'low' ? 'Recovered' : 'At or above threshold';
    }
  }
  return {label, alert: state === 'low' && units !== '' && units !== null && prior !== 'low',
          next: {sequence, state, threshold}};
}

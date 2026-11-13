(function (root) {
  'use strict';
  const sample = {
    version: 1,
    session: {
      title: 'From order to confirmation',
      question: 'What happens after an order is submitted?',
      scope: 'Order handling; payment provider is outside the boundary. Hypothetical current behavior, not implementation evidence.',
      format: 'Process Modelling', behavior: 'current',
      participants: 'None — AI-generated workshop draft. Missing: order owner, payment specialist, support, and customers.',
      review: 'Draft — not validated. Success and decline illustrated; cancellation, retries, and missing responses remain open.'
    },
    columns: [
      {id: 'submit', label: '01 · Submit order'},
      {id: 'request', label: '02 · Request payment'},
      {id: 'resolve', label: '03 · Payment outcome'},
      {id: 'confirm', label: '04 · Confirm order'}
    ],
    lanes: [
      {id: 'customer', label: 'Customer & information'},
      {id: 'main', label: 'Main flow · payment succeeds'},
      {id: 'decline', label: 'Alternative · payment declined'},
      {id: 'questions', label: 'Open questions'}
    ],
    notes: [
      {id: 'A1', type: 'actor', title: 'Customer', lane: 'customer', column: 'submit', status: 'inferred', description: 'Initiates the order submission.'},
      {id: 'R1', type: 'information', title: 'Basket and price information', lane: 'customer', column: 'submit', status: 'inferred', description: 'Decision information; not necessarily a database view.'},
      {id: 'X1', type: 'external', title: 'Payment provider', lane: 'customer', column: 'resolve', status: 'inferred', description: 'Outside the order-handling boundary. Response timing and guarantees are unknown.'},
      {id: 'C1', type: 'command', title: 'Submit order', lane: 'main', column: 'submit', status: 'inferred', description: 'A request, not a guarantee of success. Input-check rejection is not yet modeled.'},
      {id: 'E1', type: 'event', title: 'Order submitted', lane: 'main', column: 'submit', status: 'inferred'},
      {id: 'P1', type: 'policy', title: 'Request payment for unpaid orders', lane: 'main', column: 'request', status: 'inferred', owner: 'Order process (hypothesis)', description: 'Whenever Order submitted occurs, if the order is unpaid, request payment.'},
      {id: 'C2', type: 'command', title: 'Request payment', lane: 'main', column: 'request', status: 'inferred'},
      {id: 'E2', type: 'event', title: 'Payment requested', lane: 'main', column: 'request', status: 'inferred', description: 'A request was accepted; this does not establish authorization.'},
      {id: 'E3', type: 'event', title: 'Payment authorized', lane: 'main', column: 'resolve', status: 'inferred'},
      {id: 'P2', type: 'policy', title: 'Confirm after authorization', lane: 'main', column: 'confirm', status: 'inferred', owner: 'Order process (hypothesis)', description: 'Whenever Payment authorized occurs, request confirmation if confirmation remains allowed.'},
      {id: 'C3', type: 'command', title: 'Confirm order', lane: 'main', column: 'confirm', status: 'inferred'},
      {id: 'E5', type: 'event', title: 'Order confirmed', lane: 'main', column: 'confirm', status: 'inferred'},
      {id: 'E4', type: 'event', title: 'Payment declined', lane: 'decline', column: 'resolve', status: 'inferred', description: 'Alternative to authorization. Must not silently lead to confirmation.'},
      {id: 'H1', type: 'hotspot', title: 'Authorization after cancellation?', lane: 'questions', column: 'confirm', status: 'unknown', owner: 'Order owner and payment specialist (proposed)', description: 'What prevents confirmation of a cancelled order, and when is a refund required?', evidence: 'Needed: cancellation and payment rules, concrete race-condition examples.'},
      {id: 'H2', type: 'hotspot', title: 'No response, or repeated response?', lane: 'questions', column: 'request', status: 'unknown', owner: 'Payment specialist (proposed)', description: 'How does waiting end? Who owns retries and recovery?', evidence: 'Needed: provider terms and operational incidents.'},
      {id: 'H3', type: 'hotspot', title: 'Can the customer retry?', lane: 'questions', column: 'resolve', status: 'unknown', owner: 'Support and product owners (proposed)', evidence: 'Needed: examples of customer recovery after decline.'}
    ],
    links: [
      {id: 'L1', from: 'A1', to: 'R1', label: 'reads'},
      {id: 'L2', from: 'A1', to: 'C1', label: 'requests'},
      {id: 'L3', from: 'C1', to: 'E1', label: 'produces', condition: 'Submission accepted'},
      {id: 'L4', from: 'E1', to: 'P1', label: 'triggers', condition: 'Order is unpaid'},
      {id: 'L5', from: 'P1', to: 'C2', label: 'requests'},
      {id: 'L6', from: 'C2', to: 'E2', label: 'produces', condition: 'Request accepted'},
      {id: 'L7', from: 'E2', to: 'E3', label: 'precedes', condition: 'Provider authorizes payment'},
      {id: 'L8', from: 'E2', to: 'E4', label: 'precedes', condition: 'Provider declines payment'},
      {id: 'L9', from: 'X1', to: 'E3', label: 'reports'},
      {id: 'L10', from: 'X1', to: 'E4', label: 'reports'},
      {id: 'L11', from: 'E3', to: 'P2', label: 'triggers'},
      {id: 'L12', from: 'P2', to: 'C3', label: 'requests', condition: 'Confirmation remains allowed'},
      {id: 'L13', from: 'C3', to: 'E5', label: 'produces', condition: 'Confirmation accepted'},
      {id: 'L14', from: 'H1', to: 'C3', label: 'questions'},
      {id: 'L15', from: 'H2', to: 'E2', label: 'questions'},
      {id: 'L16', from: 'H3', to: 'E4', label: 'questions'}
    ]
  };
  if (typeof module !== 'undefined' && module.exports) module.exports = sample;
  else root.EventStormingSample = sample;
})(typeof globalThis !== 'undefined' ? globalThis : this);

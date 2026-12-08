# EP-004 Quotation
Harness: `291-scm-module` · Priority: 2 · Status: open

## Goal
Request quotations and compare bids.

## Scope
- Request for quotation.
- Bid comparison.

## Out of scope
What belongs to another harness: it is reached only through the communication contract (rule 9).

## Stories
- [ ] `rfq` module.
- [ ] `bid-comparison` module.

## Source in EPC-291
procurement/rfq. Ported once, as in `docs/adr/0006-port-from-epc-291.md`.

## Acceptance
- Every story is done with tests; both languages are generated; no design value is hard-coded.
- Norm values are read from `knowledge/standards` and stay `pending review` until a person approves them.
- The example in `examples/` runs the whole pipeline for what this epic covers (rule 19).

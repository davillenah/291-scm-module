# EP-002 Bill of quantities
Harness: `291-scm-module` · Priority: 1 · Status: open

## Goal
Merge the lists of every discipline into one bill of quantities.

## Scope
- Intake of lists from the contract.
- Grouping and unit handling.
- Own item codes.

## Out of scope
What belongs to another harness: it is reached only through the communication contract (rule 9).

## Stories
- [x] `boq-intake` module (CHG-001 keeps what is open).
- [ ] `boq-merge` module.

## Source in EPC-291
procurement/boq. Ported once, as in `docs/adr/0006-port-from-epc-291.md`.

## Acceptance
- Every story is done with tests; both languages are generated; no design value is hard-coded.
- Norm values are read from `knowledge/standards` and stay `pending review` until a person approves them.
- The example in `examples/` runs the whole pipeline for what this epic covers (rule 19).

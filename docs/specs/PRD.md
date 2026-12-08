# Product requirements

## Purpose
Procurement engineering harness: produce procurement engineering calculation reports and data from validated project inputs, with traceable results.

## Users
A designer who owns the project data, and the licensed professional who reviews and signs.

## In scope
- Bills of quantities built from the envelopes of every discipline.
- Data sheets.
- Requests for quotation and bid comparison.
- Reports in Spanish or English, rebuilt from templates on every run, and numbered simulations with fictitious data.

## Out of scope
- Engineering design (each discipline harness).
- Contract management (`291-pm-module`).
- Approval of engineering.

## Requirements
1. A change in an earlier module propagates through the whole pipeline.
2. Templates hold no project data and are never written by code.
3. Offline runs are reproducible.
4. Nothing private is published to the repository.
5. No norm value is hard-coded: it is read from `knowledge/standards` and stays `pending review` until a person approves it.

## Epics
| ID | Epic | PRD |
|---|---|---|
| EP-001 | Foundation | `docs/specs/epics/EP-001-foundation.md` |
| EP-002 | Bill of quantities | `docs/specs/epics/EP-002-bill-of-quantities.md` |
| EP-003 | Data sheets | `docs/specs/epics/EP-003-data-sheets.md` |
| EP-004 | Quotation | `docs/specs/epics/EP-004-quotation.md` |
| EP-005 | Deliverables | `docs/specs/epics/EP-005-deliverables.md` |
| EP-006 | Contracts and integration | `docs/specs/epics/EP-006-contracts-and-integration.md` |

# Product backlog

Macro backlog: one line per epic. Each epic has its PRD with the stories; the stories enter the sprint backlog only when
the epic is started. `CHG` is a change left open by an earlier modification. Priority: 1 highest. Status: open,
in progress, blocked, done. No project data here.

Scope: procurement engineering harness. One discipline is finished before the next starts.

## Epics
| ID | Epic | Goal | PRD | Priority | Status |
|---|---|---|---|---|---|
| EP-001 | Foundation | Engine ready and the shared facts of every procurement study in one design basis, fed by standards data. | `docs/specs/epics/EP-001-foundation.md` | 1 | in progress |
| EP-002 | Bill of quantities | Merge the lists of every discipline into one bill of quantities. | `docs/specs/epics/EP-002-bill-of-quantities.md` | 1 | in progress |
| EP-003 | Data sheets | Issue data sheets from the equipment data. | `docs/specs/epics/EP-003-data-sheets.md` | 2 | open |
| EP-004 | Quotation | Request quotations and compare bids. | `docs/specs/epics/EP-004-quotation.md` | 2 | open |
| EP-005 | Deliverables | Issue the documents of the discipline in Spanish and English, rebuilt from templates on every run. | `docs/specs/epics/EP-005-deliverables.md` | 3 | open |
| EP-006 | Contracts and integration | Exchange data with the other harnesses only through the versioned communication contract. | `docs/specs/epics/EP-006-contracts-and-integration.md` | 2 | open |

## Changes
| ID | Change | Impact | Paths | Priority | Status |
|---|---|---|---|---|---|
| CHG-001 | `boq-intake` (SCM-CP-01) ported from EPC-291: cables grouped by specification with the declared allowance, one protective device per circuit, equipment lines of other disciplines, missing data as issues. Still open: circuits are declared by the project, not yet imported through the contract from the low-voltage harness; terminal blocks and enclosures of the old engine not ported; `boq-merge` of several disciplines. | First bill of quantities for the quotation epic. | `src/procurementharness/modules/boq_intake/` | 1 | in progress |
| CHG-002 | Fill the client's quotation sheet (chapters, items, units, quantities) from the bill of quantities, and flag sheet items with no design counterpart and design items missing from the sheet. On a real project the sheet asked for perforated trays, conduit and copper cables while the design has ladder trays and aluminium feeders, and its quantities were empty (found on a real project, error log of 2026-12-18) | quotation does not match the design | `src/procurementharness/modules/` (new module) | 1 | open |

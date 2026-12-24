---
name: record-decision
description: Record architecture or design decisions atomically in the repo's decision log (D-rows, ADRs, or docs/DECISIONS.md). Use whenever a non-trivial decision is made, confirmed, amended, or delegated.
---

# Record Decision

Follow [First Principles](../../principles/first-principles.md): every recorded decision names its cost, second-best alternative, and revisit trigger.

## Recording Threshold

- **Record** choices that are hard to reverse, involve a real trade-off, introduce a dependency/vendor, or constrain future work.
- **Skip** trivial, easily reversible local implementation details (naming, private helpers, routine refactors).

## Auto-Detect the Decision Store

Check in order and match the repository's existing format:

1. **D-row table** in `docs/ARCHITECTURE.md` (append the next `D<n>` row, update revision history, and cross-link any amended rows or tracker).
2. **ADRs** in `docs/adr/` (create the next `NNNN-kebab-title.md` file).
3. **Fallback** `docs/DECISIONS.md` (create a lightweight decision log if neither exists).

## Required fields

Every decided item must include:

- **Bold summary** of the decision.
- **Numbered details** stating concrete mechanics, boundaries, or invariants.
- **Revisit if...:** an explicit condition that invalidates the choice.
- **Cost:** what is traded away (complexity, latency, maintenance, or spend).
- **Second best:** the runner-up option and why it lost.
- **Status:** `Decided (<YYYY-MM-DD>)` or `Decided (<YYYY-MM-DD>, delegated; user may reopen)`.

## Procedure

1. Confirm the decision meets the threshold, gather all required fields (note any superseded ID if amending an earlier choice), and run `unslop` on the summary and trade-offs.
2. For a D-row table or an ADR folder, edit the files by hand in the repo's own format, check that the ID is the next free one, and go to step 4. The script writes only `###` sections and refuses a file that keeps its decisions in a table.
   For `docs/DECISIONS.md`, validate and preview the entry with [record_decision.py](scripts/record_decision.py) using `--dry-run`:
   ```bash
   python3 scripts/record_decision.py --file docs/DECISIONS.md \
     --id D12 --title "Short title" --summary "Core choice." \
     --details "1. Concrete detail." --cost "Trade-off." \
     --second-best "Runner-up (why it lost)." --revisit-if "Trigger." --dry-run
   ```
3. Run without `--dry-run` to write the entry.
4. Commit the decision atomically with a clear message before moving on.

## Guardrails

- Never record a decision with missing or placeholder **Second best** or **Revisit if...** fields.
- Never self-approve delegated decisions that expand scope, cost, security/privacy, or legal posture. Confirm those with the human first.

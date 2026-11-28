---
name: cerrah
description: Closed-loop surgical remediation ("cerrah", "düzelt", "onar", "bulguları uygula") pairing FP-check, invariant variant sweep, Watch-RED-Fail TDD, shift-left compiler/test gates, and blind expert re-audit.
---

# Closed-Loop Surgical Remediation (`/cerrah`)

Fix verified findings from `/denetle` (or user-reported bugs) without introducing regressions, skipping proof tests, or self-approving patches.

## Phase 0: Baseline & Priority Order
1. Record baseline revision (`git rev-parse HEAD` when inside a Git repo; never run destructive `git checkout`/`reset`).
2. Order findings strictly by risk: **`P0 Security / Crash` → `P1 Architecture / Perf` → `P2/P3 Simplification / UI`**.
3. Honor `principal-architect` protected seams (2+ adapters) and `security-auditor` tenant/isolation boundaries. Never touch unrelated files.

## Phase 1: False-Positive Check & Variant Sweep
1. **FP-Check First:** Before editing any line, trace the reported path to verify the defect is genuinely reachable and violates an invariant. Mark unconfirmed alarms `FALSE POSITIVE` with `file#Lx-Ly` evidence instead of patching phantom issues.
2. **Invariant & Variant Sweep:** For each confirmed defect (e.g., SQLi, raw-HTML sink, missing guard, broken relative asset path), search sibling files in the affected module via `.repo-map.md --find` or `Select-String` / `rg`. Fix the shared invariant cleanly and record every sibling as `fixed` or `deferred (out-of-scope)`.

## Phase 2: Adaptive Surgical Execution & Test Lock
- **Small Fix (1–2 files / `<40` lines):** Apply directly inline using targeted `edit_file` diffs.
- **Multi-Module Fix (3+ independent file clusters):** Stay coordinator and delegate non-overlapping file sets to isolated `invoke_subagent` (`TypeName: "self"`, using `Workspace: "share"` when parallel builds would clash) with explicit file ownership and findings.
- **Watch-RED-Fail TDD:** For behavioral bugs and security fixes, write the minimal failing regression test first and observe it fail before patching (skip only for pure CSS/copy edits without behavioral assertions).
- **Anti-Cheat Test Lock:** Never delete tests, add `@skip`, weaken existing assertions, or inject test-only production backdoors to force a green run.

## Phase 3: Shift-Left Deterministic Gate
Run deterministic checks **before** calling any auditor role (do not burn LLM review tokens on syntax or type errors):
- Compiler / type checker / linter (`go vet`, `tsc --noEmit`, `ruff` / `ty`, `cargo check`, etc.).
- Relevant scanners when touched (`audit_hardcoded.py --strict` for templates; `validate_skills.py` for skills).
- Focused regression tests + affected test suite (using anti-hang timeout flags per `quality-testing-review`).

## Phase 4: Blind Scoped Re-Audit & 3-Round Circuit Breaker
1. **No Self-Certification:** The writer never marks its own patch `ADDRESSED`.
2. **Scoped Re-Review:** Dispatch only the matching read-only `expert-roles` auditor (`security-auditor`, `principal-architect`, `perf-simplifier`, or `design-architect`) with **only** the open findings list, the fix diff (`git diff`), and test command outputs — instruct it to return binary **`ADDRESSED | NOT ADDRESSED`** per finding plus **`New Breakage in Fix Diff`**.
3. **Circuit Breaker (Max 3 Rounds):** If a finding remains `NOT ADDRESSED` after 3 targeted fix rounds, **stop patching**, leave no broken half-edits, and present the exact blocking tradeoff or architectural decision to the user.

## Phase 5: Seal & Surgical Report
1. Run the final verification suite after the last edit; if `.repo-map.md` exists, sync it once (`generate_repo_map.py`).
2. Present a compact closing table:
   `| Finding | Variants Checked | Proof Test / Gate | Blind Auditor Verdict |`
   followed by residual deferred items (if any).

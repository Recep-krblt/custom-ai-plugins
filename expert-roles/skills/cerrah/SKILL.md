---
name: cerrah
description: Closed-loop surgical remediation ("cerrah", "düzelt", "onar", "bulguları uygula") pairing FP-check, invariant variant sweep, Watch-RED-Fail TDD, shift-left compiler/test gates, and blind expert re-audit.
---

# Closed-Loop Surgical Remediation (`/cerrah`)

Fix verified findings from `/denetle` (or user-reported bugs) without introducing regressions, overfitted patches, scope drift, or self-approved claims.

## Phase 0: Baseline Revision & Test Snapshot
1. Record baseline revision (`git rev-parse HEAD` inside Git; never run destructive `git checkout`/`reset`) and record baseline test counts (**`suite_before`**: passed / failed / skipped) before touching code so pre-existing failures are never confused with new regressions.
2. Order findings strictly by risk: **`P0 Security / Crash` → `P1 Architecture / Perf` → `P2/P3 Simplification / UI`**.
3. Honor `principal-architect` protected seams (2+ adapters) and `security-auditor` tenant/isolation boundaries. Never touch unrelated files.

## Phase 1: False-Positive Check & Variant Sweep
1. **FP-Check First:** Trace reachability before editing any line. Mark unconfirmed alarms `FALSE POSITIVE` with `file#Lx-Ly` evidence instead of patching phantom issues.
2. **Invariant & Variant Sweep:** For each confirmed defect (e.g., SQLi, raw-HTML sink, missing guard, broken relative asset path), search sibling files in the affected module via `.repo-map.md --find` or `Select-String` / `rg`. Fix the shared invariant cleanly and record every sibling as `fixed` or `deferred (out-of-scope)`.

## Phase 2: Adaptive Surgical Execution & Anti-Overfitting Test Lock
- **Small Fix (1–2 files / `<40` lines):** Apply directly inline using targeted `edit_file` diffs.
- **Multi-Module Fix (3+ independent file clusters):** Stay coordinator and delegate non-overlapping file sets to isolated `invoke_subagent` (`TypeName: "self"`, using `Workspace: "share"` when parallel builds would clash) with explicit file ownership and findings.
- **Anti-Overfitting Watch-RED-Fail TDD:** For behavioral and security fixes, write regression tests *before* patching (skip only for pure CSS/copy edits without behavioral assertions) covering:
  - **Bug Reproduction Input:** Observed `baseline FAIL -> patch PASS`.
  - **Valid Control & Boundary/Empty Input:** Observed `baseline PASS -> patch PASS` (blocks plausible-but-overfitted patches that break legitimate behavior).
- **Anti-Cheat Test Lock:** Never delete tests, add `@skip`, weaken existing assertions, or inject test-only production backdoors to force a green run.
- **UI & Mobile Compatibility Guard:** Whenever a fix touches UI/template/CSS files (`.html`, `.tmpl`, `.gohtml`, `.css`, `.scss`, `.tsx`, `.jsx`, `.astro`, `.vue`, `.svelte`), preserve `375px` mobile layout integrity (zero horizontal overflow, responsive wrapping with `min-w-0`/`line-clamp`, accessible tap targets, and focus states) even when the original finding was non-UI (e.g., XSS or hardcoded cleanup).

## Phase 3: Shift-Left Gate, Mechanical Scope Guard & Strategy Shift
Run deterministic checks **before** calling any auditor role (do not burn LLM review tokens on syntax or type errors):
- Compiler / type checker / linter (`go vet`, `tsc --noEmit`, `ruff` / `ty`, `cargo check`, etc.).
- Relevant scanners when touched (`audit_hardcoded.py --strict` for templates; `validate_skills.py` for skills).
- When UI/template/CSS files changed and a local dev server is running, verify `375px` (mobile) and `1440px` (desktop) layout/overflow via DevTools or Playwright before calling the auditor.
- **Mechanical Scope Guard:** Run `git diff --name-only` after every round to confirm only approved target files were modified (revert or justify any accidental stray edit immediately).
- **Same-Error Strategy Shift:** If round `i` fails with the same error/diagnostic as round `i-1`, stop repeating the patch pattern — re-read callers and invariants and switch strategy before retrying.
- **Regression Check (`suite_after` vs `suite_before`):** Never accept a patch that fails a test that passed in `suite_before`.

## Phase 4: Blind Scoped Re-Audit & 3-Round Circuit Breaker
1. **No Self-Certification:** The writer never marks its own patch `ADDRESSED`.
2. **Scoped Re-Review:** Dispatch only the matching read-only `expert-roles` auditor (`security-auditor`, `principal-architect`, `perf-simplifier`, or `design-architect`) — and always include `design-architect` whenever the fix diff modifies UI/template/CSS files, even if the original finding was non-UI — with **only** the open findings list, the fix diff (`git diff`), and test command outputs; require binary **`ADDRESSED | NOT ADDRESSED`** per finding plus **`New Breakage in Fix Diff`**.
3. **Rollback-Safe Circuit Breaker (Max 3 Rounds):** If a finding remains `NOT ADDRESSED` after 3 targeted fix rounds, **stop patching**, never leave broken half-edits unattended, report exact `git diff` state, and ask the user whether to revert or change design direction.

## Phase 5: Honest Evidence Levels & Surgical Report
1. Run the final verification suite after the last edit; if `.repo-map.md` exists, sync it once (`generate_repo_map.py`).
2. Tag every item with its highest honest **`Evidence Level`** — **`runtime`** (bug repro + valid control executed), **`build`** (compiled/linted/static-checked only), or **`source`** (code/diff review only); never promote `build`/`source` claims to `runtime`:
   `| Finding | Variants Checked | Proof & Valid Control | Evidence Level | Blind Auditor Verdict |`
   followed by residual deferred items (if any).

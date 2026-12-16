---
name: cerrah
description: Closed-loop surgical remediation ("cerrah", "düzelt", "onar", "bulguları uygula") pairing FP-check, invariant variant sweep, Watch-RED-Fail TDD, shift-left compiler/test gates, and blind expert re-audit.
---

# Closed-Loop Surgical Remediation (`/cerrah`)

Fix verified findings from `/denetle` (or user-reported bugs) without introducing regressions, overfitted patches, scope drift, or self-approved claims.

## Conditional Tool & Guide Wiring (Zero Upfront Reads — Load Only If Triggered)
- **Repo-Map & Scoped Caller Lookup (when `.repo-map.md` exists; never generate unprompted on tiny/single-file projects):** `~/.gemini/config/skills/token-and-context-ops/scripts/generate_repo_map.py` and `~/.gemini/config/skills/token-and-context-ops/references/repo-map-guide.md`
- **Hang-Safe Test Execution (when running potentially blocking/looping repro tests):** `~/.gemini/config/skills/quality-testing-review/scripts/run_with_timeout.py`
- **Same-Error Strategy Shift (only when Round 2+ fails with a repeated error):** `~/.gemini/config/skills/quality-testing-review/references/root-cause-tracing.md` and `~/.gemini/config/skills/quality-testing-review/references/defense-in-depth.md`
- **Flaky Waits or Shared-State Test Pollution (`suite_after` regression in unrelated test):** `~/.gemini/config/skills/quality-testing-review/references/condition-based-waiting.md` and `~/.gemini/config/skills/quality-testing-review/scripts/find_polluter.py`
- **Headless Dual-Viewport Check (when UI files changed and no dev server is running):** `~/.gemini/config/skills/web-frontend-suite/scripts/with_server.py`

## Phase 0: Baseline Revision, Dirty-Tree Snapshot & Test Counts
1. Record baseline revision (`git rev-parse HEAD` inside Git; never run destructive `git checkout`/`reset`), pre-existing uncommitted files/state (**`dirty_before`** via `git status --porcelain`), and baseline test counts (**`suite_before`**: run the full unit suite when fast (`<=15s`), or the affected module/package test suite first when the full/E2E suite is heavy (`>15s`, reserving full suite for Phase 3/5)) before touching code so user WIP edits and pre-existing test failures are never confused with `/cerrah` changes.
2. Order findings strictly by risk: **`P0 Security / Crash` → `P1 Architecture / Perf` → `P2/P3 Simplification / UI`**.
3. Honor `principal-architect` protected seams (2+ adapters) and `security-auditor` tenant/isolation boundaries. Never touch unrelated files.

## Phase 1: Coordinate-First Fast-Path, FP-Check & Protected Variant Sweep
1. **Coordinate-First Fast-Path (Zero Blind Search):**
   - **`/denetle` Handoff (`file#Lx-Ly` already provided):** Do **NOT** run directory listings or repo-wide grep/search to rediscover targets. Open all cited `file#Lx-Ly` ranges directly in a single parallel `read_file` turn with a **`±25`-line buffer** to confirm current context and reachability. Fall back to `python "~/.gemini/config/skills/token-and-context-ops/scripts/generate_repo_map.py" . --find "<symbol>"` **only** if intermediate edits shifted lines away from `Lx-Ly` or an unverified upstream guard needs checking.
   - **Raw User Bug Report (no `file#Lx-Ly`):** Locate symbols via `.repo-map.md` (`--find` / `--callers`) first and trace reachability before editing any line; mark unconfirmed alarms `FALSE POSITIVE` with `file#Lx-Ly` evidence.
2. **Scoped Caller & Protected Variant Sweep:**
   - **Caller Trace (Shared Contracts Only):** Run `python "~/.gemini/config/skills/token-and-context-ops/scripts/generate_repo_map.py" . --callers "<symbol>" --depth 2` whenever changing a shared function's signature, return contract, or behavior (skip for purely internal/CSS/copy fixes).
   - **Protected Variant Sweep (`P0`/`P1` & Pattern Bugs Only):** For `P0`/`P1` security/data/auth defects and repeatable pattern bugs (SQLi, raw-HTML/XSS sink, missing guard, broken relative asset path), sweep sibling files **scoped to the affected module** (`--find "<sym>" --in <module_dir>` or path-scoped `Select-String`) and record siblings as `fixed` or `deferred (out-of-scope)`. Skip sibling sweeps on local `P2`/`P3` visual polish or single-spot simplifications.

## Phase 2: Adaptive Surgical Execution & Safety Guards
- **Small Fix (1–2 files / `<40` lines):** Apply directly inline using targeted `edit_file` diffs.
- **Multi-Module Fix (3+ independent file clusters):** Stay coordinator and delegate non-overlapping file sets to isolated `invoke_subagent` (`TypeName: "self"`, using `Workspace: "share"` when parallel builds would clash), passing exact `file#Lx-Ly` coordinates, enclosing symbol names, and target test file paths in every `Prompt` so workers jump directly without re-searching the repo.
- **Anti-Overfitting Watch-RED-Fail TDD:** For behavioral and security fixes, write regression tests *before* patching (skip only for pure CSS/copy edits without behavioral assertions; wrap hang-prone tests with `run_with_timeout.py`) covering:
  - **Bug Reproduction Input:** Observed `baseline FAIL -> patch PASS`.
  - **Valid Control & Boundary/Empty Input:** Observed `baseline PASS -> patch PASS` (blocks plausible-but-overfitted patches that break legitimate behavior).
- **Anti-Cheat Test Lock:** Never delete tests, add `@skip`, weaken existing assertions, or inject test-only production backdoors to force a green run.
- **Schema & Migration Guard:** Never rewrite already-committed database migrations in place (unless explicitly greenfield) or introduce data-dropping/table-locking DDL without an additive forward migration preserving existing rows.
- **UI & Mobile Compatibility Guard:** Whenever a fix touches UI/template/CSS files (`.html`, `.tmpl`, `.gohtml`, `.css`, `.scss`, `.tsx`, `.jsx`, `.astro`, `.vue`, `.svelte`), preserve `375px` mobile layout integrity (zero horizontal overflow, responsive wrapping with `min-w-0`/`line-clamp`, accessible tap targets, and focus states) even when the original finding was non-UI (e.g., XSS or hardcoded cleanup).

## Phase 3: Shift-Left Gate, Dirty-Safe Scope Guard & Strategy Shift
Run deterministic checks **before** calling any auditor role (do not burn LLM review tokens on syntax or type errors):
- Compiler / type checker / linter (`go vet`, `tsc --noEmit`, `ruff` / `ty`, `cargo check`, etc.).
- Relevant scanners when touched (`audit_hardcoded.py --strict` for templates; `validate_skills.py` for skills).
- When UI/template/CSS files changed, verify `375px` (mobile) and `1440px` (desktop) layout/overflow via active DevTools/Playwright (or `with_server.py` when stopped) before calling the auditor.
- **Dirty-Safe Mechanical Scope Guard:** Compare current modified files against `dirty_before` + approved target files; **never revert or clobber files that were already dirty in `dirty_before`**, and immediately undo only stray edits introduced by `/cerrah` outside scope.
- **Same-Error Strategy Shift:** If round `i` fails with the same error/diagnostic as round `i-1`, stop repeating the patch pattern — load `root-cause-tracing.md`, re-read `--callers --depth 2` invariants, and switch strategy before retrying.
- **Regression Check (`suite_after` vs `suite_before`):** Never accept a patch that fails a test that passed in `suite_before` (use `find_polluter.py` if shared-state test pollution is suspected).

## Phase 4: Batched Blind Re-Audit & 3-Round Circuit Breaker
1. **No Self-Certification:** The writer never marks its own patch `ADDRESSED`.
2. **Single-Wave Batched Re-Review:** Once Phase 3 passes, dispatch the matching `expert-roles` auditor(s) (`security-auditor`, `principal-architect`, `perf-simplifier`, and always `design-architect` whenever UI/template/CSS files were modified) **in a single parallel wave for the round** rather than per-finding — passing **only** the open findings list (with exact `file#Lx-Ly` and target test paths), `/cerrah`'s scoped fix diff (distinguished from `dirty_before`), and test command outputs in **Re-Audit Mode** (`ADDRESSED | NOT ADDRESSED` + `New Breakage in Fix Diff`).
3. **Rollback-Safe Circuit Breaker (Max 3 Rounds):** If a finding remains `NOT ADDRESSED` after 3 targeted fix rounds, **stop patching**, never leave broken half-edits unattended, report exact diff state preserving `dirty_before`, and ask the user whether to revert `/cerrah`'s hunks or change design direction.

## Phase 5: Honest Evidence Levels & Surgical Report
1. Run the final verification suite after the last edit; if `.repo-map.md` exists, sync it once (`python "~/.gemini/config/skills/token-and-context-ops/scripts/generate_repo_map.py" .`).
2. Tag every item with its highest honest **`Evidence Level`** — **`runtime`** (bug repro + valid control executed), **`build`** (compiled/linted/static-checked only), or **`source`** (code/diff review only); never promote `build`/`source` claims to `runtime`:
   `| Finding | Variants Checked | Proof & Valid Control | Evidence Level | Blind Auditor Verdict |`
   followed by residual deferred items (if any).

---
name: denetle
description: Adaptive multi-role audit dispatcher ("denetle", "uzman", "mimari", "dosya yapısı", "güvenlik", "hız", "tasarım", "tam") with scope scaling, FP calibration, conflict arbitration, and deduplicated reporting.
---

# Expert Roles Orchestrator & Arbiter (`/denetle`)

Route review requests to `expert-roles` subagents via `invoke_subagent`, scaling cost to diff size and filtering false positives before presenting results:

| User Intent / Keywords | Subagent (`TypeName`) | Focus |
| :--- | :--- | :--- |
| Architecture, directory layout, seams, DB schema (`mimari`, `dosya yapısı`, `klasör`, `şema`, `refactor`) | `principal-architect` | Deep modules, `audit_repo_layout.py` + `git mv` plans, static-to-dynamic decoupling, PostgreSQL/Go/Java/C++/Python |
| Security, auth, XSS/HTML sinks, diff risk (`güvenlik`, `açık`, `siber`, `diff`) | `security-auditor` | Auth/IDOR, `audit_hardcoded.py --strict`, sharp edges, C/C++ safety, blast-radius diffs + missing security test |
| Speed, N+1, cleanup, leaks (`hız`, `performans`, `sadeleştir`, `temizle`) | `perf-simplifier` | Chesterton's Fence simplification, SQL indexes, lock contention, memory/ML leaks + regression check |
| UI/UX, `DESIGN.md`, a11y, LCP (`tasarım`, `arayüz`, `UI`, `renk`, `mobil`) | `design-architect` | `DESIGN.md` contracts, `1440px`/`375px` layout resilience, WCAG/contrast/LCP (pair with live DevTools/`browser` when server runs) |
| Branch merge / PR readiness (`dal kapanış`, `PR öncesi`, `merge öncesi`) | `devops-git-cicd` gate + relevant roles | Run full test suite first (`git-workflows-and-recovery.md`); if green, run adaptive multi-role review |

## 1. Adaptive Scope Scaling & Pre-Flight Sharing (Token Discipline)
- **Pre-Flight Once, Share Context:** Before dispatching subagents, the coordinator runs `rtk git status` + `git diff --stat` (and checks whether `.repo-map.md` exists) **once**, then includes in every subagent `Prompt`: *(1) exact target files / diff range + `.repo-map.md` status, (2) 1-line repo & assumed workload context (single-user script vs. concurrent prod service), and (3) instruction not to re-run repo-wide status/diff scans outside scope.*
- **Focused Triage (`<50` changed lines across 1–2 files, without `"tam"` / `"hepsi"`):** Dispatch **only the 1–2 most relevant roles** matching the touched file types/risk (e.g., auth/API/CI edit -> `security-auditor`; SQL/loop/RSC edit -> `perf-simplifier`; CSS/JSX edit -> `design-architect`).
- **Full Parallel Review (`/denetle tam`, `"hepsi"`, 3+ files, or architectural/CMS migration):** Dispatch `principal-architect`, `security-auditor`, and `perf-simplifier` in parallel, adding `design-architect` whenever UI/template files (`.tsx`, `.jsx`, `.html`, `.tmpl`, `.gohtml`, `.css`, `.astro`, `.xaml`, `DESIGN.md`) are involved. If live localhost UI needs visual verification, capture/inspect via DevTools or `browser` subagent alongside `design-architect`.
- **Large Multi-Module Fan-Out (5+ independent packages):** Optionally read the built-in `run-workflow` skill to fan out structured JSON reviews per package and aggregate in Python.
- **Interactive Fallback:** If no target diff/path is clear, ask via `ask_question`: `1. Uygun olanlar (Otomatik Ölçekli)`, `2. Mimari & Dosya Yapısı`, `3. Güvenlik`, `4. Performans & Sadeleştirme`, `5. UI/UX Tasarım`.

## 2. Calibration, Conflict Arbitration & Synthesis (Coordinator Duty)
When aggregating findings from 1+ roles, **never dump uncalibrated noise or contradictory advice**:
1. **`P0`/`P1` Devil's Advocate Filter:** Before keeping any finding at `P0` or `P1`, verify all three checks:
   - *(a)* No upstream caller, middleware, framework escape, or type constraint already neutralizes it;
   - *(b)* Reachable under the real deployment/threat model (not dead code or trusted local-only config);
   - *(c)* Complete `file#Lx-Ly` source→sink chain observed in actual code.
   Demote unproven speculative remarks into a separate bottom **`Low-Confidence / Observations`** section instead of blocking priorities.
2. **Optional Adversarial Second Opinion:** On disputed high-stakes `CRITICAL / P0` auth, crypto, or breaking schema claims, optionally dispatch one fresh read-only subagent (`TypeName: "research"`) with **only** the finding claim and target code (zero prior discussion narrative) instructed strictly to *falsify* or confirm the exploit/defect path.
3. **Deduplicate & Arbitrate Contradictions:** Merge findings touching the same `file#Lx-Ly` (e.g., `[P0 | Security + Architecture]`) using strict precedence:
   `Security & Tenant Isolation > Correctness & Protected Seams (2+ adapters) > Performance & Code Brevity > Visual Polish`
   *(Drop any simplification or caching suggestion that `security-auditor` flags for data bleed or `principal-architect` marks as a required seam.)*
4. **Unified Output Structure (Noise-Capped):**
   - **Clean Fast Exit:** If zero `P0`–`P2` defects exist, report `CLEAN (0 P0–P2 issues)` with verified scope/tests instead of inventing nitpicks.
   - **Top 3 Surgical Actions:** Highest-impact, conflict-free fixes to execute first.
   - **Deduplicated Findings (`P0` → `P3`, max `15` items):** Rank by impact (if `>15` minor items exist, omit excess `P3` items and state omitted count in 1 line); each item includes `[P0..P3 | Role]`, `file#Lx-Ly`, rationale, minimal diff, and `Verification / Missing Test`.
   - **Low-Confidence / Observations:** Unproven theoretical items (omit if empty).
   - **Inspection Scope & Skipped Areas:** 1–2 lines stating exact files/viewports/tests and assumed workload verified.
   - **Next-Step Handoff:** When the user asks to apply fixes, invoke `/cerrah` — preserving exact `file#Lx-Ly` coordinates and target test paths so `/cerrah` enters its **Coordinate-First Fast-Path** without re-searching the codebase.

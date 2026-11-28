---
name: denetle
description: Adaptive multi-role audit dispatcher ("denetle", "uzman", "mimari", "dosya yapısı", "güvenlik", "hız", "tasarım", "tam") with scope scaling, conflict arbitration, and deduplicated reporting.
---

# Expert Roles Orchestrator & Arbiter (`/denetle`)

Route review requests to `expert-roles` subagents via `invoke_subagent`, scaling cost to diff size and resolving cross-role conflicts before presenting results:

| User Intent / Keywords | Subagent (`TypeName`) | Focus |
| :--- | :--- | :--- |
| Architecture, directory layout, seams, DB schema (`mimari`, `dosya yapısı`, `klasör`, `şema`, `refactor`) | `principal-architect` | Deep modules, `audit_repo_layout.py` + `git mv` plans, static-to-dynamic decoupling, PostgreSQL/Go/Java/C++/Python |
| Security, auth, XSS/HTML sinks, diff risk (`güvenlik`, `açık`, `siber`, `diff`) | `security-auditor` | Auth/IDOR, `audit_hardcoded.py --strict`, sharp edges, C/C++ safety, blast-radius diffs + missing security test |
| Speed, N+1, cleanup, leaks (`hız`, `performans`, `sadeleştir`, `temizle`) | `perf-simplifier` | Chesterton's Fence simplification, SQL indexes, lock contention, memory/ML leaks + regression check |
| UI/UX, `DESIGN.md`, a11y, LCP (`tasarım`, `arayüz`, `UI`, `renk`, `mobil`) | `design-architect` | `DESIGN.md` contracts, `1440px`/`375px` layout resilience, WCAG/contrast/LCP (pair with live DevTools/`browser` when server runs) |
| Branch merge / PR readiness (`dal kapanış`, `PR öncesi`, `merge öncesi`) | `devops-git-cicd` gate + relevant roles | Run full test suite first (`git-workflows-and-recovery.md`); if green, run adaptive multi-role review |

## 1. Adaptive Scope Scaling (Token Discipline)
- **Focused Triage (`<50` changed lines across 1–2 files, without `"tam"` / `"hepsi"`):** Dispatch **only the 1–2 most relevant roles** matching the touched file types/risk (e.g., auth/API edit -> `security-auditor`; SQL/loop edit -> `perf-simplifier`; CSS/JSX edit -> `design-architect`).
- **Full Parallel Review (`/denetle tam`, `"hepsi"`, 3+ files, or architectural/CMS migration):** Dispatch `principal-architect`, `security-auditor`, and `perf-simplifier` in parallel, adding `design-architect` whenever UI/template files (`.tsx`, `.jsx`, `.html`, `.tmpl`, `.gohtml`, `.css`, `.astro`, `.xaml`, `DESIGN.md`) are involved. If live localhost UI needs visual verification, capture/inspect via DevTools or `browser` subagent alongside `design-architect`.
- **Large Multi-Module Fan-Out (5+ independent packages):** Optionally read the built-in `run-workflow` skill to fan out structured JSON reviews per package and aggregate in Python.
- **Interactive Fallback:** If no target diff/path is clear, ask via `ask_question`: `1. Uygun olanlar (Otomatik Ölçekli)`, `2. Mimari & Dosya Yapısı`, `3. Güvenlik`, `4. Performans & Sadeleştirme`, `5. UI/UX Tasarım`.

## 2. Cross-Role Conflict Resolution & Synthesis (Coordinator Duty)
When combining outputs from 2+ roles, **never dump raw concatenated walls of text**:
1. **Deduplicate Overlapping Citations:** Merge findings touching the same `file#Lx-Ly` into one entry crediting each angle (e.g., `[P0 | Security + Architecture]`).
2. **Enforce Strict Precedence on Contradictions:**
   `Security & Tenant Isolation > Correctness & Protected Seams (2+ adapters) > Performance & Code Brevity > Visual Polish`
   *(Drop any simplification or caching suggestion that `security-auditor` flags for data bleed or `principal-architect` marks as a required seam.)*
3. **Unified Output Structure:**
   - **Top 3 Surgical Actions:** Highest-impact, conflict-free fixes to execute first.
   - **Deduplicated Findings (`P0` → `P3`):** Each with `file#Lx-Ly`, rationale, minimal diff, and `Missing Test / Verification` note.
   - **Inspection Scope & Skipped Areas:** 1–2 lines stating exact files/viewports/tests verified.
   - **Next-Step Handoff:** When the user asks to apply fixes, invoke `/cerrah` for FP-checked surgical patches, regression tests, and blind re-audit.

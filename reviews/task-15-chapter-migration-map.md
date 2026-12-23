# Task 15 — Chapter Migration Map (Release v2.0 11 Chapters → ADR 0004 12 Chapters)

- **Date:** 2026-12-23
- **Governing Decision:** [`decisions/0004-executive-first-12-chapter-architecture.md`](../decisions/0004-executive-first-12-chapter-architecture.md) *(Option A — Approved)*
- **Status:** **Migration Planning Blueprint Only** — *No physical chapter moves, renumbering, or full drafting of New Chapter 8 have been executed in Task 15.*

---

## 1. Master 11 → 12 Chapter Mapping Table

Every single legacy chapter (`Ch. 1–11`) is preserved and mapped explicitly below. Zero chapters are deleted or silently dropped.

| New Ch. (ADR 0004) | Target Part & Title | Class | Legacy Source (v2.0) | Physical Action in Task 16 | Legacy Evidence File *(Preserved — No Rename)* | Preserved Evidence IDs |
|---|---|---|---|---|---|---|
| **Ch. 1** | **Part I:** AI-IDSS Strategic North Star, Intelligent Advisory & Decision Framing | **CORE** | Legacy **Ch. 1** (`chapters/chapter-01/`) | Keep in place; update cross-refs & Stage 0/North Star framing | `research/evidence/chapter-01-evidence.md` | `E-CH01-01..06` (6) |
| **Ch. 2** | **Part I:** Epistemic Discipline, Evidence Quality & Practical Uncertainty | **CORE** | Legacy **Ch. 2** (`chapters/chapter-02/`) | Keep in place; update cross-refs | `research/evidence/chapter-02-evidence.md` | `E-CH02-01..08` (8) |
| **Ch. 3** | **Part II:** Strategic Intelligence, Macro-Micro Regimes & Foresight | **CORE** | Legacy **Ch. 5** (`chapters/chapter-05/`) | `git mv chapter-05 → chapter-03` *(via temp staging)* | `research/evidence/chapter-05-evidence.md` | `E-CH05-01..08` (8) |
| **Ch. 4** | **Part II:** Pre-Investment Intelligence: Sourcing, Diligence, Underwriting & Structuring | **CORE** | Legacy **Ch. 6** (`chapters/chapter-06/`) | `git mv chapter-06 → chapter-04` | `research/evidence/chapter-06-evidence.md` | `E-CH06-01..11` (11) |
| **Ch. 5** | **Part II:** Post-Investment Intelligence: Portfolio Telemetry, Value Creation, Restructuring & Exit | **CORE** | Legacy **Ch. 7** (`chapters/chapter-07/`) | `git mv chapter-07 → chapter-05` | `research/evidence/chapter-07-evidence.md` | `E-CH07-01..11` (11) |
| **Ch. 6** | **Part III:** Decision Intelligence, Executive Memos & Early Warning Systems | **CORE** | Legacy **Ch. 8** (`chapters/chapter-08/`) | `git mv chapter-08 → chapter-06` | `research/evidence/chapter-08-evidence.md` | `E-CH08-01..09` (9) |
| **Ch. 7** | **Part III:** Red-Teaming, Cognitive Bias & Regime-Shift Resilience | **CORE** | Legacy **Ch. 10** (`chapters/chapter-10/`) | `git mv chapter-10 → chapter-07` | `research/evidence/chapter-10-evidence.md` | `E-CH10-01..08` (8) |
| **Ch. 8** | **Part IV:** Translating Advisory Needs into Solution Briefs *(The W5H1 Framework)* | **CORE** *(NEW)* | **NEW** *(seeded from `foundation/ai-idss-strategic-north-star.md` §4)* | Create placeholder/brief in Task 16; draft full chapter + worksheet + Pocket Card 5 in Task 17 | **NEW (non-colliding):** `research/evidence/w5h1-solution-translation-evidence.md` | `E-W5H1-01..` *(TBD Task 17)* |
| **Ch. 9** | **Part IV:** Understanding AI-IDSS Capabilities & Architectural Boundaries | **ENABLER** | Legacy **Ch. 3** (`chapters/chapter-03/`) | `git mv chapter-03 → chapter-09`; trim engineering minutiae to Handover Index in Task 17 | `research/evidence/chapter-03-evidence.md` | `E-CH03-01..06` (6) |
| **Ch. 10** | **Part IV:** Knowledge, Evidence Management & Confidentiality Governance | **ENABLER** | Legacy **Ch. 4** (`chapters/chapter-04/`) | `git mv chapter-04 → chapter-10`; add Institutional Memory & link plumbing to Handover Index in Task 17 | `research/evidence/chapter-04-evidence.md` | `E-CH04-01..05` (5) |
| **Ch. 11** | **Part V:** Human Authority, HITL Gates & Decision Accountability | **CORE** | Legacy **Ch. 9** (`chapters/chapter-09/`) | `git mv chapter-09 → chapter-11` | `research/evidence/chapter-09-evidence.md` | `E-CH09-01..06` (6) |
| **Ch. 12** | **Part V:** The 90-Day Capability Rollout, Evaluation & Living Governance | **CORE** | Legacy **Ch. 11** (`chapters/chapter-11/`) | `git mv chapter-11 → chapter-12` | `research/evidence/chapter-11-evidence.md` | `E-CH11-01..04` (4) |

*Cross-Cutting Regulatory Log (Preserved Unchanged):* `research/evidence/regulatory-and-standards-landscape.md` (`E-REG-01..10`, 10 IDs) continues to back all chapters.

---

## 2. Collision-Safe `git mv` Execution Sequence *(For Task 16)*

Because Legacy Ch. 3–11 overlap numerically with Target Ch. 3–12, Task 16 must execute moves in **two atomic staging phases** so no directory collides and full Git history is preserved:

1. **Stage 1 (Move to temporary `_mig/` names):**
   - `chapter-03` → `_mig-09`, `chapter-04` → `_mig-10`, `chapter-05` → `_mig-03`, `chapter-06` → `_mig-04`, `chapter-07` → `_mig-05`, `chapter-08` → `_mig-06`, `chapter-09` → `_mig-11`, `chapter-10` → `_mig-07`, `chapter-11` → `_mig-12`.
2. **Stage 2 (Move `_mig-*` to final `chapter-03..12` names):**
   - `_mig-03` → `chapter-03`, `_mig-04` → `chapter-04`, `_mig-05` → `chapter-05`, `_mig-06` → `chapter-06`, `_mig-07` → `chapter-07`, `_mig-09` → `chapter-09`, `_mig-10` → `chapter-10`, `_mig-11` → `chapter-11`, `_mig-12` → `chapter-12`.
3. **Stage 3 (Create New `chapter-08/`):**
   - Add `chapters/chapter-08/brief.md` and `chapters/chapter-08/index.md` (brief/skeleton in Task 16 or full draft in Task 17 per scope).
4. **Stage 4 (Mirror to `docs/chapters/`):**
   - Sync exact canonical `chapters/chapter-01..12/` into `docs/chapters/chapter-01..12/`.

---

## 3. Verified Internal Reference, Evidence & VitePress Inventory

Automated PowerShell scan performed on `main` (`ceae0b2`) independently verified Task 14's **555** reference count and broke it down by repository scope:

| Repository Scope | Files Matched | Verified Reference Matches | Migration Action in Task 16 |
|---|---|---|---|
| `chapters/` (`chapter-01..11/index.md` & `brief.md`) | 22 | **322** | Remap all internal `Ch. X` / `Chapter X` / `/chapters/chapter-XX/` pointers using the §1 crosswalk; keep `/research/chapter-XX-evidence` links unchanged! |
| `playbook/` (`index.md` + 4 Pocket Cards) | 5 | **33** | Remap all chapter numbers in Quick-Routing Table and Card headers/backbones. |
| `foundation/` (`book-foundation.md`, `book-intake.md`, `architecture.md`) | 3 | **78** | Switch active chapter tables and retrieval links from v2.0 layout to migrated 12-chapter layout. |
| `research/evidence/` (`chapter-01..11-evidence.md`) | 11 | **70** | **DO NOT rename files or `E-CHxx-yy` IDs.** Add a concise 1-line `ADR 0004 Chapter Mapping` header note to each moved file so readers immediately see which new chapter it backs. |
| `docs/index.md` + `docs/.vitepress/config.mts` | 2 | **52** | Update VitePress homepage table and `/chapters/` sidebar (5 Parts / 12 Chapters); keep `/research/` sidebar pointing to preserved `chapter-01..11-evidence` filenames with clear labels. |
| **Subtotal — Task 14 Verified Scope** | **43** | **555** | **Exact match with Task 14's 555 count.** |
| `README.md`, `START-HERE.md`, `references/technical-reference-index.md` | 3 | **14** | Update chapter routing links in `START-HERE.md` and `README.md` (`11 Chapters` → `12 Chapters`). |
| `docs/` mirrors (`docs/chapters/`, `docs/playbook/`, `docs/foundation/`, `docs/research/`) | 41 | **503** | Updated automatically by syncing canonical files into `docs/` after Task 16 edits. |

### Evidence File Preservation Summary (Zero Mass Rename)
- **Total Legacy Evidence Files Preserved:** `12` (`chapter-01-evidence.md` through `chapter-11-evidence.md` + `regulatory-and-standards-landscape.md`).
- **Total Canonical Evidence IDs Preserved Unchanged:** `82` (`E-CH01`..`E-CH11`) + `10` (`E-REG-01..10`) = **92 verified IDs**, zero ID churn.
- **New Evidence File Planned (Task 17):** `research/evidence/w5h1-solution-translation-evidence.md` (non-colliding filename).

---

## 4. VitePress Navigation Migration Checklist (`docs/.vitepress/config.mts`)

When Task 16 executes, update these exact sections of `docs/.vitepress/config.mts`:
1. **`sidebar['/chapters/']`:** Reorder into the 5 approved ADR 0004 Parts:
   - *Part I — Strategic North Star, Mandate & Epistemic Discipline* (`Ch. 1`, `Ch. 2`)
   - *Part II — Strategic, Investment & Risk Intelligence* (`Ch. 3`, `Ch. 4`, `Ch. 5`)
   - *Part III — Intelligent Advisory & Decision Resilience* (`Ch. 6`, `Ch. 7`)
   - *Part IV — Translating Advisory Needs into Solutions (W5H1 & Technical Enablers)* (`Ch. 8`, `Ch. 9`, `Ch. 10`)
   - *Part V — Governance, Accountability & Capability Rollout* (`Ch. 11`, `Ch. 12`)
2. **`sidebar['/research/']`:** Keep all 11 existing `/research/chapter-01..11-evidence` URLs intact; annotate sidebar labels with their ADR 0004 chapter numbers (e.g., `Ch. 3 Evidence (Legacy Ch. 5 Log)`), and add `Ch. 8 (W5H1) Evidence` in Task 17.
3. **`sidebar['/playbook/']`:** Add `Pocket Card 5: W5H1 Solution Brief` in Task 17.
4. **`docs/index.md`:** Update the navigation table to reflect the 5 Parts / 12 Chapters once files are moved.

---

## 5. New Chapter 8 (W5H1) Blueprint Scope *(For Task 17 Drafting)*

- **Title:** *Chapter 8: Translating Advisory Needs into Solution Briefs (The W5H1 Framework)*
- **Class:** **CORE** (Opening chapter of Part IV)
- **Primary Question:** *How does an Investment Director or Strategy Advisor specify a required AI-IDSS capability and evaluate IT or vendor proposals without designing software code?*
- **Core Artifacts Owned:**
  1. **W5H1 Solution Translation Framework** (*What, Why, Who, Where, When, How*)
  2. **Three-Tier Requirement Separation** (*Business/Decision Requirements* vs. *Functional Solution Requirements* vs. *Technical Implementation Specifications*)
  3. **Worked Executive Example:** *Investment Early Warning Intelligence* (plus optional deal-diligence brief comparison)
  4. **Reusable Worksheet & Field Card:** `templates/w5h1-solution-brief.md` + `playbook/w5h1-solution-brief-card.md` (Pocket Card 5)
  5. **Handover Bridge:** Explicit handoff protocol linking approved W5H1 Solution Briefs to ENABLER Chapters 9–10 and HANDOVER specifications in `references/technical-reference-index.md`.

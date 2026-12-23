# Decision Record 0004 — Executive-First 12-Chapter Architecture (Option A)

- **Date:** 2026-12-23
- **Status:** **Accepted** *(Author approval of Option A from `reviews/task-14-book-architecture-decision-brief.md`)*
- **Scope:** Book Architecture, Chapter Sequencing (11 → 12 Chapters / 5 Parts), Canonical Ownership, W5H1 Solution Translation Integration, Legacy Evidence Mapping, and Technical Handover Preservation
- **Extends:** [ADR 0001](/decisions/0001-bootstrap-decisions), [ADR 0002](/decisions/0002-core-business-and-macro-micro-expansion), [ADR 0003](/decisions/0003-v2-academic-and-decision-science-deepening)
- **Migration Status:** **Approved for Planning (Task 15).** Physical chapter renumbering, `git mv` file moves, and full authoring of the new W5H1 chapter are deferred to **Task 16+** after Task 15 readiness review.

---

## 1. Context & Problem

Tasks 12–14 established the handbook's durable identity ([`foundation/ai-idss-strategic-north-star.md`](/foundation/ai-idss-strategic-north-star))—**AI-IDSS Strategy & Intelligence Advisor for the Investment Director**—and aligned the repository's public front door (`README.md`, `START-HERE.md`, `docs/index.md`) and technical handover boundary ([`references/technical-reference-index.md`](/references/technical-reference-index)).

However, the Release v2.0 11-chapter layout retained two structural misalignments:
1. **Technical-Before-Business Detour:** Part II (`Ch. 3: Anatomy of an AI-IDSS` and `Ch. 4: Data Governance, Signal Quality & Security`) sits immediately after Epistemic Discipline (`Ch. 2`) and *before* Core Business / Macro-Micro & Investment Mechanics (`Ch. 5–7`), forcing an Investment Director through technical stack details before encountering strategic intelligence, underwriting, portfolio monitoring, or decision memos.
2. **Missing Canonical Home for W5H1 Solution Translation:** Neither the 11 chapters nor the 4 Pocket Playbook cards yet contain a dedicated, reusable **W5H1 Solution Brief** chapter and worksheet separating *Business/Decision Requirements*, *Functional Solution Requirements*, and *Technical Implementation Specifications*.

---

## 2. Decision

Adopt **Option A — Executive-First 12-Chapter / 5-Part Architecture** from `reviews/task-14-book-architecture-decision-brief.md`, governed by the following binding author directives:

1. **5 Parts / 12 Chapters (Executive-First Sequencing):**
   - **Part I — Strategic North Star, Mandate & Epistemic Discipline:** New Ch. 1 (from Legacy Ch. 1), New Ch. 2 (from Legacy Ch. 2) — *CORE*
   - **Part II — Strategic, Investment & Risk Intelligence (Core Business First):** New Ch. 3 (from Legacy Ch. 5), New Ch. 4 (from Legacy Ch. 6), New Ch. 5 (from Legacy Ch. 7) — *CORE*
   - **Part III — Intelligent Advisory & Decision Resilience:** New Ch. 6 (from Legacy Ch. 8), New Ch. 7 (from Legacy Ch. 10) — *CORE*
   - **Part IV — Translating Advisory Needs into Solutions (W5H1 & Technical Enablers):** **New Ch. 8 (NEW CORE: Translating Advisory Needs into Solution Briefs — The W5H1 Framework)**, New Ch. 9 (from Legacy Ch. 3 — *ENABLER*), New Ch. 10 (from Legacy Ch. 4 — *ENABLER*)
   - **Part V — Governance, Accountability & Capability Rollout:** New Ch. 11 (from Legacy Ch. 9 — *CORE*), New Ch. 12 (from Legacy Ch. 11 — *CORE*)
2. **W5H1 as a Dedicated CORE Chapter + Reusable Worksheet:** New Chapter 8 owns the W5H1 Solution Translation Framework and 3-tier requirement separation (*Business/Decision*, *Functional*, *Technical*), paired with a reusable worksheet (`templates/w5h1-solution-brief.md`) and **Executive Pocket Playbook Card 5**.
3. **Technical Material Strictly as ENABLER / HANDOVER:** New Chapters 9–10 remain conceptual executive **ENABLERs** for evaluating IT/vendor proposals and governing data/confidentiality. Low-level software-engineering minutiae (e.g., BM25, CDC/webhooks, Vec2Text, typed JSON orchestrator schemas) are summarized at the executive level and linked to [`references/technical-reference-index.md`](/references/technical-reference-index) rather than deleted.
4. **Full Preservation of Task 10, Task 11 & v2.1 Artifacts:** Zero deletion, rollback, or alteration of useful technical handover content in `reviews/v2.1-*.md`. All remain preserved as **Supporting Technical Reference / IT-Vendor Handover — Not Primary Executive Book Content**.
5. **Preserve Legacy Evidence Filenames (Mapping, No Mass Rename):** All existing evidence files (`research/evidence/chapter-01-evidence.md` through `chapter-11-evidence.md` and `regulatory-and-standards-landscape.md`) and all 82 canonical `E-CHxx-yy` + 10 `E-REG-xx` IDs **keep their exact existing filenames and IDs**. An explicit Legacy-to-Target mapping table (documented in `reviews/task-15-chapter-migration-map.md`) maps each new chapter to its preserved evidence file; New Chapter 8 (W5H1) will receive a non-colliding evidence file (`research/evidence/w5h1-solution-translation-evidence.md`).
6. **Target Audience Locked:** Written primarily for the **Investment Director** and **AI-IDSS Strategy & Intelligence Advisor**, not software programmers.

---

## 3. Rationale

- **Executive Learning Flow:** Investment Directors read *Strategic North Star & Truth Discipline → Macro-Micro Foresight & Investment Intelligence → Decision Memos & Red-Teaming → W5H1 Solution Commissioning & Conceptual Enablers → Human Governance & 90-Day Rollout*.
- **Zero Evidence Breakage:** Preserving legacy `research/evidence/chapter-01..11-evidence.md` filenames and `E-CHxx-yy` IDs eliminates 70+ evidence-log rename hazards while maintaining full provenance traceability.
- **High Content Preservation (~85–90%):** Existing Release v2.0 chapters transfer via disciplined `git mv` re-sequencing without indiscriminate rewriting.

---

## 4. Trade-Offs & Accepted Risks

- **One-Time Cross-Reference Migration:** Moving 9 chapters requires updating ~555 canonical cross-references (plus `docs/` mirrors and `docs/.vitepress/config.mts`), executed systematically in Task 16.
- **Legacy URL Shifts:** VitePress chapter URLs for moved chapters will shift when Task 16 executes; this ADR and `reviews/task-15-chapter-migration-map.md` provide the permanent old→new crosswalk.
- **Evidence Filename Asymmetry:** Legacy filenames (e.g., `chapter-05-evidence.md` backing New Ch. 3) will differ numerically from new chapter numbers; mitigated by explicit mapping headers and the master migration map.

---

## 5. Consequences & Execution Phasing

1. **Task 15 (Current — Planning & Alignment Only):** Formalize this ADR, align `foundation/architecture.md` and `foundation/book-foundation.md`, publish `reviews/task-15-chapter-migration-map.md` and `reviews/task-15-architecture-decision-and-migration-readiness.md`. **No physical chapter moves yet.**
2. **Task 16 (Next — Structural Migration):** Execute `git mv` chapter re-sequencing, update all verified cross-references and VitePress navigation, preserve legacy evidence filenames via mapping headers, and verify `npm run docs:build` = 0 errors.
3. **Task 17 (Following — W5H1 Authoring & Enabler Rebalancing):** Draft New Chapter 8 (W5H1), `templates/w5h1-solution-brief.md`, Pocket Card 5, and `research/evidence/w5h1-solution-translation-evidence.md`, plus targeted de-jargoning of New Ch. 9–10 and P3 precision cleanup.

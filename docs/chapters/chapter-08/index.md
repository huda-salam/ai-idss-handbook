# Chapter 8: Translating Advisory Needs into Solution Briefs (The W5H1 Framework)

> **Part IV — Translating Advisory Needs into Solutions (W5H1 & Technical Enablers)**  
> **Content Class:** **CORE** *(Canonical Chapter established by [ADR 0004](/decisions/0004-executive-first-12-chapter-architecture))*  
> **Primary Question:** *How does an Investment Director or Strategy Advisor specify a required AI-IDSS capability and evaluate IT or vendor proposals without designing software code?*  
> **Status:** **Task 16 Structural Skeleton Only** — Full chapter authoring, worked examples, reusable worksheet (`templates/w5h1-solution-brief.md`), Pocket Card 5, and primary-source evidence log (`research/evidence/w5h1-solution-translation-evidence.md`) are scheduled for **Task 17**. For the adopted W5H1 baseline and worked Early Warning Intelligence example available today, see [Strategic North Star §4](/foundation/ai-idss-strategic-north-star#_4-w5h1-as-the-solution-translation-framework).

---

## Executive Snapshot *(Skeleton — To Be Expanded in Task 17)*

An Investment Director or Strategy Advisor should never have to specify programming languages, vector databases, or API schemas to commission an AI-IDSS capability—nor should they hand IT or an external vendor a vague request that produces a generic chatbot disconnected from Investment Committee reality.

This chapter is the canonical home of the **W5H1 Solution Translation Framework** (*What, Why, Who, Where, When, How*) and the **Three-Tier Requirement Separation** (*Business/Decision Requirements*, *Functional Solution Requirements*, and *Technical Implementation Specifications*). It bridges Parts I–III (*what intelligence and advisory judgment the firm needs*) into Chapters 9–10 (*how executives evaluate conceptual technical and data-governance proposals*) and the separate IT/vendor handover specifications indexed in [`references/technical-reference-index.md`](/references/technical-reference-index).

---

## Planned Chapter Architecture *(Reserved for Task 17 Authoring)*

### 1. Why the Business–Technology Translation Gap Breaks AI-IDSS Initiatives
- *[Task 17]* Failure modes of vague AI procurement ("build us an AI investment tool") vs. executive technical micromanagement.
- *[Task 17]* Governing principle: *Define, evaluate, and govern the solution — never code the solution.*

### 2. The Three-Tier Requirement Separation
- *[Task 17]* Clear ownership boundaries across:
  1. **Tier 1 — Business / Decision Requirements** *(Owned by Investment Director & Strategy Advisor)*
  2. **Tier 2 — Functional Solution Requirements** *(Co-authored via W5H1 Solution Brief with Risk/Legal & IT Business Analysts)*
  3. **Tier 3 — Technical Implementation Specifications** *(Owned by IT Departments, External Vendors & AI Solution Providers)*

### 3. The W5H1 Solution Translation Framework
- *[Task 17]* Full executive protocol for each technology-neutral element—**WHAT**, **WHY**, **WHO**, **WHERE**, **WHEN**, and **HOW**—including explicit *must-specify* vs. *must-not-specify* boundaries.
- *[Interim Reference]* Current adopted specification lives in [Strategic North Star §4.2–4.3](/foundation/ai-idss-strategic-north-star#_4-w5h1-as-the-solution-translation-framework).

### 4. Worked Executive Examples
- *[Task 17]* End-to-end worked example: **Investment Early Warning Intelligence (`SB-EWI-001`)** (seeded from [Strategic North Star §4.4](/foundation/ai-idss-strategic-north-star#_4-4-practical-worked-example-w5h1-solution-brief-investment-early-warning-intelligence)).
- *[Task 17]* Comparative deal-diligence / pre-investment underwriting W5H1 Solution Brief example.

### 5. Proposal Evaluation, Acceptance Criteria & Handover Protocol
- *[Task 17]* How to evaluate IT or vendor proposals against W5H1 requirements before committing budget.
- *[Task 17]* Handoff protocol connecting a signed W5H1 Solution Brief to ENABLER checks ([Ch. 9](/chapters/chapter-09/) & [Ch. 10](/chapters/chapter-10/)) and HANDOVER technical specs ([Technical Reference Index](/references/technical-reference-index)).

### 6. Reusable Artifacts *(Scheduled for Task 17)*
- Reusable Worksheet: `templates/w5h1-solution-brief.md` *(TBD Task 17)*
- Executive Pocket Playbook: **Card 5 — W5H1 Solution Brief Field Card** *(TBD Task 17)*

---

## Evidence Boundaries & Cross-References

- **Planned Evidence Log (Non-Colliding):** `research/evidence/w5h1-solution-translation-evidence.md` (`E-W5H1-01..`, to be authored and verified in Task 17; zero collision with preserved legacy logs `chapter-01-evidence.md` through `chapter-11-evidence.md`).
- **Governing Strategic Anchor:** [AI-IDSS Strategic North Star §4](/foundation/ai-idss-strategic-north-star) | [ADR 0004](/decisions/0004-executive-first-12-chapter-architecture)
- **Upstream CORE Dependencies:** [Chapter 1](/chapters/chapter-01/) (Decision Framing) · [Chapter 2](/chapters/chapter-02/) (Epistemic Discipline) · [Chapters 3–5](/chapters/chapter-03/) (Strategic & Investment Intelligence) · [Chapter 6](/chapters/chapter-06/) (Decision Memos & EWS) · [Chapter 7](/chapters/chapter-07/) (Red-Teaming)
- **Downstream ENABLER & Governance Bridges:** [Chapter 9](/chapters/chapter-09/) (AI-IDSS Capabilities & Architectural Boundaries — *ENABLER*) · [Chapter 10](/chapters/chapter-10/) (Knowledge, Evidence & Confidentiality Governance — *ENABLER*) · [Chapter 11](/chapters/chapter-11/) (Human Authority & HITL Gates) · [Chapter 12](/chapters/chapter-12/) (90-Day Capability Rollout)
- **IT / Vendor Handover Reference:** [Technical Reference & IT-Vendor Handover Index](/references/technical-reference-index)

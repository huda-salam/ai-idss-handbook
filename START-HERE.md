# START HERE — AI-IDSS Handbook Navigation Guide

Welcome to the **AI-IDSS Handbook** (*AI-IDSS Strategy & Intelligence Advisor for the Investment Director*).

This guide routes you directly to the right starting point based on your role and immediate need. For the book's governing strategic identity and scope, read [`foundation/ai-idss-strategic-north-star.md`](foundation/ai-idss-strategic-north-star.md).

> **Architecture & Release Note:** The canonical repository uses the approved **[ADR 0004](decisions/0004-executive-first-12-chapter-architecture.md) Executive-First 12-Chapter / 5-Part Architecture** *(Chapter 8 W5H1, reusable template, and Pocket Card 5 authored in Task 17)*. The latest formally cut release record remains **[Release v2.0](releases/release-v2.0.md)** *(11-chapter baseline)*.

---

## 1. If You Want to Understand What AI-IDSS Is

Start here if you are new to AI-Enabled Intelligent Decision Support Systems and want to understand how AI-IDSS differs from ordinary chatbots, BI dashboards, reporting tools, and conventional DSS:

1. **Strategic Overview (10 min):** [`foundation/ai-idss-strategic-north-star.md`](foundation/ai-idss-strategic-north-star.md) (§1 Strategic Identity & §2 Seven Capability Domains)
2. **Foundational Chapters:**
   - [Chapter 1: The Advisor Mandate & Investment Decision Architecture](chapters/chapter-01/index.md) — Taxonomy, 6-Stage Decision Lifecycle, and human authority boundaries
   - [Chapter 2: Epistemic Discipline, Probabilistic Reasoning & Evidence Boundaries](chapters/chapter-02/index.md) — Separating facts, assumptions, inferences, and unknowns

---

## 2. If You Are an Investment Director or IC Member

Start here if you need fast executive synthesis, clear decision framing, anti-advocacy option comparison, and governance guardrails without technical jargon:

1. **Immediate Boardroom Tools (2–4 min per card):** [Executive Pocket Playbook (5 Field Cards)](playbook/index.md)
   - [Pocket Card 1: IC & Due Diligence Question Bank](playbook/ic-question-bank.md)
   - [Pocket Card 2: 1-Page Executive Brief Template](playbook/one-page-executive-brief.md)
   - [Pocket Card 4: Strategic Framing, VoI & Bayesian Calibration](playbook/framing-voi-bayesian-card.md)
2. **High-Leverage Executive Chapters:**
   - [Chapter 6: Decision Memos & Early Warning Systems](chapters/chapter-06/index.md) — Pull-mode decision memos and push-mode early warning discipline
   - [Chapter 7: Red-Teaming, Failure Modes & Cognitive Bias](chapters/chapter-07/index.md) — Premortems, regime shifts, and bias defenses
   - [Chapter 11: Human-in-the-Loop & Decision Accountability](chapters/chapter-11/index.md) — Non-transferable human ownership (`A`), RACI, overrides, and Decision Records
3. **Commissioning & Controlled Pilot Execution:** Read [Chapter 8: Translating Advisory Needs into Solution Briefs (W5H1)](chapters/chapter-08/index.md), use the reusable [W5H1 Solution Brief Template](templates/w5h1-solution-brief.md) and [Pocket Card 5](playbook/w5h1-solution-brief-card.md), and govern your first field test using the [Controlled Pilot Guide (60-Day Field-Test Design)](pilot/controlled-pilot-guide.md).

---

## 3. If You Are a Strategy & Intelligence Advisor

Start here if you act as the strategic and epistemic bridge between Regional Leadership / Investment Committees and Analysts, Risk, Legal, or IT teams:

1. **Master the Core Advisory & Economic Spine:**
   - **Part I — Framing & Truth Discipline:** [Chapter 1](chapters/chapter-01/index.md) & [Chapter 2](chapters/chapter-02/index.md)
   - **Part II — Strategic & Investment Intelligence (Core Business First):** [Chapter 3 (Country Macro & Sector Micro)](chapters/chapter-03/index.md) → [Chapter 4 (Pre-Investment Underwriting)](chapters/chapter-04/index.md) → [Chapter 5 (Post-Investment Portfolio, Restructuring & Exit)](chapters/chapter-05/index.md)
   - **Part III — Intelligent Advisory & Resilience:** [Chapter 6 (Memos & EWS)](chapters/chapter-06/index.md) → [Chapter 7 (Red-Teaming & Bias)](chapters/chapter-07/index.md)
   - **Part V — Governance & Rollout:** [Chapter 11 (HITL & Accountability)](chapters/chapter-11/index.md) → [Chapter 12 (90-Day Roadmap & Evaluation)](chapters/chapter-12/index.md)
2. **Translate Needs into Solution Briefs & Evaluate Technical Proposals (Part IV):**
   - [Chapter 8: Translating Advisory Needs into Solution Briefs — The W5H1 Framework](chapters/chapter-08/index.md) *(paired with [W5H1 Template](templates/w5h1-solution-brief.md) & [Pocket Card 5](playbook/w5h1-solution-brief-card.md))*
   - [Chapter 9: Anatomy of an AI-IDSS *(ENABLER)*](chapters/chapter-09/index.md) — 10-Question Technical Architecture Audit
   - [Chapter 10: Data Governance, Signal Quality & Security *(ENABLER)*](chapters/chapter-10/index.md) — 8-Point Data Readiness Checklist
3. **Daily Field Tools & Controlled Pilot:** Keep [Executive Pocket Playbook (5 Field Cards)](playbook/index.md) (including [Pocket Card 3: Anti-Hallucination Prompting Cheatsheet](playbook/anti-hallucination-prompt-cheatsheet.md)) on hand before every committee session, and use the [Controlled Pilot Guide](pilot/controlled-pilot-guide.md) to run a bounded Gate Tier 2 pilot aligned to Chapter 12.

---

## 4. If You Are an IT Department, Vendor, or AI Solution Provider

This handbook is written primarily for executive decision-makers, **not** as a software implementation manual. However, when the Investment Director or Strategy Advisor commissions a tool via a **W5H1 Solution Brief**, supporting technical handover and acceptance references are indexed cleanly outside the primary book narrative:

- **Start Here:** [`references/technical-reference-index.md`](references/technical-reference-index.md) — **Supporting Technical Reference / IT-Vendor Handover Index**
- **Conceptual Alignment (ENABLER):** Read [Chapter 9](chapters/chapter-09/index.md) (3-layer separation & zero-LLM-arithmetic boundary), [Chapter 10](chapters/chapter-10/index.md) (4-tier confidentiality & pre-retrieval access control), and [Chapter 11](chapters/chapter-11/index.md) (HITL gates & Decision Records) so technical proposals match executive governance expectations.
- **Important Boundary:** All firm-specific policies, thresholds, SLAs, legal clearances, and NDA permissions (`OD-01`–`OD-07`) require explicit sponsor and legal sign-off before technical implementation.

---

## 5. If You Are a Contributor, Researcher, or Editor

This repository operates on **Book OS** editorial, epistemic, and quality-gate standards (`core/`, `workflow/`, `templates/`):

1. **Read the Strategic & Editorial Anchors First:**
   - [`foundation/ai-idss-strategic-north-star.md`](foundation/ai-idss-strategic-north-star.md) — Identity, 7 capability domains, W5H1, and `CORE / ENABLER / HANDOVER` rules
   - [`foundation/book-foundation.md`](foundation/book-foundation.md) & [`foundation/architecture.md`](foundation/architecture.md) — Canonical ownership and terminology
   - [`decisions/0004-executive-first-12-chapter-architecture.md`](decisions/0004-executive-first-12-chapter-architecture.md) & [`reviews/task-15-chapter-migration-map.md`](reviews/task-15-chapter-migration-map.md) — Approved ADR 0004 12-chapter architecture and legacy-to-target crosswalk *(structurally migrated in Task 16; Ch. 8 W5H1 authored in Task 17)*
2. **Follow Repository & Evidence Workflows:**
   - [`workflow/repository-contribution-guide.md`](workflow/repository-contribution-guide.md)
   - [`workflow/research-and-evidence.md`](workflow/research-and-evidence.md)
   - [`workflow/ai-quality-assurance.md`](workflow/ai-quality-assurance.md)
   - [`core/principles.md`](core/principles.md) & [`core/epistemic-model.md`](core/epistemic-model.md)
3. **Preserved Book OS Authoring References:**
   - Generic Book OS operating instructions are preserved for reference in [`workflow/book-os-usage-guide.md`](workflow/book-os-usage-guide.md) and [`workflow/book-os-quickstart.md`](workflow/book-os-quickstart.md).

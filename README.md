# AI-IDSS Handbook

**AI-IDSS Strategy & Intelligence Advisor for the Investment Director**

> **Current Recorded Release:** [Release v2.0](releases/release-v2.0.md) *(originally published as 11 Chapters / 5 Parts + 4-Card Executive Pocket Playbook; English-only canonical edition; Asia Regional & International governance scope)*  
> **Active Canonical Architecture ([ADR 0004](decisions/0004-executive-first-12-chapter-architecture.md)):** **Executive-First 12 Chapters / 5 Parts + 5-Card Executive Pocket Playbook** *(structural migration completed in Task 16; [Chapter 8 (W5H1)](chapters/chapter-08/index.md), [W5H1 Template](templates/w5h1-solution-brief.md), and [Pocket Card 5](playbook/w5h1-solution-brief-card.md) authored in Task 17; next formal release cut pending)*  
> **Strategic Compass:** [AI-IDSS Strategic North Star](foundation/ai-idss-strategic-north-star.md)

---

## 1. Book Identity & Purpose

This handbook is an **executive intelligence, decision-support, and governance guide** for investment organizations operating under high capital stakes and uncertainty.

Its primary purpose is to help an **Investment Director** and their **AI-IDSS Strategy & Intelligence Advisor** strengthen strategic investment judgment—defining what intelligence is needed, evaluating alternatives and consequences, producing unbiased **Intelligent Advisory**, translating decision needs into clear **W5H1 Solution Briefs**, and governing AI-enabled capabilities under unambiguous human authority.

**What this book is NOT:** It is **not** a software engineering handbook. It does not teach readers how to write code, design databases, build APIs, or train AI models. When software tools must be built, technical implementation belongs to the IT department, external vendors, or AI solution providers.

> **Governing Principle:** *Teach the reader how to define, evaluate, and govern the solution — not how to code the solution.*

---

## 2. Audience

- **Primary Audience:**
  1. **Investment Director** *(Regional Directors, Investment Committee Chairs, Senior Capital Allocators)*
  2. **AI-IDSS Strategy & Intelligence Advisor** *(Special Assistant / Strategic Advisory Lead)*
  3. **Investment Decision-Makers** *(IC Members, Portfolio Heads, Deal Principals)*
- **Supporting Audience** *(collaborating with the Primary Audience via shared vocabulary and W5H1 Solution Briefs)*:
  - Investment Analysts
  - Risk & Compliance Professionals *(including Legal Counsel)*
  - IT Departments
  - External Technology Vendors & AI Solution Providers

---

## 3. Reader Outcomes

After studying this handbook, readers will be able to:

1. **Frame strategic investment decisions** with explicit objectives, hard constraints, and priority intelligence needs before commissioning analysis or tools.
2. **Enforce epistemic and evidence discipline**—separating *Fact*, *Assumption*, *Evidence*, *Inference*, *Interpretation*, *Judgment*, *Recommendation*, and *Unknown*—so fluent AI prose never masquerades as certainty.
3. **Connect economic reality to investment judgment** across country macroeconomics, sector pricing power, pre-investment underwriting, and post-investment portfolio/exit management.
4. **Evaluate alternatives and consequences rigorously** without false scoring precision, stress-testing theses against regime shifts, cognitive bias, and structured red-team premortems.
5. **Deliver high-signal Intelligent Advisory** via 1–2 page Decision Memos and calibrated Early Warning Systems that avoid alert fatigue.
6. **Translate intelligence needs into W5H1 Solution Briefs**—distinguishing *Business/Decision Requirements*, *Functional Solution Requirements*, and *Technical Implementation Specifications*—to commission and evaluate IT or vendor solutions without designing code.
7. **Govern AI-enabled advisory safely** through non-transferable human accountability (`A`), meaningful Human-in-the-Loop (HITL) gates, auditable Decision Records, and outcome-based evaluation.

---

## 4. Seven Capability Domains

The handbook organizes AI-IDSS knowledge around seven complementary capability domains grouped into three functional tiers (detailed in [Strategic North Star §2](foundation/ai-idss-strategic-north-star.md)):

| Tier | Capability Domains | Primary Executive Focus |
|---|---|---|
| **Executive Interface** | **5. Intelligent Advisory** | Decision Memos, Crisis Flash Alerts, IC Challenge, and **W5H1 Solution Briefs** |
| **Core Intelligence & Judgment** | **1. Strategic Intelligence**<br>**2. Investment Intelligence**<br>**3. Decision Intelligence**<br>**4. Risk Intelligence & Foresight** | Macro/sector/regulatory signals; pre- & post-investment economics; framing, options & info-gap triage; scenarios, EWS, contagion & red-teaming |
| **Foundational Discipline & Memory** | **6. Knowledge & Evidence Management**<br>**7. Governance, Accountability & Human Oversight** | Epistemic verification, confidentiality & institutional memory; human decision rights (RACI), HITL gates, overrides & outcome governance |

---

## 5. Content Boundaries: CORE / ENABLER / HANDOVER

To keep the primary narrative focused on executive judgment rather than software plumbing, all repository material is classified into four tiers:

- **A. CORE** — Essential AI-IDSS and Intelligent Advisory knowledge *(Primary Book Narrative & Pocket Playbook)*.
- **B. ENABLER** — Conceptual technology, AI capability, and data-governance knowledge needed to evaluate proposals and manage risk *(Supporting Narrative inside the Handbook)*.
- **C. HANDOVER** — Detailed operational schemas, domain contracts, and acceptance specifications for IT, vendors, and AI providers *(Indexed separately in [`references/technical-reference-index.md`](references/technical-reference-index.md); never allowed to dominate the primary narrative)*.
- **D. OUT OF SCOPE** — Software coding tutorials, vendor/LLM product rankings, cloud/infrastructure setup guides, or mathematical formalism detached from executive decisions.

---

## 6. Repository Structure & Quick Navigation

| Path | Purpose | Start Here |
|---|---|---|
| [`START-HERE.md`](START-HERE.md) | Role-based entry guide for Directors, Advisors, Contributors, and IT/Vendors | First-time visitors |
| [`foundation/`](foundation/ai-idss-strategic-north-star.md) | [Strategic North Star](foundation/ai-idss-strategic-north-star.md), [Book Foundation](foundation/book-foundation.md), [Book Intake](foundation/book-intake.md), [Knowledge Architecture](foundation/architecture.md) | Strategic & editorial anchor |
| [`chapters/`](chapters/chapter-01/index.md) | Canonical **ADR 0004** handbook: **12 Chapters across 5 Parts** *(Ch. 1–12; Ch. 8 W5H1 CORE authored in Task 17; Ch. 9–10 ENABLER)* | Sequential or topic reading |
| [`playbook/`](playbook/index.md) | **Executive Pocket Playbook** — **5 field cards** for 2–4 minute pre-IC & commissioning execution *(incl. Card 5: W5H1 Solution Brief)* | Fast boardroom application |
| [`pilot/controlled-pilot-guide.md`](pilot/controlled-pilot-guide.md) | **Controlled Pilot Guide** — 60-day Gate Tier 2 field-test design aligned to Chapter 12's canonical timeline (Days 1–30 / 31–60 / Day-60 Gate 2) | First controlled pilot |
| [`references/technical-reference-index.md`](references/technical-reference-index.md) | **Supporting Technical Reference & IT/Vendor Handover Index** *(Task 10, Task 11 Rev 2.0, Pilot Operating Pack, Readiness & Acceptance Specs)* | IT, vendors & solution evaluators |
| [`research/evidence/`](research/evidence/regulatory-and-standards-landscape.md) | Verified primary-source evidence logs (`chapter-01..11-evidence.md` preserved without rename + mapped to ADR 0004 chapters) and Asia/International AI governance landscape | Evidence verification |
| [`decisions/`](decisions/0004-executive-first-12-chapter-architecture.md) | Architecture Decision Records (`ADR 0001`–`0004`, incl. approved 12-chapter executive-first architecture) | Editorial history |
| [`reviews/`](reviews/task-16-structural-migration-verification.md) | QA reviews, [Task 15 Migration Map](reviews/task-15-chapter-migration-map.md), [Task 16 Migration Verification](reviews/task-16-structural-migration-verification.md), and v2.1 design reviews | Governance & audit trail |
| [`releases/`](releases/release-v2.0.md) | Formal release records (`v1.0`, `v1.1`, `v2.0`) | Release history |
| [`docs/`](docs/index.md) | VitePress documentation site source mirroring canonical handbook content | Web presentation |
| [`core/`](core/principles.md), [`workflow/`](workflow/ai-repository-operating-model.md), [`templates/`](templates/chapter-brief.md) | Inherited **Book OS** authoring, epistemic, and QA operating system | Contributors & editors |

---

## 7. Working With This Repository (Contributors & Editors)

This handbook is authored and maintained using **Book OS** discipline (`core/`, `workflow/`, `templates/`). Generic Book OS operating guides are preserved under [`workflow/book-os-usage-guide.md`](workflow/book-os-usage-guide.md) and [`workflow/book-os-quickstart.md`](workflow/book-os-quickstart.md).

Before proposing edits or new research:
1. Read [`foundation/ai-idss-strategic-north-star.md`](foundation/ai-idss-strategic-north-star.md) and [`foundation/architecture.md`](foundation/architecture.md) to respect canonical ownership and the `CORE / ENABLER / HANDOVER` boundary.
2. Follow [`workflow/repository-contribution-guide.md`](workflow/repository-contribution-guide.md) and [`workflow/research-and-evidence.md`](workflow/research-and-evidence.md) — never use unverified AI output as evidence.
3. Keep `docs/` mirrors synchronized with canonical files when editing published handbook sections.
4. Preview or verify the VitePress documentation site locally:
   ```bash
   npm install
   npm run docs:dev     # Local preview server
   npm run docs:build   # Production build verification
   ```

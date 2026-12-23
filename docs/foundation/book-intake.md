# Book Intake — AI-IDSS Handbook

> Status: **Confirmed (Bootstrap Phase 1)** — locked to **English only** with **Asia Regional + International** governance scope and multi-asset illustrative default (see `decisions/0001-bootstrap-decisions.md`).

## 1. Book Identity

- **Working title:** AI-IDSS Handbook (*The AI-IDSS Playbook for Executive Advisors*)
- **Subtitle:** A Technical and Non-Technical Guidebook for the *Special Assistant to the Regional Director – AI-IDSS Strategy & Intelligence Advisor* in the Investment and Capital Industry
- **Domain:** Artificial Intelligence–Enabled Intelligent Decision Support Systems (AI-IDSS), regional investment strategy, executive intelligence, and capital decision governance.
- **Primary problem:** Regional investment leaders are flooded with dashboards, LLM outputs, and analytical projections, yet often lack a disciplined bridge between **AI-IDSS technical architecture** and **executive decision reasoning**. As a result, recommendations risk overclaiming, automation bias, or crossing evidence boundaries on high-stakes capital allocations.
- **Why this book exists:** To provide one unified operating playbook that executive advisors can use directly to design, audit, translate, and operate AI-IDSS without sacrificing either technical rigor or executive clarity.
- **Intended lifespan / time horizon:** 2–4 years for core principles (epistemic model, decision governance, human-in-the-loop); 6–12 month review cycle for AI/LLM technical patterns and financial-sector regulations.

## 2. Audience

- **Primary audience:** *Special Assistant to the Regional Director – AI-IDSS Strategy & Intelligence Advisor* and equivalent roles (analytics Chief of Staff, Strategy & Intelligence Advisor) at investment firms, capital allocators, and regional holding organizations.
- **Secondary audience:**
  - *Executive / Non-technical:* Regional Directors, Investment Committees, and business decision-makers consuming AI-IDSS outputs.
  - *Technical:* Data Architects, AI Engineers, and Analytics Leads building decision-support pipelines and models.
- **Existing knowledge:** Readers are assumed to understand basic strategy, portfolio/investment management, or software/data engineering—though not necessarily both simultaneously.
- **What they can already do:** Read financial/performance reports, prepare executive briefings, or build analytics/data prototypes.
- **What they struggle to do:** Translate technical claims (models, data quality, uncertainty) into concise, red-team-tested decision memos with clear accountability.
- **What must not be assumed:** Do not assume every reader writes ML code or specializes in advanced statistics; do not assume a single country's regulatory regime applies universally across regional operations.

## 3. Reader Outcomes

After reading this handbook, the reader will be able to:

1. **Distinguish** the exact roles of BI, predictive analytics, generative AI, and AI-IDSS within regional investment workflows.
2. **Audit** an AI-assisted recommendation by separating *Fact*, *Evidence*, *Inference*, *Interpretation*, *Recommendation*, and *Unknown*.
3. **Specify** a high-level AI-IDSS architecture (data pipeline, retrieval, reasoning layer, guardrails, and human-in-the-loop integration) aligned with Investment Committee needs.
4. **Produce** executive decision memos and early warning indicators that make assumptions, trade-offs, and failure modes explicit without diluting clarity.
5. **Run** red-teaming and escalation protocols to catch regime shifts, model drift, automation bias, and governance gaps before capital is deployed.

## 4. Core Questions

1. What structurally separates an AI-IDSS from reporting dashboards or general-purpose AI chatbots, and where does it create real value in investment decisions?
2. How do we separate mechanism, evidence, inference, and judgment so advisors never present probabilistic outputs as certainty?
3. What minimum technical architecture and data governance controls are required for an AI-IDSS to be safe, auditable, and resilient against incomplete or sensitive data?
4. How do we package complex signals and uncertainty into executive decision briefs that scan quickly while remaining epistemically honest?
5. Where should the authority boundary sit between humans and AI systems in capital allocation, and how should overrides, escalations, and decision records work?

## 5. Thesis

- **Central thesis:** The greatest value of AI-IDSS in regional investment is not automating capital decisions, but **raising the quality of reasoning and evidence discipline** between technical teams and executive decision-makers.
- **Supporting propositions:**
  1. An AI-IDSS without epistemic discipline simply accelerates overconfidence and capital misallocation risk.
  2. Separating the data/evidence layer, reasoning/model layer, and executive presentation layer keeps the system auditable and resilient to rapid technology shifts.
  3. The advisor functions as an *epistemic bridge*—not merely a relay for automated summaries.
- **Important counterarguments:**
  - In high-frequency trading (HFT) or pure quantitative execution, human latency destroys value; this thesis applies specifically to complex, medium-to-long-horizon strategic and regional capital decisions.
- **Conditions under which the thesis does not hold:** Low-risk, repetitive operational decisions governed by stable deterministic rules (better suited for full automation).

## 6. Scope

### In scope

- The strategic mandate of the *AI-IDSS Strategy & Intelligence Advisor* in investment/capital executive offices.
- Conceptual and high-level technical architecture of AI-IDSS (data pipelines, analytics, RAG/agentic patterns, evaluation).
- Epistemic discipline, data governance, transaction confidentiality, and human-in-the-loop controls.
- Decision memo design, early warning systems, decision rights, and red-teaming.
- First 90-day implementation roadmap and outcome-based evaluation metrics.

### Out of scope

- Step-by-step coding tutorials for training ML models or fine-tuning LLMs from scratch.
- Specific stock/instrument picks or licensed financial advice.
- High-frequency trading (HFT) or microsecond market execution systems.
- Deep-dive legal compliance analysis for a specific country prior to author confirmation.

### Boundary conditions

- Focused on **regional strategic and tactical decisions** (weekly to multi-year horizons) with material impact.
- Does not replace legal, compliance, or independent audit functions.

## 7. Language and Style

- **Language:** English (single canonical language, per author decision).
- **Tone:** Executive, crisp, analytical, calm, and practical—written like a senior Chief of Staff advising a Regional Director.
- **Editorial style:** Hybrid (executive + structured technical). Explain *mechanism before judgment*.
- **Technical depth:** Layered—a fast-scanning executive snapshot at the start of each chapter, followed by architectural/procedural depth for technical readers and advisors auditing systems.
- **Accessibility:** High for non-technical executives via clear terminology, clean diagrams, and grounded decision scenarios.

## 8. Evidence

- **Expected evidence level:** Medium-high (recognized governance standards, decision-science literature, technical architecture docs, and clearly labeled illustrative scenarios).
- **Primary sources required?** Yes, for specific technical claims, AI governance standards (e.g., NIST AI RMF, ISO/IEC 42001), and any cited regulations.
- **Official / regulatory sources?** Confirmed: International standards (NIST AI RMF 1.0/600-1, ISO/IEC 42001, EU AI Act benchmark) + Asian regimes (ASEAN, Indonesia OJK/UU PDP, Singapore MAS FEAT, Hong Kong HKMA ART, Japan METI/MIC & FSA, South Korea AI Basic Act, China CAC). Logged in `research/evidence/regulatory-and-standards-landscape.md`.
- **Time sensitivity:** Medium-high for AI/LLM capabilities and regulatory rules; low for epistemic and governance principles.

## 9. Intended Use

- **Hybrid:** Reference, Advisory, Decision Support, and Training (onboarding new advisors and aligning language between leadership and technical teams).

## 10. Constraints

- **Available source material:** Currently in Book OS bootstrap phase; chapter-level primary-source research has not yet begun.
- **Maintenance constraints:** VitePress serves as the presentation layer; Markdown files are the single source of truth.

## 11. Initial Unknowns

- Cross-firm empirical ROI of AI-IDSS deployments in Asian investment offices (to be measured per organization via Chapter 11 baseline metrics).
- Evolving country-level rules on autonomous *agentic AI* execution in banking/capital markets (active quarterly monitoring item).

## 12. Intake Decision

- **Sufficiently clear:** Book identity, core problem, dual-layer audience, reader outcomes, central thesis, scope boundaries, and **English-only** language policy.
- **Requires author decision:** Primary regulatory jurisdiction and priority asset class(es) for illustrative case examples.
- **Must be researched before full drafting:** Primary AI governance standards for financial/investment contexts, published DSS/AI failure cases, and AI-IDSS evaluation benchmarks.

**Gate:** Foundation and chapter briefs are stabilized in English. Substantive Chapter 1 drafting follows primary-source research and confirmation of the remaining open questions.

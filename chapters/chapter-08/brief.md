# Chapter Brief — Chapter 8: Translating Advisory Needs into Solution Briefs (The W5H1 Framework)

## Identity

- **Chapter:** 8 (Part IV — Translating Advisory Needs into Solutions: W5H1 & Technical Enablers | Class: **CORE**)
- **Authoring Status:** **v1.0 Complete (Task 17)** — Fully authored per [ADR 0004](/decisions/0004-executive-first-12-chapter-architecture), paired with [`templates/w5h1-solution-brief.md`](/templates/w5h1-solution-brief), [`playbook/w5h1-solution-brief-card.md`](/playbook/w5h1-solution-brief-card) (Pocket Card 5), and [`research/evidence/w5h1-solution-translation-evidence.md`](/research/w5h1-solution-translation-evidence).
- **Purpose:** Equip the Investment Director and AI-IDSS Strategy & Intelligence Advisor with a technology-neutral **W5H1 Solution Translation Framework** (*What, Why, Who, Where, When, How*) to specify required intelligence capabilities, separate business/decision and functional requirements from technical implementation, evaluate IT or vendor proposals, and manage a clean handover without writing software code.
- **Reader capability improved:** Translate any executive intelligence or decision-support need into a 1–3 page, governance-ready **W5H1 Solution Brief** that IT, vendors, or AI solution providers can build against and leadership can objectively accept or reject.
- **Primary question:** *How does an Investment Director or Strategy Advisor specify a required AI-IDSS capability and evaluate IT or vendor proposals without designing software code?*
- **Related questions:** Where does executive responsibility end and IT/vendor technical specification begin? How do we prevent vague AI requests from turning into unused chatbots or unverified black boxes?

## Knowledge

### Canonical concepts
- **W5H1 Solution Translation Framework** (*What, Why, Who, Where, When, How* — **this handbook's practical executive synthesis**, not an ISO or IIBA standard)
- **Three-Level Requirement Separation** (*Requirement Level 1: Business & Decision Requirements* vs. *Requirement Level 2: Functional Solution Requirements* vs. *Requirement Level 3: Technical Implementation Specifications*)
- **Gate-Separated RACI Accountability** (strictly one human `A` per specific decision/domain: Investment Director `A` strictly for commercial, capital & portfolio-intervention decisions; Legal/Compliance `A` for privacy, external-AI permission & NDA purge; Strategy Advisor `R` for drafting & audits)
- **Transition Requirements** (Stage A Retrospective Replay → Stage B Non-Binding Shadow Mode → Live Go/Kill)
- **W5H1 Solution Brief** (technology-neutral executive commissioning & acceptance artifact)
- **Handover Bridge Protocol** (connecting approved W5H1 Briefs → ENABLER Ch. 9–10 audits → HANDOVER [`references/technical-reference-index.md`](/references/technical-reference-index) after closing `OD-01`–`OD-07`)

### Verified Claims & Evidence Plan
| Claim / Requirement Area | Type | Primary Source | Canonical Evidence ID |
|---|---|---|---|
| Separating business/decision and stakeholder/functional requirements from technical implementation—and keeping executive requirements implementation-free and verifiable—anchors end-to-end traceability *(W5H1 itself is this handbook's practical synthesis)* | Authoritative Standard + Handbook Synthesis | ISO/IEC/IEEE 29148:2018; IIBA BABOK Guide v3 | `research/evidence/w5h1-solution-translation-evidence.md` (`E-W5H1-01`, `E-W5H1-02`) |
| ISO/IEC 42001:2023 Clause 8.1 & risk-selected Annex A.10 controls (interpreted alongside NIST AI RMF, SR 11-7, and Asia's 4-tier landscape: binding laws incl. South Korea AI Basic Act eff. 22 Jan 2026, binding sectoral regulations incl. POJK 11/2022 IT governance for commercial banks, regulator-issued supervisory guidance incl. OJK Apr 2025 banking guidance, and voluntary frameworks) require controlling external AI providers, independent validation, and replay/shadow testing | Authoritative Standard / Binding Law / Sectoral Regulation / Supervisory Guidance | ISO/IEC 42001:2023; NIST AI RMF 1.0 & 600-1; Federal Reserve/OCC SR 11-7; Asia 4-tier primary baseline | `research/evidence/w5h1-solution-translation-evidence.md` (`E-W5H1-03`–`E-W5H1-06`) |

### Mechanism
An executive who hands IT or a vendor a vague AI wish list invites generic demos; an executive who dictates software stacks micromanages engineering and absorbs technical risk. The W5H1 framework locks the boundary: leadership owns **Requirement Level 1 (Business & Decision Requirements)**, co-authors **Requirement Level 2 (Functional Solution Requirements & Transition Gates)** via W5H1, and verifies **Requirement Level 3 (Technical Implementation Specifications)** delivered by IT/vendors against explicit governance and acceptance criteria.

### Worked Examples (`[ILLUSTRATIVE ONLY]`)
1. **Investment Early Warning Intelligence (`SB-EWI-001`)** — Post-investment portfolio telemetry and macro/FX early warning.
2. **Pre-Investment Deal Diligence & Underwriting Intelligence (`SB-DD-002`)** — VDR contradiction hunting, deterministic underwriting integrity, and NDA purge governance.

### Trade-offs, Failure Modes & Counterarguments
- **Trade-offs:** Upfront clarity (2–4 hours) vs. months of misaligned prototype rework; locking outcomes/guardrails vs. leaving technical design open.
- **Failure modes:** Shelfware Briefs (not scoring proposals against `HOW`), demo-season scope creep, unowned Legal/Compliance gates.
- **Counterargument:** Waterfall over-specification bureaucracy — mitigated by keeping W5H1 briefs to 1–3 pages and scaling rigor by materiality gate (`Gate Tier 1` lightweight vs. `Gate Tier 2/3` full replay/shadow gating).

## Evidence boundary
- **Established:** Requirements-separation principles, non-delegable third-party AI accountability, independent validation expectations, and Asian supervisory convergence (`E-W5H1-01`–`E-W5H1-06`).
- **Not established (`Unknown`):** Empirical percentage reduction in AI project failure rates specifically attributable to W5H1 briefs in Asian investment offices (measured per organization in Ch. 12).

## Cross-references
- **Depends on:** Ch. 1 (Decision Framing & Human Authority), Ch. 2 (Epistemic Discipline), Ch. 3–5 (Strategic & Investment Intelligence), Ch. 6–7 (Decision Memos, EWS & Red-Teaming)
- **Used by:** Ch. 9 (Architectural Boundaries — *ENABLER*), Ch. 10 (Knowledge & Confidentiality Governance — *ENABLER*), Ch. 11 (HITL & Decision Accountability), Ch. 12 (90-Day Capability Rollout)
- **Paired Artifacts:** [`templates/w5h1-solution-brief.md`](/templates/w5h1-solution-brief) · [`playbook/w5h1-solution-brief-card.md`](/playbook/w5h1-solution-brief-card) · [`references/technical-reference-index.md`](/references/technical-reference-index)

## Retrieval metadata
- **Questions:** How do I specify an AI-IDSS tool for IT or a vendor without writing code? What is a W5H1 Solution Brief? How do Business, Functional, and Technical requirements differ? How do I evaluate an AI vendor pitch?
- **Concepts:** W5H1 Solution Translation Framework, Three-Level Requirement Separation, Transition Requirements, W5H1 Solution Brief, Executive Proposal Scorecard, IT/Vendor Handover Bridge
- **Cases:** Commissioning an Early Warning Intelligence (`SB-EWI-001`) or Pre-Investment Deal Diligence (`SB-DD-002`) capability from IT or an external vendor
- **Red flags:** Buying vendor AI demos without a target decision; executives specifying databases/LLMs; vendors claiming LLMs compute financial ratios or refusing independent replay validation

## Chapter gate
- [x] Purpose is clear and aligned with ADR 0004
- [x] Primary question is answered without coding tutorials or software-engineering bloat
- [x] Concepts have canonical ownership
- [x] Important claims verified against primary standards (`E-W5H1-01`–`E-W5H1-06`)
- [x] Mechanism, two worked examples, vendor evaluation, and handover protocol included
- [x] Trade-offs, failure modes, and proportionality boundary addressed
- [x] Reusable worksheet (`templates/w5h1-solution-brief.md`) & Pocket Card 5 published
- [x] Cross-references and retrieval metadata consistent

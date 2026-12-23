# Book Foundation — AI-IDSS Handbook

> **Book Identity:** *AI-IDSS Strategy & Intelligence Advisor for the Investment Director*  
> **Status:** **Confirmed — Active Canonical Architecture: [ADR 0004](/decisions/0004-executive-first-12-chapter-architecture)** (*Executive-First 12-Chapter / 5-Part Architecture — structurally migrated in Task 16; Ch. 8 W5H1 is a CORE skeleton pending Task 17 full authoring*) | **Current Recorded Release:** [Release v2.0](/releases/release-v2.0) *(11-chapter baseline; next formal release follows Task 17)* — English-only canonical edition with Asia Regional + International governance scope.

## 1. Book Thesis

### Central problem
In regional investment organizations, the speed of AI-assisted analysis far outpaces the institutional discipline required to frame the right decision, verify evidence, link economic reality to model assumptions, communicate uncertainty, specify required tools clearly, and assign human accountability. This gap produces three recurring executive failures: *blind reliance* (trusting fluent but brittle model outputs), *executive dismissal* (ignoring valuable signals buried in technical jargon), and the *business–technology translation gap* (commissioning generic AI demos disconnected from real investment decisions).

### Thesis
The strategic advantage of an AI-IDSS in investment and capital industries comes from the quality of its **Intelligent Advisory, epistemic translation, economic grounding, and decision governance layer**—enabling the Investment Director and Strategy Advisor to connect macro-micro economic mechanics and investment workflows with auditable AI-assisted reasoning, technology-neutral **W5H1 Solution Briefs**, explicit evidence boundaries, and non-transferable human accountability.

### Why the thesis matters
Treating AI-IDSS as a software-buying or model-building exercise—without grounding it in strategic intelligence, investment economics, and human advisory discipline—increases capital misallocation, alert fatigue, and regulatory exposure as AI scales.

### Limits of the thesis
Applies to medium-to-long-horizon strategic, tactical, and portfolio investment decisions with material stakes and high uncertainty. It does not apply to microsecond algorithmic execution (HFT) or low-risk deterministic back-office workflows. This handbook teaches readers how to **define, evaluate, and govern** AI-IDSS capabilities—not how to write software code, design databases, or implement APIs.

## 2. Audience and Reader Outcomes

### Primary audience
1. **Investment Director** *(Regional Directors, Investment Committee Chairs, Senior Capital Allocators)* — owns investment mandate, risk appetite, final capital/portfolio decisions (`A`), solution commissioning, and governance oversight.
2. **AI-IDSS Strategy & Intelligence Advisor** *(Special Assistant to the Regional Director / Strategic Advisory Lead)* — acts as the epistemic, commercial, and translation bridge between Regional Leadership / Investment Committees and Analysts, Risk, Legal, and IT/Vendors.
3. **Investment Decision-Makers** *(IC Members, Portfolio Heads, Deal Principals)* — exercise independent challenge and execute capital allocation, active ownership, and exits under human accountability.

### Supporting audience
- **Investment Analysts:** prepare verified evidence registers, financial models, and diligence inputs aligned with the handbook's epistemic standards.
- **Risk & Compliance Professionals *(including Legal Counsel)*:** govern independent model challenge, regulatory/privacy compliance, external-AI permission policy, and NDA purge controls.
- **IT Departments:** receive technology-neutral **W5H1 Solution Briefs** and supporting technical handover references (`references/technical-reference-index.md`) to design, secure, and operate systems.
- **External Technology Vendors & AI Solution Providers:** respond to W5H1 Solution Briefs and acceptance criteria under strict governance and auditability boundaries.

### Reader outcomes
Readers will be able to:
1. Differentiate AI-IDSS from ordinary chatbots, reporting systems, BI dashboards, predictive analytics, and conventional DSS by decision function, human authority boundary, and risk profile.
2. Tag every material claim with its canonical epistemic status (*Fact / Assumption / Evidence / Inference / Interpretation / Judgment / Recommendation / Unknown*), apply practical uncertainty discipline, and prioritize only decision-changing `Unknown`s (Value of Information).
2a. Frame a strategic investment question with explicit objectives, hard constraints, and a risk budget before analysis begins, then generate and compare genuinely distinct alternatives without false scoring precision.
3. Evaluate AI-IDSS solution proposals and minimum data-readiness/confidentiality gates at the executive level—and translate intelligence or decision-support needs into technology-neutral **W5H1 Solution Briefs** (separating *Business/Decision*, *Functional*, and *Technical* requirements) without designing code.
4. Translate country macroeconomics, sovereign risk, regulatory/geopolitical shifts, and sector microeconomics into concrete intelligence requirements, valuation parameters, and early warning thresholds.
5. Map AI-IDSS capabilities directly onto pre-investment underwriting (sourcing, screening, diligence, valuation, structuring) and post-investment lifecycle management (portfolio telemetry, value creation, restructuring, exit).
6. Produce high-signal **Intelligent Advisory** outputs—1–2 page executive decision memos and calibrated early warning indicators—ready for leadership review without alert fatigue.
7. Design non-transferable human decision rights (`A`), meaningful HITL override protocols, red-team premortems, and an outcome-measured 90-day capability rollout before major capital commitments.

## 3. Core Questions

| # | Core Question | Capability & Knowledge Domains |
|---|---|---|
| Q1 | What is AI-IDSS and Intelligent Advisory, what separates AI-IDSS from chatbots, BI dashboards, and conventional DSS, and what remains exclusively human-owned? | Domain 5 (Intelligent Advisory), Domain 3 (Decision Intelligence) / D1 |
| Q2 | How do we enforce evidence discipline, institutional memory, and practical uncertainty so fluent AI outputs never masquerade as settled facts? | Domain 6 (Knowledge & Evidence Management), Domain 3 / D2 |
| Q3 | How do the Investment Director and Advisor translate an intelligence need into a W5H1 Solution Brief—and what conceptual architectural and data-governance boundaries must they verify in IT or vendor proposals? | Domain 5 (Intelligent Advisory), Domain 6, Domain 7 / D3, D4 *(ENABLER)* |
| Q4 | How do country macroeconomics, regulatory/geopolitical shifts, and sector microeconomics transmit into investment risk, foresight scenarios, and AI-IDSS signals? | Domain 1 (Strategic Intelligence), Domain 4 (Risk Intelligence & Foresight) / D7 |
| Q5 | How does the investment core business operate across pre-investment underwriting and post-investment value creation, restructuring, and exit—and where does AI-IDSS fit at each stage? | Domain 2 (Investment Intelligence) / D8 |
| Q6 | How do we package alternatives, uncertainty, and trade-offs into executive Decision Memos and calibrated Early Warning Systems without alert fatigue? | Domain 5 (Intelligent Advisory), Domain 3, Domain 4 / D5 |
| Q7 | Where do human vs. AI authority boundaries sit, how do we defend against bias and regime shifts, and how do we launch and govern the capability incrementally? | Domain 7 (Governance, Accountability & Human Oversight), Domain 4 / D6 |

## 4. Knowledge & Capability Domains

The Strategic North Star ([`foundation/ai-idss-strategic-north-star.md`](/foundation/ai-idss-strategic-north-star)) organizes AI-IDSS capability into **seven complementary domains** across three functional tiers. The table below maps these seven North Star domains directly onto the repository's original domain IDs (`D1`–`D8`) to preserve full traceability:

| North Star Capability Domain | Legacy Domain ID(s) | Purpose | Core Concepts | Primary Outputs |
|---|---|---|---|---|
| **1. Strategic Intelligence** | **D7** *(macro/external)* | Track country macro regimes, sovereign/FX risk, regulatory shifts, and competitive dynamics | Leading Macro Indicators (KLR), CRP & $\lambda$, Five Forces, PIRs, Horizon Scanning, Strategic Interaction | Country/Sector Posture Briefs, Regulatory Watchlists, PIRs |
| **2. Investment Intelligence** | **D8** | Ground AI-IDSS in pre-investment underwriting and post-investment active ownership | Deal Funnel, DCF/WACC/Multiples, IRR/MOIC/DPI, Reference Class, Real Options, Winner's Curse, Covenant Telemetry, Value Creation, Restructuring, Exit | Opportunity Triage Cards, Underwriting Audits, Portfolio & Exit Scorecards |
| **3. Decision Intelligence** | **D1** *(framing)* + **D2** *(uncertainty)* | Frame decisions, generate distinct options, compare trade-offs, and triage unknowns | Decision Framing Charter, 6-Stage Decision Lifecycle, VoI Triage, Practical Uncertainty & Calibration, Strategy Generation Table, Dominance & Trade-Off Frontier | Framing Charters, Prioritized Info-Gap Lists, Multi-Option Trade-Off Matrices |
| **4. Risk Intelligence & Foresight** | **D7** *(scenarios/loops)* + **D6** *(resilience)* | Anticipate vulnerabilities, systemic contagion, regime shifts, and thesis break-points | Scenario Planning, Causal Feedback Loops, Early Warning Indicators (EWI/PPV), Portfolio Tail Risk, Drift vs. Regime Shift, Red-Teaming & Premortems | Scenario Stress Views, Tiered EWS Contracts, Red-Team & Premortem Reports |
| **5. Intelligent Advisory** *(Executive Interface)* | **D1** *(mandate)* + **D5** | Synthesize intelligence into unbiased executive counsel and commission solutions via W5H1 | Advisor Mandate (Epistemic Bridge), Anti-Advocacy Decision Memo, Crisis Flash Alert, **W5H1 Solution Translation Framework** (*Business / Functional / Technical* tiers) | 1–2 Page Executive Decision Memos, 3-Bullet Flash Alerts, **W5H1 Solution Briefs** |
| **6. Knowledge & Evidence Management** *(Foundation)* | **D2** *(epistemic)* + **D4** *(data/memory)* | Enforce provenance, confidentiality, data quality, and institutional memory across cycles | 8 Claim Types, Evidence Boundary, ACH, Source Grading, BCBS 239 Hygiene, Signal Traps, 4-Tier Confidentiality, Cross-Border Privacy, Institutional Memory | Epistemic Audits, Verified Evidence Registers, Data Readiness & Confidentiality Gates |
| **7. Governance, Accountability & Human Oversight** *(Foundation)* | **D3** *(enabler boundaries)* + **D6** *(HITL/rollout)* | Ensure human authority, safe AI capability boundaries, and sustainable rollout | Conceptual 3-Layer & 4-Function Separation *(ENABLER)*, HITL/HOTL Gates, RACI Decision Rights, Override Protocol, Calibrated Decision Record, 90-Day Rollout & Outcome KPIs | Signed RACI, Decision Records, Vendor/IT Audit Checks, Outcome KPI Dashboards |

## 5. Conceptual Model

### Entities
- **Executive Decision** (target regional capital allocation, risk, or strategic choice owned by a named human `A`)
- **Investment Director & Strategy Advisor** (decision owner and Intelligent Advisory bridge)
- **W5H1 Solution Brief** (technology-neutral translation of intelligence/decision needs for IT, vendors, or AI providers)
- **AI-IDSS Capability Stack** (Governed Evidence & Memory → Deterministic Analysis & Grounded AI Reasoning → Advisory Framing & Human Gates)
- **Economic & Investment Engine** (Strategic/Macro-Micro Context → Pre-Investment Underwriting → Post-Investment Portfolio, Restructuring & Exit)
- **Claim / Evidence Record** (verified knowledge unit with explicit validity boundaries)
- **Guardrail & Escalation Gate** (rule defining when execution pauses or escalates to humans)

### Relationships
```text
[Stage 0: Strategic Framing] ──► (Strategic Question, Objectives, Hard Constraints, Risk Budget, PIRs)
        │
        ▼
Strategic, Macro/Micro & Deal Intelligence (Internal + External)
        │
        ▼
[Knowledge & Evidence Management] ──► (Provenance, Freshness, 4-Tier Confidentiality, Institutional Memory)
        │
        ▼
[AI-IDSS Capability Layer] ──► (Deterministic Financial/Stress Engines, Grounded Synthesis, Scenario & EWS)
        │
        ▼
[Intelligent Advisory Layer (Advisor)] ──► (Fact vs Assumption vs Unknown, Distinct Options, Trade-offs, W5H1 Briefs)
        │
        ▼
[Executive Decision & HITL Gate (Investment Director A)] ──► (Approve / Re-Price / Override / Defer / Pass)
        │
        ▼
[Calibrated Decision Record & Institutional Feedback Loop] ──► (Assumptions, Outcomes, Overrides → Stage 0)
```

### Boundaries
This model separates **intelligence, computation, and synthesis** (AI-IDSS capabilities) from **decision accountability** (human leadership), and separates **executive capability definition** (CORE/ENABLER) from **software implementation** (HANDOVER to IT, vendors, and AI providers). AI is never the final owner of a strategic capital decision.

## 6. Book Architecture (Active ADR 0004 Executive-First 12-Chapter Layout)

*Editorial Classification (`CORE / ENABLER / HANDOVER`): Per **[ADR 0004](/decisions/0004-executive-first-12-chapter-architecture)**, the canonical repository was structurally migrated in Task 16 to the **Executive-First 12-Chapter / 5-Part Architecture** (placing Strategic, Investment & Advisory Intelligence ahead of Technical Enablers, establishing **Ch. 8: W5H1 Solution Translation** as a CORE skeleton pending Task 17 full authoring, preserving legacy `research/evidence/chapter-01..11-evidence.md` filenames via mapping, and keeping Task 10/11 in [`references/technical-reference-index.md`](/references/technical-reference-index)). See `reviews/task-15-chapter-migration-map.md` and `reviews/task-16-structural-migration-verification.md` for the full 11→12 crosswalk and verification record.*

| Part / Chapter | Class | Purpose | Core question | Canonical concepts | Dependencies |
|---|---|---|---|---|---|
| **Part I — Strategic North Star, Mandate & Epistemic Discipline** | | | | | |
| Ch. 1: The Advisor Mandate & Investment Decision Architecture | CORE | Establish the advisor role, AI-IDSS taxonomy, and decision framing | Q1 | Advisor Mandate, AI-IDSS Taxonomy, 6-Stage Decision Lifecycle, Decision Framing Charter | — |
| Ch. 2: Epistemic Discipline, Probabilistic Reasoning & Evidence Boundaries | CORE | Build a rigorous language for truth, probability, and uncertainty | Q2 | Claim Typing, Analytical Sub-Layer, VoI Triage, Bayesian Updating & Calibration, Risk vs. Deep Uncertainty, ACH, Source Grading, Evidence Boundary | Ch. 1 |
| **Part II — Strategic, Investment & Risk Intelligence** | | | | | |
| Ch. 3: Country Macroeconomics, Sector Microeconomics & AI-IDSS Signal Transmission *(Legacy Ch. 5)* | CORE | Link country macro indicators, sovereign risk, and industry structure directly to AI-IDSS feeds, valuation shocks, and EWS triggers | Q4 | Leading Macro Indicators (Noise-to-Signal), CRP & Company $\lambda$, Five Forces & Pricing Power, Macro-Micro Transmission Matrix | Ch. 2, Ch. 9, Ch. 10 |
| Ch. 4: Investment Economics, Deal Sourcing & Underwriting (Pre-Investment) *(Legacy Ch. 6)* | CORE | Explain how investment teams source, screen, value, and structure deals—and where AI-IDSS accelerates vs. endangers underwriting | Q5 | Deal Funnel, DCF/WACC/Multiples, IRR/MOIC/Risk-Adjusted Return, Reference Class Forecasting, Real Options, Winner's Curse, Adverse Selection Screening, AI Underwriting Guardrails | Ch. 1, Ch. 2, Ch. 3 |
| Ch. 5: Portfolio Management, Value Creation, Restructuring & Exit (Post-Investment) *(Legacy Ch. 7)* | CORE | Cover post-close operational tracking, covenant early warnings, distressed restructuring, and exit readiness | Q5 | Portfolio KPI Telemetry, Covenant Triggers, Portfolio Risk Budget & CVaR, Value Creation Levers, Restructuring Bargaining, Exit Readiness | Ch. 3, Ch. 4, Ch. 10 |
| **Part III — Intelligent Advisory & Decision Resilience** | | | | | |
| Ch. 6: Decision Memos & Early Warning Systems *(Legacy Ch. 8)* | CORE | Convert signals into fast decision instruments | Q6 | Decision Memo, Strategy Generation Table, Dominance & Trade-Off Protocol, Early Warning Indicator (Bayesian PPV), Red Flag | Ch. 2, Ch. 3–5, Ch. 9 |
| Ch. 7: Red-Teaming, Failure Modes & Cognitive Bias *(Legacy Ch. 10)* | CORE | Stress-test systems before major capital commitments | Q7 | Automation Bias, Regime Shift, Decision Noise & Hygiene, Explanation-Induced Over-Reliance, Red-Team Protocol | Ch. 2, Ch. 3, Ch. 9, Ch. 11 |
| **Part IV — Translating Advisory Needs into Solutions (W5H1 & Technical Enablers)** | | | | | |
| Ch. 8: Translating Advisory Needs into Solution Briefs *(The W5H1 Framework — NEW CORE Skeleton)* | CORE | Translate executive intelligence needs into technology-neutral Solution Briefs without designing code *(full authoring in Task 17)* | Q3 | W5H1 Solution Translation Framework, Three-Tier Requirement Separation (*Business / Functional / Technical*), IT/Vendor Handover Bridge | Ch. 1–7 |
| Ch. 9: Anatomy of an AI-IDSS *(Legacy Ch. 3)* | ENABLER | Explain conceptual AI-IDSS building blocks for solution evaluation | Q3 | Layered Stack × 6 Functions, RAG vs Reasoning, Scenario Engine, Decision-Science Engine, Hybrid Entity Graph, Orchestrator Contract | Ch. 1, Ch. 2, Ch. 8 |
| Ch. 10: Data Governance, Signal Quality & Security *(Legacy Ch. 4)* | ENABLER | Ensure integrity, confidentiality, and audit readiness | Q3 | Data Lineage, PROV-DM Provenance, Entity Ontology, Signal Freshness, Reference-Class Store, Confidentiality Gate | Ch. 2, Ch. 8, Ch. 9 |
| **Part V — Governance, Accountability & Capability Rollout** | | | | | |
| Ch. 11: Human-in-the-Loop & Decision Accountability *(Legacy Ch. 9)* | CORE | Govern decision rights, overrides, and audit trails | Q7 | HITL Gate, Decision Rights (RACI), Calibrated Decision Record, Override Value-Add | Ch. 1, Ch. 4–6, Ch. 10 |
| Ch. 12: The 90-Day Roadmap, Evaluation & Maintenance *(Legacy Ch. 11)* | CORE | Connect concepts to execution and outcome metrics | Q1–Q7 | 90-Day Roadmap, Outcome Metrics, Living Playbook | Ch. 1–11 |

## 7. Cross-Chapter Dependencies

| Source concept / claim | Canonical home | Used by | Risk |
|---|---|---|---|
| AI-IDSS Identity, Intelligent Advisory, W5H1 & CORE/ENABLER/HANDOVER | Strategic North Star (`foundation/ai-idss-strategic-north-star.md`) & Ch. 8 | All chapters & handover packs | Software-engineering drift if technical details displace advisory framing |
| AI-IDSS vs BI vs GenAI definition | Ch. 1 | Ch. 4, Ch. 6, Ch. 9, Ch. 12 | Terminology drift if redefined downstream |
| Claim Typing & Evidence Boundary | Ch. 2 | All chapters | Blurring facts and inference inside memo examples |
| CRP / $\lambda$ & Macro-Micro Signal Transmission | Ch. 3 | Ch. 4, Ch. 5, Ch. 6, Ch. 7 | Static valuation assumptions ignoring sovereign or FX shocks |
| Pre- & Post-Investment Mechanics | Ch. 4, Ch. 5 | Ch. 6, Ch. 7, Ch. 11, Ch. 12 | Designing executive memos disconnected from deal/portfolio economics |
| W5H1 Solution Translation & 3-Tier Requirements | Ch. 8 *(+ North Star §4)* | Ch. 9, Ch. 10, Ch. 12 + Handover Index | Executives specifying code or vendors rewriting business judgment |
| Data Lineage & Confidentiality Gate | Ch. 10 | Ch. 3, Ch. 4, Ch. 5, Ch. 7, Ch. 11 | Technical designs bypassing privacy or freshness boundaries |
| HITL Gate & Decision Record | Ch. 11 | Ch. 7, Ch. 12 | Ambiguity over final risk ownership |

## 8. Terminology Foundation

| Term | Canonical meaning | Scope | Not meaning | Canonical home |
|---|---|---|---|---|
| **AI-IDSS** | Institutionalized AI-enabled intelligence and decision-support capability combining governed evidence, analytical models, foresight, and human advisory workflows | Strategic, tactical & portfolio investment decisions | Not a generic chatbot, software stack, or unsupervised auto-trader | Strategic North Star / Ch. 1 |
| **Intelligent Advisory** | Human-led discipline translating intelligence, models, and AI synthesis into clear, unbiased, decision-ready executive counsel | Boardroom & IC advisory | Not automated slide generation or unchallenged deal advocacy | Strategic North Star |
| **W5H1 Solution Brief** | Technology-neutral specification (*What, Why, Who, Where, When, How*) translating an executive intelligence need for IT, vendors, or AI providers | Commissioning & evaluating capabilities | Not software code, database schema, or API design | Strategic North Star / Ch. 8 |
| **CORE / ENABLER / HANDOVER** | Editorial classification separating essential executive advisory knowledge (CORE), conceptual tech/data literacy (ENABLER), and IT/vendor specs (HANDOVER) | Entire repository | Not a deletion rule for technical artifacts | Strategic North Star |
| **Evidence Boundary** | Explicit limit stating what the evidence establishes and what it does not | All claims & memos | Not merely a bibliography | Ch. 2 |
| **Country Risk Premium (CRP) & $\lambda$** | Incremental equity return demanded for sovereign/country risk, scaled by a company's operational exposure ($\lambda$) rather than headquarters location alone | Cross-border valuation & macro-shock modeling | Not a flat country surcharge applied identically to exporters and domestic firms | Ch. 3 |
| **Noise-to-Signal Ratio** | Ratio of false alarms to true crisis detections in an early-warning indicator | Macro EWS calibration | Not a measure of point-forecast accuracy | Ch. 3 |
| **Early Warning Indicator (EWI)** | Measurable signal triggering assumption review before material loss occurs | Portfolio & risk monitoring | Not a guaranteed crisis prediction | Ch. 6 |
| **HITL Gate** | Mandatory control point where humans verify, modify, or reject AI recommendations | High-materiality decisions | Not a rubber-stamp confirmation button | Ch. 11 |
| **Regime Shift** | Structural change in market/macro conditions invalidating historical model patterns | Model risk testing | Not routine daily volatility | Ch. 7 |
| **Decision Framing Charter** | One-page Stage 0 record of the strategic question, objectives, hard constraints, risk budget, reversibility, and PIRs | Tier 2–3 decisions | Not a project charter or a deal teaser summary | Ch. 1 |
| **Value of Information (VoI)** | The expected improvement in decision value from resolving an uncertainty before choosing; zero if no possible answer would change the chosen option | `Unknown` triage, diligence budgeting | Not "more data is always better" | Ch. 2 |
| **Bayesian Updating** | Revising a stated prior (anchored in a reference class) by the diagnosticity (likelihood ratio) of new evidence, reported as a banded posterior | Recurring, quantifiable risks | Not decimal-precise subjective odds; not applicable to deep uncertainty | Ch. 2 |
| **Calibration (Brier Score)** | Mean squared error between stated probabilities and realized binary outcomes, tracked across Decision Records | Forecast accountability | Not outcome-based blame for single decisions | Ch. 2 (metric) / Ch. 11 (logging) |
| **Deep (Knightian) Uncertainty** | Uncertainty where the outcome space or its probabilities cannot be credibly specified | Novel regime, policy, or technology shocks | Not ordinary measurable risk | Ch. 2 |
| **Reference Class Forecast** | An estimate anchored first in the distribution of outcomes of comparable past cases (outside view), then adjusted | Capex, timelines, IRR, exit multiples | Not management's bottom-up plan | Ch. 4 |
| **Real Option / Staged Commitment** | A contractual right, not obligation, to expand, defer, or abandon capital after uncertainty resolves | Staged tranches, CPs, step-in rights | Not an unpriced "strategic value" plug | Ch. 4 |
| **Winner's Curse** | Systematic overpayment by the winning bidder in common-value auctions because winning selects the most optimistic estimate | Competitive M&A and infrastructure auctions | Not bad luck | Ch. 4 |
| **Strategy Generation Table** | Grid of decision areas and options used to construct genuinely distinct composite alternatives | Option development | Not a scoring matrix | Ch. 6 |
| **Decision Noise** | Unwanted variability in judgments of the same case across reviewers or occasions | IC consistency | Not directional bias | Ch. 7 |

## 9. Evidence Strategy

- **Source classes:** (1) Official international & Asian governance standards (NIST AI RMF 1.0/600-1, ISO/IEC 42001, EU AI Act, ASEAN, Indonesia OJK/UU PDP, MAS FEAT, HKMA ART, Japan METI/FSA, Korea AI Basic Act, China CAC), (2) peer-reviewed decision-science, macroeconomics, and corporate-finance literature (IMF, BIS, NYU Stern/Damodaran, HBS/Porter), (3) primary technical architecture documentation, (4) verified published case studies.
- **Version/date requirements:** Record publication year/version for all standards and regulatory sources; state temporal boundaries for AI/LLM capability claims.
- **Handling conflicting evidence:** Do not average conflicting findings; surface the source of disagreement, each claim's boundary conditions, and decision implications.
- **Citation convention:** Track structured claim-source records under `research/evidence/`.
- **Unknowns:** Label anything lacking verified evidence as `Unknown` and queue it for research prior to release.

## 10. Quality Strategy

Each chapter passes staged Book OS Quality Gates:
1. Structural integrity (answers its assigned core question and respects `CORE / ENABLER / HANDOVER` boundaries?)
2. Conceptual correctness (*mechanism before judgment* satisfied?)
3. Evidence verification (no unsupported claims?)
4. Terminology consistency (matches `Terminology Foundation`?)
5. Red-team pass (failure modes and counterexamples checked)
6. Retrieval & editorial check (discoverable by question/problem?)

## 11. Retrieval Strategy

Readers enter via five paths:
1. **Learning path:** sequentially Ch. 1 → Ch. 12.
2. **Role-based path:** via `START-HERE.md` (repository root) or the [Strategic North Star](/foundation/ai-idss-strategic-north-star) for Investment Directors, Strategy Advisors, Contributors, or IT/Vendors.
3. **Question-first:** start from Q1–Q7 to the owning chapter.
4. **Artifact-first:** jump straight to *Macro-Micro Transmission Matrix* (Ch. 3), *Underwriting & Portfolio Checklists* (Ch. 4–5), *Decision Memo* (Ch. 6), *Red-Team Protocol* (Ch. 7), *W5H1 Solution Brief* (Ch. 8 / Strategic North Star), or *HITL/RACI* (Ch. 11).
5. **Technical handover path:** IT/vendor stakeholders enter via [`references/technical-reference-index.md`](/references/technical-reference-index) outside the primary narrative.

## 12. Foundation Decisions

| Decision | Options | Chosen approach | Reason | Trade-offs | What would change it |
|---|---|---|---|---|---|
| Chapter structure | 11 chapters / 5 Parts (ADR 0002) vs. Executive-First 12 chapters / 5 Parts (Option A) | **Migrated: Executive-First 12 chapters / 5 Parts ([ADR 0004](/decisions/0004-executive-first-12-chapter-architecture))** *(Task 16 complete; Ch. 8 authoring in Task 17)* | Places Core Business & Intelligent Advisory before Technical Enablers and gives W5H1 a dedicated CORE chapter | Requires one-time migration of internal cross-references; legacy evidence filenames preserved via mapping | Only if a future ADR supersedes ADR 0004 |
| Sequence | Technical-before-Business (Part II before Part III) vs. Executive-First | **Migrated: Executive-First (ADR 0004)** | Matches how an Investment Director thinks: North Star → Intelligence → Advisory → W5H1 & Enablers → Governance | Shifts URLs for moved chapters (completed in Task 16) | Recorded via ADR 0004 crosswalk |
| Language | Bilingual (ID+EN) vs. English only | **English only** | Explicit author decision (`2026-12-22`); single canonical layer without translation drift | Non-English readers require external translation if needed | Author later requests a translated edition |
| v2.0 academic deepening | 11 chapters deepened in place vs. new 12th chapter | **11 chapters deepened in place** (ADR 0003) | Concepts sit where the Investment Director applies them; zero URL churn | Some chapters grow longer | Only if a future ADR authorizes restructuring |
| Technical artifact boundary | Mix specs in book vs. separate Technical Reference / Handover index | **Separate Handover Index** (`references/technical-reference-index.md`) | Preserves Task 10/11 & v2.1 rigor without letting software engineering hijack the executive handbook | Requires maintaining two clear navigation tracks | Only if technical specs are later moved to a separate engineering repo |

## 13. Foundation Gate

- [x] Strategic North Star established (`foundation/ai-idss-strategic-north-star.md`)
- [x] Thesis is clear and aligned with Intelligent Advisory & W5H1
- [x] Primary Audience (Investment Director + Strategy Advisor) and Supporting Audiences are clear
- [x] Reader outcomes are observable
- [x] Core questions are stable enough
- [x] Seven North Star capability domains mapped cleanly to D1–D8
- [x] Conceptual model is coherent
- [x] Executive-First 12-Chapter Architecture formally approved via ADR 0004 and structurally migrated in Task 16 (Ch. 8 full authoring queued for Task 17)
- [x] Canonical terminology is identified
- [x] Evidence, Quality, and Retrieval strategies exist
- [x] Technical Handover artifacts clearly separated from primary executive narrative

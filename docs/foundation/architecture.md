# Knowledge Architecture & Canonical Ownership

This document maps canonical ownership across the **AI-IDSS Handbook** (11 Chapters / 5 Parts, updated per [Decision Record 0002](/decisions/0002-core-business-and-macro-micro-expansion) and deepened in place per [Decision Record 0003](/decisions/0003-v2-academic-and-decision-science-deepening)) to prevent duplicate definitions and cross-chapter contradictions.

## 1. Architecture Principles

1. **One concept, one canonical home.** Downstream chapters reuse and apply the concept without creating competing definitions.
2. **Dual reading paths:**
   - **Learning Path:** Ch. 1 → Ch. 2 → Ch. 3 → Ch. 4 → Ch. 5 → Ch. 6 → Ch. 7 → Ch. 8 → Ch. 9 → Ch. 10 → Ch. 11.
   - **Retrieval Path:** Readers enter directly from an urgent question, red flag, or artifact need.

## 2. Canonical Ownership Map

| Canonical Concept | Owner Chapter | Allowed Reuse | Prohibited Drift |
|---|---|---|---|
| Advisor Mandate & AI-IDSS Taxonomy | Ch. 1 | Ch. 3, Ch. 5, Ch. 8, Ch. 11 | Equating AI-IDSS with a generic LLM chatbot |
| Decision Lifecycle (6-Stage, incl. Stage 0 Framing) & Decision Framing Charter | Ch. 1 | Ch. 6, Ch. 7, Ch. 8, Ch. 9 | Dropping Stage 0 framing or the post-decision feedback loop |
| Claim Typing, Analytical Sub-Layer & Evidence Boundary | Ch. 2 | All chapters | Presenting recommendations with the tone of facts or conflating estimates with verified facts |
| Value of Information (VoI), Bayesian Updating, Calibration (Brier) & Knightian Boundary | Ch. 2 | Ch. 5, Ch. 6, Ch. 8, Ch. 9, Ch. 11 | Assigning decimal probabilities to deep uncertainty or investigating low-VoI unknowns |
| Analysis of Competing Hypotheses (ACH), Source Reliability × Credibility Grading & Causal Check | Ch. 2 | Ch. 5, Ch. 6, Ch. 10 | Confirming a single favored thesis without testing disconfirming evidence |
| Mechanism Before Judgment | Ch. 2 | All chapters | Assigning scores or labels without explaining mechanics |
| AI-IDSS Layered Stack × 6 Advisory Functions & Orchestrator Contract | Ch. 3 | Ch. 4, Ch. 5, Ch. 10, Ch. 11 | Mixing retrieval layers with presentation layers or allowing unvalidated LLM-to-math handoffs |
| Deterministic Decision-Science Engine (Tornado/Global Sensitivity, VoI, Bayesian Updater) | Ch. 3 | Ch. 5, Ch. 6, Ch. 7, Ch. 8 | Computing sensitivity or Bayesian updates via LLM prose instead of deterministic code |
| RAG vs Reasoning vs Action & Hybrid Entity Knowledge Graph (GraphRAG) | Ch. 3 | Ch. 4, Ch. 6, Ch. 7, Ch. 9, Ch. 10 | Claiming flat vector retrieval catches multi-hop SPV/guarantor links |
| Data Lineage (W3C PROV-DM), Entity Ontology, Reference-Class Store & Freshness | Ch. 4 | Ch. 5, Ch. 6, Ch. 7, Ch. 8, Ch. 10 | Ignoring data staleness or unreconciled SPV/related-party identities |
| Confidentiality & Access Gate | Ch. 4 | Ch. 6, Ch. 7, Ch. 9 | Routing sensitive deal data to ungoverned services |
| Country Macro Risk, CRP & Company Exposure ($\lambda$) | Ch. 5 | Ch. 6, Ch. 7, Ch. 8, Ch. 10 | Applying flat sovereign spreads regardless of revenue/asset geography |
| Macro-Micro Signal Transmission Matrix, PIRs, Scenario Planning & Causal Feedback Loops | Ch. 5 | Ch. 6, Ch. 7, Ch. 8 | Treating lagging GDP releases as leading risk triggers or ignoring FX–rate–credit feedback delays |
| Sector Microeconomics, Pricing Power (Five Forces) & Strategic Rival/Sovereign Bargaining | Ch. 5 | Ch. 6, Ch. 7 | Assuming revenue growth preserves unit margins or rivals/regulators stay passive |
| Investment Value Chain & Deal Funnel (Pre-Investment) | Ch. 6 | Ch. 7, Ch. 8, Ch. 9 | Treating screening scores as underwriting sign-off |
| Underwriting Mechanics, Merton Credit Asymmetry, Reference Class Forecasting & Non-Financial Scorecard | Ch. 6 | Ch. 7, Ch. 8, Ch. 10 | Confusing management projections with base-rate reality or ignoring credit downside asymmetry |
| Real Options / Staged Commitment, Winner's Curse & Adverse Selection Screening | Ch. 6 | Ch. 7, Ch. 8 | Fabricating unpriced "strategic option value" or bidding unshaded in competitive auctions |
| Portfolio Monitoring, Value Creation, Prospect Theory Loss-Aversion & Portfolio CVaR/Risk Budget | Ch. 7 | Ch. 8, Ch. 9, Ch. 10 | Waiting for quarterly audited statements or pouring rescue capital into broken business models |
| Restructuring Bargaining (Holdout Games) & Exit Readiness Architecture | Ch. 7 | Ch. 8, Ch. 9 | Treating exit multiples as guaranteed or ignoring creditor/sponsor game dynamics |
| Decision Memo Structure, Strategy Generation Table & Non-False-Precision MCDA Trade-Offs | Ch. 8 | Ch. 9, Ch. 11 | Presenting single-option pitches or arbitrary weighted-sum scoring theater |
| Early Warning Indicator (EWI) & Bayesian PPV Calibration | Ch. 8 | Ch. 5, Ch. 7, Ch. 10, Ch. 11 | Treating EWIs as guaranteed forecasts or ignoring base-rate false-alarm inflation |
| HITL Gate & Decision Rights (RACI) | Ch. 9 | Ch. 6, Ch. 7, Ch. 10, Ch. 11 | Naming AI as the final decision owner |
| Calibrated Decision Record (Forecast Bands, Brier Score, Override Value-Add) | Ch. 9 | Ch. 6, Ch. 7, Ch. 11 | Logging decisions without counterevidence, probability bands, or override rationale |
| Automation Bias, Decision Noise Hygiene & Explanation-Induced Over-Reliance | Ch. 10 | Ch. 5, Ch. 9, Ch. 11 | Assuming AI explanations improve human error detection or ignoring inter-reviewer noise |
| Red-Team Protocol | Ch. 10 | Ch. 6, Ch. 8, Ch. 11 | Reducing reviews to copy-editing |
| 90-Day Roadmap & Outcome Metrics | Ch. 11 | — | Measuring success purely by dashboard counts or ML metrics |

## 3. Retrieval Entry Points

| If the reader is facing... | Go to... |
|---|---|
| "How is this AI-IDSS project different from the BI tools we already have?" | Ch. 1 |
| "The team delivered an AI recommendation that sounds overconfident." | Ch. 2 & Ch. 10 |
| "I need to review a technical AI-IDSS architecture proposal from engineering or a vendor." | Ch. 3 & Ch. 4 |
| "How do country macro shifts, sovereign risk, or industry margins change our AI-IDSS signals?" | Ch. 5 |
| "How does the investment team source, underwrite, and price deals—and where does AI-IDSS fit?" | Ch. 6 |
| "How do we monitor portfolio companies, manage covenant stress, and plan exits with AI-IDSS?" | Ch. 7 |
| "Leadership wants a 1–2 page decision memo distilled from complex analysis." | Ch. 8 |
| "Who is accountable if an AI-assisted recommendation turns out wrong?" | Ch. 9 |
| "How do we launch an AI-IDSS capability in the first 90 days?" | Ch. 11 |
| "How do I frame a strategic investment question and constraints before intelligence gathering begins?" | Ch. 1 |
| "Which `Unknown`s are worth delaying a deal or spending diligence budget to resolve (VoI)?" | Ch. 2 & Playbook Card 4 |
| "How do we avoid overpaying in a competitive Asian M&A auction or structuring weak credit terms?" | Ch. 6 |
| "How do we generate genuinely distinct options and compare trade-offs without fake scoring?" | Ch. 8 |

## 4. Language & Presentation Layer

- **Canonical language:** English only.
- **Visual profile:** Technical / Editorial hybrid—high scannability, concise tables, clean architecture diagrams, and distinct callouts for *Evidence*, *Red Flag*, and *Executive Takeaway*.
- **Chapter internal rhythm (for drafting):**
  1. *Executive Snapshot* (30-second synthesis for leadership / busy readers)
  2. *Core Mechanism & Architecture* (deeper explanation)
  3. *Trade-offs, Boundaries & Failure Modes*
  4. *Advisor Action Protocol* (practical steps / checklist)
  5. *Cross-References & Open Unknowns*

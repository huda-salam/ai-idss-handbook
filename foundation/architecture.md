# Knowledge Architecture & Canonical Ownership

This document maps canonical ownership across the **AI-IDSS Handbook** (11 Chapters / 5 Parts, updated per [Decision Record 0002](/decisions/0002-core-business-and-macro-micro-expansion)) to prevent duplicate definitions and cross-chapter contradictions.

## 1. Architecture Principles

1. **One concept, one canonical home.** Downstream chapters reuse and apply the concept without creating competing definitions.
2. **Dual reading paths:**
   - **Learning Path:** Ch. 1 → Ch. 2 → Ch. 3 → Ch. 4 → Ch. 5 → Ch. 6 → Ch. 7 → Ch. 8 → Ch. 9 → Ch. 10 → Ch. 11.
   - **Retrieval Path:** Readers enter directly from an urgent question, red flag, or artifact need.

## 2. Canonical Ownership Map

| Canonical Concept | Owner Chapter | Allowed Reuse | Prohibited Drift |
|---|---|---|---|
| Advisor Mandate & AI-IDSS Taxonomy | Ch. 1 | Ch. 3, Ch. 5, Ch. 8, Ch. 11 | Equating AI-IDSS with a generic LLM chatbot |
| Decision Lifecycle | Ch. 1 | Ch. 6, Ch. 7, Ch. 8, Ch. 9 | Dropping the post-decision feedback loop |
| Claim Typing & Evidence Boundary | Ch. 2 | All chapters | Presenting recommendations with the tone of facts |
| Mechanism Before Judgment | Ch. 2 | All chapters | Assigning scores or labels without explaining mechanics |
| AI-IDSS Layered Stack (Data/Reasoning/Advisory) | Ch. 3 | Ch. 4, Ch. 5, Ch. 10, Ch. 11 | Mixing retrieval layers with presentation layers |
| RAG vs Reasoning vs Action | Ch. 3 | Ch. 6, Ch. 7, Ch. 9, Ch. 10 | Claiming retrieval guarantees reasoning accuracy |
| Data Lineage & Freshness | Ch. 4 | Ch. 5, Ch. 7, Ch. 8, Ch. 10 | Ignoring data staleness inside early warning alerts |
| Confidentiality & Access Gate | Ch. 4 | Ch. 6, Ch. 7, Ch. 9 | Routing sensitive deal data to ungoverned services |
| Country Macro Risk, CRP & Company Exposure ($\lambda$) | Ch. 5 | Ch. 6, Ch. 7, Ch. 8, Ch. 10 | Applying flat sovereign spreads regardless of revenue/asset geography |
| Macro-Micro Signal Transmission Matrix | Ch. 5 | Ch. 6, Ch. 7, Ch. 8 | Treating lagging GDP releases as leading risk triggers |
| Sector Microeconomics & Pricing Power (Five Forces) | Ch. 5 | Ch. 6, Ch. 7 | Assuming revenue growth automatically preserves unit margins |
| Investment Value Chain & Deal Funnel (Pre-Investment) | Ch. 6 | Ch. 7, Ch. 8, Ch. 9 | Treating screening scores as underwriting sign-off |
| Underwriting Mechanics, Return Metrics & Capital Structure | Ch. 6 | Ch. 7, Ch. 8, Ch. 10 | Confusing IRR/MOIC sensitivity with deterministic valuation truth |
| Portfolio Monitoring, Value Creation & Covenant Triggers | Ch. 7 | Ch. 8, Ch. 9, Ch. 10 | Waiting for quarterly audited statements to detect liquidity stress |
| Restructuring & Exit Readiness Architecture | Ch. 7 | Ch. 8, Ch. 9 | Treating exit multiples as guaranteed rather than regime-dependent |
| Decision Memo Structure | Ch. 8 | Ch. 9, Ch. 11 | Presenting numbers without assumptions and trade-offs |
| Early Warning Indicator (EWI) | Ch. 8 | Ch. 5, Ch. 7, Ch. 10, Ch. 11 | Treating EWIs as guaranteed forecasts |
| HITL Gate & Decision Rights (RACI) | Ch. 9 | Ch. 6, Ch. 7, Ch. 10, Ch. 11 | Naming AI as the final decision owner |
| Decision Record | Ch. 9 | Ch. 6, Ch. 7, Ch. 11 | Logging decisions without counterevidence or override rationale |
| Automation Bias & Regime Shift | Ch. 10 | Ch. 5, Ch. 11 | Assuming historical model performance holds permanently |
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

## 4. Language & Presentation Layer

- **Canonical language:** English only.
- **Visual profile:** Technical / Editorial hybrid—high scannability, concise tables, clean architecture diagrams, and distinct callouts for *Evidence*, *Red Flag*, and *Executive Takeaway*.
- **Chapter internal rhythm (for drafting):**
  1. *Executive Snapshot* (30-second synthesis for leadership / busy readers)
  2. *Core Mechanism & Architecture* (deeper explanation)
  3. *Trade-offs, Boundaries & Failure Modes*
  4. *Advisor Action Protocol* (practical steps / checklist)
  5. *Cross-References & Open Unknowns*

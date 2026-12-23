# Evidence Review — Chapter 11: The 90-Day Roadmap, Evaluation & Maintenance

- **Review ID:** `EV-CH11`
- **Target Chapter:** `chapters/chapter-11/index.md` (Part V — Risk Resilience & Execution)
- **Verification Date:** 2026-12-22
- **Epistemic Standard:** Peer-reviewed management and AI-evaluation scholarship, canonical executive-transition frameworks, and international AI lifecycle governance standards (`core/evidence.md`, `core/governance.md`).

---

## 1. Verified Evidence Registry

### `E-CH11-01` — Goodhart's Law & AI Metric Reliance (Vanity vs. Outcome Metrics)
- **Primary Authorities:**
  - Charles Goodhart (1975), *Problems of Monetary Management: The U.K. Experience*, Reserve Bank of Australia (reiterated 2015).
  - Marilyn Strathern (1997), *"Improving Ratings": Audit in the British University System*, *European Review* 5(3): 305–321 — canonical formulation: *"When a measure becomes a target, it ceases to be a good measure."*
  - Rachel L. Thomas & David Uminsky (2020), *Reliance on Metrics is a Fundamental Challenge for AI*, arXiv preprint (`arXiv:2002.08512`, `https://arxiv.org/pdf/2002.08512`), synthesizing Manheim & Garrabrant (2019)'s four Goodhart failure modes (*regressional*, *extremal*, *causal*, and *adversarial Goodhart*) for AI/ML systems.
- **Core Verified Finding:** Optimizing narrow proxy metrics (such as prompt volume, active dashboard logins, or raw model accuracy scores) systematically diverges from true organizational outcomes once agents or teams optimize the metric itself. Thomas & Uminsky (2020) show that over-reliance on single quantitative proxies in AI deployments induces gaming, short-termism, and loss of qualitative context unless paired with multi-dimensional outcome audits and human judgment.
- **Handbook Application:** Grounds Chapter 11's rejection of adoption vanity metrics (prompt counts, login streaks) in favor of paired leading/lagging decision-quality KPIs and qualitative Decision Record audits.

### `E-CH11-02` — Balanced Scorecard: Pairing Leading Drivers with Lagging Outcomes
- **Primary Authorities:**
  - Robert S. Kaplan & David P. Norton (January–February 1992), *The Balanced Scorecard — Measures That Drive Performance*, *Harvard Business Review*, pp. 71–79; expanded in Kaplan & Norton (1996), *The Balanced Scorecard: Translating Strategy into Action*, Harvard Business School Press.
  - Cross-referenced operational syntheses: Stratrix KPI Craft (`https://www.stratrix.com/learn/craft/kpi-examples`) and HEFLO Solution Evaluation Guide (`https://www.heflo.com/guides/business-analysis/solution-evaluation/metrics-and-kpis`).
- **Core Verified Finding:** Effective executive performance systems pair **lagging outcome measures** (results already realized, e.g., underwriting error reduction, realized risk-loss avoidance) with **leading driver measures** (operational drivers of future performance, e.g., Decision Record completeness, evidence-provenance coverage, red-team premortem adherence), while strictly separating both from raw **activity metrics** that merely count effort. Kaplan & Norton emphasize establishing a pre-deployment **baseline before setting targets** and maintaining metric restraint (*"Companies rarely suffer from having too few measures"*).
- **Handbook Application:** Structures the Chapter 11 *Outcome KPI Template* and the mandatory Days 1–30 pre-pilot baseline measurement rule.

### `E-CH11-03` — Phased 90-Day Executive Transition & Early-Win Sequencing
- **Primary Authority:**
  - Michael Watkins (2003; updated 2013), *The First 90 Days: Proven Strategies for Getting Up to Speed Faster and Smarter*, Harvard Business School Press (verified via executive syntheses: `https://dcsleadership.co.uk/wp-content/uploads/The-First-90-Days-Michael-Watkins-3.pdf` and `https://www.bookey.app/deepreadpdf/first-90-days-summary-by-watkins-michael-watkins.pdf`).
- **Core Verified Finding:** Executive transitions succeed when leaders:
  1. Diagnose institutional maturity first using the **STARS model** (*Start-up, Turnaround, Accelerated Growth, Realignment, Sustaining Success*) rather than applying a one-size-fits-all rollout;
  2. **Accelerate Learning & Negotiate Expectations** with the principal sponsor before launching major initiatives;
  3. **Secure Early Wins** — narrowly scoped, high-visibility, high-credibility wins aligned with sponsor priorities that build institutional momentum without overreaching; and
  4. **Achieve Alignment & Build Coalitions** across governance, risk, and investment teams before scaling.
- **Handbook Application:** Anchors Chapter 11's 3-phase 90-Day Advisor Execution Roadmap (Days 1–30 Audit & Baseline → Days 31–60 Narrow High-Signal Pilot & Guardrails → Days 61–90 Operational IC Cadence & Scale/Kill Gate).

### `E-CH11-04` — Continuous AI Lifecycle Governance & Event-Driven Playbook Maintenance
- **Primary Authorities:**
  - **ISO/IEC 42001:2023** (*Information technology — Artificial intelligence — Management system*): mandates a continuous **Plan–Do–Check–Act (PDCA)** improvement loop, periodic internal audits, and management reviews (`research/evidence/regulatory-and-standards-landscape.md`).
  - **NIST AI RMF 1.0** (`NIST AI 100-1`, Jan 2023): frames AI risk management as an ongoing, iterative `GOVERN → MAP → MEASURE → MANAGE` lifecycle rather than a one-time deployment gate.
  - **Book OS `core/governance.md`:** defines event-driven knowledge maintenance triggered by model/data drift, regulatory updates, or Decision Record post-mortem findings.
- **Core Verified Finding:** Static handbooks and static AI guardrails decay rapidly as foundation models, market regimes, and Asian AI regulations evolve. Event-driven triggers paired with scheduled quarterly governance reviews keep institutional playbooks synchronized with live risk realities.
- **Handbook Application:** Grounds Chapter 11's *Living Playbook Maintenance Cycle* and its four mandatory update triggers.

---

## 2. Evidence Boundaries & Open Unknowns

| Topic | Epistemic Status | Boundary / How an Advisory Office Resolves It |
|---|---|---|
| Universal AI-IDSS implementation cost, headcount, or payback timeline | `Unknown` (organization-dependent) | No valid universal industry benchmark exists across diverse Asian fund structures, data maturities, and regulatory regimes. Offices must establish an internal Days 1–30 baseline and track incremental cost vs. decision-quality gain in their own Decision Records. |
| Exact optimal duration of a narrow pilot (e.g., 30 vs. 60 days) | `Judgment / Context-Dependent` | Depends on investment committee frequency (weekly liquid credit vs. monthly PE/infra IC). Align the pilot window to cover at least 3–5 full committee decision cycles. |
| Long-term compounding ROI of AI-IDSS on realized fund IRR / MOIC | `Unknown` (multi-year lag) | Realized private-market IRR/MOIC takes 3–7 years to observe; interim evaluation must rely on validated leading decision-quality indicators (Ch. 8–10) rather than premature IRR attribution. |

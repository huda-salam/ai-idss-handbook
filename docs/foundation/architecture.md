# Knowledge Architecture & Canonical Ownership

> **Governance Status:** Updated per **[ADR 0004](/decisions/0004-executive-first-12-chapter-architecture)** (*Executive-First 12-Chapter Architecture — Structurally Migrated in Task 16*).  
> **Migration Notice:** Physical chapter files on disk follow the **ADR 0004 12-Chapter / 5-Part Architecture** (`chapters/chapter-01..12/`), with **Ch. 8 (W5H1)**, `templates/w5h1-solution-brief.md`, Pocket Card 5, and `research/evidence/w5h1-solution-translation-evidence.md` fully authored in Task 17. Legacy Release v2.0 chapter numbers are retained in the rightmost reference column below for historical crosswalk traceability.

---

## 1. Architecture Principles

1. **One concept, one canonical home.** Downstream chapters reuse and apply the concept without creating competing definitions.
2. **CORE / ENABLER / HANDOVER discipline:** Per [`foundation/ai-idss-strategic-north-star.md`](/foundation/ai-idss-strategic-north-star), primary chapters own **CORE** advisory intelligence and conceptual **ENABLER** evaluation literacy; detailed IT/vendor implementation specs live strictly in **HANDOVER** ([`references/technical-reference-index.md`](/references/technical-reference-index)).
3. **Legacy evidence preservation (ADR 0004):** Existing `research/evidence/chapter-01..11-evidence.md` filenames and `E-CHxx-yy` IDs are preserved without mass renaming and mapped explicitly in `reviews/task-15-chapter-migration-map.md`.
4. **Dual reading paths:**
   - **Approved Executive Learning Path (ADR 0004):** Part I (Ch. 1–2) → Part II Core Intelligence (Ch. 3–5) → Part III Intelligent Advisory & Resilience (Ch. 6–7) → Part IV W5H1 & Technical Enablers (Ch. 8–10) → Part V Governance & Rollout (Ch. 11–12).
   - **Retrieval Path:** Readers enter directly from an urgent question, red flag, or artifact need.

---

## 2. Canonical Ownership Map *(Active ADR 0004 Layout + Legacy v2.0 Crosswalk)*

| Canonical Concept | Class | Active Owner (ADR 0004) | Legacy v2.0 Source | Allowed Reuse | Prohibited Drift |
|---|---|---|---|---|---|
| AI-IDSS Strategic Identity, Intelligent Advisory & Human-Only Authority | CORE | **Ch. 1** *(+ North Star)* | Ch. 1 | All chapters | Equating AI-IDSS with a generic chatbot or software stack |
| Decision Lifecycle (6-Stage, incl. Stage 0 Framing) & Decision Framing Charter | CORE | **Ch. 1** | Ch. 1 | Ch. 4, 5, 6, 8, 11 | Dropping Stage 0 framing or the post-decision feedback loop |
| Claim Typing, Analytical Sub-Layer & Evidence Boundary | CORE | **Ch. 2** | Ch. 2 | All chapters | Presenting recommendations with the tone of facts |
| Value of Information (VoI), Practical Uncertainty Calibration & Knightian Boundary | CORE | **Ch. 2** | Ch. 2 | Ch. 3, 4, 6, 11, 12 | Assigning decimal probabilities to deep uncertainty or investigating low-VoI unknowns |
| Analysis of Competing Hypotheses (ACH), Admiralty Source Grading & Causal Check | CORE | **Ch. 2** | Ch. 2 | Ch. 3, 4, 7 | Confirming a single favored thesis without testing disconfirming evidence |
| Mechanism Before Judgment | CORE | **Ch. 2** | Ch. 2 | All chapters | Assigning scores or labels without explaining mechanics |
| Country Macro Risk, CRP & Company Exposure ($\lambda$) | CORE | **Ch. 3** | Ch. 5 | Ch. 4, 5, 6, 7 | Applying flat sovereign spreads regardless of revenue/asset geography |
| Strategic Intelligence, PIRs, Horizon Scanning, Scenario Planning & Causal Loops | CORE | **Ch. 3** | Ch. 5 | Ch. 4, 5, 6, 7 | Treating lagging GDP releases as leading risk triggers or ignoring feedback delays |
| Sector Microeconomics, Pricing Power (Five Forces) & Rival/Sovereign Bargaining | CORE | **Ch. 3** | Ch. 5 | Ch. 4, 5 | Assuming revenue growth preserves unit margins or rivals/regulators stay passive |
| Investment Value Chain & Pre-Investment Deal Funnel | CORE | **Ch. 4** | Ch. 6 | Ch. 5, 6, 11 | Treating screening scores as underwriting sign-off |
| Underwriting Mechanics, Merton Credit Asymmetry, Reference Class & Non-Financial Scorecard | CORE | **Ch. 4** | Ch. 6 | Ch. 5, 6, 7 | Confusing management projections with base-rate reality or ignoring credit downside asymmetry |
| Real Options / Staged Commitment, Winner's Curse & Adverse Selection Screening | CORE | **Ch. 4** | Ch. 6 | Ch. 5, 6 | Fabricating unpriced "strategic option value" or bidding unshaded in competitive auctions |
| Portfolio Telemetry, Value Creation, Prospect Theory & Portfolio Risk Budget | CORE | **Ch. 5** | Ch. 7 | Ch. 6, 7, 11 | Waiting for quarterly audited statements or pouring rescue capital into broken business models |
| Restructuring Bargaining (Holdout Games) & Exit Readiness Architecture | CORE | **Ch. 5** | Ch. 7 | Ch. 6, 11 | Treating exit multiples as guaranteed or ignoring creditor/sponsor game dynamics |
| Decision Memo Structure, Strategy Generation Table & Non-False-Precision Trade-Offs | CORE | **Ch. 6** | Ch. 8 | Ch. 8, 11, 12 | Presenting single-option pitches or arbitrary weighted-sum scoring theater |
| Early Warning Indicator (EWI) & Composite PPV Calibration | CORE | **Ch. 6** | Ch. 8 | Ch. 3, 5, 7, 8, 12 | Treating EWIs as guaranteed forecasts or ignoring false-alarm fatigue |
| Automation Bias, Decision Noise Hygiene & Explanation-Induced Over-Reliance | CORE | **Ch. 7** | Ch. 10 | Ch. 3, 11, 12 | Assuming fluent AI explanations improve error detection or ignoring inter-reviewer noise |
| Red-Team & Premortem Protocol | CORE | **Ch. 7** | Ch. 10 | Ch. 4, 6, 12 | Reducing red-team reviews to copy-editing |
| **W5H1 Solution Translation Framework & 3-Tier Requirements (Business / Functional / Technical)** | **CORE** | **Ch. 8 *(NEW)*** | *North Star §4* | Ch. 9, 10, 12 + Handover Index | Letting executives specify code/databases or letting vendors rewrite business decisions |
| Conceptual 3-Layer Stack, 4-Function Split & Zero-LLM-Arithmetic Boundary | ENABLER | **Ch. 9** | Ch. 3 | Ch. 8, 10, 11, 12 | Allowing probabilistic LLMs to compute financial ratios or conflating retrieval with execution |
| Security Boundaries (Prompt Injection, Excessive Agency) & 10-Q Vendor Audit | ENABLER | **Ch. 9** | Ch. 3 | Ch. 8, 10, 11 | Relying on prompt-only defenses or turning Ch. 9 into a software-engineering manual |
| Knowledge & Institutional Memory, BCBS 239 Hygiene & 4 Signal Traps | ENABLER | **Ch. 10** | Ch. 4 | Ch. 3, 4, 5, 6, 7 | Ignoring data staleness, survivorship bias, or institutional amnesia across deal cycles |
| 4-Tier Confidentiality, Pre-Retrieval Access Control & Asia Cross-Border Privacy | ENABLER | **Ch. 10** | Ch. 4 | Ch. 4, 5, 8, 11 | Routing sensitive deal data to ungoverned services or relying on post-filtering |
| HITL/HOTL Gates, Decision Rights (RACI) & Effective Challenge | CORE | **Ch. 11** | Ch. 9 | Ch. 4, 5, 7, 12 | Naming AI or a vendor as the final Accountable (`A`) decision owner |
| Calibrated Decision Record & Override Protocol | CORE | **Ch. 11** | Ch. 9 | Ch. 4, 5, 12 | Logging decisions without counterevidence, kill triggers, or override rationale |
| 90-Day Capability Rollout, Outcome Metrics & Living Playbook | CORE | **Ch. 12** | Ch. 11 | — | Measuring success purely by prompt counts or dashboard logins |
| Detailed Domain Contracts, Ports, State Machines & Pilot Acceptance Specs | HANDOVER | **Technical Ref Index** | `references/` + `reviews/v2.1-*` | IT / Vendors *(post-W5H1)* | Pulling software-contract specs into the primary executive narrative |

---

## 3. Retrieval Entry Points *(Active ADR 0004 Links)*

| If the reader is facing... | Active Chapter (ADR 0004) | Legacy v2.0 Chapter |
|---|---|---|
| "How is AI-IDSS different from BI tools or chatbots, and what stays human-owned?" | [Ch. 1](/chapters/chapter-01/) | Ch. 1 |
| "How do I frame a strategic investment question and constraints before intelligence gathering begins?" | [Ch. 1](/chapters/chapter-01/) | Ch. 1 |
| "The team delivered an AI recommendation that sounds overconfident—or which `Unknown`s matter (VoI)?" | [Ch. 2](/chapters/chapter-02/) & Playbook Card 4 | Ch. 2 & Card 4 |
| "How do country macro shifts, sovereign risk, or industry margins change our AI-IDSS signals?" | [Ch. 3](/chapters/chapter-03/) | Ch. 5 |
| "How does the investment team source, underwrite, and avoid overpaying in Asian M&A auctions?" | [Ch. 4](/chapters/chapter-04/) | Ch. 6 |
| "How do we monitor portfolio companies, manage covenant stress, and plan exits with AI-IDSS?" | [Ch. 5](/chapters/chapter-05/) | Ch. 7 |
| "Leadership wants a 1–2 page decision memo with distinct options and calibrated early warnings." | [Ch. 6](/chapters/chapter-06/) | Ch. 8 |
| "How do we stress-test a thesis for regime shifts, cognitive bias, and decision noise?" | [Ch. 7](/chapters/chapter-07/) | Ch. 10 |
| **"How do I specify an intelligence tool for IT or a vendor without writing code (W5H1)?"** | **[Ch. 8](/chapters/chapter-08/) · [W5H1 Template](/templates/w5h1-solution-brief) · [Card 5](/playbook/w5h1-solution-brief-card)** | *North Star §4* |
| "I need to evaluate a technical AI-IDSS proposal or data-confidentiality readiness from IT/vendors." | [Ch. 9](/chapters/chapter-09/) & [Ch. 10](/chapters/chapter-10/) *(ENABLER)* | Ch. 3 & Ch. 4 |
| "Who is accountable if an AI-assisted recommendation turns out wrong?" | [Ch. 11](/chapters/chapter-11/) | Ch. 9 |
| "How do we launch and measure an AI-IDSS capability in the first 90 days?" | [Ch. 12](/chapters/chapter-12/) | Ch. 11 |
| "Our IT team or vendor needs detailed Phase 1 domain contracts and acceptance specs." | [`references/technical-reference-index.md`](/references/technical-reference-index) | `references/technical-reference-index.md` |

---

## 4. Language & Presentation Layer

- **Canonical language:** English only.
- **Visual profile:** Executive / Editorial hybrid—high scannability, concise tables, clean diagrams, and distinct callouts for *Evidence*, *Red Flag*, and *Executive Takeaway*.
- **Chapter internal rhythm:**
  1. *Executive Snapshot* (30–60 second synthesis for Investment Directors)
  2. *Core Mechanism & Practical Framework*
  3. *Trade-offs, Boundaries & Failure Modes*
  4. *Advisor Action Protocol* (practical steps / checklist)
  5. *Evidence Boundaries, Open Unknowns & Cross-References*

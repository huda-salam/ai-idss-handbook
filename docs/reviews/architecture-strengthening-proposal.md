# Architecture Strengthening Proposal — 3-Layer Stack × 6 Advisory Functions (Phase 3B)

- **Audit Scope:** Validation of the existing 3-Layer AI-IDSS Reference Stack (`chapters/chapter-03/index.md`, `chapters/chapter-04/index.md`, `foundation/book-foundation.md`) against six conceptual advisory functions: *(A) Strategic Intelligence, (B) Investment Intelligence, (C) Decision Science, (D) Knowledge & Evidence, (E) AI Reasoning & Orchestration,* and *(F) Governance & Human Oversight*
- **Date:** 2026-12-23
- **Architectural Recommendation:** **PRESERVE the canonical 3-Layer Execution Stack** (do NOT replace it with a redundant 6-layer software stack). Instead, strengthen it into an explicit **3-Layer Execution Stack × 6 Functional Capabilities Architecture**, adding missing deterministic, knowledge-graph, and calibration modules cleanly inside Layers 1, 2, and 3.

---

## Executive Summary

When stress-testing the current AI-IDSS architecture (`chapters/chapter-03/index.md` §1) against the six conceptual functions required by an Investment Director's advisory office, a clear architectural insight emerges:

- **Why a 6-Layer Stack Would Be a Mistake:** Converting six conceptual *capabilities* into six sequential *software layers* creates artificial latency, duplicated governance boundaries, and confusion between engineering teams (who build *Data → Compute/Reasoning → Interface/Control*) and executives (who audit *Lineage → Deterministic Math → Human Decision Gate*).
- **Where the Current 3-Layer Stack Has Real Architectural Blind Spots:** While the 3-layer topology is clean and resilient, mapping all six functions onto Layers 1–3 reveals **four missing internal subsystems**:
  1. **In Layer 1 (Knowledge & Evidence):** Missing an **Entity-Relationship & Provenance Graph** (W3C PROV-DM + corporate/SPV/guarantor ontology) alongside flat vector/BM25 stores—leaving multi-hop related-party and shared-guarantor queries blind.
  2. **In Layer 2 (Decision Science & Strategic Intelligence):** Missing a **Decision-Science Deterministic Engine** (Tornado/global sensitivity, VoI / Decision-Flip calculator, Bayesian prior-posterior updater, and portfolio constraint/CVaR aggregator) and a **Structured Intelligence Module** (PIR collection tracker, Source-Reliability grading, ACH hypothesis matrix, and causal-loop/counterparty-reaction prompts).
  3. **In Layer 3 (Governance & Calibration Telemetry):** Missing a **Blind-First-Pass Input Gate** (enforcing independent human pre-AI judgment per Ch. 10 & Bansal et al., 2021) and a **Calibration & Override Outcome Ledger** (computing Brier scores and override value-add over 4–8 quarters).
  4. **Across Layers 1–3 (Cross-Cutting Orchestration):** Missing an explicit **Orchestration Policy & State Contract** governing how deterministic Layer 2 tools, RAG retrieval, and human HITL interrupts coordinate without crossing OWASP `LLM06:2025` excessive-agency boundaries.

---

## 1. Existing Strengths (Verified in Current Repository)

- **Clean Separation of Concerns (`chapters/chapter-03/index.md` §1–2, `foundation/book-foundation.md` §5):** Cleanly partitions *Layer 1 (Data & Evidence)*, *Layer 2 (Analytic, Deterministic & Reasoning)*, and *Layer 3 (Advisory, Guardrail & Interface)*, ensuring model portability and layer-level fault isolation.
- **Hard Deterministic Math Boundary (`chapters/chapter-03/index.md` §2–3; `chapters/chapter-05..07/index.md`):** Enforces *Zero LLM Arithmetic* backed by Gao et al. (2023) PAL, keeping DCF, WACC/CRP/$\lambda$, $\text{RR}=g/\text{ROIC}$, IRR/MOIC, DSCR, and Altman Z''-Score inside auditable deterministic code.
- **Defense-in-Depth Data & Agentic Security (`chapters/chapter-03/index.md` §4; `chapters/chapter-04/index.md` §1–5):** Integrates BCBS 239 lineage/freshness, 4-tier classification, pre-retrieval ACLs across vector/BM25/semantic caches, OWASP `LLM01`/`LLM02`/`LLM06`/`LLM08` v2025, DLP against Shadow AI, and Asian cross-border privacy gates.
- **Proportionate Materiality Scaling (`chapters/chapter-03/index.md` §6; `chapters/chapter-04/index.md` §7; `chapters/chapter-09/index.md` §3.2):** Explicitly splits *Zone A (Public Sandbox)* vs. *Zone B (Governed Deal Vault)* and scales oversight across *Tier 1 HOTL / Tier 2 Advisor HITL / Tier 3 Multi-Person IC HITL*.

---

## 2. Diagnostic Mapping: 6 Conceptual Functions onto the 3-Layer Stack

| Conceptual Function | Primary Home in 3-Layer Stack | Current Coverage in Ch. 3–4 & Ch. 5–10 | Specific Architectural Gap Diagnosed | Priority |
|---|---|---|---|---|
| **(A) Strategic Intelligence** | Layer 1 (Feeds) + Layer 2 (Intelligence Engine) | **Partial:** Regulatory gazette & macro feeds (`Ch. 5 §6`), Porter Five Forces (`Ch. 5 §5`), ICD 203 (`Ch. 2 §3`) | Missing **PIR Collection Registry** in Layer 1; missing **2-axis Source Reliability × Credibility metadata**, **ACH Competing-Hypothesis Workspace**, and **Causal-Loop / Counterparty-Response** module in Layer 2. | **High** |
| **(B) Investment Intelligence** | Layer 2 (Deterministic Financial & Portfolio Engines) | **Strong:** CRP/$\lambda$, DCF/TV, ILPA returns, DSCR stress, Z''-Score, portfolio bear-market correlation (`Ch. 5–7`) | Missing **Real-Options / Staged-Tranche Payoff Module**, **Reference-Class Benchmark Store** (historical sector/deal base rates), and **Portfolio Constraint / CVaR Aggregator** in Layer 2. | **High** |
| **(C) Decision Science** | Layer 2 (Quantitative Decision Engine) + Layer 3 (Framing UI) | **Weak:** Spetzler 6-element memo template (`Ch. 8 §3`); ad-hoc 2-factor shocks (`Ch. 6 §4.4`) | Missing **Tornado & Global Sensitivity Engine**, **Bayesian Prior→Posterior & EWS-PPV Calculator**, **Value of Information (VoI) Triage Module**, and **Strategy Generation / MCDA Trade-Off Matrix**. | **Critical** |
| **(D) Knowledge & Evidence** | Layer 1 (Data, Metadata & Provenance Vault) | **Moderate-Strong:** BCBS 239 definitions, `as_of_timestamp`, version tags, pre-retrieval ACLs (`Ch. 4`) | Missing **W3C PROV-DM Provenance Graph** and **Corporate/SPV/Covenant Entity Knowledge Graph (Hybrid GraphRAG)** for multi-hop related-party, guarantor, and cross-default queries. | **High** |
| **(E) AI Reasoning & Orchestration** | Layer 2 (Grounded RAG + Orchestrator) | **Strong (Core) / Partial (Orchestration):** 4-function split (Retrieval, Math, Synthesis, Action) & OWASP `LLM01`/`LLM06` (`Ch. 3 §2, §4`) | Missing explicit **Deterministic State-Machine Orchestrator Contract** (typed JSON handoffs between RAG extraction, unit-validation gate, Layer 2 math engine, and Layer 3 epistemic tagger) and **Citation-Verification Judge** checking every claim before output rendering. | **High** |
| **(F) Governance & Human Oversight** | Layer 3 (Guardrails, HITL & Audit Ledger) | **Strong:** 3-tier HITL/HOTL, RACI, Override Protocol, Decision Record, Red-Team Checklist (`Ch. 9–11`) | Missing **Blind-First-Pass Pre-AI Capture UI** (prevents anchoring & Bansal et al. explanation over-reliance) and **Calibration Telemetry Engine** (Brier scores & override value-add tracking across Decision Records). | **Medium** |

---

## 3. Target Strengthened Architecture: 3-Layer Stack × 6 Functions

The diagram below preserves the exact 3-layer execution architecture from `chapters/chapter-03/index.md` while embedding the missing functional subsystems cleanly inside their natural engineering homes:

```mermaid
flowchart TB
    subgraph L3["LAYER 3: ADVISORY, DECISION FRAMING & GOVERNANCE LAYER (Functions C & F)"]
        L3A["Blind-First-Pass Human Input Gate (Ch. 10)<br/>Captures Independent Risk View Before AI Output"]
        L3B["Decision Framing & Strategy Table UI (Ch. 8)<br/>1-2 Page Memo, MCDA Trade-Offs, VoI & Kill Triggers"]
        L3C["Push-Mode Composite EWS & Flash Alert Router (Ch. 8)<br/>Bayesian PPV Filter + Tier 1/2/3 SLA Contracts"]
        L3D["HITL Approval Gate, Immutable Decision Record & Calibration Ledger (Ch. 9 & 11)<br/>Single Human A Owner, Override KRI, Brier Score & PROV-DM Audit Trail"]
    end

    subgraph L2["LAYER 2: DETERMINISTIC, DECISION-SCIENCE & AI REASONING LAYER (Functions A, B, C & E)"]
        L2A["Deterministic Investment & Macro Engine (Ch. 5-7)<br/>CRP/Lambda, DCF/RR, DSCR, EM Z-Score, Real Options, Portfolio CVaR"]
        L2B["Deterministic Decision-Science Engine (NEW)<br/>Tornado/Global Sensitivity, Bayesian Updater, VoI Decision-Flip, Reference Class"]
        L2C["Grounded Retrieval, ACH & Synthesis Engine (Ch. 2-3)<br/>Hybrid Vector + GraphRAG, ACH Matrix, Unit-Gate Extraction, No Free Math"]
        L2D["Least-Privilege State-Machine Orchestrator (Ch. 3)<br/>Typed JSON Handoffs, Citation Verifier, Untrusted-Input Isolation (OWASP LLM01/06)"]
    end

    subgraph L1["LAYER 1: GOVERNED KNOWLEDGE, EVIDENCE & DATA LAYER (Functions A, D & F)"]
        L1A["Structured & Reference-Class Stores (Ch. 4-7)<br/>ERP/CFO Telemetry, Macro/FX Feeds, Historical Deal Base Rates, IPS Rules"]
        L1B["Unstructured Document Vault & Semantic Index (Ch. 3-4)<br/>Signed Contracts, VDR PDFs, PIR Feeds, Source-Reliability & Version Tags"]
        L1C["Entity Knowledge Graph & W3C PROV-DM Provenance Registry (NEW)<br/>Parent/SPV/Guarantor Web, Related Parties, Lineage, Pre-Retrieval ACLs & Freshness SLAs"]
    end

    L1A --> L2A
    L1A --> L2B
    L1B --> L2C
    L1C --> L2C
    L1C --> L2A
    L2A --> L2D
    L2B --> L2D
    L2C --> L2D
    L2D --> L3B
    L2D --> L3C
    L3A --> L3B
    L3B --> L3D
    L3C --> L3D
    L3D -.->|"Quarterly Calibration, Override KRI & Post-Mortem Feedback"| L1A
```

---

## 4. Evidence from the Current Repository

- **`chapters/chapter-03/index.md` (lines 19–40):** Layer 1 currently contains Structured Stores, Unstructured Vaults, and a flat Metadata Registry (`Document Version, Date, Lineage, Access ACLs`), with no Entity Knowledge Graph or PROV-DM provenance graph. Layer 2 contains Deterministic Engines (`DCF/DSCR, FX & Rate Stress Sims, Rule-Based Thresholds`) and Grounded RAG, with no Bayesian/VoI/Tornado engine or explicit Orchestrator schema boundary.
- **`chapters/chapter-04/index.md` (lines 48–50):** Correctly identifies *"Unreconciled Entity / Definition Drift"* across Asian subsidiaries and SPVs as Signal Trap #4, confirming the exact business need for a Layer 1 Entity Knowledge Graph.
- **`chapters/chapter-09/index.md` (lines 106–117):** Logs `Override Status` and `Rationale`, but lacks structured fields for *Initial Forecast Probability Band* and *Realized Outcome Resolution*, preventing automated calibration scoring in Layer 3.
- **`chapters/chapter-10/index.md` (line 50 & line 125):** Instructs teams to *"collect independent human views before displaying the AI output,"* yet Layer 3 in Chapter 3 has no architectural component enforcing blind-first-pass capture before rendering the AI summary.

---

## 5. Proposed Improvements (Concrete Architecture Upgrades)

| # | Architecture Upgrade | Layer | Concrete Technical & Governance Specification | Priority |
|---|---|---|---|---|
| **AR-1** | **Add Deterministic Decision-Science Engine (Tornado + VoI + Bayesian Updater)** | Layer 2 | Extend Layer 2 deterministic code beyond static 2-variable stress tables to compute: (a) Tornado top-5 NPV/DSCR drivers, (b) Qualitative/Quantified VoI Decision-Flip flags for `Unknown`s, and (c) Bayesian Prior→Posterior odds & EWS PPV updates using banded intervals. | **Critical** |
| **AR-2** | **Add Lightweight Entity Knowledge Graph + W3C PROV-DM Registry (Hybrid GraphRAG)** | Layer 1 | Pair vector/BM25 indexes with a scoped entity graph tracking 5 core classes (*Legal Entities/SPVs, Sponsors/Related Parties, Facilities/Covenants, Countries/Regulators, Decision Records*) linked via W3C PROV-DM lineage and identical pre-retrieval ACL predicates. | **High** |
| **AR-3** | **Codify the Layer 2 State-Machine Orchestrator & Citation-Verification Gate** | Layer 2 | Specify strict typed JSON handoffs: `RAG Extraction (with verbatim quote + page) → Unit/Schema Validator → Deterministic Math Engine → Grounded Narrative Synthesizer → Automated Citation Verifier`—blocking unverified numerical drift before Layer 3 rendering. | **High** |
| **AR-4** | **Add Reference-Class & Portfolio Constraint/CVaR Store** | Layer 1–2 | Store anonymized historical deal/sector base rates (capex overrun %, exit-multiple dispersion, default recovery rates) in Layer 1 and wire IPS concentration, FX, and downside CVaR limits into Layer 2 horizontal portfolio stress tests. | **High** |
| **AR-5** | **Embed Blind-First-Pass Gate & Calibration Ledger in Layer 3** | Layer 3 | Require Tier 3 IC reviewers to log 3 independent risks *before* unlocking the AI synthesis view (countering anchoring and Bansal et al. 2021 explanation over-reliance), and add probabilistic Brier-score & override-outcome tracking to Decision Records. | **Medium** |

---

## 6. Expected Impact on the Investment Director's Decisions

- **Solves Asian Conglomerate & SPV Blind Spots:** Hybrid GraphRAG in Layer 1 instantly answers multi-hop risk questions (*"Which of our portfolio companies share a common promoter, guarantor, or regulated electricity supplier?"*) that flat vector search consistently misses.
- **Prevents Architectural Bloat:** Keeping the clean 3-Layer Stack while integrating all six advisory functions gives the Investment Director and CTO a single unified blueprint—avoiding vendor-driven multi-agent sprawl.
- **Turns Every Deal Cycle Into Measurable Learning:** Wiring Reference-Class stores (Layer 1) to Brier-score & override-value-add telemetry (Layer 3) creates an institutional compounding advantage unique to the regional office.

---

## 7. Priority Summary

| Upgrade ID | Architectural Component | Priority |
|---|---|---|
| **AR-1** | Layer 2 Deterministic Decision-Science Engine (Tornado, VoI, Bayesian Updater) | **Critical** |
| **AR-2** | Layer 1 Scoped Entity Knowledge Graph & W3C PROV-DM Provenance Registry | **High** |
| **AR-3** | Layer 2 State-Machine Orchestrator & Citation-Verification Gate | **High** |
| **AR-4** | Layer 1–2 Reference-Class Store & Portfolio Constraint / CVaR Aggregator | **High** |
| **AR-5** | Layer 3 Blind-First-Pass Pre-AI Gate & Calibration Ledger | **Medium** |

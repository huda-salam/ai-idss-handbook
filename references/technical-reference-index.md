# Technical Reference & IT-Vendor Handover Index

> **Classification:** **Supporting Technical Reference / IT-Vendor Handover — Not Primary Executive Book Content.**  
> **Strategic Boundary:** Per [`foundation/ai-idss-strategic-north-star.md`](../foundation/ai-idss-strategic-north-star.md), the AI-IDSS Handbook teaches the **Investment Director** and **Strategy & Intelligence Advisor** how to define intelligence needs, strengthen judgment, author **W5H1 Solution Briefs**, and govern AI-enabled capabilities. The artifacts indexed below belong to **Class C (HANDOVER)** (with selected **Class B ENABLER** bridges) and are preserved strictly for **IT departments, external technology vendors, AI solution providers, and independent technical validators** when an organization commissions a technical build.

---

## How to Use This Index

1. **Executive Readers (Investment Directors & Strategy Advisors):** You do **not** need to read these specifications to master the handbook. Start with [`foundation/ai-idss-strategic-north-star.md`](../foundation/ai-idss-strategic-north-star.md), the canonical chapters (`chapters/chapter-01..12/`), and the [Executive Pocket Playbook](../playbook/index.md). Use this index only when handing over requirements to IT or evaluating vendor proposals.
2. **IT Departments, Vendors & AI Providers:** Do **not** begin software implementation from these documents alone. Every implementation must start from a sponsor-approved **W5H1 Solution Brief** (*Business / Decision Requirements* + *Functional Solution Requirements*) and formal closure of firm-specific open decisions (`OD-01`–`OD-07`).
3. **Preservation Notice:** All existing v2.1 technical artifacts remain intact in their original `reviews/` locations; none have been deleted, renamed, or rolled back.

---

## 1. Optional Implementation Appendix & IT Architecture Handover *(Task 10 & Task 11 Rev 2.0)*

**Label:** *Supporting Technical Reference / IT-Vendor Handover — Not Primary Executive Book Content.*

| Document | Exact Repository Path | Status / Scope |
|---|---|---|
| **Task 11 Rev 2.0 Specification** *(incorporating and revising the **Task 10 Domain & Interface Contract Specification**)* | [`reviews/v2.1-phase1-domain-and-interface-contract-specification.md`](../reviews/v2.1-phase1-domain-and-interface-contract-specification.md) | Rev 2.0 provisional vendor-neutral contract (commit `c4b10d1`, superseding Task 10 Rev 1.0 at commit `dc9317c`). Zero software tests executed. |
| **Task 10 Independent Review** | [`reviews/review-v2.1-phase1-domain-and-interface-contract-specification.md`](../reviews/review-v2.1-phase1-domain-and-interface-contract-specification.md) | Independent assessment of Task 10 identifying `C-01`–`C-02` and `H-01`–`H-07` (subsequently addressed in Task 11 Rev 2.0). |

- **What it contains:** Vendor-neutral Clean Architecture domain model (17 distinct domain objects), entity-relationship diagram, deterministic underwriting rules (no-double-hedge invariant, annual MVP debt scope, multi-entity/multi-currency output grain), five formal state machines (`Evidence`, `ExtractedClaim`, `Scenario`, `ExternalAIPermission`, `DecisionRecord`), nine technology-neutral port interfaces, 8-surface security/purge contracts, and 35 synthetic software test vectors (`FX-01..03`, `NF-01..09`, `CT-01..07`, `ST-01..09`).
- **When it should be used:** Only *after* an Investment Director has approved a W5H1 Solution Brief for a Phase 1 single-deal underwriting pilot and Legal/Compliance has cleared data and external-AI policies.
- **Who should use it:** IT Solution Architects, Lead Software Engineers, External Technology Vendors, AI Solution Providers, and Independent Technical/Risk Validators.
- **Business or advisory capability supported:** Pre-Investment Underwriting, Evidence & Claim Verification, Epistemic Citation Verification, and Auditable Non-Binding Pilot Decision Records (Phase 1 restricted strictly to `Retrospective_Replay` and `Non_Binding_Shadow`).
- **What must be defined or approved before IT/vendor implementation:**
  - Sponsor-approved W5H1 Solution Brief defining business scope and acceptance criteria.
  - Formal firm sign-off on `OD-01`–`OD-07` (Delegated Authority Matrix mapping, IPS hard rules, External AI Permission Policy, data freshness limits/SLAs, numeric rounding/tolerance policy, legally cleared retrospective cases, and NDA purge/backup verification standard).
  - Independent review of Task 11 Rev 2.0 and verification of executable tests (zero tests have been executed to date).

---

## 2. Vendor / IT Handover & Sponsor Readiness Pack *(Phase 1 Operating Pack & Readiness Review)*

**Label:** *Supporting Technical Reference / IT-Vendor Handover — Not Primary Executive Book Content.*

| Document | Exact Repository Path | Status / Scope |
|---|---|---|
| **Phase 1 Pilot Operating Pack (Rev 1.2)** | [`reviews/v2.1-phase1-pilot-operating-pack.md`](../reviews/v2.1-phase1-pilot-operating-pack.md) | Corrected vendor-neutral Phase 1 operational design baseline (resolving `R1`–`R8`). |
| **Operating Pack Reviews** | [`reviews/review-v2.1-phase1-pilot-operating-pack.md`](../reviews/review-v2.1-phase1-pilot-operating-pack.md) · [`reviews/review-v2.1-phase1-pilot-operating-pack-correction.md`](../reviews/review-v2.1-phase1-pilot-operating-pack-correction.md) | Independent consistency reviews of Rev 1.0 and Rev 1.2. |
| **Technical Design Readiness Review** | [`reviews/v2.1-technical-design-readiness-review.md`](../reviews/v2.1-technical-design-readiness-review.md) | Verdict: **Conditionally Ready**; catalogs Critical Blockers `CB-01`–`CB-04` and High Gaps `HG-01`–`HG-03`. |
| **Technical Design Readiness Assessment** | [`reviews/review-v2.1-technical-design-readiness.md`](../reviews/review-v2.1-technical-design-readiness.md) | Independent review of the readiness gate assessment. |

- **What it contains:** Gate-separated 9-gate Pilot RACI (strictly one human `A` per gate, separating Investment authority from Legal/Compliance authority), 11-entity minimum data dictionary and controlled vocabularies, CFADS/NWC/Equity Check formulas, YAML Decision Record schema, reproducible calculation bridges (`FX-01`–`FX-03`), negative security/governance fixtures (`NF-01`–`NF-09`), 7-step Operational Runbook, Open Decisions Register (`OD-01`–`OD-07`), and readiness blockers (`CB-01`–`CB-04`).
- **When it should be used:** During pre-build sponsor governance sign-off, vendor RFP/handover preparation, and operational readiness gating prior to committing engineering resources.
- **Who should use it:** Pilot Sponsor (Investment Director), Strategy & Intelligence Advisor, Legal/Compliance, Independent Risk Challenger, and IT Delivery Lead.
- **Business or advisory capability supported:** End-to-end single-deal pilot governance, evidence-to-model lineage, NDA-compliant purge certification, and non-binding shadow IC execution.
- **What must be defined or approved before IT/vendor implementation:**
  - Formal closure of Critical Blockers `CB-01`–`CB-04` (`OD-01`–`OD-07`), starting with `OD-03` (External AI Policy) and `OD-07` (NDA Purge & Backup Standard) to unblock `OD-06` (Retrospective Case Selection).
  - Confirmation that Phase 1 remains strictly `Retrospective_Replay` and `Non_Binding_Shadow` (no `Live_Binding` authorization).

---

## 3. Solution Acceptance Specification *(Phase 1 Pilot Definition & Acceptance Tests)*

**Label:** *Supporting Technical Reference / IT-Vendor Handover — Not Primary Executive Book Content.*

| Document | Exact Repository Path | Status / Scope |
|---|---|---|
| **Phase 1 Pilot Definition & Acceptance Tests** | [`reviews/v2.1-phase1-pilot-definition-and-acceptance-tests.md`](../reviews/v2.1-phase1-pilot-definition-and-acceptance-tests.md) | Defines pilot decision scope, minimum underwriting slice, 8-stage workflow, `AT-01`–`AT-08`, and Stage A / Stage B evaluation. |
| **Pilot Definition Review** | [`reviews/review-v2.1-phase1-pilot-definition.md`](../reviews/review-v2.1-phase1-pilot-definition.md) | Independent assessment of pilot scope and acceptance test rigor. |

- **What it contains:** Primary pilot decision definition (*Bid / Bid Ceiling / Structural Conditions / Walk Away*), minimum data & evidence requirements, 8-stage Phase 1 workflow separating AI synthesis from deterministic math and human authority, eight formal acceptance tests (`AT-01` Calculation Reproducibility through `AT-08` Decision Memo Usefulness), two-stage evaluation protocol (*Stage A Retrospective Replay* → *Stage B Non-Binding Shadow Mode*), and capability-gated Scale-or-Kill criteria.
- **When it should be used:** When defining vendor/IT acceptance criteria in a W5H1 Solution Brief, verifying prototype delivery during Stage A Replay, and evaluating Stage B Shadow Mode against baseline IC metrics.
- **Who should use it:** Strategy & Intelligence Advisor, Independent Risk Challenger, Investment Director (for `AT-08` usefulness evaluation), and IT/Vendor QA Leads.
- **Business or advisory capability supported:** Objective solution evaluation, anti-pilot-purgatory governance, and verified decision-quality improvement over legacy workflows.
- **What must be defined or approved before IT/vendor implementation:**
  - Sponsor-agreed numeric rounding tolerances (`AT-01`), acceptable contradiction review overhead (`AT-04`), comparative Stage B baseline metrics (`OD-06`), and legally cleared historical replay deals stripped of post-IC hindsight files.

---

## 4. Supporting Architectural & Scoping References *(Operational Modelling Blueprint & MVP Prioritization)*

**Label:** *Supporting Technical Reference / IT-Vendor Handover — Not Primary Executive Book Content.* *(Serves as a Class B ENABLER → Class C HANDOVER bridge.)*

| Document | Exact Repository Path | Status / Scope |
|---|---|---|
| **AI-IDSS Operational Modelling Blueprint** | [`reviews/v2.1-ai-idss-operational-modelling-blueprint.md`](../reviews/v2.1-ai-idss-operational-modelling-blueprint.md) | Maps 8 investment capabilities onto 7 reusable logical models (`M1`–`M7`) across the 3-Layer Stack. |
| **Operational Modelling Blueprint Review** | [`reviews/review-v2.1-operational-modelling-blueprint.md`](../reviews/review-v2.1-operational-modelling-blueprint.md) | Independent review recommending clean de-bundling of `M2`, `M3`, `M5`, and `M7`. |
| **AI-IDSS Model Dependency & MVP Prioritization** | [`reviews/v2.1-ai-idss-mvp-prioritization.md`](../reviews/v2.1-ai-idss-mvp-prioritization.md) | Dependency matrix across `M1`–`M7`, MVP recommendation (`M3 + M5 + M7-Lite`), and 3-phase rollout roadmap. |
| **MVP Prioritization Review** | [`reviews/review-v2.1-mvp-prioritization.md`](../reviews/review-v2.1-mvp-prioritization.md) | Independent assessment of MVP scope and dependency boundaries. |

- **What it contains:** Logical decomposition of eight investment capabilities (*Screening, Market/Country Intelligence, Underwriting, Due Diligence/VoI, Acquisition Structuring, Portfolio Monitoring/EWS, Distressed Restructuring, Strategic Alternatives/Exit*) into seven reusable models (`M1`–`M7`), dependency graphs, multi-criteria MVP ranking, and a phased capability roadmap (Phase 1 Single-Deal MVP → Phase 2 Portfolio & Macro Scale → Phase 3 Institutional Compounding).
- **When it should be used:** During Days 1–30 capability scoping (alongside Chapter 12) when deciding *which* intelligence capability to commission first via a W5H1 Solution Brief and how to sequence future phases without stalling in multi-quarter data-lake builds.
- **Who should use it:** Strategy & Intelligence Advisor, IT Business Analysts, Solution Architects, and Pilot Sponsors.
- **Business or advisory capability supported:** Multi-capability strategic roadmapping, avoiding premature Knowledge Graph or full-EWS over-engineering, and aligning phased delivery with executive priorities.
- **What must be defined or approved before IT/vendor implementation:**
  - Executive selection of the target Phase 1 decision workflow via W5H1 Solution Brief.
  - Alignment of reusable logical models (`M1`–`M7`) with firm data availability, NDA retention constraints, and Delegated Authority Matrix boundaries.

---

## 5. Conceptual-to-Technical Engineering Notes *(Preserved from ENABLER Ch. 9–10)*

**Label:** *Supporting Technical Reference / IT-Vendor Handover — Not Primary Executive Book Content.*  
*(Preserved here per ADR-0004 & Task 22 so ENABLER Chapters 9–10 remain executive-readable without losing engineering guidance for IT architects and vendors.)*

- **Hybrid Retrieval & GraphRAG Topology (from Ch. 9):** Combine dense vector search with lexical keyword search (`BM25`) and metadata/version filters, paired with a **Scoped Entity Knowledge Graph (Hybrid GraphRAG)** anchored in a 5-class ontology (*Legal Entities/SPVs, Sponsors/Related Parties, Facilities/Covenants, Countries/Regulators, Decision Records*) for multi-hop corporate-structure queries (`Edge et al., 2024`; `Gruber, 1993`).
- **Deterministic Orchestrator Contract (from Ch. 9):** Enforce a **State-Machine Orchestrator** with typed JSON handoffs (`RAG Extraction → Unit/Schema Validator → Deterministic Python/SQL Math Engine → Grounded Narrative Synthesizer → Automated Citation Verifier`) rather than unconstrained autonomous agent loops. Bind tool calls to the requesting user's least-privilege `OAuth/RBAC` identity (never a shared super-admin service account).
- **W3C PROV-DM Provenance Implementation (from Ch. 10):** Implement BCBS 239 source-to-report lineage using **W3C PROV-DM** linked primitives—`Entity` (source filing, contract version, computed table), `Activity` (extraction, FX conversion, stress run), and `Agent` (pipeline version, analyst, reviewer).
- **Pre-Retrieval ACL Enforcement & Revocation Sync (from Ch. 10):** Apply identical user/group ACL predicates **pre-retrieval** across vector search, keyword search (`BM25`), rerankers, and **semantic caches** (preventing cross-user cache leakage). Synchronize permission revocations via **webhooks / change-data-capture (CDC)** or live Identity Provider / **ReBAC** checks rather than weekly batch jobs.
- **Embedding Inversion & Vector Store Security (from Ch. 10):** Because embedding-inversion research (*Vec2Text*) shows dense vectors can leak substantial portions of source text, encrypt vector stores at rest, restrict raw vector-read APIs, and include vector chunks in legal deletion/NDA purge pipelines.

---

## 6. Summary of Pre-Implementation Prerequisites *(Zero Approvals Inferred)*

No artifact in this index authorizes software development, vendor procurement, external AI egress, or live-deal deployment on its own. Before IT or any vendor begins building:

1. **W5H1 Solution Brief Approved:** Signed by the Investment Director (`A`) covering *What, Why, Who, Where, When, How* and business acceptance criteria.
2. **Sponsor & Legal Open Decisions Closed (`OD-01`–`OD-07`):** Recorded firm decisions on DAM mapping, IPS rules, External AI Policy (default `DENIED`), freshness SLAs, numeric tolerances, cleared replay cases, and NDA purge/backup verification standards.
3. **Technology Choices Kept Separate from Book Narrative:** Vendor, LLM, database, and cloud selections belong strictly to the organization's IT/procurement process—never to the AI-IDSS Handbook.

# Chapter Brief — Chapter 10: Data Governance, Signal Quality & Security

## Identity

- **Chapter:** 10 (Part IV — Translating Advisory Needs into Solutions (W5H1 & Technical Enablers) | Class: **ENABLER**; migrated from Legacy Ch. 4 per ADR 0004)
- **Purpose:** Establish minimum standards for data lineage, signal quality and freshness, 4-tier confidentiality classification, RAG ACL security, and Asia cross-border data controls.
- **Reader capability improved:** Decide whether a dataset is fit for AI-IDSS ingestion, spot signal-distortion traps (*staleness*, *survivorship bias*, *unreconciled definitions*), and enforce pre-retrieval ACL and privacy gates.
- **Primary question:** What data governance, signal quality, and security controls must be active before an AI-IDSS touches live regional portfolio or deal data?
- **Related questions:** Why is post-filtering unsafe for RAG access control? How should internal vs. public data be separated to avoid slowing research?

## Knowledge

### Canonical concepts
- Data Lineage & Governed Definitions (BCBS 239 baseline)
- Signal Freshness & Staleness Thresholds (Normal vs. Stress Cadence)
- 4-Tier Confidentiality & Access Control Gate (Public / Internal / Deal-Confidential / Restricted-MNPI & PII)
- Pre-Retrieval ACL Inheritance & Vector-Store Security

### Claims
| Claim | Type | Evidence required | Canonical source |
|---|---|---|---|
| Effective risk/capital reporting requires governed definitions, queryable lineage, accuracy, completeness, and stress-grade timeliness—including for third-party outsourced processes | International Standard | BCBS 239 (Basel Committee, 2013) | `research/evidence/chapter-04-evidence.md` (E-CH04-01) |
| Prompt-level confidentiality rules and self-hosting alone do not prevent internal horizontal privilege escalation or sensitive data disclosure in RAG pipelines | Security Standard / Architecture | OWASP LLM02:2025 & LLM08:2025 | `research/evidence/chapter-04-evidence.md` (E-CH04-02, E-CH04-03) |
| Sending personal data to offshore LLM APIs triggers cross-border statutory safeguards in Asian jurisdictions (e.g., Indonesia UU PDP) | Statutory Summary | Indonesia UU PDP (No. 27/2022) & Asia governance log | `research/evidence/chapter-04-evidence.md` (E-CH04-04); `research/evidence/regulatory-and-standards-landscape.md` (E-REG-05) |

### Mechanism
Every dataset clears three Layer 1 gates before entering Layer 2: *Provenance & Lineage* (origin, owner, governed definition, version), *Signal Quality & Freshness* (valid for today's normal or stress cadence?), and *Confidentiality & Access Control* (4-tier classification, pre-retrieval ACLs, and cross-border API routing rules).

### Requirements / constraints
- Ground regional privacy and banking data controls in `research/evidence/regulatory-and-standards-landscape.md` and `research/evidence/chapter-04-evidence.md` without giving formal legal counsel.

### Alternatives
- Allowing staff to paste deal memos into ungoverned public AI tools, or indexing all folders into one flat vector store.

### Trade-offs
- Lineage, ACLs, and data classification slow initial connector onboarding, yet protect deal confidentiality, prevent horizontal internal leaks, and satisfy Asian financial supervisors.

### Failure modes
- *Silent staleness:* generating confident projections from outdated macro or portfolio figures.
- *Leakage via flat RAG / stale ACLs:* junior users retrieving restricted M&A summaries or retaining access after leaving a deal team.
- *Offshore PII routing:* sending unredacted client/guarantor PII to external LLM endpoints without cross-border legal clearance.

### Counterexamples
- Public-signal monitoring (news, open filings) should run in an isolated **Public Research Sandbox** with lighter barriers than restricted deal vaults.

### Practical implications
- Advisors require a completed *8-Point Data Readiness Checklist* before approving any new data connector into the AI-IDSS.

## Evidence boundary
- **Established:** BCBS 239 data-aggregation principles, OWASP LLM02/LLM08:2025 security baseline, pre-retrieval ACL mechanics, and Indonesia UU PDP cross-border transfer pillars.
- **Not established:** Final regulatory rulings on whether dense vector embeddings legally constitute personal data across every Asian jurisdiction (*Unknown / Evolving* — treat embeddings of PII as PII).

## Cross-references
- **Depends on:** Ch. 2, Ch. 9
- **Used by:** Ch. 3, Ch. 4, Ch. 5, Ch. 6, Ch. 11, Ch. 7, Ch. 12
- **Related chapters:** Ch. 9 (Layer 1 architecture), Ch. 3 (macro feed freshness), Ch. 11 (auditability & Decision Records)

## Retrieval metadata
- **Questions:** How do we prevent deal-data leaks in RAG/LLM pipelines? Why is post-filtering unsafe for vector databases? What is silent staleness?
- **Concepts:** Data Lineage, Signal Freshness, Confidentiality Gate, Pre-Retrieval ACL, Survivorship Bias, BCBS 239
- **Cases:** Classifying due-diligence files and checking cross-border API rules prior to AI ingestion
- **Red flags:** Flat vector indexes without pre-retrieval ACLs, unredacted PII sent to external APIs, missing data-freshness timestamps

## v2.0 Additions (ADR 0003)

- **W3C PROV-DM Provenance Graph:** Anchors Layer 1 lineage in the W3C PROV-DM (2013) *Entity–Activity–Agent* model.
- **Scoped Asian Corporate/SPV/Guarantor Entity Ontology:** Resolves Signal Trap #4 (*Unreconciled Entity Drift*) across holding companies, offshore SPVs, related parties, and shared guarantors under identical pre-retrieval ACL predicates.
- **Reference-Class Historical Store:** Governs anonymized internal/sector base-rate records (capex overruns, exit-multiple dispersion, recovery rates) feeding Ch. 4 Reference Class Forecasting.

## Chapter gate
- [x] Purpose is clear
- [x] Primary question is answerable
- [x] Concepts have canonical ownership
- [x] Important claims have evidence plans
- [x] Mechanism is explained where needed
- [x] Alternatives / trade-offs are addressed where material
- [x] Failure modes or boundaries are considered
- [x] Cross-references are consistent
- [x] Retrieval metadata is useful

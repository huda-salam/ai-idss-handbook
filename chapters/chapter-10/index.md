# Chapter 10: Data Governance, Signal Quality & Security

> **Part IV — Translating Advisory Needs into Solutions (W5H1 & Technical Enablers)** | **Content Class:** **ENABLER** *(Conceptual Executive Enabler — not a software engineering tutorial; see [Technical Reference Index](/references/technical-reference-index) for IT/vendor handover specs)*
> **Primary Question:** *What data governance, signal quality, and security controls must be active in Layer 1 before an AI-IDSS touches live regional portfolio or deal data?*  
> **Status:** v3.0 (v2.0 Academic Deepening — [ADR 0003](/decisions/0003-v2-academic-and-decision-science-deepening): adds W3C PROV-DM Provenance, Scoped Asian Entity Ontology & Reference-Class Store)

---

## Executive Snapshot

A brilliant Layer 2 reasoning engine fed by stale, biased, or improperly permissioned Layer 1 data will produce **confident, high-speed mistakes**—or leak confidential transactions across your organization. Enforce three rules before connecting any dataset to an AI-IDSS:

1. **Enforce BCBS 239 discipline on critical data elements:** Every key metric needs a named owner, a single versioned definition, queryable *lineage*, and explicit *freshness* thresholds for both normal and stress conditions—including data from third-party vendors.
2. **Classify before connecting:** Apply a 4-tier classification (*Public*, *Internal*, *Deal-Confidential*, *Restricted—MNPI & PII*) so confidential deal files and personal data never cross into ungoverned or offshore LLM APIs without legal and security clearance.
3. **Self-hosting an LLM does not secure RAG.** Under OWASP `LLM02:2025` and `LLM08:2025`, preventing internal deal leaks requires **pre-retrieval document-level ACL filtering** across vector search, keyword search, and semantic caches—plus timely permission revocation.

---

## 1. The Three Layer 1 Data Gates

Before any internal ledger, deal-room folder, or external market feed enters Layer 2 (Chapter 9), it must pass three sequential gates:

```text
Raw Internal / External Source
        │
        ▼
[Gate 1: Provenance & Lineage] ──► Named Owner + Governed Definition + Version/Date
        │
        ▼
[Gate 2: Signal Quality & Freshness] ──► Completeness + Bias Check + Staleness Threshold
        │
        ▼
[Gate 3: Confidentiality & Access] ──► 4-Tier Classification + Pre-Retrieval ACL + Cross-Border Route
        │
        ▼
Approved for Layer 2 (Deterministic Engines & Grounded RAG)
```

---

## 2. Institutional Data Quality & Lineage *(BCBS 239 Baseline)*

The global gold standard for financial risk data is the Basel Committee on Banking Supervision's **BCBS 239** (*Principles for Effective Risk Data Aggregation and Risk Reporting*, 2013). While formally directed at systemically important banks (G-SIBs/D-SIBs), its core principles give regional investment offices a battle-tested governance blueprint for Layer 1:

- **Governed Definitions & Ownership (Principles 1–2):** Every Critical Data Element (e.g., *Net Debt*, *Consolidated EBITDA*, *Country Exposure*) must have **one named owner and one versioned definition**—preventing three regional teams from feeding three conflicting definitions of "exposure" into the same AI-IDSS.
- **Accuracy, Integrity & Lineage (Principle 3):** Source-to-report lineage must be queryable as data, including manual adjustments, so an advisor or supervisor can trace every figure back to its origin.
- **Completeness (Principle 4):** All material risk exposures across legal entities and geographies must be captured—no silent blind spots in joint ventures or offshore SPVs.
- **Timeliness Under Normal & Stress Conditions (Principle 5):** Freshness thresholds are not static. Monthly lag may be acceptable for steady-state private equity monitoring, whereas liquidity, FX, and counterparty exposures require **intraday or rapid-stress refresh** during market dislocations.
- **Third-Party Parity (§19):** BCBS 239 explicitly applies to **processes outsourced to third parties**—matching Asian supervisory expectations (OJK 2025, MAS FEAT, HKMA ART 2026) that vendor data or cloud AI never dilutes institutional accountability.

### 2.1 W3C PROV-DM Provenance, Scoped Entity Ontology & Reference-Class Store
To operationalize BCBS 239 lineage across unstructured deal rooms and Layer 2 engines (`E-CH04-05`), Layer 1 implements three lightweight knowledge-engineering structures:

1. **W3C PROV-DM Provenance Graph (2013):** Every derived metric or memo claim records three linked primitives—**Entity** (source filing, contract version, or computed table), **Activity** (extraction, FX conversion, Layer 2 stress run), and **Agent** (specific pipeline version, analyst, or named reviewer). Supervisors and auditors can trace any boardroom figure back to its exact origin in one query.
2. **Scoped Asian Corporate/SPV/Guarantor Ontology (Gruber, 1993):** Directly remedies Signal Trap #4 (*Unreconciled Entity Drift*) across regional conglomerates by maintaining canonical entity IDs and directed relationships (`Parent → Operating Sub → Offshore SPV → Guarantor → Related Party → Facility Covenant`). Both the relational store and Layer 1–2 GraphRAG (Ch. 9) inherit identical pre-retrieval ACLs.
3. **Governed Reference-Class Store:** Maintains anonymized historical base-rate tables (e.g., actual vs. underwriting capex overruns, exit-multiple dispersion, and default recovery rates by sector/country) so Layer 2 can automatically supply an objective **Outside View** during underwriting (Ch. 4) without leaking deal-level MNPI.

---

## 3. Four Signal Distortion Traps in Investment Datasets

Even cleanly formatted databases silently corrupt AI-IDSS recommendations through four recurring traps:

| Signal Trap | Mechanism (How It Corrupts Output) | Concrete Detection Control |
|---|---|---|
| **1. Silent Staleness** | A pipeline breaks quietly; the AI-IDSS continues generating crisp memos using last quarter's FX rates, macro figures, or borrower financials. | Attach mandatory `as_of_timestamp` and `max_age_threshold` metadata to every feed; auto-flag stale inputs in Layer 3 briefs. |
| **2. Survivorship Bias** | Historical benchmarks or credit databases exclude failed companies, defaulted funds, or delisted issuers—systematically inflating expected returns and understating downside tail risk. | Require every historical dataset ingested into Layer 2 to declare whether exited/defaulted entities are retained (*point-in-time* vs. *survivor-only*). |
| **3. Non-Random Missingness** | Distressed portfolio companies or private borrowers report late or omit sensitive footnotes—making "average" portfolio health look artificially strong. | Track missing-field rates explicitly; treat unreported covenant metrics as `Unknown` / amber risk flag, never zero or imputed average. |
| **4. Unreconciled Entity / Definition Drift** | Subsidiary names, local accounting standards (PSAK, IFRS, J-GAAP), or currency units differ across Asian markets, causing double-counting or missed concentration risk. | Maintain reconciled entity master IDs and explicit accounting-standard + currency tags before cross-border aggregation. |

---

## 4. Confidentiality Classification & Asia Cross-Border AI Routing

Under **OWASP `LLM02:2025` (*Sensitive Information Disclosure*)**, instructing an LLM via system prompt *"do not leak confidential data"* is unreliable because prompt controls can be bypassed. Governance must begin with a **4-Tier Data Classification Matrix** enforced at the infrastructure routing layer:

| Tier | Examples | Permitted AI Routing | Mandatory Controls |
|---|---|---|---|
| **Tier 1 — Public** | Published filings, central-bank releases, public news | Approved cloud or internal LLMs | Standard provenance & date tagging |
| **Tier 2 — Internal** | Non-sensitive SOPs, general market research, internal training decks | Enterprise-contracted AI (zero-data-retention / no-training SLA) | Authentication + standard audit logs |
| **Tier 3 — Deal-Confidential** | Term sheets, due-diligence memos, IC decks, proprietary valuations | Private VPC / enterprise zero-retention endpoint + strict deal-team ACLs | Pre-retrieval ACLs, watermarking, immutable access logs |
| **Tier 4 — Restricted (MNPI & PII)** | Material Non-Public Information (live M&A), guarantor/client PII, KYC records | **Restricted VPC / approved local jurisdiction only**; PII redacted/tokenized before external API calls | Pre-retrieval ACLs, PII scrubbing, legal/compliance cross-border sign-off |

### Asia Cross-Border Privacy Reality *(Non-Legal Governance Reference)*
Routing raw deal documents containing client, director, or guarantor PII to an offshore LLM API is a **cross-border personal data transfer**. Across Asia, statutory transfer rules vary sharply:
- **Indonesia (`UU No. 27/2022` — UU PDP, GR 71/2019, implementing GR 33/2026 & OJK/BI rules):** Cross-border transfer of personal data requires either destination-country legal equivalence, adequate binding contractual safeguards, or explicit data-subject consent—alongside sectoral financial reporting/supervisory requirements.
- **Regional Diversity:** Singapore (PDPA), Hong Kong (PDPO), Japan (APPI), South Korea (PIPA), and China (PIPL/DSL) each enforce distinct transfer, consent, and localization thresholds.
- **Advisor Rule:** Never let engineering connect a Tier 4 (PII/MNPI) repository to an offshore model endpoint without (1) automated PII redaction/tokenization at the boundary, or (2) formal local legal/compliance clearance confirming lawful transfer basis.
- **Closing the Shadow AI Backdoor:** Ironclad Layer 1 vault controls fail if analysts copy Tier 3–4 deal PDFs into personal consumer chatbots. Pair technical Data Loss Prevention (DLP) egress controls with a fast, approved enterprise AI workspace—and maintain a live AI inventory covering shadow tools (consistent with Japan METI/MIC v1.2, 2026).

---

## 5. Securing RAG & Vector Databases *(Why Self-Hosting Alone Fails)*

A common executive misconception is: *"If we self-host the LLM inside our own cloud VPC, our data is safe."* **False.** Self-hosting stops data from leaving to an external model provider, but it does **zero** to stop **internal horizontal privilege escalation**—where an analyst outside a restricted M&A deal team queries the RAG assistant and receives confidential deal valuations pulled from an unpartitioned vector database.

To mitigate **OWASP `LLM02:2025`** and **`LLM08:2025` (*Vector and Embedding Weaknesses*)**, Layer 1–2 RAG pipelines must enforce five technical controls:

1. **Pre-Retrieval Document-Level ACL Filtering:** Every text chunk inherits the exact access-control list (ACL) of its source document and is filtered **before** vector similarity ranking—never *post-filtering* alone (post-filtering collapses recall when top-*k* hits belong to restricted docs and risks leaking document existence via timing or count differences).
2. **Identical Filtering Across Hybrid & Cache Paths:** Enforce the exact same user/group ACL predicate across vector search, keyword search (BM25), rerankers, and **semantic caches** (an un-scoped cache can serve a Regional Director's confidential answer to a junior user asking a similar question).
3. **Timely Permission Revocation Sync:** When a staff member leaves a deal team or resigns, cached ACL metadata in the vector store must update via webhooks/change-data-capture (CDC) or live Identity Provider / ReBAC checks—not weekly batch jobs.
4. **Encrypt & Govern Embeddings Like Source Text:** Research on embedding inversion (*Vec2Text*) shows dense vectors can leak substantial portions of original text. Encrypt vector stores at rest, restrict raw vector-read APIs, and include vector chunks in legal deletion/retention workflows.
5. **Immutable Retrieval Audit Logs:** Log *who* queried, *which document IDs/versions* were retrieved, and *when*—essential for OJK, MAS, HKMA, and internal audit examinations.

---

## 6. Illustrative Scenario: Flat RAG Leak vs. Governed Deal Vault

> *Note: Composite Asia regional scenario for illustrating Layer 1 governance mechanics, not an empirical incident report.*

A regional investment firm deploys a self-hosted RAG assistant across its SharePoint folders using one shared service account:
- **Failure Path (Flat Index):** An analyst in the public-equities desk asks: *"Summarize our current exposure and valuation multiples for Southeast Asian cold-chain logistics."* Because the vector index dropped SharePoint folder ACLs, the assistant retrieves chunks from a restricted *Project Glacier* M&A folder (MNPI) alongside public reports—triggering an immediate compliance breach.
- **Governed Path (3-Gate Layer 1):** *Project Glacier* is tagged `Tier 4 (MNPI)` with deal-team-only ACLs enforced pre-retrieval across both BM25 and vector indexes. The public-equities analyst's query returns *only* Tier 1–2 permitted research, logs the retrieval audit trail, and never reveals that *Project Glacier* exists.

---

## 7. Trade-offs, Failure Modes & Strong Counterargument

### Key Trade-offs
- **Onboarding Friction vs. Breach Prevention:** Enforcing metadata schemas, lineage registration, and pre-retrieval ACLs slows adding new data sources from hours to days—yet prevents catastrophic MNPI leaks and silent data-staleness errors.
- **PII Redaction vs. Contextual Fidelity:** Scrubbing names at ingestion permanently reduces privacy risk, but in KYC or sponsor due diligence authorized teams need exact entity names; in those cases, enforce strict Tier 4 ACLs internally and redact only at external API boundaries.

### Strong Counterargument & Boundary Condition: *Governance Bottleneck on Public Research*
- **Counterargument:** *"If analysts must file BCBS 239 lineage tickets and legal transfer reviews just to test a new public macroeconomic API or scrape regional trade news, our intelligence team will move slower than competitors."*
- **Boundary Resolution:** Split your environment cleanly into two zones:
  - **Zone A — Public Research Sandbox (Tier 1 Only):** Fast self-service ingestion of verified public feeds with automated `as_of_timestamp` tagging and zero access to internal/deal data.
  - **Zone B — Governed Production & Deal Vault (Tiers 2–4):** Mandatory 3-Gate controls, BCBS 239 definitions, pre-retrieval ACLs, and cross-border compliance gates.

---

## 8. Advisor Action Protocol: The 8-Point Data Readiness Checklist

Require engineering and data owners to sign off on all eight items before approving a new data connector into the production AI-IDSS:

1. **Named Data Owner:** Is a specific business/data owner accountable for accuracy and definitions?
2. **Governed Definition:** Do key financial/risk fields match the organization's versioned dictionary?
3. **Lineage Recorded:** Can every aggregated figure be traced back to source system, version, and manual adjustments?
4. **Freshness SLA:** Are `as_of_timestamp` and normal vs. stress staleness thresholds automated and visible to users?
5. **Bias & Missingness Declared:** Are survivorship-bias status and missing-field rates explicitly documented?
6. **4-Tier Classification & DLP:** Is the source tagged (Tier 1–4), and are Tier 3–4 PII/MNPI items blocked—both via API routing and endpoint DLP—from ungoverned consumer or unauthorized offshore endpoints?
7. **Pre-Retrieval ACL & Cache Scope:** Are source ACLs enforced pre-retrieval across vector, BM25, and semantic-cache paths with timely revocation sync?
8. **Audit & Deletion Parity:** Are retrieval logs immutable and vector chunks wired into retention/deletion schedules?

---

## 9. Evidence Boundaries, Unknowns & Cross-References

- **What this chapter establishes:**
  - The 3-Gate Layer 1 Data Governance model anchored in BCBS 239 (2013) principles for lineage, accuracy, completeness, and stress timeliness.
  - Authoritative RAG/LLM security controls under OWASP `LLM02:2025` and `LLM08:2025` (pre-retrieval ACLs, cache scoping, revocation sync, embedding encryption).
  - Structural mechanics of Asia cross-border personal data transfer gates (anchored in Indonesia UU PDP No. 27/2022 and regional diversity).
- **Evidence boundaries:**
  - BCBS 239 is formally a banking prudential standard; non-bank capital allocators adopt it proportionally.
  - Cross-border privacy guidance here is an architectural governance reference, not formal legal advice.
- **Explicit Unknowns & How to Know Them:**
  - *Whether dense vector embeddings legally constitute personal data under every Asian privacy regulator's enforcement practice:* **Unknown / Evolving**. **How your office should handle it:** treat embeddings generated from Tier 4 PII as PII (encrypt, enforce ACLs, honor deletion requests) and review quarterly with regional legal counsel.
- **Cross-references:**
  - **Previous Chapter:** [Chapter 9 — Anatomy of an AI-IDSS *(ENABLER)*](/chapters/chapter-09/)
  - **Next in Learning Path:** [Chapter 11 — Human-in-the-Loop & Decision Accountability](/chapters/chapter-11/)
  - **Related Economic Signal Feeds:** [Chapter 3 — Country Macroeconomics, Sector Microeconomics & AI-IDSS Signal Transmission](/chapters/chapter-03/)
  - **Primary Evidence Logs:** [Chapter 4 Evidence Review](/research/chapter-04-evidence) | [International & Asia AI Governance Landscape](/research/regulatory-and-standards-landscape)

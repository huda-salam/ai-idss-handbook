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

### 2.1 Institutional Memory, Auditable Lineage & Reference-Class Baselines
To turn BCBS 239 principles into durable **institutional memory** across deal cycles (`E-CH04-05`), verify that Layer 1 maintains three executive-level knowledge assets *(technical implementation details for IT/vendors live in [Technical Reference Index §5](/references/technical-reference-index))*:

1. **End-to-End Provenance Trail:** Every derived number or memo claim must trace back across three questions—*which exact source document/version was used*, *what calculation or conversion step ran*, and *which system version or human reviewer approved it* (anchored in W3C PROV-DM standards). Auditors can inspect any boardroom figure in one step.
2. **Reconciled Corporate & Guarantor Directory:** Directly remedies Signal Trap #4 (*Unreconciled Entity Drift*) across regional conglomerates by linking `Parent → Operating Sub → Offshore SPV → Guarantor → Related Party → Facility Covenant` under identical access permissions—so hidden cross-portfolio concentrations surface early.
3. **Governed Reference-Class Store:** Preserves anonymized historical base-rate tables (e.g., actual vs. underwriting capex overruns, exit-multiple dispersion, and default recovery rates by sector/country) so Layer 2 supplies an objective **Outside View** during underwriting (Ch. 4) without leaking deal-level MNPI.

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

Under **OWASP `LLM02:2025` (*Sensitive Information Disclosure*)**, instructing an LLM via system prompt *"do not leak confidential data"* is unreliable because prompt controls can be bypassed. Governance must begin with a **4-Tier Data Confidentiality Classification Matrix (`Data Tier 1`–`Data Tier 4`)** enforced at the infrastructure routing layer *(distinct from the 3-level **Decision Materiality / HITL Gate Tiers** `Gate Tier 1`–`Gate Tier 3` in Chapter 11)*:

| Data Confidentiality Tier | Examples | Permitted AI Routing | Mandatory Controls |
|---|---|---|---|
| **Data Tier 1 — Public** | Published filings, central-bank releases, public news | Approved cloud or internal LLMs | Standard provenance & date tagging |
| **Data Tier 2 — Internal** | Non-sensitive SOPs, general market research, internal training decks | Enterprise-contracted AI (zero-data-retention / no-training SLA) | Authentication + standard audit logs |
| **Data Tier 3 — Deal-Confidential** | Term sheets, due-diligence memos, IC decks, proprietary valuations | Private VPC / enterprise zero-retention endpoint + strict deal-team ACLs | Pre-retrieval ACLs, watermarking, immutable access logs |
| **Data Tier 4 — Restricted (MNPI & PII)** | Material Non-Public Information (live M&A), guarantor/client PII, KYC records | **Restricted VPC / approved local jurisdiction only**; PII redacted/tokenized before external API calls | Pre-retrieval ACLs, PII scrubbing, legal/compliance cross-border sign-off |

### Asia Cross-Border Privacy & Regulatory Reality *(Non-Legal Governance Reference)*
Routing raw deal documents containing client, director, or guarantor PII to an offshore LLM API is a **cross-border personal data transfer**. Consistent with Chapter 8's **four-tier classification** (full primary-source registry in [International & Asia AI Governance Landscape](/research/regulatory-and-standards-landscape)):
- **Binding National Laws:** Indonesia's pre-existing *UU PDP* (`UU No. 27/2022`, Art. 74 transition ended **17 October 2024**, already binding) alongside implementing *PP No. 33/2026* *(secondary-reported: Art. 225 effective 6 months post-promulgation on 16 January 2027; official JDIH gazette text pending direct verification)*; alongside distinct statutory privacy/AI regimes across Singapore (*PDPA*), Hong Kong (*PDPO*), Japan (*APPI*), South Korea (*PIPA* & *AI Basic Act* Act No. 20676, effective **22 January 2026**, applying extraterritorially under Art. 4(1) where foreign acts affect the Korean market or users, with high-impact loan screening under Art. 2(4)(g) scoped to **individuals' rights and obligations**), and China (*PIPL/DSL*).
- **Binding Sectoral Regulations:** Enforceable sector rules such as Indonesia's *POJK 11/POJK.03/2022* (**IT governance and third-party outsourcing for commercial banks**—not AI-specific requirements).
- **Regulator-Issued Supervisory Guidance & Voluntary Frameworks:** Banking AI guidance (Indonesia *OJK Apr 2025*, *MAS FEAT*, *HKMA GenAI Circular / ART*, *Japan FSA*) and voluntary guides (*ASEAN AI Guides*, *Japan METI/MIC v1.2*).
- **Advisor Rule:** Never let engineering connect a Data Tier 4 (PII/MNPI) repository to an offshore model endpoint without (1) automated PII redaction/tokenization at the boundary, or (2) formal local legal/compliance (`A`) clearance confirming lawful transfer basis.
- **Closing the Shadow AI Backdoor:** Ironclad Layer 1 vault controls fail if analysts copy Data Tier 3–4 deal PDFs into personal consumer chatbots. Pair technical Data Loss Prevention (DLP) egress controls with a fast, approved enterprise AI workspace—and maintain a live AI inventory covering shadow tools (consistent with Japan METI/MIC v1.2, 2026).

---

## 5. Securing RAG & Vector Databases *(Why Self-Hosting Alone Fails)*

A common executive misconception is: *"If we self-host the LLM inside our own cloud VPC, our data is safe."* **False.** Self-hosting stops data from leaving to an external model provider, but it does **zero** to stop **internal horizontal privilege escalation**—where an analyst outside a restricted M&A deal team queries the RAG assistant and receives confidential deal valuations pulled from an unpartitioned vector database.

To mitigate **OWASP `LLM02:2025`** and **`LLM08:2025` (*Vector and Embedding Weaknesses*)**, verify that IT or vendors enforce five conceptual security controls *(low-level implementation mechanics—such as `BM25`/cache predicates, `CDC/webhooks/ReBAC`, and `Vec2Text` protections—are documented for engineers in [Technical Reference Index §5](/references/technical-reference-index))*:

1. **Pre-Retrieval Document Access Filtering:** Every indexed document chunk must inherit the exact permissions of its source file and be filtered **before** search ranking—never filtered only after retrieval (post-filtering degrades quality and risks leaking that a restricted deal exists).
2. **Consistent Access Enforcement Across All Search & Cache Paths:** Enforce identical user-permission checks across every search path and saved-answer cache so an un-scoped cache never serves an Investment Director's confidential answer to an unauthorized user.
3. **Prompt Permission Revocation:** When an analyst leaves a deal team or resigns, access rights in the AI search store must revoke promptly (automated near-real-time sync)—never waiting for weekly manual batch updates.
4. **Protect AI Search Indexes Like Source Documents:** Because mathematical text representations (embeddings) can partially reconstruct original text if exposed, require IT/vendors to encrypt AI search stores at rest, lock down raw access, and include them in NDA deletion and retention schedules.
5. **Immutable Retrieval Audit Logs:** Log *who* queried, *which document IDs/versions* were retrieved, and *when*—essential for OJK, MAS, HKMA, and internal audit examinations.

---

## 6. Illustrative Scenario: Flat RAG Leak vs. Governed Deal Vault

> *Note: Composite Asia regional scenario for illustrating Layer 1 governance mechanics, not an empirical incident report.*

A regional investment firm deploys a self-hosted RAG assistant across its SharePoint folders using one shared service account:
- **Failure Path (Flat Index):** An analyst in the public-equities desk asks: *"Summarize our current exposure and valuation multiples for Southeast Asian cold-chain logistics."* Because the vector index dropped SharePoint folder ACLs, the assistant retrieves chunks from a restricted *Project Glacier* M&A folder (MNPI) alongside public reports—triggering an immediate compliance breach.
- **Governed Path (3-Gate Layer 1):** *Project Glacier* is tagged `Data Tier 4 (MNPI)` with deal-team-only ACLs enforced pre-retrieval across both BM25 and vector indexes. The public-equities analyst's query returns *only* Data Tier 1–2 permitted research, logs the retrieval audit trail, and never reveals that *Project Glacier* exists.

---

## 7. Trade-offs, Failure Modes & Strong Counterargument

### Key Trade-offs
- **Onboarding Friction vs. Breach Prevention:** Enforcing metadata schemas, lineage registration, and pre-retrieval ACLs slows adding new data sources from hours to days—yet prevents catastrophic MNPI leaks and silent data-staleness errors.
- **PII Redaction vs. Contextual Fidelity:** Scrubbing names at ingestion permanently reduces privacy risk, but in KYC or sponsor due diligence authorized teams need exact entity names; in those cases, enforce strict Data Tier 4 ACLs internally and redact only at external API boundaries.

### Strong Counterargument & Boundary Condition: *Governance Bottleneck on Public Research*
- **Counterargument:** *"If analysts must file BCBS 239 lineage tickets and legal transfer reviews just to test a new public macroeconomic API or scrape regional trade news, our intelligence team will move slower than competitors."*
- **Boundary Resolution:** Split your environment cleanly into two zones:
  - **Zone A — Public Research Sandbox (Data Tier 1 Only):** Fast self-service ingestion of verified public feeds with automated `as_of_timestamp` tagging and zero access to internal/deal data.
  - **Zone B — Governed Production & Deal Vault (Data Tiers 2–4):** Mandatory 3-Gate controls, BCBS 239 definitions, pre-retrieval ACLs, and cross-border compliance gates.

---

## 8. Advisor Action Protocol: The 8-Point Data Readiness Checklist

Require engineering and data owners to sign off on all eight items before approving a new data connector into the production AI-IDSS:

1. **Named Data Owner:** Is a specific business/data owner accountable for accuracy and definitions?
2. **Governed Definition:** Do key financial/risk fields match the organization's versioned dictionary?
3. **Lineage Recorded:** Can every aggregated figure be traced back to source system, version, and manual adjustments?
4. **Freshness SLA:** Are `as_of_timestamp` and normal vs. stress staleness thresholds automated and visible to users?
5. **Bias & Missingness Declared:** Are survivorship-bias status and missing-field rates explicitly documented?
6. **4-Tier Data Classification & DLP:** Is the source tagged (`Data Tier 1–4`), and are Data Tier 3–4 PII/MNPI items blocked—both via API routing and endpoint DLP—from ungoverned consumer or unauthorized offshore endpoints?
7. **Pre-Retrieval Access & Cache Parity:** Are source document permissions enforced pre-retrieval across all search paths and answer caches with prompt revocation sync?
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
  - *Whether dense vector embeddings legally constitute personal data under every Asian privacy regulator's enforcement practice:* **Unknown / Evolving**. **How your office should handle it:** treat embeddings generated from Data Tier 4 PII as PII (encrypt, enforce ACLs, honor deletion requests) and review quarterly with regional legal counsel.
- **Cross-references:**
  - **Previous Chapter:** [Chapter 9 — Anatomy of an AI-IDSS *(ENABLER)*](/chapters/chapter-09/)
  - **Next in Learning Path:** [Chapter 11 — Human-in-the-Loop & Decision Accountability](/chapters/chapter-11/)
  - **Related Economic Signal Feeds:** [Chapter 3 — Country Macroeconomics, Sector Microeconomics & AI-IDSS Signal Transmission](/chapters/chapter-03/)
  - **Primary Evidence Logs:** [Chapter 4 Evidence Review](/research/chapter-04-evidence) | [International & Asia AI Governance Landscape](/research/regulatory-and-standards-landscape)

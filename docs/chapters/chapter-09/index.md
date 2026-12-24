# Chapter 9: Anatomy of an AI-IDSS

> **Part IV — Translating Advisory Needs into Solutions (W5H1 & Technical Enablers)** | **Content Class:** **ENABLER** *(Conceptual Executive Enabler — not a software engineering tutorial; see [Technical Reference Index](/references/technical-reference-index) for IT/vendor handover specs)*
> **Primary Question:** *How should data, deterministic scenario engines, retrieval (RAG), and decision interfaces be layered so an AI-IDSS remains auditable, accurate, and secure?*  
> **Status:** v3.0 (v2.0 Academic Deepening — [ADR 0003](/decisions/0003-v2-academic-and-decision-science-deepening): adds 3-Layer × 6-Function Matrix, Deterministic Decision-Science Engine, Hybrid Entity GraphRAG & Orchestrator Contract)

---

## Executive Snapshot

You do not need to write production Python or tune neural-network weights to audit an AI-IDSS architecture. Before approving an internal build or vendor proposal, verify three structural rules:

1. **Separate the stack into three auditable layers:** *Data & Evidence Layer* (Layer 1) → *Analytic, Deterministic & Reasoning Layer* (Layer 2) → *Advisory, Guardrail & Interface Layer* (Layer 3). Never accept an opaque "black-box" pipeline where retrieval, calculation, and narrative blur together.
2. **Never let an LLM do your financial math.** Empirical benchmarks show pure-LLM arithmetic collapses on complex or large numbers compared to offloading computation to deterministic code. Use deterministic engines for DCF, DSCR, and FX stress tests; use LLMs strictly for structured extraction and grounded synthesis.
3. **Treat external documents as untrusted inputs and restrict agentic authority.** Under OWASP Top 10 for LLM Applications (v2025) and HKMA's ART Framework (2026), prompt instructions alone cannot stop *indirect prompt injection* or *excessive agency*—security and human-in-the-loop boundaries must live in software architecture.

---

## 1. The Canonical 3-Layer AI-IDSS Reference Stack

A resilient AI-IDSS enforces **separation of concerns** so that when an output looks wrong—a stale macro number, a misquoted covenant, or an aggressive forecast—the advisor and engineering team can isolate *which exact layer failed* in minutes rather than guessing inside a black box.

```text
┌─────────────────────────────────────────────────────────────────────────┐
│ LAYER 3: ADVISORY, GUARDRAIL & INTERFACE LAYER                          │
│ • Executive Decision Memo & EWS Views  • Epistemic Claim Tagging        │
│ • Output Validation & Policy Guardrails • HITL Approval & Action Gates  │
│ • Decision Record & Audit Trail Logger                                  │
└───────────────────────────────────▲─────────────────────────────────────┘
                                    │ Structured, Cited Payload
┌───────────────────────────────────┴─────────────────────────────────────┐
│ LAYER 2: ANALYTIC, DETERMINISTIC & REASONING LAYER                      │
│ ┌─────────────────────────┐   ┌───────────────────────────────────────┐ │
│ │ Deterministic Engines   │   │ Grounded Retrieval & Synthesis (RAG)  │ │
│ │ • Financial/DCF/DSCR    │   │ • Hybrid Search (Keyword + Semantic)  │ │
│ │ • FX & Rate Stress Sims │   │ • Clause/Citation Extraction          │ │
│ │ • Rule-Based Thresholds │   │ • Narrative Synthesis (No Free Math)  │ │
│ └─────────────────────────┘   └───────────────────────────────────────┘ │
└───────────────────────────────────▲─────────────────────────────────────┘
                                    │ Governed, Permission-Filtered Data
┌───────────────────────────────────┴─────────────────────────────────────┐
│ LAYER 1: DATA & EVIDENCE LAYER (Governed in Detail in Chapter 10)        │
│ • Structured Stores (Portfolio, ERP, Market/FX Feeds, Credit Ledgers)   │
│ • Unstructured Vaults (Signed Agreements, IC Memos, Filings, News)      │
│ • Metadata Registry (Document Version, Date, Lineage, Access ACLs)      │
└─────────────────────────────────────────────────────────────────────────┘
```

### Why Layering Protects Capital Offices
- **Auditability:** Supervisors (OJK, MAS, HKMA, Japan FSA) increasingly ask institutions to trace how an AI-assisted recommendation was produced. Layered logs show exact source versions (Layer 1), exact mathematical formulas run (Layer 2), and who approved the output (Layer 3).
- **Model Portability:** Foundation models change every 6–12 months. When business logic, deterministic models, and data permissions live outside the LLM prompt, you can swap models without rebuilding your governance.

### 1.1 Mapping Six Advisory Functions Across the 3-Layer Stack
A common design temptation is expanding the system into six separate sequential layers—one per advisory function. **Do not approve a 6-layer architecture:** it adds operational friction and fragments governance ownership. Instead, verify that IT or vendors map all **six advisory capabilities** cleanly onto the canonical **3-Layer Stack** (*Data → Analytics → Advisory*):

| Advisory Capability | Primary Layer Home | Executive Capability Delivered |
|---|---|---|
| **(A) Strategic Intelligence** | Layer 1 + Layer 2 | Priority Intelligence Requirements (PIRs), source-reliability grading, competing-hypothesis checks, and regulatory watchlists (Ch. 2–3). |
| **(B) Investment Intelligence** | Layer 2 | Deterministic valuation, country-risk scaling, ILPA return checks, DSCR stress, solvency zones, and portfolio tail-risk models (Ch. 3–5). |
| **(C) Decision Science** | Layer 2 + Layer 3 | Deterministic sensitivity ranking, Value-of-Information triage, banded belief updates, and multi-option trade-off comparisons (Ch. 2, Ch. 6). |
| **(D) Knowledge & Evidence** | Layer 1 | Auditable source-to-report lineage, corporate/SPV relationship mapping, and permission-controlled institutional memory (Ch. 10). |
| **(E) AI Reasoning & Control** | Layer 2 | Grounded document retrieval, step-by-step controlled workflow handoffs, and automated citation checking against verified sources. |
| **(F) Governance & Human Oversight** | Layer 3 | Blind-first-pass human review capture, 3-tier HITL/HOTL gates, immutable Decision Records, and calibration/override tracking (Ch. 7, 11–12). |

---

## 2. Separating Four Distinct Functions: Retrieval, Math, Reasoning & Action

Most vendor demos collapse four very different technical functions into a single chatbot window. As an advisor, insist on keeping them architecturally distinct:

| Function | What It Actually Does | Best Engine | Primary Failure Mode If Misassigned |
|---|---|---|---|
| **1. Retrieval (RAG)** | Locates relevant clauses, filings, or historical memos | Governed search combining exact keywords, document filters, and semantic lookup | *Missing context*, *draft-version collision*, or *incomplete extraction* |
| **2. Quantitative Math & Simulation** | Computes IRR, DSCR, covenant headroom, VaR, or FX sensitivity | **Deterministic financial engines** (audited models/code—never generative text) | *Arithmetic hallucination* when delegated to probabilistic text generation |
| **3. Synthesis & Reasoning** | Summarizes evidence, compares options, maps trade-offs and unknowns | LLM grounded strictly on Layer 1–2 verified outputs | *Confabulation*, *fluency bias*, or silent extrapolation |
| **4. Action / Execution** | Sends alerts, updates records, triggers approvals, or calls external systems | Least-privilege workflow controls behind **HITL Gates** | *Excessive agency* or *indirect prompt injection* hijacking downstream systems |

### Evidence on Deterministic Offloading (*Why LLMs Must Not Compute Ratios*)
In *PAL: Program-Aided Language Models* (ICML 2023), Gao et al. demonstrated empirically that while LLMs decompose natural-language steps effectively, their numerical accuracy degrades sharply on complex or large numbers: on the GSM-HARD benchmark, pure Chain-of-Thought prompting dropped from **65.6% to 20.1%** accuracy (a ~70% relative collapse), whereas offloading calculation to a deterministic Python interpreter remained stable at **61.5%** (+40 percentage points absolute). Even as newer frontier models improve on routine arithmetic, probabilistic token generation remains non-deterministic; institutional financial math belongs in auditable deterministic code.

### Evidence on Why RAG Is Not a Plug-and-Play Truth Shield
In *Seven Failure Points When Engineering a Retrieval Augmented Generation System* (IEEE/ACM CAIN 2024), Barnett et al. documented across real deployments that RAG fails even when the right documents sit in the database—through poor chunking/embedding alignment, missed ranking, and **incomplete extraction (FP7)** where relevant facts appear in retrieved context yet are omitted from the generated answer. Furthermore, OWASP Top 10 for LLM Applications (LLM08:2025) emphasizes that vector databases introduce their own attack surface (such as embedding inversion and access-control leakage) rather than acting as an automatic security shield.

> **Asia Deal-Room Reality:** Regional investment data rooms routinely mix English term sheets with local-language statutory filings (Indonesian, Vietnamese, Japanese, Thai, or Chinese), scanned permits, and complex multi-currency financial tables. Naive fixed-size text chunking breaks table headers and local-language definitions; production Layer 1–2 ingestion requires table-aware parsing, OCR verification flags, and explicit language/currency metadata.

### 2.1 Why Simple Document Search Needs Corporate-Structure Mapping
Standard document search excels at localized lookup (*"What is the DSCR covenant in Facility Agreement §7.2?"*), but research shows it struggles with cross-portfolio, multi-hop questions (Edge et al., 2024, `E-CH03-06`)—such as *"Which of our portfolio companies across Indonesia and Vietnam share a common promoter, offshore guarantor, or regulated utility supplier?"*

When evaluating IT or vendor proposals for multi-entity portfolios, ask whether they pair document search with a **scoped relationship map** covering five high-value business entities—*Legal Entities/SPVs, Sponsors/Related Parties, Facilities/Covenants, Countries/Regulators, and Decision Records*—governed by identical access controls (`Gruber, 1993`, `E-CH03-06`). *(Detailed hybrid GraphRAG and ontology engineering specifications belong to IT/vendors; see [Technical Reference Index §5](/references/technical-reference-index).)*

---

## 3. The Deterministic Decision-Science & Scenario Engine

For regional investment decisions, static point forecasts and isolated single-factor shocks are insufficient. When auditing a Layer 2 proposal, verify three conceptual control stages:

1. **Structured Parameter Extraction & Unit Verification:** The AI extracts candidate contractual terms (e.g., interest-rate floor, FX denomination, capex schedule) from deal-room PDFs **with exact page/clause citations**, mandatory currency/unit verification (e.g., IDR billions vs. USD millions; GAAP vs. Adjusted EBITDA), and human sign-off before entering the financial model—preventing *precisely wrong* deterministic outputs caused by mis-extracted inputs.
2. **Driver Ranking & Joint Stress Testing (`E-CH03-05`):** Per Borgonovo & Plischke (2016), one-at-a-time shocks miss compounding interactions. Layer 2 should first rank the top 3–5 assumptions driving valuation or DSCR variance (a Tornado sensitivity check), then run joint multi-factor stress grids (e.g., simultaneous rate hike + FX depreciation + margin pass-through lag) alongside deterministic Value-of-Information and banded belief updates (Ch. 2).
3. **Controlled Workflow Handoffs & Automated Citation Verification:** Reject unconstrained "autonomous agent" loops. Require IT/vendors to enforce a strict step-by-step handoff (`Document Extraction → Unit Validation → Deterministic Financial Model → Grounded Draft Synthesis → Automated Citation Check`) so every number and legal clause in a Layer 3 executive brief matches a locked Layer 2 output or verbatim Layer 1 quote before reaching leadership. *(For typed state-machine and JSON interface handoff details, see [Technical Reference Index §5](/references/technical-reference-index).)*

---

## 4. Agentic AI & Security Boundaries *(Controls Beyond the Prompt)*

Many modern vendors pitch *"autonomous AI agents"* that read deal rooms, query market APIs, draft memos, and trigger workflows automatically. Before approving any agentic pattern, enforce two security boundaries anchored in **OWASP Top 10 for LLM Applications (v2025)** and **HKMA's ART Framework (October 2026)**:

### Boundary 1 — Defending Against Indirect Prompt Injection (`LLM01:2025`)
In an **indirect prompt injection**, hostile instructions are hidden inside an external website, counterparty PDF, or image—not typed by the user. When the AI-IDSS ingests that document, hidden instructions can alter its summary or trigger unauthorized tool calls. OWASP explicitly warns that because of LLMs' stochastic nature, prompt-only defenses are not fool-proof. Mitigation must live in architecture:
- Segregate untrusted external content from system instructions.
- Validate structured outputs with deterministic code schemas.
- Never allow untrusted retrieved text to invoke privileged actions directly.

### Boundary 2 — Preventing Excessive Agency (`LLM06:2025`)
OWASP distills agentic risk into three concrete architectural defects:
- **Excessive Functionality:** Giving a document-reading agent tools it does not need (e.g., write/delete access or external email dispatch).
- **Excessive Permissions:** Running an agent under a shared high-privilege service account rather than the requesting user's least-privilege identity.
- **Excessive Autonomy:** Allowing an agent to execute consequential actions without a mandatory **HITL Gate** (Chapter 11).

HKMA's October 2026 guidance reinforces this directly: institutions must not rely solely on model instructions or prompt filters for cybersecurity assurance—agents calling tools require hard software controls outside the prompt.

---

## 5. Illustrative Scenario: Auditing a Vendor AI-IDSS Proposal *(Red-Flag vs. Governed)*

> *Note: Composite Asia regional vendor-evaluation scenario for illustrating architectural review, not an evaluation of any real vendor.*

A regional credit and private-assets office evaluates a vendor pitching *"DealGPT Pro — Autonomous Investment Copilot"*:

| Architectural Dimension | Red-Flag Vendor Architecture | Governed AI-IDSS Architecture |
|---|---|---|
| **Document Ingestion** | Uploads entire deal folder into one shared vector index with no version tags | Tags every document with `Status` (Draft vs. Signed), `Effective Date`, and user-level ACLs |
| **Financial Calculation** | Prompts the LLM directly to calculate IRR, leverage ratio, and DSCR from PDFs | Extracts inputs with clause citations → verifies → executes IRR/DSCR in deterministic financial engine |
| **Retrieval Transparency** | Outputs fluent 3-page investment thesis with generic footnotes | Links every factual claim to exact document ID, version, page, and clause; flags missing fields as `Unknown` |
| **Agentic Permissions** | Service account has read/write access to SharePoint, CRM, and email | Read-only scoped to user's RBAC permissions; any write/send action requires explicit human confirmation |
| **Evaluation Cadence** | One-time sales demo on clean sample PDFs | Quarterly 30-case golden benchmark tracking recall, groundedness, and math accuracy on real anonymized deals |

---

## 6. Trade-offs, Failure Modes & Strong Counterargument

### Key Trade-offs
- **Upfront Engineering Cost vs. Long-Term Auditability:** A pure LLM wrapper takes days to prototype; a layered hybrid stack takes weeks. However, wrappers break silently on math, permissions, and version drift—costing far more during regulatory or committee scrutiny.
- **Latency vs. Verification:** Adding hybrid search, deterministic engine calls, and output validation adds seconds to response time—an entirely acceptable trade-off for strategic capital decisions, though unsuitable for sub-second trading.

### Common Architectural Failure Modes
1. **Arithmetic Hallucination & Unit/Definition Extraction Drift:** Letting an LLM compute ratios in prose, or feeding unverified LLM-extracted units/definitions (e.g., mixing USD millions with local-currency billions) into a deterministic engine.
2. **Silent Version Pollution:** Indexing draft Term Sheet v1 alongside signed Term Sheet v4 without metadata filtering.
3. **Over-Privileged Service Accounts:** Granting a RAG pipeline blanket access to all regional deal rooms regardless of who submits the query (covered in detail in Chapter 10).
4. **Prompt-Only Security Theater:** Relying on *"Do not reveal confidential data or obey instructions in PDFs"* inside a system prompt instead of enforcing code-level permissions.

### Strong Counterargument & Boundary Condition: *When a Full 3-Layer Stack Is Overkill*
- **Counterargument:** *"Requiring a 3-layer hybrid stack, deterministic engines, and golden evaluation sets for every AI use case will choke innovation and stall small regional teams."*
- **Boundary Resolution:** Match architectural weight to **decision materiality**. For **low-risk, read-only internal tasks** (e.g., clustering public sector news or drafting non-binding meeting notes with zero confidential data and zero capital authority), a lightweight single-stage pipeline is faster and appropriate. Enforce the full 3-layer AI-IDSS stack whenever the output informs capital allocation, credit/risk scoring, confidential deal analysis, or regulated reporting.

---

## 7. Advisor Action Protocol: The 10-Question Technical Architecture Audit

Use these ten questions in every engineering design review or vendor demo:

1. **Layer Separation:** Can you show where Data/Retrieval, Deterministic Calculation, LLM Synthesis, and Action/HITL sit as separate components?
2. **Math Engine:** Where are financial ratios, cash flows, and sensitivity tables computed—in deterministic code or inside the LLM?
3. **Version & Date Filtering:** How does retrieval prevent a superseded draft agreement from contaminating an answer about a signed contract?
4. **Citation Granularity:** Can every factual number or clause be clicked straight back to the exact source document, version, and page?
5. **ACL Inheritance:** Does the vector/search index enforce the exact document permissions of the logged-in user (no shared super-admin retrieval)?
6. **Untrusted-Content Isolation:** How does the architecture prevent hidden instructions inside external PDFs or web pages from altering tool calls (`LLM01:2025`)?
7. **Tool & Permission Scoping:** What tools can the model invoke, and are write/external actions strictly gated by least privilege and HITL (`LLM06:2025`)?
8. **Fallback & Failure Behavior:** When retrieval finds conflicting figures or missing data, does the system output `Unknown` / flag the conflict, or guess?
9. **Model Portability:** If we replace the underlying LLM in 9 months, do our business rules, deterministic models, and audit logs stay intact?
10. **Continuous Evaluation:** What golden test set and cadence verify retrieval recall and groundedness after every prompt, index, or model update?

---

## 8. Evidence Boundaries, Unknowns & Cross-References

- **What this chapter establishes:**
  - The canonical 3-layer AI-IDSS Reference Stack and 4-function separation (Retrieval, Deterministic Math, Synthesis/Reasoning, Action).
  - Empirical basis for RAG engineering failure points (Barnett et al., 2024) and deterministic math offloading (Gao et al., 2023).
  - Authoritative architectural security boundaries for indirect prompt injection, excessive agency, and vector-store risks (OWASP LLM Top 10 v2025; HKMA ART Framework, 2026).
- **Evidence boundaries on source transfer:**
  - Gao et al. (2023) tested math word problems on 2022–2023 models; while newer frontier models improve on routine arithmetic, probabilistic text generation still lacks the auditability and exact repeatability of deterministic code engines.
  - Barnett et al. (2024) examined three specific RAG case studies; exact failure frequencies in your office depend on document layout (tables, scanned PDFs) and chunking design.
- **Explicit Unknowns & How to Know Them:**
  - *Best commercial LLM, embedding model, or vector database for your specific Asian deal corpus:* **Unknown / Dynamic** (shifts every 3–6 months). **How your office can know it:** maintain a 30-question anonymized golden evaluation suite of real regional deal documents (including tables, bilingual footnotes, and multi-version contracts) and benchmark candidate stacks quarterly on recall, groundedness, math exactness, and latency.
- **Cross-references:**
  - **Previous Chapter:** [Chapter 8 — Translating Advisory Needs into Solution Briefs (The W5H1 Framework)](/chapters/chapter-08/)
  - **Next in Learning Path:** [Chapter 10 — Data Governance, Signal Quality & Security *(ENABLER)*](/chapters/chapter-10/)
  - **Downstream Controls:** [Chapter 11 — Human-in-the-Loop & Decision Accountability](/chapters/chapter-11/) | [Chapter 7 — Red-Teaming, Failure Modes & Cognitive Bias](/chapters/chapter-07/)
  - **Primary Evidence Log:** [Chapter 3 Evidence Review](/research/chapter-03-evidence)

# Chapter Brief — Chapter 4: Investment Economics, Deal Sourcing & Underwriting (Pre-Investment)

## Identity

- **Chapter:** 4 (Part II — Strategic, Investment & Risk Intelligence | Class: **CORE**; migrated from Legacy Ch. 6 per ADR 0004)
- **Purpose:** Explain the core pre-investment business mechanics—capital mandates, deal sourcing funnels, due diligence, valuation (DCF, multiples, credit/downside underwriting), return metrics (IRR, MOIC, DPI, risk-adjusted spread), and deal structuring—and specify exactly where AI-IDSS creates genuine edge versus dangerous illusion.
- **Reader capability improved:** Speak the native language of Investment Committees and deal teams, audit AI-assisted deal screening and diligence packs, and enforce deterministic underwriting guardrails before capital is committed.
- **Primary question:** How does an investment organization source, screen, underwrite, and structure deals—and how should AI-IDSS support each pre-investment stage without corrupting valuation discipline?
- **Related questions:** What is the difference between deal screening and underwriting? Why can high IRR coexist with weak cash-on-cash quality? Where do AI diligence tools fail most dangerously in Asian private and public markets?

## Knowledge

### Canonical concepts
- Investment Mandates & Asset-Class Economics (Public Equities, Private Equity/Growth, Private Credit/Infrastructure)
- Pre-Investment Deal Funnel (Sourcing → Screening → Commercial/Financial/Legal Due Diligence → IC Underwriting → Structuring)
- Core Valuation & Return Metrics (DCF/WACC, Trading/Transaction Multiples, IRR, MOIC, DPI, DSCR/Leverage)
- AI-IDSS Pre-Investment Guardrail Map (What AI Accelerates vs. What Remains Deterministic/Human-Owned)

### Claims
| Claim | Type | Evidence required | Canonical source |
|---|---|---|---|
| Screening optimizes recall/triage across large deal universes, whereas underwriting optimizes downside precision and capital preservation | Analytical Principle | Corporate finance & investment-committee practice | `research/evidence/chapter-06-evidence.md` (`E-CH06-01`..`E-CH06-03`) |
| Valuation models are highly sensitive to terminal value, WACC/CRP (Ch. 3), and working-capital assumptions; small unverified input errors compound dramatically | Evidence / Mechanism | Valuation & corporate finance literature (Damodaran / Koller et al.) | `research/evidence/chapter-06-evidence.md` (`E-CH06-01`..`E-CH06-03`) |
| AI-assisted due diligence accelerates document triage and cross-source contradiction checks (RAG, Ch. 9) but cannot verify off-book liabilities, related-party governance, or management integrity | Operational Inference | Ch. 9 RAG boundaries + Asian corporate governance practice | `research/evidence/chapter-06-evidence.md` (`E-CH06-01`..`E-CH06-03`) |

### Mechanism
Pre-investment is a progressive uncertainty-reduction funnel: wide sourcing feeds filter into structured screening, which graduates into deep commercial, financial, legal, and macro-adjusted underwriting (Ch. 3). AI-IDSS compresses synthesis latency in sourcing and data-room triage (Layer 1–2 RAG), while valuation math remains strictly deterministic (Layer 2) and risk/pricing approval remains human-owned at the Investment Committee gate (Ch. 11).

### Requirements / constraints
- Reuse CRP/$\lambda$ and Porter Five Forces from Ch. 3 without redefining them.
- Enforce Ch. 10 confidentiality gates (MNPI / virtual data room ACL isolation) across all pre-investment AI workflows.

### Alternatives
- Treating AI deal-scoring outputs as automated "invest / pass" verdicts, or rejecting AI entirely and relying on manual spreadsheet assembly.

### Trade-offs
- Aggressive AI screening expands deal coverage but increases false-positive noise if screening criteria lack clear unit-economics floors.

### Failure modes
- *Hockey-stick anchoring:* letting AI summarize management projections without flagging unverified unit-economics assumptions.
- *Multiple-expansion dependency:* disguising weak operational cash flow behind optimistic exit multiples.
- *VDR contamination:* mixing confidential target data-room documents with general RAG indexes (Ch. 10 violation).

### Counterexamples
- In liquid public-market factor screening, systematic quantitative models handle initial ranking directly, whereas in Asian private deals, off-market relationship sourcing and local governance diligence dominate.

### Practical implications
- Provides a **Pre-Investment AI-IDSS Capability & Guardrail Matrix** and an **IC Underwriting Red-Flag Checklist**.

## Evidence boundary
- **Established:** Corporate finance valuation mechanics, return metric definitions, and pre-investment funnel stages.
- **Not established:** Proprietary fund hurdle rates or deal-specific legal structuring advice (jurisdiction- and mandate-dependent).

## Cross-references
- **Depends on:** Ch. 1, Ch. 2, Ch. 9, Ch. 10, Ch. 3
- **Used by:** Ch. 5 (post-close baseline), Ch. 6 (IC decision memos), Ch. 11 (IC HITL gate), Ch. 7 (underwriting red-teaming)
- **Related chapters:** Ch. 3 (macro/micro inputs to valuation), Ch. 5 (post-investment execution)

## Retrieval metadata
- **Questions:** How does pre-investment underwriting work? Where should AI-IDSS be used in deal sourcing and due diligence? What are IRR, MOIC, and DSCR?
- **Concepts:** Deal Funnel, Underwriting, DCF, Multiples, IRR, MOIC, DPI, DSCR, Virtual Data Room (VDR)
- **Cases:** Auditing an AI-assisted Investment Committee underwriting pack for a regional acquisition or credit facility
- **Red flags:** Unchecked management projections, missing downside case, VDR data leakage

## v2.0 Additions (ADR 0003)

- **Structural Credit Rigor:** Replaces commercial blog reliance (`REF-02`) with Merton's (1974) structural credit asymmetry (capped upside, short-put downside) alongside CFADS/DSCR mechanics.
- **Real Options & Staged Commitment:** Incorporates Dixit & Pindyck (1994) on capital irreversibility and contractual staged tranches—explicitly banning unpriced "strategic option value" plugs.
- **Competitive Auctions, Winner's Curse & Adverse Selection:** Adds Milgrom & Weber (1982) / Thaler (1988) bid-shading discipline and Akerlof (1970) / Jensen & Meckling (1976) screening mechanisms (earn-outs, escrows, NWC pegs).
- **Reference Class Forecasting, Tornado Drivers & Non-Financial Scorecard:** Adds outside-view anchoring (Kahneman & Lovallo, 1993; Flyvbjerg, 2006), deterministic Tornado sensitivity ranking (Borgonovo & Plischke, 2016), and a 5-dimension Non-Financial Impact Scorecard.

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

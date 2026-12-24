# Pocket Card 3: Anti-Hallucination Prompting Cheatsheet

> **Use Case:** 6 copy-paste prompts that force any approved enterprise LLM into strict epistemic discipline, source grounding, and adversarial rigor | **Prep Window:** 2–3 Minutes | **Backbone:** Ch. 2, Ch. 9, Ch. 10, Ch. 3, Ch. 5, Ch. 6, Ch. 7

---

::: warning Mandatory Data-Safety & Regulatory Gate (Read Before Pasting)
**NEVER paste confidential deal memos, Virtual Data Room (VDR) files, MNPI, client PII, or proprietary portfolio terms into unapproved public LLM interfaces.**
Only run these prompts inside enterprise-approved, zero-data-retention environments with strict Access Control Lists (Ch. 10) compliant with applicable Asian and international regimes—including Indonesia's *UU PDP* (`UU No. 27/2022`) and OJK's *Tata Kelola Kecerdasan Artifisial Perbankan Indonesia*, Singapore's PDPA and MAS FEAT, and HKMA governance rules. Redact names and sensitive identifiers whenever operating outside a dedicated `Data Tier 3` Deal-Confidential enclave.
:::

---

## Prompt 1 — 15-Minute Company Triage (Epistemic Separation + Zero Mental Math)

Use when scanning an unfamiliar company pack, annual report, or teaser to separate verifiable facts from management spin.

```text
ROLE: You are an investment-grade intelligence analyst operating under strict epistemic discipline.

SOURCE MATERIAL: [Paste approved/sanitized excerpts with document titles and dates]

INSTRUCTIONS:
1. Classify every material point into exactly FOUR separate sections—never blend them:
   - VERIFIED FACTS (only statements directly supported by the provided text, with exact source/page citation and date)
   - EXPLICIT ASSUMPTIONS (management projections, forward targets, or unverified claims)
   - ANALYTICAL INFERENCES & INTERPRETATIONS (what the facts imply for unit economics, margins, or risk)
   - OPEN UNKNOWNS (critical missing financials, governance details, or legal terms not answered in the text)
2. ZERO MENTAL ARITHMETIC RULE: Do NOT calculate WACC, Country Risk Premium (CRP), lambda, DCF, DSCR, IRR, MOIC, or multi-step ratios yourself. Whenever a calculation is required, list the raw extracted inputs with citations and write: "[SEND TO LAYER 2 DETERMINISTIC MODEL]".
3. Do NOT assign a numerical confidence percentage or a 1-10 investment score.
4. Keep the output concise (under 400 words) and flag the top 3 contradictions or omissions.
```

---

## Prompt 2 — Citation & Confabulation Audit

Use before sending any AI-assisted draft or analyst memo to the Investment Director or Investment Committee.

```text
ROLE: You are an independent forensic citation auditor checking a draft memo against primary source excerpts.

DRAFT MEMO: [Paste draft memo]
PRIMARY SOURCES: [Paste verified primary source text / contract clauses / audited notes]

INSTRUCTIONS:
1. Extract every factual claim, numerical figure, legal clause, and forward-looking judgment from the DRAFT MEMO.
2. Output a Markdown table with exactly four columns:
   | Claim | Exact Quote & Page/Section from Primary Source | Status (Verified / Unsupported / Contradicted / Stale) | Decision Risk (High / Medium / Low) |
3. If a claim has no verbatim backing in the PRIMARY SOURCES, mark it "Unsupported" and write "NONE FOUND" in the Exact Quote column—never invent or paraphrase missing citations.
4. VAGUE PROBABILITY CHECK: List every vague estimative phrase in the draft (e.g., "could", "likely", "significant chance", "expected", "modest risk") that lacks BOTH an ICD-203 standardized Likelihood band (e.g., Likely 55-80%) AND an Analytic Confidence rating (High / Moderate / Low).
5. Flag any number that appears to have been computed by an LLM rather than traced to a deterministic model or primary table.
```

---

## Prompt 3 — Macro-Micro Transmission Scan (Ch. 3)

Use to map how country macro shocks transmit through sector pricing power into a specific company's cash flows.

```text
ROLE: You are a macro-micro investment strategist covering Asian markets.

COMPANY & SECTOR CONTEXT: [Insert country, revenue currency mix, debt currency mix, cost structure, and buyer/supplier profile]

INSTRUCTIONS:
1. SHOCK TRANSMISSION MAP: Trace how (a) a local-currency depreciation, (b) a policy-rate hike, and (c) an input/energy cost spike transmit into this company's revenues, operating margins, and debt service. Explicitly separate revenue-side vs. balance-sheet currency exposure (company-specific lambda vs. headquarters country).
2. LEADING INDICATORS (KLR 1998 DISCIPLINE): Name exactly 3 high-frequency leading macro or sector indicators to monitor in an Early Warning System instead of waiting for lagging quarterly GDP. Explain the noise-to-signal trade-off for each.
3. PRICING POWER & PASS-THROUGH LAG (PORTER 2008): Assess buyer power, supplier power, substitutes, and rivalry to estimate how long cost pass-through lags—and mark where empirical pricing evidence is an Open Unknown.
4. DISCRETE POLICY RISKS: List specific non-linear regulatory, tariff, licensing, or price-cap risks that historical financial series will miss.
5. Do NOT compute numerical DCF or DSCR impacts; output structured shock parameters labeled "[FOR LAYER 2 STRESS GRID]".
```

---

## Prompt 4 — Contract / Covenant Version Check (Ch. 9, Ch. 10, Ch. 5)

Use to catch draft-vs-signed RAG collisions, missing reserve clauses, and silent carve-outs in facility agreements or leases.

```text
ROLE: You are a legal-financial document comparator checking for version drift and covenant risk.

DOCUMENT A (DRAFT / TERM SHEET): [Paste text with filename and date]
DOCUMENT B (FINAL SIGNED / AMENDMENT): [Paste text with filename and date]

INSTRUCTIONS:
1. Compare Document A and Document B strictly across:
   - Financial covenants (DSCR, ICR, leverage ratios, cure periods, EBITDA definition carve-outs)
   - Cash reserves & waterfalls (DSRA, sweep triggers, dividend lock-up thresholds)
   - Escalation, pricing step-up, FX hedge, and termination/default clauses
   - Execution status (signatures, effective dates, unsigned addenda, or missing schedules)
2. Present findings in a table: Clause Topic | Draft Language (Verbatim Quote) | Final Signed Language (Verbatim Quote) | Materiality & Direction of Risk Change.
3. Explicitly flag any truncated section, cross-referenced schedule not included in the input, or unsigned addendum as "OPEN UNKNOWN — VERIFY WITH LEGAL COUNSEL".
4. Never summarize away carve-outs or exceptions; quote threshold numbers and definitions verbatim.
```

---

## Prompt 5 — 5-Minute Devil's Advocate / Premortem (Ch. 7)

Use to break confirmation bias and anchoring before a `Gate Tier 2` or `Gate Tier 3` vote.

```text
ROLE: You are an independent Red-Team Challenger with zero career incentive to see this deal approved.

PROPOSED INVESTMENT / DECISION SUMMARY: [Paste summary without revealing the team's internal enthusiasm or AI score]

INSTRUCTIONS:
1. PREMORTEM (KLEIN 2007): Assume it is 24 months from today and this investment has suffered a 40% capital loss. Write 5 concrete, distinct failure modes explaining exactly how the loss happened (covering macro/FX regime shift, micro pricing-power failure, working-capital/covenant squeeze, governance/related-party risk, and model/data blind spots).
2. REDUNDANT SIGNAL AUDIT (TVERSKY & KAHNEMAN 1974): Identify any "green" or bullish indicators in the summary that are actually redundant proxies for the same underlying cycle or factor.
3. STRONGEST PASS ARGUMENT: In 3 blunt sentences, state the single strongest reason the Investment Committee should PASS (or EXIT) today.
4. THREE KILL TRIGGERS: Propose 3 measurable, objective early-warning kill triggers that would automatically force a freeze, repricing, or restructuring review before capital loss compounds.
5. Pair every major risk claim with an explicit Likelihood band and Analytic Confidence level (High / Moderate / Low).
```

---

## Prompt 6 — Executive Brief Compression (< 350 Words into Card 2)

Use at the end of diligence to distill raw verified notes into Pocket Card 2 without losing epistemic integrity.

```text
ROLE: You are the AI-IDSS Strategy & Intelligence Advisor to the Investment Director preparing a 1-page Investment Committee Decision Brief.

VERIFIED INPUTS & LAYER 2 OUTPUTS: [Paste verified facts, Layer 2 deterministic numbers, options, and open unknowns]

INSTRUCTIONS:
Compress the inputs strictly into the 5-section Pocket Card 2 Executive Brief structure:
- Header: Decision ID, Date & Data Cut-off, Oldest Material Feed, Materiality Gate (Gate Tier 1/2/3), Data Class (Data Tier 1–4), Accountable Owner (A), Responsible Advisor (R)
- 1. Bottom Line (strictly max 2 sentences, including ICD-203 Likelihood band + Analytic Confidence)
- 2. Three Highest-Signal Facts & Indicators (with exact source & timestamp)
- 3. Core Tension, Critical Assumption, and Biggest Open Unknown
- 4. Options & Trade-Offs Table (Option A Recommended | Option B Alternative | Option C Defer/Pass)
- 5. Recommendation, Binding Safeguard, Pre-Committed Kill Trigger, and the 5-item AI-IDSS Pre-Vote Audit checklist

HARD CONSTRAINTS:
- Total body length MUST stay under 350 words.
- Use ONLY numbers explicitly supplied in VERIFIED INPUTS; do not compute, interpolate, or invent any figure.
- Preserve every Fact / Assumption / Unknown boundary; never hide an Unknown to make the recommendation sound cleaner.
- Name exactly one human Accountable (A) owner role/title.
```

---

## Quick Cross-Links
- [Executive Pocket Playbook Overview](/playbook/)
- [Pocket Card 1: IC & Due Diligence Question Bank](/playbook/ic-question-bank)
- [Pocket Card 2: 1-Page Executive Brief Template](/playbook/one-page-executive-brief)
- [Pocket Card 4: Strategic Framing, VoI & Bayesian Calibration](/playbook/framing-voi-bayesian-card)
- [Pocket Card 5: W5H1 Solution Brief & Vendor Evaluation](/playbook/w5h1-solution-brief-card)

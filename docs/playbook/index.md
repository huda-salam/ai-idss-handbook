# Executive Pocket Playbook

> **Companion Edition:** Aligned with [ADR 0004](/decisions/0004-executive-first-12-chapter-architecture) *(12 Chapters / 5 Parts; expands the v2.0 4-card baseline with Pocket Card 5)* | **Audience:** Investment Director & AI-IDSS Strategy & Intelligence Advisor | **Prep Window:** 2–4 Minutes per Card

---

## Why This Playbook Exists

The [AI-IDSS Handbook](/chapters/chapter-01/) spans **12 chapters across 5 parts** (per [ADR 0004](/decisions/0004-executive-first-12-chapter-architecture))—built for executive decision framing, macro-micro and investment intelligence, intelligent advisory, W5H1 solution translation, and regulatory alignment. Before a live Investment Committee (IC) vote, portfolio covenant review, or IT/vendor commissioning meeting, however, an advisor rarely has an hour to re-read full chapters.

This **Executive Pocket Playbook** distills the handbook's highest-leverage controls into **five plug-and-play field cards** designed for **2–4 minute pre-meeting execution**. Every card enforces the full Book OS epistemic taxonomy (`Fact`, `Assumption`, `Evidence`, `Inference`, `Interpretation`, `Judgment`, `Recommendation`, `Unknown`), clear separation between **Decision Materiality Gates (`Gate Tier 1–3`, Ch. 11)** and **Data Confidentiality Classes (`Data Tier 1–4`, Ch. 10)**, and single-owner human accountability (`A`).

---

## Quick-Routing Table

| Immediate Task | Pocket Card | Prep Window | Handbook Chapters Backing |
|---|---|---|---|
| **Challenge a deal deck, IC memo, or portfolio update live** | [Pocket Card 1: IC & Due Diligence Question Bank](/playbook/ic-question-bank) | 2–3 min | Ch. 3 (Macro/Micro), Ch. 4 (Underwriting), Ch. 5 (Portfolio & Exit), Ch. 11 (HITL), Ch. 7 (Red-Teaming) |
| **Compress complex analysis into an executive-ready decision note** | [Pocket Card 2: 1-Page Executive Brief Template](/playbook/one-page-executive-brief) | 3–4 min | Ch. 2 (Epistemic Discipline), Ch. 3–5 (Core Investment), Ch. 6 (Decision Memos), Ch. 11 (Decision Records) |
| **Run fast, safe LLM triage, citation checks, or premortems** | [Pocket Card 3: Anti-Hallucination Prompting Cheatsheet](/playbook/anti-hallucination-prompt-cheatsheet) | 2–3 min | Ch. 2 (Evidence Boundaries), Ch. 9 (RAG & Layer 2), Ch. 10 (Data Governance), Ch. 7 (Premortem) |
| **Frame a decision, triage `Unknown`s via VoI, or run a Bayesian update** | [Pocket Card 4: Strategic Framing, VoI & Bayesian Calibration](/playbook/framing-voi-bayesian-card) | 2–3 min | Ch. 1 (Stage 0), Ch. 2 (VoI, Bayes, ACH), Ch. 4 (Reference Class), Ch. 6 (Strategy Table), Ch. 11 (Brier Calibration) |
| **Scope an AI-IDSS need without coding, screen vendors, or gate handover** | [Pocket Card 5: W5H1 Solution Brief & Vendor Evaluation](/playbook/w5h1-solution-brief-card) | 2–4 min | Ch. 8 (W5H1 & 3-Tier Requirements), Ch. 9–10 (ENABLER Audits), Ch. 11 (Accountability), Ch. 12 (Rollout) |

---

## Four Non-Negotiable Ground Rules

Never enter an Investment Committee, portfolio review, or AI-assisted briefing without enforcing these four hard boundaries:

1. **Zero LLM Arithmetic (Ch. 9, Ch. 3–5):** Never allow a Large Language Model to calculate WACC, Country Risk Premium (CRP), company-specific exposure (`λ`), DCF terminal value, DSCR, IRR, MOIC, or working-capital ratios via token prediction. All quantitative computation must execute inside **Layer 2 deterministic models or audited spreadsheets**; LLMs may only extract inputs, flag contradictions, and draft structured prose around verified outputs.
2. **Fluency ≠ Evidence (Ch. 2, Ch. 10):** Polished prose and plausible-looking footnotes are not verification. Every material `Fact` or `Evidence` claim must trace to a **timestamped primary source** (audited financial statement, central-bank release, or final signed contract—never a superseded draft or stale RAG chunk). Strip uncalibrated LLM percentage confidence scores on sight.
3. **Always Pair Likelihood & Confidence (Ch. 2):** Eliminate vague estimative words (*"could," "significant chance," "expected"*). Report every material forward-looking `Judgment` on two separate axes per ICD 203 standards: **Likelihood** (standardized probability band, e.g., *Likely, 55–80%*) and **Analytic Confidence** (*High / Moderate / Low* based on source quality and assumption sensitivity).
4. **Always Name the Kill Trigger — and One Human Owner (Ch. 6 & 11):** Every `Gate Tier 2` or `Gate Tier 3` recommendation must specify measurable **"What Would Change Our Mind" kill/reversal triggers** and a **single named human Accountable (`A`) owner**. An AI system, model score, or external vendor is never `A`.

::: tip Companion Note on Illustrative Numbers
Any numerical example inside this Pocket Playbook is explicitly marked `[ILLUSTRATIVE ONLY]`. Illustrative figures demonstrate governance mechanics and stress-testing structure—they are never live market quotes, sovereign ratings, or investment recommendations.
:::

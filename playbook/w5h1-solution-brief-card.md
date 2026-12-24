# Pocket Card 5: W5H1 Solution Brief & Vendor Evaluation Field Card

> **Use Case:** 3-minute pre-commissioning check to scope an AI-IDSS need without writing code, screen vendor pitches, and gate IT/vendor handovers | **Prep Window:** 2–4 Minutes | **Backbone:** Ch. 8 (W5H1 & 3-Level Requirements), Ch. 9 (ENABLER Architecture Audit), Ch. 10 (ENABLER Data & Confidentiality), Ch. 11 (Human Accountability), Ch. 12 (90-Day Rollout)

---

## 1. The Three-Level Requirement Boundary Rule (Keep Executive & Engineering Separate)

| Requirement Level | Who Owns It (Gate-Separated RACI) | What Belongs Here |
|---|---|---|
| **Requirement Level 1: Business & Decision** | **Investment Director (`A` — Commercial, Capital & Portfolio-Intervention Gate)**; **Advisor (`R`)** | Target investment decision, pain point, risk appetite, gate-separated `A`, outcome criteria |
| **Requirement Level 2: Functional & Transition (W5H1)** | **Advisor (`R`)** + **Legal/Compliance (`A` — Privacy, External-AI Permission & NDA Purge Gate)** + Risk (`C`) + IT BA (`C`) | Inputs/outputs, citations, zero-LLM math within rounding tolerances (`OD-05`), `STALE` handling, Data Classification Tier, replay/shadow gates, testable acceptance criteria |
| **Requirement Level 3: Technical Implementation** | **IT Department & External Vendors (`R` — Engineering)** | Code, databases, APIs, LLM adapters, cloud topology, RBAC implementation, automated test harnesses |

*Golden Rule:* **Define, evaluate, and govern the solution — never code the solution.** *(The W5H1 Solution Brief is this handbook's practical executive synthesis, not a formal ISO or IIBA standard.)*

---

## 2. The 6-Line W5H1 Rapid Scoping Checklist

Lock all six lines before calling IT or issuing an RFP (full worksheet: [W5H1 Solution Brief Template](/templates/w5h1-solution-brief)):

1. **WHAT:** *Exact investment decision supported + required outputs + explicit Human-Only / Out-of-Scope list.*
2. **WHY:** *Concrete decision pain point + measurable decision-outcome criteria (never prompt counts or login vanity metrics).*
3. **WHO:** *Primary users + Advisor (`R`) / Analysts (`R`) / Risk (`C`) + **strictly one human `A` per gate** (Investment Director = `A` strictly for commercial, capital & portfolio-intervention decisions; Legal/Compliance = separate `A` for privacy, external-AI permission & NDA purge) + strict access boundaries.*
4. **WHERE:** *Exact workflow stage + jurisdiction-specific **binding laws** (incl. South Korea AI Basic Act eff. 22 Jan 2026), **binding sectoral regulations** (e.g., POJK 11/2022 IT governance for commercial banks), **regulator-issued supervisory guidance** (e.g., OJK Apr 2025 banking AI guidance, HKMA, MAS FEAT), & **voluntary frameworks** + `Data Tier 1–4` confidentiality classification (distinct from `Gate Tier 1–3` materiality) + NDA / External-AI rule (default `DENIED`).*
5. **WHEN:** *Pull vs. push cadence + freshness expiry limits + escalation response windows + **Stage A Replay → Stage B Shadow** phasing.*
6. **HOW:** *Zero LLM arithmetic (deterministic outputs matching within sponsor-agreed rounding tolerances `OD-05`) + exact source citations + `Fact/Assumption/Unknown` split + `STALE` flags + testable pass/fail acceptance criteria.*

---

## 3. Five Walk-Away Red Flags in IT / Vendor Proposals

Stop or disqualify any proposal that claims:
1. **"Our AI calculates WACC/DSCR directly from your PDFs"** → Violates deterministic math boundary (Ch. 9).
2. **"Our scoring model is proprietary IP — you can't inspect or replay-test it"** → Violates independent validation (Ch. 8 / SR 11-7).
3. **"Prompt rules keep your VDR private in our shared cloud"** → Prompt-only privacy is not pre-retrieval access control (Ch. 10).
4. **"Success = daily active prompts and faster slide drafting"** → Vanity metrics detached from capital outcomes (Ch. 12).
5. **"Sign the enterprise license now; we'll define acceptance tests later"** → Guarantees pilot purgatory.

---

## 4. Mandatory 3-Gate Handover Sequence

Before any engineering build or live-deal use:
1. **Signed W5H1 Brief** (Investment Director `A` + Legal/Risk sign-off on confidentiality & `OD-01`–`OD-07`).
2. **ENABLER Audits Passed:** [Ch. 9 Architecture Audit](/chapters/chapter-09/) + [Ch. 10 Data Readiness Check](/chapters/chapter-10/).
3. **Empirical Proof:** Pass **Stage A Retrospective Replay** and **Stage B Non-Binding Shadow Mode** before any live IC vote. *(Detailed IT specs live strictly in [Technical Reference Index](/references/technical-reference-index).)*

---

## Quick Cross-Links
- [Executive Pocket Playbook Overview](/playbook/)
- [Chapter 8: Translating Advisory Needs into Solution Briefs (W5H1)](/chapters/chapter-08/)
- [W5H1 Solution Brief Template](/templates/w5h1-solution-brief)
- [Pocket Card 1: IC & Due Diligence Question Bank](/playbook/ic-question-bank)
- [Pocket Card 2: 1-Page Executive Brief Template](/playbook/one-page-executive-brief)
- [Pocket Card 3: Anti-Hallucination Prompting Cheatsheet](/playbook/anti-hallucination-prompt-cheatsheet)
- [Pocket Card 4: Strategic Framing, VoI & Bayesian Calibration](/playbook/framing-voi-bayesian-card)

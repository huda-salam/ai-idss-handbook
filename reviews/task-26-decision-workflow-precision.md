# Task 26 — Decision Workflow Ambiguities & Calibration Precision QA Report

- **Date:** 2026-12-24
- **Repository:** `huda-salam/ai-idss-handbook` (`main`)
- **Baseline Commit:** `26a31a1` (Task 25 — End-to-End Investment Decision Walkthrough)
- **Acceptance Verdict:** **PASS — ALL THREE WORKFLOW AMBIGUITIES RESOLVED & VERIFIED**

---

## 1. Three Precision Fixes Applied

### 1.1 Tier Terminology Disambiguation (`Gate Tier 1–3` vs. `Data Tier 1–4`)
- **Ambiguity Resolved:** Previously, bare `"Tier 3"` referred simultaneously to **Decision Materiality / HITL Gate Tier 3** (Regional Director / IC Multi-Person HITL) and **Data Confidentiality Tier 3** (Deal-Confidential).
- **Standardized Convention Applied Across Handbook & Playbook:**
  - **Decision Materiality / HITL Oversight Gates (Ch. 11):** **`Gate Tier 1` (HOTL)**, **`Gate Tier 2` (Advisor HITL)**, **`Gate Tier 3` (Regional Director / IC Multi-Person HITL)**.
  - **Data Confidentiality Classification (Ch. 10):** **`Data Tier 1` (Public)**, **`Data Tier 2` (Internal)**, **`Data Tier 3` (Deal-Confidential)**, **`Data Tier 4` (Restricted — MNPI & PII)**.
- **Updated Files (+ `docs/` mirrors):** `chapters/chapter-02/index.md`, `chapters/chapter-08/index.md`, `chapters/chapter-10/index.md`, `chapters/chapter-11/index.md`, `templates/w5h1-solution-brief.md`, `playbook/index.md`, `playbook/one-page-executive-brief.md`, `playbook/framing-voi-bayesian-card.md`, `playbook/anti-hallucination-prompt-cheatsheet.md`, `playbook/w5h1-solution-brief-card.md`, and `reviews/task-25-end-to-end-walkthrough.md`.

### 1.2 DSCR Threshold Distinction (`1.25x` Initial Mandate Floor vs. `1.15x` Operational Kill Trigger)
- **Ambiguity Resolved:** Clarified the purpose, measurement basis, and relationship between the two illustrative DSCR thresholds across `chapters/chapter-06/index.md` (§3.1), `playbook/one-page-executive-brief.md`, and `reviews/task-25-end-to-end-walkthrough.md`:
  - **Initial Investment Mandate Floor (`>= 1.25x` `[ILLUSTRATIVE ONLY]`):** *Pre-investment underwriting entry gate* measured on **projected / stressed forward DSCR** at financial close to establish an adequate safety buffer above debt-service breakeven (`1.00x`) before committing capital.
  - **Operational Kill / Intervention Trigger (`< 1.15x` for 2 consecutive quarters `[ILLUSTRATIVE ONLY]`):** *Post-investment early-intervention threshold* measured on **realized trailing 12-month (TTM) DSCR**—deliberately set *below* the entry underwriting floor (`1.25x`) to filter routine single-quarter operating noise, yet *above* `1.00x` technical default so leadership freezes Tranche 2 drawdowns and initiates out-of-court restructuring before liquidity breaks.

### 1.3 Brier Calibration Specification (Explicit Binary Event, Resolution Criteria, Evaluation Window & `0/1` Outcome)
- **Ambiguity Resolved:** Added an explicit **Mandatory Brier-Scorability Rule** in `chapters/chapter-02/index.md` (§3.1), `chapters/chapter-11/index.md` (§5.2 Decision Record template), `playbook/framing-voi-bayesian-card.md`, and `reviews/task-25-end-to-end-walkthrough.md` forbidding vague predictions such as *"investment success"* and requiring four objective fields at decision time:
  1. **Falsifiable Binary Event** (e.g., *"Trailing TTM DSCR stays >= 1.15x across all 8 quarters post-close"*).
  2. **Objective Resolution Criteria & Primary Source** (e.g., audited/reconciled quarterly lender compliance certificates).
  3. **Fixed Evaluation Date / Window** (e.g., exact calendar date at `T + 24 months`).
  4. **Binary Outcome (`o`):** `1` if the exact stated event occurred by the evaluation date, `0` if not; Brier Score computed strictly as `(p - o)^2` against the logged ICD-203 likelihood band midpoint (`p`).

---

## 2. QA Verification Results

| QA Check | Method / Command | Result | Actual Output / Evidence |
|---|---|---|---|
| **Tier Terminology, DSCR & Brier Assertions** | Automated assertions across Ch. 2, 6, 8, 10, 11, Template, Playbook Cards & Walkthrough | **PASS** | `Gate Tier 1–3` vs. `Data Tier 1–4`, `1.25x` forward entry floor vs. `1.15x` TTM kill trigger, and 4-field Brier calibration rules verified across all target files |
| **Internal Link Integrity** | Automated markdown link resolver across all 12 updated files | **PASS** | **0** broken links |
| **Canonical ↔ `docs/` Mirror Parity** | SHA-256 hash comparison across all 48 mirrored canonical files | **PASS** | **48 / 48** files identical (**0** diffs) |
| **VitePress Production Build** | `npm run docs:build` (`vitepress v1.6.4`) | **PASS** | `build complete in 4.60s.` — **0** errors, **0** dead links |
| **ADR-0004 & Architecture Preservation** | Diff & structure review | **PASS** | 12 chapters / 5 parts, 7 capability domains, CORE/ENABLER/HANDOVER boundaries, and 3-layer architecture preserved untouched |

# Task 24 — Evidence Attribution & Regulatory Scope Correction QA Report

- **Date:** 2026-12-24
- **Repository:** `huda-salam/ai-idss-handbook` (`main`)
- **Baseline Commit:** `9e5ac2e` (Task 23 — Evidence Quality & Regulatory Precision)
- **Scope:** Correct three precision defects identified after Task 23 across canonical evidence logs (`regulatory-and-standards-landscape.md`, `chapter-10-evidence.md`, `w5h1-solution-translation-evidence.md`), Chapters 1, 7, 8, 10, and 12, and all `docs/` mirrors.
- **Acceptance Verdict:** **PASS ON CORRECTIONS — WITH EXPLICIT SECONDARY-SOURCE BOUNDARY ON INDONESIA PP 33/2026** *(Zero unsupported claims marked as PASS.)*

---

## 1. Exact Corrections Applied

### 1.1 Premortem Evidence Attribution (`E-CH10-02` & Chapter 7)
- **Defect Corrected:** Task 23 attributed a "~30% increase in failure-cause identification" to Mitchell, Russo & Pennington (1989). Re-examination of the primary abstract (*Journal of Behavioral Decision Making*, 2(1):25–38) confirms that in Experiment 1, **temporal perspective itself showed relatively little independent influence**, whereas **outcome uncertainty** (framing an event as *certain* vs. *uncertain*) strongly affected explanation generation—producing longer, more episodic (specific) reasons.
- **Fix Applied:** **Removed the unverified "30%" percentage completely** from [`chapters/chapter-07/index.md`](../chapters/chapter-07/index.md) (§5 & §9) and [`research/evidence/chapter-10-evidence.md`](../research/evidence/chapter-10-evidence.md) (`E-CH10-02`). Preserved Gary Klein's (2007, *HBR*) **Project Premortem** as a practical red-team technique, clearly separating:
  1. *Research finding (`Mitchell, Russo & Pennington, 1989`):* outcome certainty drove longer, more specific explanations; temporal perspective alone had little independent influence.
  2. *Practitioner technique (`Klein, 2007`):* certainty-framed organizational premortem.
  3. *Institutional inference:* applying premortems to Investment Committee red-teaming (not an empirical investment-industry benchmark).

### 1.2 Indonesia `UU PDP` vs. `PP No. 33/2026` (`E-REG-05`, `E-W5H1-06`, Ch. 1, 8, 10, 12)
- **Defect Corrected:** Task 23 conflated the effective date of implementing *PP No. 33/2026* with pre-existing statutory obligations under *UU No. 27/2022 (UU PDP)* and implied primary-source verification of *PP No. 33/2026* when only secondary Indonesian legal portals were retrieved.
- **Fix Applied:**
  - **Pre-existing binding statute (`UU No. 27/2022` — UU PDP):** Explicitly distinguished as **already legally binding** (enacted 17 Oct 2022; Art. 74 two-year transition ended **17 October 2024**; official primary text on `peraturan.bpk.go.id`).
  - **Implementing Regulation (`PP No. 33/2026`):** Explicitly distinguished as effective **6 months after promulgation** (reported as promulgated 16 Jul 2026, Art. 225 effective 16 Jan 2027, LN 2026 No. 88 / TLN No. 7190) and **honestly labeled `secondary-reported — official JDIH gazette text pending direct verification`** because site-restricted searches of `peraturan.bpk.go.id`, `jdih.setneg.go.id`, and `peraturan.go.id` returned only secondary Indonesian legal portals (`meridianhukum.com`, `ddslaw.id`, `kres.id`, `paralegal.id`).

### 1.3 South Korea AI Basic Act Scope (`Act No. 20676` — `E-REG-10`, `E-W5H1-06`, Ch. 1, 8, 10, 12)
- **Defect Corrected:** Task 23 summarized South Korea's AI Basic Act loan-screening scope too broadly, risking the misimpression that every institutional corporate credit-scoring model is automatically covered.
- **Fix Applied (Verified against KLRI `klri.re.kr`, Act No. 20676, promulgated 21 Jan 2025, effective 22 Jan 2026):**
  - **Extraterritorial Trigger (Article 4, Paragraph 1):** *"This Act shall apply to acts conducted abroad that affect the domestic market or users in the Republic of Korea."*
  - **High-Impact AI Scope (Article 2, Subparagraph 4(g)):** Explicitly limited to *"judgments or evaluations that have a significant impact on the **rights and obligations of individuals**, such as hiring and loan screening"*—clarifying that it targets **individuals (natural persons)** and does **not** automatically cover every institutional corporate credit-scoring or private-equity underwriting model.

---

## 2. Quality Assurance Verification Table *(Honest Status — Zero Unsupported Claims Marked PASS)*

| QA Check | Method / Verification Basis | Status | Actual Evidence / Remaining Uncertainty |
|---|---|---|---|
| **Premortem Attribution (`E-CH10-02` & Ch. 7)** | Primary abstract check (`Mitchell, Russo & Pennington, 1989`) + automated regex check | **PASS** | Unverified "30%" uplift removed from Ch. 7 & `E-CH10-02`; temporal-perspective vs. outcome-certainty finding and institutional inference clearly separated |
| **South Korea AI Basic Act (`Act No. 20676`)** | Official KLRI statutory wording (`Art. 2(4)(g)` & `Art. 4(1)`) + cross-chapter check | **PASS** | Exact extraterritorial trigger (`Art. 4(1)`) and individual-rights loan-screening scope (`Art. 2(4)(g)`) verified across `E-REG-10`, `E-W5H1-06`, and Ch. 1, 8, 10, 12 |
| **Indonesia `UU PDP` (`UU No. 27/2022`) & `POJK 11/2022`** | Official primary-source references (`peraturan.bpk.go.id`, `ojk.go.id`) | **PASS** | Pre-existing UU PDP binding since 17 Oct 2024 (Art. 74); POJK 11/2022 clarified as commercial-bank IT governance; OJK Apr 2025 clarified as regulator-issued banking guidance |
| **Indonesia `PP No. 33/2026` Official Gazette Text** | Site-restricted search of `peraturan.bpk.go.id`, `jdih.setneg.go.id`, `peraturan.go.id` | **OPEN / SECONDARY-REPORTED** | Only secondary Indonesian legal portals (`meridianhukum.com`, `ddslaw.id`, `kres.id`, `paralegal.id`) returned; **not marked primary-verified** until direct official JDIH gazette PDF is verified by local counsel |
| **Chapter 2 Evidence Integrity (`E-CH02-05`)** | Verified unchanged from Task 23 (`Xiong et al., ICLR 2024` + `NIST AI 600-1` + `Byun et al., 2026` boundary) | **PASS** | Peer-reviewed calibration anchor and Fact vs. Inference boundary intact |
| **Internal Link Integrity** | Automated markdown link resolver across Ch. 1, 2, 7, 8, 10, 12 & evidence logs | **PASS** | **0** broken links |
| **Canonical ↔ `docs/` Mirror Parity** | SHA-256 hash comparison across all 48 mirrored canonical files | **PASS** | **48 / 48** files identical (**0** diffs) |
| **VitePress Production Build** | `npm run docs:build` (`vitepress v1.6.4`) | **PASS** | `build complete in 4.69s.` — **0** errors, **0** dead links |

---

## 3. Remaining Uncertainties

1. **Direct Official Gazette Verification of Indonesia `PP No. 33/2026` (`OPEN`):** Obtain and archive the official `jdih.setneg.go.id` or `peraturan.bpk.go.id` gazette PDF for *PP No. 33/2026* (LN 2026 No. 88 / TLN No. 7190) and confirm exact Article 225 effective-date wording with Indonesian counsel prior to relying on derivative operational timelines.
2. **Full Primary-Text Access to Mitchell, Russo & Pennington (1989):** Because only the published abstract was directly inspected, the handbook intentionally omits any numeric percentage uplift and treats the premortem strictly as a practical behavioral red-team technique.

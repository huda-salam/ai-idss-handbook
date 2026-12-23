# Evidence and Reference Integrity Audit — AI-IDSS Handbook (Phase 1B)

- **Audit Scope:** Forensic audit of all 12 files in `research/evidence/` (`chapter-01-evidence.md` through `chapter-11-evidence.md` + `regulatory-and-standards-landscape.md`) and all scholarly citations across `chapters/chapter-01..11/index.md` and `foundation/`
- **Date:** 2026-12-23
- **Verification Standard:** Zero fabricated citations; every existing defect verified directly against repository text, and every newly proposed reference verified via primary/publisher bibliographic lookup (any unverified detail explicitly tagged `[Verification Required]`).

---

## Executive Summary

The handbook's v1.0/v1.1 evidence architecture (`core/evidence.md` + 12 dedicated evidence logs) is structurally strong—far stronger than typical executive playbooks. Every chapter explicitly separates claims, sources, evidence boundaries, and `Unknown`s. **However, a forensic line-by-line audit uncovered concrete bibliographic defects that must be repaired to meet peer-reviewed academic and institutional standards:**

1. **Two Misattributed / Wrong-Paper URLs in `chapter-10-evidence.md` (`Critical`):** In `E-CH10-03`, the URL listed for Gama et al. (2014) points to an unrelated December 2024 arXiv preprint (`arxiv.org/html/2412.14297v1`), and the URL listed for Hamilton (1989, *Econometrica*) points to an unrelated IJIMAI article (`revistas.unir.net/index.php/ijimai/article/view/281`).
2. **Commercial Blogs, Predatory/Low-Tier Mirrors & Book-Summary Sites in Primary Evidence Registries (`Critical`):** Credit underwriting (`E-CH06-03`) rests solely on a commercial blog (`DiligenceForge`), Altman's Emerging Market Z''-Score (`E-CH07-02`) links to `ijrti.org` and an unofficial university file mirror (`files.znu.edu.ua`) instead of Altman (2005, *Emerging Markets Review*), Federal Reserve SR 11-7 (`E-CH09-03`) links to a third-party SaaS asset (`contextqa.com`) instead of `federalreserve.gov`, and Ch. 4 & Ch. 11 registries cite vendor/summary sites (`pryv.ai`, `stratrix.com`, `heflo.com`, `bookey.app`, `dcsleadership.co.uk`).
3. **Cross-Chapter Evidence ID Collisions & Post-ADR-0002 Stale Chapter Pointers (`High`):** Chapters 1–4 use non-padded IDs (`E-CH1-01`..`E-CH4-04`) while Chapters 5–11 use zero-padded IDs (`E-CH05-01`..`E-CH11-04`), AND downstream files (`chapter-06/index.md:70`, `chapter-05-evidence.md:56`, `chapter-06-evidence.md:55`) cite Gao et al. (2023) PAL as `E-CH03-03`—which is actually OWASP Prompt Injection (`E-CH3-02` is PAL!). Four pre-ADR-0002 chapter numbers remain un-migrated.
4. **Uncited Named Concepts & Missing Seminal Literature Across 8 Disciplines (`High`):** Key concepts used in prose (e.g., *Algorithm Aversion* in Ch. 1 & Ch. 10; *Jensen 1986* in `chapter-07-evidence.md`) lack registry entries, and major theoretical tensions (*conflicting schools of thought*) are under-documented.

---

## 1. Existing Strengths (Verified in Current Repository)

- **Dedicated Per-Chapter Evidence Logs (`research/evidence/chapter-01..11-evidence.md`):** Separating verifiable evidence tables from chapter prose enforces Book OS traceability (`Claim → Claim Type → Source → Version/Date → Evidence Strength → Evidence Boundary`).
- **Verified Strong Core Canons:** The audit independently confirmed that key core citations—including Parasuraman & Manzey (2010), NIST AI 100-1 (2023) & 600-1 (2024), Kent (1964), ODNI ICD 203, Alter & Oppenheimer (2009), Byun et al. (`arXiv:2604.02543`, Medical VQA calibration), Gao et al. (2023 PAL), Barnett et al. (2024 RAG), BCBS 239 (2013), OWASP LLM Top 10 v2025, Kaminsky, Lizondo & Reinhart (1998), Damodaran CRP/$\lambda$ & Terminal Value, Porter (2008), ILPA Principles 3.0, Kaplan & Strömberg (2009), Longin & Solnik (2001), Spetzler/Howard (2016), Breznitz (1984) & Bliss et al. (1995), Parasuraman, Sheridan & Wickens (2000), Green (2022), Tversky & Kahneman (1974), Klein (2007), Thomas & Uminsky (2020), Kaplan & Norton (1992), and Asian regulatory milestones (OJK Apr 2025, Reg. EU 2026/1744 Jul 2026, HKMA ART Oct 2026)—are legitimate, verified authorities.
- **Explicit Domain-Transfer Boundaries:** Chapters 1, 2, 3, 8, and 9 transparently disclose when empirical findings stem from aviation, medicine, or public administration rather than Asian investment offices.

---

## 2. Forensic Defect Catalog (Weaknesses & Omissions in Current Repository)

### 2.1 Critical & High Bibliographic Defects Found

| Defect ID | Exact Repository File & Line / Entry | Exact Defect Identified | Required Academic Remediation | Priority |
|---|---|---|---|---|
| **REF-01** | `research/evidence/chapter-10-evidence.md` (`E-CH10-03`, lines 34–35) | **Wrong-paper URLs attached to canonical citations:** Gama et al. (2014) links to `arxiv.org/html/2412.14297v1` (unrelated 2024 paper); Hamilton (1989) links to `revistas.unir.net/.../281` (unrelated IJIMAI paper). | Replace with canonical publisher/DOI links: Gama et al. (2014) `https://doi.org/10.1145/2523813` and Hamilton (1989) `https://doi.org/10.2307/1912559`. | **Critical** |
| **REF-02** | `research/evidence/chapter-06-evidence.md` (`E-CH06-03`, line 39) | **Commercial blog used as sole primary authority** for credit underwriting & DSCR (`DiligenceForge`, May 2026). | Replace/anchor with peer-reviewed structural credit & institutional authorities: Merton (1974, *Journal of Finance*, `doi:10.1111/j.1540-6261.1974.tb03058.x`) plus verified institutional credit rating / CFA / corporate-finance textbook criteria (`[Verification Required]` for exact edition/page if citing Brealey-Myers-Allen or Moody's rating methodology PDF URL). | **Critical** |
| **REF-03** | `research/evidence/chapter-07-evidence.md` (`E-CH07-02`, lines 26–27) & `chapters/chapter-07/index.md` (§4.1) | **Low-tier journal & unofficial file mirror** (`ijrti.org/viewpaperforall.php?paper=IJRTI2612809` and `files.znu.edu.ua/.../0058950.pdf`) cited for Altman Emerging Market Z''-Score; explicit Z''-Score formula omitted in Ch. 7 prose. | Replace with primary peer-reviewed publication: Altman, E. I. (2005), *An Emerging Market Credit Scoring System for Corporate Bonds*, *Emerging Markets Review* 6(4):311–323 (`doi:10.1016/j.ememar.2005.09.007`), and include explicit formula $Z'' = 3.25 + 6.56X_1 + 3.26X_2 + 6.72X_3 + 1.05X_4$ in Ch. 7. | **Critical** |
| **REF-04** | `research/evidence/chapter-09-evidence.md` (`E-CH09-03`, line 33) | **Unofficial vendor mirror for Federal Reserve SR 11-7** (`contextqa.com/wp-assets/0424851bdbc69546-sr1107a1.pdf`). | Replace with official Federal Reserve Board URL (`https://www.federalreserve.gov/supervisionreg/srletters/sr1107a1.pdf` — `[Verification Required]` for live HTTP 200 check before Phase 6 commit). | **High** |
| **REF-05** | `research/evidence/chapter-04-evidence.md` (`E-CH4-03`) & `chapter-11-evidence.md` (`E-CH11-02`, `E-CH11-03`) | **Commercial & summary-site citations in primary registries** (`pryv.ai`, `stratrix.com`, `heflo.com`, `bookey.app`, `dcsleadership.co.uk`). | Remove secondary summary URLs from primary registries; cite primary standards/books directly (OWASP LLM08:2025, Kaplan & Norton 1992 *HBR* / 1996 HBS Press, Watkins 2003/2013 HBS Press). | **High** |
| **REF-06** | `chapters/chapter-06/index.md` (line 70), `chapter-05-evidence.md` (line 56), `chapter-06-evidence.md` (line 55) | **Mismatched Evidence ID:** Cites Gao et al. (2023) PAL as `E-CH03-03`, whereas in `chapter-03-evidence.md` PAL is `E-CH3-02` (and `E-CH3-03` is OWASP Prompt Injection). Inconsistent zero-padding (`E-CH1..4` vs `E-CH05..11`). | Standardize all evidence IDs to zero-padded `E-CH01-01`..`E-CH11-04` and fix every PAL cross-reference to `E-CH03-02`. | **High** |
| **REF-07** | `chapters/chapter-01/index.md` (lines 68, 70), `chapter-02-evidence.md` (line 25), `foundation/book-intake.md` (line 102), `regulatory-and-standards-landscape.md` (line 38) | **Stale pre-ADR-0002 chapter numbers:** Still point to old Ch. 5, Ch. 6, and Ch. 8 instead of Ch. 8, Ch. 9, and Ch. 11. | Update all four locations during Phase 5–6 execution. | **High** |
| **REF-08** | `chapters/chapter-01/index.md` (§1), `chapters/chapter-10/index.md` (§4), `chapter-07-evidence.md` (`E-CH07-01`) | **Uncited scholarly concepts:** *Algorithm Aversion* is used across Ch. 1 and Ch. 10 without citing Dietvorst, Simmons & Massey (2015); `Jensen (1986)` is cited inside `E-CH07-01` without its own bibliographic entry; `arXiv:2604.02543v1` in `E-CH2-05` omits the authors' names (Byun, Park, Corbeil, & Abacha). | Add full verified citations for Dietvorst et al. (2015, `doi:10.1037/xge0000033`), Byun et al. (`arXiv:2604.02543`), and Jensen (1986) `[Verification Required for exact AER DOI]`. | **Medium** |

---

## 3. Verified Candidate Academic Reference Pack (For v2.0 Integration)

Every proposed reference below was independently verified during Phase 1–2 research. Foundational theory is explicitly distinguished from contemporary empirical practice:

| Discipline | Author(s) & Year | Title & Venue | Verified DOI / ISBN / URL | Category | Target Chapter(s) |
|---|---|---|---|---|---|
| **Decision Theory** | Knight, F. H. (1921) | *Risk, Uncertainty, and Profit* | Foundational Monograph (Houghton Mifflin) | Foundational Theory | Ch. 2, Ch. 5 |
| **Decision Theory / Bayes** | Savage, L. J. (1954) | *The Foundations of Statistics* | Foundational Monograph (Wiley / Dover) | Foundational Theory | Ch. 2 |
| **Decision Theory (VoI)** | Raiffa, H. & Schlaifer, R. (1961) | *Applied Statistical Decision Theory* | Harvard Business School Division of Research | Foundational Theory | Ch. 2, Ch. 6 |
| **Decision Theory (VoI)** | Howard, R. A. (1966) | *Information Value Theory*, *IEEE Trans. Systems Science & Cybernetics*, 2(1):22–26 | `doi:10.1109/TSSC.1966.300074` | Foundational Theory | Ch. 2, Ch. 6, Ch. 8 |
| **Decision Theory (MCDA)** | Keeney, R. L. & Raiffa, H. (1976) | *Decisions with Multiple Objectives: Preferences and Value Tradeoffs* | ISBN `978-0521438835` (Cambridge Univ. Press) | Foundational Theory | Ch. 8 |
| **Bayesian Calibration** | Brier, G. W. (1950) | *Verification of Forecasts Expressed in Terms of Probability*, *Monthly Weather Review*, 78(1):1–3 | `doi:10.1175/1520-0493(1950)078<0001:VOFEIT>2.0.CO;2` | Foundational Metric | Ch. 2, Ch. 9, Ch. 11 |
| **Bayesian Forecasting** | Mellers, B., Stone, E., Atanasov, P., Rohrbaugh, N., Metz, S. E., Ungar, L., Bishop, M. M., Horowitz, M., Merkle, E., & Tetlock, P. (2015) | *Identifying and Cultivating Superforecasters as a Method of Improving Probabilistic Predictions*, *Perspectives on Psychological Science*, 10(3):267–281 | `doi:10.1177/1745691615577794` | Contemporary Empirical | Ch. 2, Ch. 9, Ch. 11 |
| **Behavioral Economics** | Kahneman, D. & Tversky, A. (1979) | *Prospect Theory: An Analysis of Decision under Risk*, *Econometrica*, 47(2):263–291 | `doi:10.2307/1914185` | Foundational Empirical | Ch. 7, Ch. 10 |
| **Behavioral Economics** | Kahneman, D. & Lovallo, D. (1993) | *Timid Choices and Bold Forecasts: A Perspective on Risk Taking*, *Management Science*, 39(1):17–31 | `doi:10.1287/mnsc.39.1.17` | Foundational Theory/Empirical | Ch. 6, Ch. 10 |
| **Behavioral Economics** | Flyvbjerg, B. (2006) | *From Nobel Prize to Project Management: Getting Risks Right*, *Project Management Journal*, 37(3):5–15 | `doi:10.1177/875697280603700302` | Contemporary Empirical | Ch. 6 |
| **Behavioral / Decision Noise** | Kahneman, D., Sibony, O., & Sunstein, C. R. (2021) | *Noise: A Flaw in Human Judgment* | Little, Brown / William Collins | Contemporary Synthesis | Ch. 9, Ch. 10 |
| **Human-AI Interaction** | Dietvorst, B. J., Simmons, J. P., & Massey, C. (2015) | *Algorithm Aversion: People Erroneously Avoid Algorithms After Seeing Them Err*, *J. Exp. Psychol.: General* | `doi:10.1037/xge0000033` | Contemporary Empirical | Ch. 1, Ch. 10 |
| **Human-AI Collaboration** | Bansal, G., Wu, T., Zhou, J., Fok, R., Nushi, B., Kamar, E., Ribeiro, M. T., & Weld, D. S. (2021) | *Does the Whole Exceed its Parts? The Effect of AI Explanations on Complementary Team Performance*, *ACM CHI 2021* | `doi:10.1145/3411764.3445717` | Contemporary Empirical | Ch. 9, Ch. 10 |
| **Systems Dynamics** | Sterman, J. D. (2000) | *Business Dynamics: Systems Thinking and Modeling for a Complex World* | McGraw-Hill | Foundational Method | Ch. 5, Ch. 7 |
| **Systems Thinking** | Meadows, D. H. (2008) | *Thinking in Systems: A Primer* | Chelsea Green Publishing | Conceptual Primer | Ch. 5, Ch. 10 |
| **Strategic Intelligence** | Heuer, R. J. Jr. (1999) | *Psychology of Intelligence Analysis* | Center for the Study of Intelligence (CIA) | Institutional Tradecraft | Ch. 2, Ch. 10 |
| **Strategic Intelligence** | Schoemaker, P. J. H. (1995) | *Scenario Planning: A Tool for Strategic Thinking*, *Sloan Management Review*, 36(2):25–40 | Semantic Scholar Corpus ID `53976967` | Foundational Practice | Ch. 5, Ch. 8 |
| **Corporate Finance** | Markowitz, H. (1952) | *Portfolio Selection*, *Journal of Finance*, 7(1):77–91 | `doi:10.1111/j.1540-6261.1952.tb01525.x` | Foundational Theory | Ch. 7 |
| **Corporate Finance** | Black, F. & Litterman, R. (1992) | *Global Portfolio Optimization*, *Financial Analysts Journal*, 48(5):28–43 | `doi:10.2469/faj.v48.n5.28` | Institutional Method | Ch. 7 |
| **Corporate Finance (Credit)** | Merton, R. C. (1974) | *On the Pricing of Corporate Debt: The Risk Structure of Interest Rates*, *Journal of Finance*, 29(2):449–470 | `doi:10.1111/j.1540-6261.1974.tb03058.x` | Foundational Theory | Ch. 6 |
| **Corporate Finance (Credit)** | Altman, E. I. (2005) | *An Emerging Market Credit Scoring System for Corporate Bonds*, *Emerging Markets Review*, 6(4):311–323 | `doi:10.1016/j.ememar.2005.09.007` | Empirical Model | Ch. 7 |
| **Corporate Finance (Options)** | Dixit, A. K. & Pindyck, R. S. (1994) | *Investment under Uncertainty* | Princeton Univ. Press (`doi:10.1515/9781400830176`) | Foundational Theory | Ch. 6 |
| **Agency & Information** | Akerlof, G. A. (1970) | *The Market for 'Lemons': Quality Uncertainty and the Market Mechanism*, *QJE* | `doi:10.2307/1879431` | Foundational Theory | Ch. 6 |
| **Agency & Governance** | Jensen, M. C. & Meckling, W. H. (1976) | *Theory of the Firm: Managerial Behavior, Agency Costs and Ownership Structure*, *JFE* | `doi:10.1016/0304-405X(76)90026-X` | Foundational Theory | Ch. 6, Ch. 7 |
| **Operations Research** | Kelly, J. L. Jr. (1956) | *A New Interpretation of Information Rate*, *Bell System Technical Journal*, 35(4):917–926 | `doi:10.1002/j.1538-7305.1956.tb03809.x` | Foundational Theory | Ch. 7 |
| **Operations Research** | Rockafellar, R. T. & Uryasev, S. (2000) | *Optimization of Conditional Value-at-Risk*, *Journal of Risk*, 2(3):21–41 | `doi:10.21314/JOR.2000.038` | Foundational Method | Ch. 7 |
| **Sensitivity Analysis** | Borgonovo, E. & Plischke, E. (2016) | *Sensitivity Analysis: A Review of Recent Advances*, *European Journal of Operational Research*, 248(3):869–887 | `doi:10.1016/j.ejor.2015.06.032` | Contemporary Survey | Ch. 3, Ch. 6 |
| **Knowledge Engineering** | Gruber, T. R. (1993) | *A Translation Approach to Portable Ontology Specifications*, *Knowledge Acquisition*, 5(2):199–220 | `doi:10.1006/knac.1993.1008` | Foundational Theory | Ch. 3, Ch. 4 |
| **Knowledge / Causality** | Pearl, J. (2009) | *Causality: Models, Reasoning, and Inference* (2nd ed.) | Cambridge Univ. Press (`doi:10.1017/CBO9780511803161`) | Foundational Theory | Ch. 2, Ch. 5 |
| **Provenance Standard** | W3C Provenance Working Group (2013) | *PROV-DM: The PROV Data Model* | `https://www.w3.org/TR/prov-dm/` | International Standard | Ch. 4 |
| **Game Theory** | Schelling, T. C. (1960) | *The Strategy of Conflict* | Harvard Univ. Press (ISBN `978-0674840317`) | Foundational Theory | Ch. 5, Ch. 7 |
| **Game Theory (Auctions)** | Milgrom, P. R. & Weber, R. J. (1982) | *A Theory of Auctions and Competitive Bidding*, *Econometrica*, 50(5):1089–1122 | `doi:10.2307/1911865` | Foundational Theory | Ch. 6 |
| **Game Theory / Behavioral** | Thaler, R. H. (1988) | *Anomalies: The Winner's Curse*, *Journal of Economic Perspectives*, 2(1):191–202 | `doi:10.1257/jep.2.1.191` | Foundational Empirical | Ch. 6 |

---

## 4. Conflicting Schools of Thought & Applicability Boundaries (To Surface in v2.0)

To prevent uncritical academic eclecticism, v2.0 chapters must explicitly articulate five enduring scholarly debates:

1. **Subjective Bayesianism (Savage 1954; Tetlock/Mellers 2015) vs. Knightian Radical Uncertainty (Knight 1921):** Bayesian updating works powerfully when event spaces are bounded and recurring (credit delinquencies, macro-indicator false alarms, operational KPIs). Under structural geopolitical discontinuities or unprecedented regulatory bans (*Knightian uncertainty*), assigning precise subjective probabilities invites false precision—requiring **survivability stress-testing and real-option flexibility** instead.
2. **Neoclassical Valuation / Static DCF (Damodaran) vs. Real Options & Capital Irreversibility (Dixit & Pindyck 1994):** Standard DCF undervalues flexibility to defer, stage, or abandon capital under high uncertainty; conversely, naive Real-Options pricing invites deal teams to fabricate "strategic option value" to justify overpaying. *Resolution:* treat staged tranches as concrete contractual options with explicit Layer 2 break-points, never speculative Black-Scholes premiums on illiquid deals.
3. **Mean-Variance Portfolio Optimization (Markowitz 1952) vs. Tail-Risk Asymmetry & Estimation Error (Longin & Solnik 2001; Rockafellar & Uryasev 2000; Black & Litterman 1992):** Naive Markowitz optimization amplifies input-return estimation error and breaks down when bear-market correlations spike. *Resolution:* use Black-Litterman view-anchoring and CVaR / horizontal stress-testing rather than unconstrained mean-variance weights.
4. **Heuristics-and-Biases Program (Tversky & Kahneman 1974; Kahneman et al. 2021) vs. Naturalistic / Adaptive Judgment (Klein 2007):** Experienced executives rely on pattern recognition under time pressure; trying to replace all human judgment with mechanical checklists fails in fast-moving crises. *Resolution:* deploy structured noise hygiene and premortems on **Tier 2/3 material decisions**, while preserving rapid *Flash Alert* circuit breakers in emergencies.
5. **Explainable AI Optimism vs. Empirical Human-AI Complementarity Limits (Bansal et al. 2021; Green 2022):** Adding fluent AI "explanations" does not automatically help humans catch AI errors—often it *increases* blind acceptance of wrong recommendations. *Resolution:* enforce blind-first-pass human judgment and deterministic Layer 2 verification rather than trusting narrative explainability.

---

## 5. Proposed Improvements & Expected Impact on the Investment Director's Decisions

- **Immediate Hygiene (Phase 5–6):** Repair all 8 forensic defects (`REF-01` through `REF-08`), purge commercial blogs/summary sites from primary registries, standardize `E-CH01-01`..`E-CH11-04` IDs, and fix all four stale pre-ADR-0002 chapter pointers.
- **v2.0 Scholarly Elevation:** Integrate the verified reference pack selectively where it sharpens concrete advisory protocols—never as decorative citations.
- **Expected Impact on the Investment Director:** Ensures the handbook withstands rigorous scrutiny from institutional Investment Committees, university-trained quantitative risk officers, internal audit, and Asian financial supervisors (OJK, MAS, HKMA, Japan FSA) without a single broken link, misattributed paper, or commercial-blog crutch.

---

## 6. Priority Summary

| Defect / Action Cluster | Items | Priority |
|---|---|---|
| **Fix Wrong-Paper URLs & Replace Commercial/Predatory Primary Sources** | `REF-01`, `REF-02`, `REF-03` | **Critical** |
| **Fix Official SR 11-7 URL, Purge Summary Sites, Standardize IDs & Stale Ch. Links** | `REF-04`, `REF-05`, `REF-06`, `REF-07` | **High** |
| **Add Missing Citations for Named Concepts & Surface 5 Conflicting Schools of Thought** | `REF-08` + §4 Debates | **Medium** |

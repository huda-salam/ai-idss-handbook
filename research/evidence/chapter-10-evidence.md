# Evidence Review — Chapter 10: Red-Teaming, Failure Modes & Cognitive Bias

> **ADR 0004 Chapter Mapping:** Backs **Chapter 7** (Part III — *CORE*; migrated from Legacy Ch. 10). Preserved filename & `E-CH10-xx` IDs per ADR 0004.

- **Target chapter:** Chapter 10 (Part V — Risk Resilience & Execution)
- **Reviewer:** Book OS Research & Evidence Pass
- **Verification date:** December 22, 2026
- **Scope:** Authoritative cognitive-psychology, econometrics, machine-learning drift, and human-automation scholarship governing AI-IDSS failure modes, cognitive bias amplification, regime shifts, and adversarial red-teaming.

---

## 1. Evidence Registry

### `E-CH10-01` — Heuristics, Anchoring & The Illusion of Validity from Redundant Inputs (Tversky & Kahneman, 1974)
- **Citation:** Tversky, A. & Kahneman, D. (September 27, 1974). *Judgment under Uncertainty: Heuristics and Biases*. Science, Vol. 185, No. 4157, pp. 1124–1131. DOI: `10.1126/science.185.4157.1124` | PMID: `17835457`.
- **Primary URLs:**
  - `https://pubmed.ncbi.nlm.nih.gov/17835457/`
  - `https://sites.socsci.uci.edu/~bskyrms/bio/readings/tversky_k_heuristics_biases.pdf`
- **Key Verified Findings:**
  - Identifies systematic cognitive heuristics that distort judgment even among experienced experts: **Representativeness** (neglecting base rates in favor of compelling narratives), **Availability** (overweighting vivid or recent events), and **Anchoring** (initial reference numbers exert disproportionate pull on final estimates—even when arbitrary, and even when accuracy is financially incentivized).
  - **Illusion of Validity from Redundant Inputs:** Highly correlated/redundant input variables simultaneously **increase human confidence while reducing predictive accuracy**—explaining why dashboards displaying multiple correlated "Green" metrics create dangerous false certainty.
- **Evidence Boundary:** Original experiments used controlled probability tasks; in real investment committees, organizational incentives and AI output framing interact with these cognitive heuristics to amplify or dampen errors.
- **Used in Chapter 10 for:** Explaining how AI-IDSS amplifies executive anchoring, confirmation bias, and redundant-signal overconfidence.

### `E-CH10-02` — Prospective Hindsight & The Project Premortem (Mitchell, Russo & Pennington, 1989; Klein, 2007)
- **Citations:**
  - **Underlying Behavioral Study:** Mitchell, D. J., Russo, J. E., & Pennington, N. (1989). *Back to the Future: Temporal Perspective in the Explanation of Events*. *Journal of Behavioral Decision Making*, Vol. 2, No. 1, pp. 25–38.
  - **Practitioner Application:** Klein, G. (September 2007). *Performing a Project Premortem*. *Harvard Business Review*.
- **Key Verified Findings (Research vs. Practitioner Technique):**
  - **Research Finding (`Mitchell, Russo & Pennington, 1989`):** In laboratory experiments evaluating temporal perspective vs. outcome uncertainty, **temporal perspective itself showed relatively little independent influence**, whereas **outcome uncertainty** strongly affected event explanations: framing an outcome as *certain* (rather than uncertain) led participants to generate longer, more episodic (specific detail-oriented) explanations. *(Note: No specific percentage uplift—such as "30%"—is claimed here without direct primary-text verification of the underlying study.)*
  - **Practitioner Technique (`Klein, 2007`):** Adapts certainty-framed prospective hindsight into the organizational **project premortem**—asking a team to assume a proposed decision *"has already failed"* so candid risk identification becomes socially safe inside hierarchical groups.
- **Evidence Boundary (Research Finding vs. Institutional Inference):** Mitchell et al. (1989) is a laboratory behavioral study on explanation generation, **not** an empirical investment-committee field trial. Adopting premortems as a structured Investment Committee red-team protocol is a practical **institutional inference** whose effectiveness depends on psychological safety and independent facilitation.
- **Used in Chapter 7 (Legacy Ch. 10) for:** Designing the structured **Premortem & Red-Team Protocol** before Tier 3 capital decisions.

### `E-CH10-03` — Concept Drift vs. Structural Economic Regime Shifts (Gama et al., 2014; Hamilton, 1989)
- **Citations:**
  - Gama, J., Žliobaitė, I., Bifet, A., Pechenizkiy, M., & Bouchachia, A. (March 2014). *A Survey on Concept Drift Adaptation*. *ACM Computing Surveys (CSUR)*, Vol. 46, No. 4, pp. 1–37. DOI: `10.1145/2523813` (`https://doi.org/10.1145/2523813`).
  - Hamilton, J. D. (1989). *A New Approach to the Economic Analysis of Nonstationary Time Series and the Business Cycle*. *Econometrica*, Vol. 57, No. 2, pp. 357–384. DOI: `10.2307/1912559` (`https://doi.org/10.2307/1912559`).
- **Key Verified Findings:**
  - **Concept Drift (`Gama et al., 2014`):** Statistical relationships between input features and target outcomes change over time (suddenly, gradually, incrementally, or recurrently), silently degrading machine-learning models left without continuous monitoring.
  - **Macro Regime Switching (`Hamilton, 1989`):** Economic and financial time series are nonstationary and shift across discrete structural regimes (e.g., low-rate expansion vs. high-rate contraction); models calibrated exclusively on one historical regime fail abruptly when the underlying regime switches.
- **Evidence Boundary:** Statistical drift detectors catch distribution shifts *after* observations arrive; they cannot predict unprecedented political or regulatory shocks in advance—reinforcing the need for human scenario stress testing.
- **Used in Chapter 10 for:** Distinguishing routine model/data drift from structural macro regime shifts in the AI-IDSS Failure Mode Catalog.

### `E-CH10-04` — Decision Noise & Human-AI Complementarity Limits (Kahneman et al., 2021; Bansal et al., 2021)
- **Citations:**
  - Kahneman, D., Sibony, O., & Sunstein, C. R. (2021). *Noise: A Flaw in Human Judgment*. Little, Brown / William Collins.
  - Bansal, G., Wu, T., Zhou, J., Fok, R., Nushi, B., Kamar, E., Ribeiro, M. T., & Weld, D. S. (2021). *Does the Whole Exceed its Parts? The Effect of AI Explanations on Complementary Team Performance*. *ACM CHI 2021* (`doi:10.1145/3411764.3445717`).
- **Key Verified Findings:**
  - **Decision Noise:** Unwanted variability in judgments of the same case across reviewers or occasions erodes decision quality independently of directional bias; *decision hygiene* (independent pre-discussion scoring, structured criteria, delaying holistic intuition) reduces noise.
  - **Explanation-Induced Over-Reliance:** Empirical CHI experiments show that presenting AI explanations increases human reliance on AI recommendations *both when the AI is right and when the AI is wrong*, preventing true complementary team performance unless independent judgment is enforced first.
- **Used in Chapter 10 for:** Adding Decision Noise Hygiene and warning against treating fluent LLM explanations as a safeguard against automation bias.

### `E-CH10-05` — Cross-Chapter Anchors (Reused)
- **Citations:** Parasuraman & Manzey (2010, `E-CH01-03` — Automation Bias omission & commission errors); Dietvorst, Simmons & Massey (2015, `E-CH01-06` — Algorithm Aversion); Alter & Oppenheimer (2009, `E-CH02-03` — processing fluency illusion); NIST AI RMF 1.0 & NIST AI 600-1 (`regulatory-and-standards-landscape.md` — structured AI red-teaming & TEVV).

---

## 2. Explicit Unknowns & Boundaries

1. **Exact Quantitative Failure Reduction from Red-Teaming Inside a Specific Asian Investment Office (`Unknown`):** While behavioral research shows certainty-framed explanation generates more specific failure reasons (`E-CH10-02`), no universal empirical loss-avoidance benchmark exists for private-market Investment Committees; firm-specific results depend on portfolio risk profile and team candor. *How your office can know it:* log red-team findings inside Decision Records (Ch. 11) and audit over 4–8 quarters how many pre-identified failure modes later materialized.
2. **Timing of Future Unprecedented ("Black Swan") Regime Shifts (`Unknown`):** Neither statistical drift detectors nor historical backtests can forecast novel geopolitical or regulatory shocks. *How your office can know it:* focus red-teaming on **survivability and break-point stress** (Ch. 3–5; legacy Ch. 5–7) rather than attempting to assign fake probabilities to unprecedented events.

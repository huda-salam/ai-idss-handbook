# Evidence Review — Chapter 10: Red-Teaming, Failure Modes & Cognitive Bias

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

### `E-CH10-02` — Prospective Hindsight & The Project Premortem (Klein, 2007)
- **Citation:** Klein, G. (September 2007). *Performing a Project Premortem*. Harvard Business Review.
- **Primary URL:** `https://lmscontent.embanet.com/USC/PPD554/Week10/PPD554_W10_HBR_Klein_Performaing_a_Project_Premortem.pdf`
- **Key Verified Findings:**
  - Citing prospective hindsight research (Mitchell, Russo & Pennington), **imagining that a future failure has already occurred** increases a team's ability to correctly identify reasons for future outcomes by **30%** compared to standard forward-looking risk reviews.
  - Because the exercise assumes the investment or project *"has already failed,"* it breaks optimism bias and makes candid critique socially safe inside hierarchical teams.
- **Evidence Boundary:** Effectiveness depends on psychological safety and independent facilitation; if leadership punishes dissenters, premortems degenerate into "theater red-teaming."
- **Used in Chapter 10 for:** Designing the structured **Premortem & Red-Team Protocol** before Tier 3 capital decisions.

### `E-CH10-03` — Concept Drift vs. Structural Economic Regime Shifts (Gama et al., 2014; Hamilton, 1989)
- **Citations:**
  - Gama, J., Žliobaitė, I., Bifet, A., Pechenizkiy, M., & Bouchachia, A. (March 2014). *A Survey on Concept Drift Adaptation*. ACM Computing Surveys (CSUR), Vol. 46, No. 4, pp. 1–37. DOI: `10.1145/2523813`. (`https://arxiv.org/html/2412.14297v1`)
  - Hamilton, J. D. (1989). *A New Approach to the Economic Analysis of Nonstationary Time Series and the Business Cycle*. Econometrica, Vol. 57, No. 2, pp. 357–384. (`https://revistas.unir.net/index.php/ijimai/article/view/281`)
- **Key Verified Findings:**
  - **Concept Drift (`Gama et al., 2014`):** Statistical relationships between input features and target outcomes change over time (suddenly, gradually, incrementally, or recurrently), silently degrading machine-learning models left without continuous monitoring.
  - **Macro Regime Switching (`Hamilton, 1989`):** Economic and financial time series are nonstationary and shift across discrete structural regimes (e.g., low-rate expansion vs. high-rate contraction); models calibrated exclusively on one historical regime fail abruptly when the underlying regime switches.
- **Evidence Boundary:** Statistical drift detectors catch distribution shifts *after* observations arrive; they cannot predict unprecedented political or regulatory shocks in advance—reinforcing the need for human scenario stress testing.
- **Used in Chapter 10 for:** Distinguishing routine model/data drift from structural macro regime shifts in the AI-IDSS Failure Mode Catalog.

### `E-CH10-04` — Cross-Chapter Anchors (Reused)
- **Citations:** Parasuraman & Manzey (2010, `E-CH01-03` — Automation Bias omission & commission errors); Alter & Oppenheimer (2009, `E-CH02-03` — processing fluency illusion); NIST AI RMF 1.0 & NIST AI 600-1 (`regulatory-and-standards-landscape.md` — structured AI red-teaming & TEVV).

---

## 2. Explicit Unknowns & Boundaries

1. **Exact Quantitative Failure Reduction from Red-Teaming Inside a Specific Asian Investment Office (`Unknown`):** While prospective hindsight improved failure-cause identification by 30% in controlled studies (`E-CH10-02`), firm-specific loss avoidance depends on portfolio risk profile and team candor. *How your office can know it:* log red-team findings inside Decision Records (Ch. 9) and audit over 4–8 quarters how many pre-identified failure modes later materialized.
2. **Timing of Future Unprecedented ("Black Swan") Regime Shifts (`Unknown`):** Neither statistical drift detectors nor historical backtests can forecast novel geopolitical or regulatory shocks. *How your office can know it:* focus red-teaming on **survivability and break-point stress** (Ch. 5–7) rather than attempting to assign fake probabilities to unprecedented events.

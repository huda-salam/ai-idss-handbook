# Evidence Review — Chapter 6: Investment Economics, Deal Sourcing & Underwriting (Pre-Investment)

> **ADR 0004 Chapter Mapping:** Backs **Chapter 4** (Part II — *CORE*; migrated from Legacy Ch. 6). Preserved filename & `E-CH06-xx` IDs per ADR 0004.

- **Target chapter:** Chapter 6 (Part III — Core Business: Macro-Micro Economics & Investment Mechanics in Asia)
- **Reviewer:** Book OS Research & Evidence Pass
- **Verification date:** December 22, 2026
- **Scope:** Primary corporate-finance, valuation, private-markets reporting, and credit-underwriting sources establishing timeless pre-investment mechanics and AI-IDSS guardrails.

---

## 1. Evidence Registry

### `E-CH06-01` — DCF Closure, Terminal Value & Reinvestment Discipline (Damodaran, NYU Stern)
- **Citations:**
  - Damodaran, A. (NYU Stern). *Terminal Value: The Tail That Wags the Dog?* (`https://pages.stern.nyu.edu/~adamodar/pdfiles/country/TerminalValue.pdf`)
  - Damodaran, A. (NYU Stern). *Valuation: It's Not That Complicated!* (`https://pages.stern.nyu.edu/~adamodar/pdfiles/country/val2day2023.pdf`)
- **Key Verified Findings:**
  - Terminal Value in a discounted cash flow (DCF) model is governed by:
    $$\text{Terminal Value}_n = \frac{\text{EBIT}_{n+1}(1 - t)(1 - \text{Reinvestment Rate})}{\text{Cost of Capital} - \text{Expected Growth } (g)}$$
  - Perpetual growth requires capital reinvestment constrained by return on invested capital:
    $$g = \text{Reinvestment Rate (RR)} \times \text{ROIC} \implies \text{RR} = \frac{g}{\text{ROIC} }$$
  - *"Terminal value is not an ATM"*: projecting high perpetual growth without deducting the required reinvestment rate (or letting terminal growth exceed the long-run nominal growth / risk-free rate of the economy) systematically inflates intrinsic value.
- **Evidence Boundary:** Intrinsic valuation discipline applies across operating businesses; distressed, asset-heavy liquidation, or early-stage pre-revenue ventures require adapted valuation tools (liquidation/NAV or scenario-weighted option frameworks).
- **Used in Chapter 6 for:** Auditing DCF underwriting packs and exposing terminal-value inflation in Layer 2 valuation models.

### `E-CH06-02` — Private Markets Return Triangulation & Subscription-Line Distortion (ILPA)
- **Citations:**
  - Institutional Limited Partners Association (ILPA) (June 2017). *Subscription Lines of Credit and Alignment of Interests*. (`https://ilpa.org/wp-content/uploads/2017/06/ILPA-Subscription-Lines-of-Credit-and-Alignment-of-Interests-June-2017.pdf`)
  - ILPA (2019). *ILPA Principles 3.0*. (`https://ilpa.org/wp-content/uploads/2019/06/ILPA-Principles-3.0_2019.pdf`)
  - ILPA (September 2024). *Quarterly Reporting Standards Initiative (QRSI)*. (`https://ilpa.org/wp-content/uploads/2024/09/ILPA-QRSI-Webcast-September-2024-Update-Final.pdf`)
  - ILPA. *Quarterly Reporting Standards Best Practices (v1.1)*. (`https://ilpa.org/wp-content/uploads/2016/09/ILPA-Best-Practices-Quarterly-Reporting-Standards_Version-1.1.pdf`)
- **Key Verified Findings:**
  - Private investment performance must be evaluated using complementary metrics—never a single headline ratio:
    - **Net IRR:** Money-weighted annualized return sensitive to cash-flow timing.
    - **TVPI / MOIC:** Total Value to Paid-In (or Multiple on Invested Capital) measuring total capital multiplication without a time dimension; $\text{TVPI} = \text{DPI} + \text{RVPI}$.
    - **DPI (Distributions to Paid-In):** Realized cash actually returned to investors.
    - **RVPI (Residual Value to Paid-In):** Unrealized mark-to-market/fair-value estimate subject to valuation and exit risk.
  - **Subscription Credit Line Distortion:** Delaying capital calls via fund-level credit lines mechanically inflates reported IRR early in a fund's life without altering underlying business cash flows. ILPA cites a Cobalt analysis of 498 funds showing that delaying the first cash flow by up to one year yielded a median IRR boost of **206 bps by year 3** (falling to 35–45 bps by end of fund life) for funds with $\text{TVPI} > 1.0\times$, while decreasing IRR when $\text{TVPI} < 1.0\times$.
  - **Disclosure Standard:** ILPA reporting standards require reporting Net IRR and Net TVPI **both with and without** subscription-line impact.
- **Evidence Boundary:** Applies primarily to closed-end private equity, growth equity, infrastructure, and private credit funds; liquid public-market portfolios use time-weighted returns (TWR) rather than money-weighted IRR.
- **Used in Chapter 6 for:** Preventing IRR illusions during underwriting and fund/co-investment evaluation.

### `E-CH06-03` — Structural Credit Asymmetry, Cash Conversion & Coverage-Before-Leverage
- **Citation:** Merton, R. C. (1974). *On the Pricing of Corporate Debt: The Risk Structure of Interest Rates*. *Journal of Finance*, 29(2):449–470 (`doi:10.1111/j.1540-6261.1974.tb03058.x`).
- **Key Verified Findings:**
  - **Asymmetric Credit Payoff:** Corporate debt is economically equivalent to risk-free debt minus a **put option on the firm's assets** written to equity holders. Lenders face capped contractual upside and full downside impairment if asset value falls below the debt threshold—making cash conversion, coverage floors (DSCR including scheduled principal amortization), and collateral seniority primary underwriting anchors rather than growth stories.
  - **Coverage Fails Before Leverage Under Rate Shocks:** Under floating-rate tightening (Ch. 5), debt-service coverage (DSCR/ICR) compresses immediately even while historical balance-sheet leverage ($\text{Net Debt} / \text{EBITDA}$) appears unchanged.
- **Evidence Boundary:** Merton's structural model provides the economic intuition for credit asymmetry; exact covenant bands (e.g., 1.20x–1.50x DSCR) depend on sector cyclicality and local Asian collateral enforceability.
- **Used in Chapter 6 for:** Grounding downside credit underwriting, CFADS/DSCR break-point testing, and equity-vs-credit payoff asymmetry.

### `E-CH06-04` — Real Options, Competitive Auctions, Adverse Selection & Reference Class Forecasting
- **Citations:**
  - Dixit, A. K., & Pindyck, R. S. (1994). *Investment under Uncertainty*. Princeton University Press (`doi:10.1515/9781400830176`).
  - Milgrom, P. R., & Weber, R. J. (1982). *A Theory of Auctions and Competitive Bidding*. *Econometrica*, 50(5):1089–1122 (`doi:10.2307/1911865`); Thaler, R. H. (1988). *Anomalies: The Winner's Curse*. *Journal of Economic Perspectives*, 2(1):191–202 (`doi:10.1257/jep.2.1.191`).
  - Akerlof, G. A. (1970). *The Market for 'Lemons': Quality Uncertainty and the Market Mechanism*. *Quarterly Journal of Economics*, 84(3):488–500 (`doi:10.2307/1879431`); Jensen, M. C., & Meckling, W. H. (1976). *Theory of the Firm: Managerial Behavior, Agency Costs and Ownership Structure*. *Journal of Financial Economics*, 3(4):305–360 (`doi:10.1016/0304-405X(76)90026-X`).
  - Kahneman, D., & Lovallo, D. (1993). *Timid Choices and Bold Forecasts*. *Management Science*, 39(1):17–31 (`doi:10.1287/mnsc.39.1.17`); Flyvbjerg, B. (2006). *From Nobel Prize to Project Management: Getting Risks Right*. *Project Management Journal*, 37(3):5–15 (`doi:10.1177/875697280603700302`).
- **Key Verified Findings:**
  - **Irreversibility & Staged Real Options:** Under uncertainty and irreversible capital outlays, the contractual right to stage, defer, or abandon tranches has tangible economic value—distinct from speculative "strategic value" plugs.
  - **Winner's Curse & Adverse Selection:** In common-value auctions, the winning bidder tends to hold the most upward-biased valuation estimate unless bids are shaded downward; sellers hold private information about hidden asset defects, requiring contractual screening mechanisms (earn-outs, escrows, NWC pegs, reps/warranties).
  - **Reference Class Forecasting (Outside View):** Anchoring capex, timeline, and return projections in the empirical distribution of comparable past projects systematically reduces inside-view optimism bias.
- **Evidence Boundary:** Reference classes must match regional market and asset-class structure; speculative real-option pricing formulas must not be used to justify overpaying in illiquid deals.
- **Used in Chapter 6 for:** Staged-tranche structuring, auction bid-shading, VDR adverse-selection screening, and Reference Class Forecasting.

### `E-CH06-05` — Cross-Chapter Architecture & Economic Anchors (Reused)
- **Citations:**
  - Gao et al. (2023) PAL (`E-CH03-02`) & Borgonovo & Plischke (2016) (`E-CH03-05`): Deterministic Layer 2 underwriting math & Tornado sensitivity ranking.
  - OWASP LLM Top 10 v2025 & BCBS 239 (`E-CH04-01`, `E-CH04-02`): Virtual Data Room (VDR) ACL isolation, MNPI containment, and lineage.
  - Damodaran CRP / $\lambda$ (`E-CH05-02`) & Porter Five Forces (`E-CH05-03`): Macro-micro inputs feeding pre-investment underwriting.

---

## 2. Explicit Unknowns & Boundaries

1. **Firm-Specific Hurdle Rates & Mandate Constraints (`Unknown`):** Every regional fund, sovereign investor, or corporate holding company has distinct minimum IRR/MOIC targets, concentration caps, and ESG/regulatory exclusions. *How your office can know it:* encode the Investment Policy Statement (IPS) directly as Layer 2 hard rules before deploying AI screening.
2. **Off-Book Liabilities & Promoter Governance Integrity (`Unknown`):** Virtual Data Rooms (VDRs) in Asian private markets often omit informal guarantees, undisclosed related-party transactions, or local political dependencies. *How your office can know it:* treat AI VDR synthesis strictly as a *starting map* and require independent local legal, tax, channel-check, and background diligence before IC sign-off.
3. **Deal-Specific Collateral Enforceability Across Asian Jurisdictions (`Unknown`):** Recovery rates in default depend on local insolvency courts, land-title laws, and cross-border security enforcement. *How your office can know it:* obtain binding local-counsel legal opinions rather than relying on regional recovery averages.

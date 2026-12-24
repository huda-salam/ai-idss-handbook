#!/usr/bin/env python3
"""
Task 32D — Reproducible Deterministic Layer 2 Scenario Calculator
Synthetic Case: PT Pelabuhan Energi Timur (EAET) [SYNTHETIC / ILLUSTRATIVE ONLY]

Zero LLM arithmetic: all DSCR, debt service, FX pass-through, hedging,
amortization deferral, debt paydown, one-time working-capital requirement,
and recurring cash-burn calculations execute deterministically from explicit
inputs and assumptions.

Scope & convention notes:
- Synthetic tabletop calculator only (not a full 3-statement financial model).
- S1 (Synthetic Q3-Q4 Proxy, DSCR 1.14x) is a synthetic scenario output, NOT a
  reconstruction of historical financial statements.
- cash_unrestricted_usd_m ($6.80m) is explicitly defined as the PRE-DSO-shock
  unrestricted cash balance (before one-time WC absorption), so one-time WC
  is deducted once in post_wc_cash_usd_m with zero double-counting.
- credit_sales_share (100%) is an explicit proxy assumption for one-time WC
  estimation; it ignores VAT, withholding taxes, and billing-cycle nuances.
- Option A and Option C remain [Provisional] pending external counterparty
  approvals (offtaker pass-through, USD and IDR lender amortization deferral
  consents, and non-core asset sale valuation/closing).

Usage:
    python3 reviews/artifacts/eaet_scenario_calculator.py
"""

from dataclasses import dataclass
from typing import Optional


@dataclass(frozen=True)
class BaseInputs:
    """Base T0 synthetic portfolio parameters for EAET [SYNTHETIC / ILLUSTRATIVE ONLY]."""

    fx_base_idr_per_usd: float = 16000.0
    rev_base_idr_bn: float = 1600.0
    ebitda_margin: float = 0.36
    tax_and_maint_capex_idr_bn: float = 128.0

    debt_usd_m: float = 80.0
    sofr_base: float = 0.045
    usd_spread: float = 0.030
    amort_usd_m_per_yr: float = 8.0
    fx_hedge_carry_rate: float = 0.020  # 200 bps/yr on hedged USD principal

    debt_idr_bn: float = 480.0
    idr_fixed_rate: float = 0.095
    amort_idr_bn_per_yr: float = 48.0

    cash_unrestricted_usd_m: float = 6.80  # pre-DSO-shock unrestricted cash (before one-time WC absorption)
    dsra_restricted_usd_m: float = 4.50    # excluded from unrestricted liquidity
    dso_base_days: float = 42.0            # T0 baseline DSO
    credit_sales_share: float = 1.0        # explicit proxy assumption: 100% credit sales (ignores VAT/billing nuances)


@dataclass(frozen=True)
class ScenarioInput:
    """Explicit per-scenario drivers — zero hidden assumptions inside formulas."""

    code: str
    name: str
    fx_shock_pct: float                   # e.g., 0.15 = +15% IDR depreciation
    rate_shock_bps: float                 # e.g., 150 = +150 bps SOFR shock
    vol_shock_pct: float                  # e.g., -0.12 = -12% throughput volume
    tariff_passthrough_ratio: float       # fraction of FX shock passed through to IDR tariff
    fx_hedge_ratio: float                 # fraction of effective USD debt hedged at FX_base
    usd_amort_defer_m: float              # 12-month USD principal deferral (USD m; requires USD syndicate consent)
    idr_amort_defer_bn: float             # 12-month IDR principal deferral (IDR bn; requires IDR lender consent)
    usd_debt_paydown_m: float             # permanent USD debt paydown post-closing (USD m)
    dso_delta_days: float                 # one-time DSO increase vs T0 (days; e.g., 42 -> 74 = +32 days)
    recurring_wc_drain_usd_m_per_mo: float  # recurring monthly WC drain (0.0 unless ongoing deterioration assumed)
    verification_status: str              # Reproducible (Synthetic) vs Provisional (Pending Counterparty)


@dataclass(frozen=True)
class ScenarioResult:
    code: str
    name: str
    fx: float
    rev_idr_bn: float
    ebitda_idr_bn: float
    cfads_idr_bn: float
    cfads_usd_m: float
    eff_usd_debt_m: float
    usd_rate: float
    usd_ds_unhedged_m: float
    usd_ds_hedged_m: float
    usd_ds_total_m: float
    idr_ds_usd_m: float
    total_ds_usd_m: float
    dscr: float
    net_cash_usd_m_per_mo: float
    one_time_wc_req_usd_m: float
    post_wc_cash_usd_m: float
    recurring_wc_drain_usd_m_per_mo: float
    recurring_burn_usd_m_per_mo: float
    runway_months: Optional[float]
    verification_status: str


def evaluate_scenario(base: BaseInputs, s: ScenarioInput) -> ScenarioResult:
    """Pure deterministic Layer 2 evaluation with transparent intermediate values."""
    # 1. FX & Operating Cash Flow (IDR billion -> USD million)
    fx = base.fx_base_idr_per_usd * (1.0 + s.fx_shock_pct)
    rev_idr_bn = (
        base.rev_base_idr_bn
        * (1.0 + s.vol_shock_pct)
        * (1.0 + s.fx_shock_pct * s.tariff_passthrough_ratio)
    )
    ebitda_idr_bn = rev_idr_bn * base.ebitda_margin
    cfads_idr_bn = ebitda_idr_bn - base.tax_and_maint_capex_idr_bn
    cfads_usd_m = cfads_idr_bn / (fx / 1000.0)

    # 2. USD Debt Service (paydown, floating rate, deferral, FX hedge + carry)
    eff_usd_debt_m = base.debt_usd_m - s.usd_debt_paydown_m
    usd_rate = base.sofr_base + base.usd_spread + (s.rate_shock_bps / 10000.0)
    usd_interest_m = eff_usd_debt_m * usd_rate
    usd_sched_amort_m = base.amort_usd_m_per_yr * (eff_usd_debt_m / base.debt_usd_m)
    usd_amort_m = max(0.0, usd_sched_amort_m - s.usd_amort_defer_m)
    usd_ds_raw_m = usd_interest_m + usd_amort_m

    usd_ds_unhedged_m = usd_ds_raw_m * (1.0 - s.fx_hedge_ratio)
    # Hedged portion locked in IDR at FX_base, converted to USD-equivalent at scenario FX, plus carry
    hedged_idr_bn = (usd_ds_raw_m * s.fx_hedge_ratio) * (base.fx_base_idr_per_usd / 1000.0)
    hedge_carry_usd_m = eff_usd_debt_m * s.fx_hedge_ratio * base.fx_hedge_carry_rate
    usd_ds_hedged_m = (hedged_idr_bn / (fx / 1000.0)) + hedge_carry_usd_m
    usd_ds_total_m = usd_ds_unhedged_m + usd_ds_hedged_m

    # 3. IDR Fixed Debt Service (with optional IDR amortization deferral — requires IDR lender consent)
    idr_interest_bn = base.debt_idr_bn * base.idr_fixed_rate
    idr_amort_bn = max(0.0, base.amort_idr_bn_per_yr - s.idr_amort_defer_bn)
    idr_ds_usd_m = (idr_interest_bn + idr_amort_bn) / (fx / 1000.0)

    # 4. Coverage & Liquidity Separation (One-Time WC Absorption vs. Recurring Monthly Burn)
    total_ds_usd_m = usd_ds_total_m + idr_ds_usd_m
    dscr = cfads_usd_m / total_ds_usd_m

    net_cash_usd_m_per_mo = (cfads_usd_m - total_ds_usd_m) / 12.0
    # One-time working-capital proxy from a DSO level shift:
    # Rev * credit_sales_share * (Delta_DSO / 365), where credit_sales_share = 100% (explicit proxy assumption)
    one_time_wc_req_usd_m = (
        rev_idr_bn * base.credit_sales_share * (s.dso_delta_days / 365.0)
    ) / (fx / 1000.0)
    # Deducted once from pre-DSO-shock unrestricted cash ($6.80m) — no double counting
    post_wc_cash_usd_m = base.cash_unrestricted_usd_m - one_time_wc_req_usd_m

    # Recurring burn excludes one-time WC shift; recurring_wc_drain defaults to 0.0
    recurring_wc_drain_usd_m_per_mo = s.recurring_wc_drain_usd_m_per_mo
    recurring_burn_usd_m_per_mo = max(
        0.0, -net_cash_usd_m_per_mo + recurring_wc_drain_usd_m_per_mo
    )
    # Runway uses post-WC unrestricted cash consistently (never pre-WC cash)
    runway_months = (
        max(0.0, post_wc_cash_usd_m) / recurring_burn_usd_m_per_mo
        if recurring_burn_usd_m_per_mo > 0.0
        else None
    )

    return ScenarioResult(
        code=s.code,
        name=s.name,
        fx=fx,
        rev_idr_bn=rev_idr_bn,
        ebitda_idr_bn=ebitda_idr_bn,
        cfads_idr_bn=cfads_idr_bn,
        cfads_usd_m=cfads_usd_m,
        eff_usd_debt_m=eff_usd_debt_m,
        usd_rate=usd_rate,
        usd_ds_unhedged_m=usd_ds_unhedged_m,
        usd_ds_hedged_m=usd_ds_hedged_m,
        usd_ds_total_m=usd_ds_total_m,
        idr_ds_usd_m=idr_ds_usd_m,
        total_ds_usd_m=total_ds_usd_m,
        dscr=dscr,
        net_cash_usd_m_per_mo=net_cash_usd_m_per_mo,
        one_time_wc_req_usd_m=one_time_wc_req_usd_m,
        post_wc_cash_usd_m=post_wc_cash_usd_m,
        recurring_wc_drain_usd_m_per_mo=recurring_wc_drain_usd_m_per_mo,
        recurring_burn_usd_m_per_mo=recurring_burn_usd_m_per_mo,
        runway_months=runway_months,
        verification_status=s.verification_status,
    )


SCENARIOS = [
    ScenarioInput(
        code="S0",
        name="T0 Entry Baseline",
        fx_shock_pct=0.00,
        rate_shock_bps=0.0,
        vol_shock_pct=0.00,
        tariff_passthrough_ratio=0.00,
        fx_hedge_ratio=0.00,
        usd_amort_defer_m=0.0,
        idr_amort_defer_bn=0.0,
        usd_debt_paydown_m=0.0,
        dso_delta_days=0.0,
        recurring_wc_drain_usd_m_per_mo=0.0,
        verification_status="Reproducible (Synthetic)",
    ),
    ScenarioInput(
        code="S1",
        name="Synthetic Q3-Q4 Proxy (EWS Tier 2)",
        fx_shock_pct=0.08,
        rate_shock_bps=50.0,
        vol_shock_pct=-0.10,
        tariff_passthrough_ratio=0.00,
        fx_hedge_ratio=0.00,
        usd_amort_defer_m=0.0,
        idr_amort_defer_bn=0.0,
        usd_debt_paydown_m=0.0,
        dso_delta_days=32.0,
        recurring_wc_drain_usd_m_per_mo=0.0,
        verification_status="Reproducible (Synthetic Proxy)",
    ),
    ScenarioInput(
        code="S2",
        name="Severe Stress (EWS Tier 3 Red)",
        fx_shock_pct=0.15,
        rate_shock_bps=150.0,
        vol_shock_pct=-0.12,
        tariff_passthrough_ratio=0.00,
        fx_hedge_ratio=0.00,
        usd_amort_defer_m=0.0,
        idr_amort_defer_bn=0.0,
        usd_debt_paydown_m=0.0,
        dso_delta_days=32.0,
        recurring_wc_drain_usd_m_per_mo=0.0,
        verification_status="Reproducible (Synthetic)",
    ),
    ScenarioInput(
        code="S3",
        name="Option A (Structured Intervention)",
        fx_shock_pct=0.15,
        rate_shock_bps=150.0,
        vol_shock_pct=-0.12,
        tariff_passthrough_ratio=0.40,
        fx_hedge_ratio=0.50,
        usd_amort_defer_m=4.0,
        idr_amort_defer_bn=24.0,
        usd_debt_paydown_m=0.0,
        dso_delta_days=16.0,
        recurring_wc_drain_usd_m_per_mo=0.0,
        verification_status="Provisional (Pending Pass-Through & USD/IDR Lender Consents)",
    ),
    ScenarioInput(
        code="S4",
        name="Option B (Status Quo)",
        fx_shock_pct=0.15,
        rate_shock_bps=150.0,
        vol_shock_pct=-0.12,
        tariff_passthrough_ratio=0.00,
        fx_hedge_ratio=0.00,
        usd_amort_defer_m=0.0,
        idr_amort_defer_bn=0.0,
        usd_debt_paydown_m=0.0,
        dso_delta_days=32.0,
        recurring_wc_drain_usd_m_per_mo=0.0,
        verification_status="Reproducible (Synthetic)",
    ),
    ScenarioInput(
        code="S5",
        name="Option C (Post-Closing Steady-State)",
        fx_shock_pct=0.15,
        rate_shock_bps=150.0,
        vol_shock_pct=-0.12,
        tariff_passthrough_ratio=0.00,
        fx_hedge_ratio=0.00,
        usd_amort_defer_m=0.0,
        idr_amort_defer_bn=0.0,
        usd_debt_paydown_m=25.0,
        dso_delta_days=32.0,
        recurring_wc_drain_usd_m_per_mo=0.0,
        verification_status="Provisional (Steady-State; 4-6m Closing Lag)",
    ),
]

# Expected Task 32C report headline output metrics (4 outputs per scenario x 6 scenarios = 24 assertions):
# (cfads_usd_m, total_ds_usd_m, dscr, one_time_wc_req_usd_m)
EXPECTED_TASK_32C_OUTPUTS = {
    "S0": (28.00, 19.85, 1.41, 0.00),
    "S1": (22.59, 19.82, 1.14, 7.31),
    "S2": (20.59, 20.29, 1.02, 6.71),
    "S3": (22.24, 15.05, 1.48, 3.56),
    "S4": (20.59, 20.29, 1.02, 6.71),
    "S5": (20.59, 15.54, 1.33, 6.71),
}


def run_assertions(results: list[ScenarioResult]) -> None:
    """
    Assert agreement with the 4 headline output metrics across all 6 scenarios
    (24 assertions total) within OD-05 tolerances.

    Note: These 24 assertions validate the 6 scenarios x 4 headline output metrics
    (CFADS, Total DS, DSCR, One-Time WC Req); they do not individually assert
    every intermediate calculation.
    """
    tol_usd = 0.01
    tol_dscr = 0.01

    for r in results:
        exp_cfads, exp_ds, exp_dscr, exp_wc = EXPECTED_TASK_32C_OUTPUTS[r.code]
        assert abs(round(r.cfads_usd_m, 2) - exp_cfads) <= tol_usd, (
            f"{r.code} CFADS mismatch: got {r.cfads_usd_m:.2f}, expected {exp_cfads:.2f}"
        )
        assert abs(round(r.total_ds_usd_m, 2) - exp_ds) <= tol_usd, (
            f"{r.code} Total DS mismatch: got {r.total_ds_usd_m:.2f}, expected {exp_ds:.2f}"
        )
        assert abs(round(r.dscr, 2) - exp_dscr) <= tol_dscr, (
            f"{r.code} DSCR mismatch: got {r.dscr:.2f}x, expected {exp_dscr:.2f}x"
        )
        assert abs(round(r.one_time_wc_req_usd_m, 2) - exp_wc) <= tol_usd, (
            f"{r.code} One-Time WC Req mismatch: got {r.one_time_wc_req_usd_m:.2f}, expected {exp_wc:.2f}"
        )


def main() -> None:
    base = BaseInputs()
    results = [evaluate_scenario(base, s) for s in SCENARIOS]
    by_code = {r.code: r for r in results}

    print("=== EXPLICIT PARAMETER MATRIX ACROSS SCENARIOS ===")
    p_hdr = (
        f"{'Code':4s} | {'FX%':>5s} | {'RateBp':>6s} | {'Vol%':>6s} | {'PassT':>5s} | "
        f"{'Hedge':>5s} | {'USDDef$':>7s} | {'IDRDefBn':>8s} | {'Paydn$':>6s} | {'dDSO':>5s} | {'RecWC$':>6s}"
    )
    print(p_hdr)
    print("-" * len(p_hdr))
    for s in SCENARIOS:
        print(
            f"{s.code:4s} | {s.fx_shock_pct*100:+4.0f}% | {s.rate_shock_bps:+6.0f} | "
            f"{s.vol_shock_pct*100:+5.0f}% | {s.tariff_passthrough_ratio*100:4.0f}% | "
            f"{s.fx_hedge_ratio*100:4.0f}% | {s.usd_amort_defer_m:7.1f} | "
            f"{s.idr_amort_defer_bn:8.1f} | {s.usd_debt_paydown_m:6.1f} | "
            f"{s.dso_delta_days:+4.0f}d | {s.recurring_wc_drain_usd_m_per_mo:6.2f}"
        )

    print("\n=== DETERMINISTIC LAYER 2 INTERMEDIATE & OUTPUT TABLE (Rev/EBITDA in IDR bn; Cash/DS in USD m) ===")
    o_hdr = (
        f"{'Code':4s} | {'Scenario':37s} | {'FX':>6s} | {'RevBn':>7s} | {'EBITDABn':>8s} | "
        f"{'CFADS$':>6s} | {'USD_DS$':>7s} | {'IDR_DS$':>7s} | {'TotDS$':>6s} | {'DSCR':>5s} | "
        f"{'Net$/m':>6s} | {'1xWC$':>6s} | {'PostWC$':>7s} | {'RecBurn':>7s} | Status"
    )
    print(o_hdr)
    print("-" * len(o_hdr))
    for r in results:
        print(
            f"{r.code:4s} | {r.name:37s} | {r.fx:6.0f} | {r.rev_idr_bn:7.1f} | {r.ebitda_idr_bn:8.1f} | "
            f"{r.cfads_usd_m:6.2f} | {r.usd_ds_total_m:7.2f} | {r.idr_ds_usd_m:7.2f} | "
            f"{r.total_ds_usd_m:6.2f} | {r.dscr:4.2f}x | {r.net_cash_usd_m_per_mo:+6.2f} | "
            f"{r.one_time_wc_req_usd_m:6.2f} | {r.post_wc_cash_usd_m:+7.2f} | "
            f"{r.recurring_burn_usd_m_per_mo:7.2f} | {r.verification_status}"
        )

    # Illustrative transition note for Option C (6-month closing lag: 6m at S2 + 6m at S5 steady-state)
    s2, s5 = by_code["S2"], by_code["S5"]
    opt_c_6m_blended_ds = 0.5 * s2.total_ds_usd_m + 0.5 * s5.total_ds_usd_m
    opt_c_6m_blended_dscr = s2.cfads_usd_m / opt_c_6m_blended_ds
    print(
        f"\nLIQUIDITY & PROXY NOTES: "
        f"Unrestricted cash (${base.cash_unrestricted_usd_m:.2f}m) is PRE-DSO-shock (before one-time WC absorption; no double counting); "
        f"1x WC uses explicit proxy credit_sales_share={base.credit_sales_share*100:.0f}% (ignores VAT/billing nuances); "
        f"S1 (DSCR {by_code['S1'].dscr:.2f}x) is a synthetic Q3-Q4 proxy scenario, not a historical financial-statement reconstruction."
    )
    print(
        f"OPTION C TRANSITION NOTE (Illustrative 6-month closing lag): "
        f"Pre-closing (4-6m) DSCR = {s2.dscr:.2f}x (S2); "
        f"Simple 6m-blended current-year DS = ${opt_c_6m_blended_ds:.2f}m, "
        f"DSCR = {opt_c_6m_blended_dscr:.2f}x; "
        f"Post-closing steady-state (S5) DSCR = {s5.dscr:.2f}x."
    )

    run_assertions(results)
    print(
        "\nASSERTIONS: ALL 24 OUTPUT CHECKS PASSED "
        "(6 scenarios x 4 headline output metrics: CFADS, Total DS, DSCR, One-Time WC Req; "
        "within OD-05 tolerances; does not assert every intermediate calculation)."
    )


if __name__ == "__main__":
    main()

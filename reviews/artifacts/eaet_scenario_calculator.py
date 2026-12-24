#!/usr/bin/env python3
"""
Task 32B — Reproducible Deterministic Layer 2 Scenario Calculator
Synthetic Case: PT Pelabuhan Energi Timur (EAET) [SYNTHETIC / ILLUSTRATIVE ONLY]

Zero LLM arithmetic: all DSCR, debt service, FX pass-through, hedging,
amortization deferral, debt paydown, and cash-runway calculations execute
deterministically from explicit inputs and assumptions.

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

    cash_unrestricted_usd_m: float = 6.80
    dsra_restricted_usd_m: float = 4.50  # excluded from unrestricted runway
    wc_drain_qtr_usd_m: float = 3.00     # DSO 42 -> 74 days = $3.0m/qtr ($1.0m/mo)


@dataclass(frozen=True)
class ScenarioInput:
    """Explicit per-scenario drivers — zero hidden assumptions inside formulas."""

    code: str
    name: str
    fx_shock_pct: float               # e.g., 0.15 = +15% IDR depreciation
    rate_shock_bps: float             # e.g., 150 = +150 bps SOFR shock
    vol_shock_pct: float              # e.g., -0.12 = -12% throughput volume
    tariff_passthrough_ratio: float   # fraction of FX shock passed through to IDR tariff
    fx_hedge_ratio: float             # fraction of effective USD debt hedged at FX_base
    usd_amort_defer_m: float          # 12-month USD principal deferral (USD m)
    idr_amort_defer_bn: float         # 12-month IDR principal deferral (IDR bn)
    usd_debt_paydown_m: float         # permanent USD debt paydown from asset sale (USD m)
    wc_drain_multiplier: float        # 0.0 = normal DSO, 1.0 = full stress drag, 0.5 = half cured
    verification_status: str          # Reproducible (Synthetic) vs Provisional (Pending Counterparty)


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
    wc_drain_usd_m_per_mo: float
    monthly_burn_usd_m: float
    runway_months: Optional[float]
    verification_status: str


def evaluate_scenario(base: BaseInputs, s: ScenarioInput) -> ScenarioResult:
    """Pure deterministic Layer 2 evaluation with transparent intermediate values."""
    # 1. FX & Operating Cash Flow (IDR -> USD)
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

    # 3. IDR Fixed Debt Service (with optional IDR amortization deferral)
    idr_interest_bn = base.debt_idr_bn * base.idr_fixed_rate
    idr_amort_bn = max(0.0, base.amort_idr_bn_per_yr - s.idr_amort_defer_bn)
    idr_ds_usd_m = (idr_interest_bn + idr_amort_bn) / (fx / 1000.0)

    # 4. Coverage & Unrestricted Liquidity Runway
    total_ds_usd_m = usd_ds_total_m + idr_ds_usd_m
    dscr = cfads_usd_m / total_ds_usd_m

    net_cash_usd_m_per_mo = (cfads_usd_m - total_ds_usd_m) / 12.0
    wc_drain_usd_m_per_mo = (base.wc_drain_qtr_usd_m / 3.0) * s.wc_drain_multiplier
    monthly_burn_usd_m = max(0.0, -net_cash_usd_m_per_mo + wc_drain_usd_m_per_mo)
    runway_months = (
        base.cash_unrestricted_usd_m / monthly_burn_usd_m
        if monthly_burn_usd_m > 0.0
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
        wc_drain_usd_m_per_mo=wc_drain_usd_m_per_mo,
        monthly_burn_usd_m=monthly_burn_usd_m,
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
        wc_drain_multiplier=0.0,
        verification_status="Reproducible (Synthetic)",
    ),
    ScenarioInput(
        code="S1",
        name="Q3-Q4 Trailing Actual (EWS Tier 2)",
        fx_shock_pct=0.08,
        rate_shock_bps=50.0,
        vol_shock_pct=-0.10,
        tariff_passthrough_ratio=0.00,
        fx_hedge_ratio=0.00,
        usd_amort_defer_m=0.0,
        idr_amort_defer_bn=0.0,
        usd_debt_paydown_m=0.0,
        wc_drain_multiplier=1.0,
        verification_status="Reproducible (Synthetic)",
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
        wc_drain_multiplier=1.0,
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
        wc_drain_multiplier=0.5,
        verification_status="Provisional (Pending 2 High-VoI)",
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
        wc_drain_multiplier=1.0,
        verification_status="Reproducible (Synthetic)",
    ),
    ScenarioInput(
        code="S5",
        name="Option C (Partial Asset Sale Delever)",
        fx_shock_pct=0.15,
        rate_shock_bps=150.0,
        vol_shock_pct=-0.12,
        tariff_passthrough_ratio=0.00,
        fx_hedge_ratio=0.00,
        usd_amort_defer_m=0.0,
        idr_amort_defer_bn=0.0,
        usd_debt_paydown_m=25.0,
        wc_drain_multiplier=1.0,
        verification_status="Provisional (Pending Market Valuation)",
    ),
]

# Expected Task 32A report values: (cfads_usd_m, total_ds_usd_m, dscr, runway_months)
EXPECTED_TASK_32A = {
    "S0": (28.00, 19.85, 1.41, None),
    "S1": (22.59, 19.82, 1.14, 8.8),
    "S2": (20.59, 20.29, 1.02, 7.0),
    "S3": (22.24, 15.05, 1.48, None),
    "S4": (20.59, 20.29, 1.02, 7.0),
    "S5": (20.59, 15.54, 1.33, 11.7),
}


def run_assertions(results: list[ScenarioResult]) -> None:
    """Assert exact agreement with Task 32A report within OD-05 tolerances."""
    tol_usd = 0.01
    tol_dscr = 0.01
    tol_runway = 0.1

    for r in results:
        exp_cfads, exp_ds, exp_dscr, exp_runway = EXPECTED_TASK_32A[r.code]
        assert abs(round(r.cfads_usd_m, 2) - exp_cfads) <= tol_usd, (
            f"{r.code} CFADS mismatch: got {r.cfads_usd_m:.2f}, expected {exp_cfads:.2f}"
        )
        assert abs(round(r.total_ds_usd_m, 2) - exp_ds) <= tol_usd, (
            f"{r.code} Total DS mismatch: got {r.total_ds_usd_m:.2f}, expected {exp_ds:.2f}"
        )
        assert abs(round(r.dscr, 2) - exp_dscr) <= tol_dscr, (
            f"{r.code} DSCR mismatch: got {r.dscr:.2f}x, expected {exp_dscr:.2f}x"
        )
        if exp_runway is None:
            assert r.runway_months is None, (
                f"{r.code} Runway mismatch: got {r.runway_months}, expected None (cash-flow positive)"
            )
        else:
            assert r.runway_months is not None and abs(round(r.runway_months, 1) - exp_runway) <= tol_runway, (
                f"{r.code} Runway mismatch: got {r.runway_months}, expected {exp_runway:.1f}"
            )


def main() -> None:
    base = BaseInputs()
    results = [evaluate_scenario(base, s) for s in SCENARIOS]

    print("=== EXPLICIT PARAMETER MATRIX ACROSS SCENARIOS ===")
    p_hdr = f"{'Code':4s} | {'FX%':>5s} | {'RateBp':>6s} | {'Vol%':>6s} | {'PassT':>5s} | {'Hedge':>5s} | {'USDDef$':>7s} | {'IDRDefB':>7s} | {'Paydn$':>6s} | {'WCMult':>6s}"
    print(p_hdr)
    print("-" * len(p_hdr))
    for s in SCENARIOS:
        print(
            f"{s.code:4s} | {s.fx_shock_pct*100:+4.0f}% | {s.rate_shock_bps:+6.0f} | "
            f"{s.vol_shock_pct*100:+5.0f}% | {s.tariff_passthrough_ratio*100:4.0f}% | "
            f"{s.fx_hedge_ratio*100:4.0f}% | {s.usd_amort_defer_m:7.1f} | "
            f"{s.idr_amort_defer_bn:7.1f} | {s.usd_debt_paydown_m:6.1f} | {s.wc_drain_multiplier:6.1f}"
        )

    print("\n=== DETERMINISTIC LAYER 2 INTERMEDIATE & OUTPUT TABLE ===")
    o_hdr = (
        f"{'Code':4s} | {'Scenario':37s} | {'FX':>6s} | {'CFADS$':>6s} | "
        f"{'USD_DS$':>7s} | {'IDR_DS$':>7s} | {'TotDS$':>6s} | {'DSCR':>5s} | "
        f"{'Burn$/m':>7s} | {'Runway':>7s} | Status"
    )
    print(o_hdr)
    print("-" * len(o_hdr))
    for r in results:
        runway_str = f"{r.runway_months:5.1f}m" if r.runway_months is not None else "N/A (+)"
        print(
            f"{r.code:4s} | {r.name:37s} | {r.fx:6.0f} | {r.cfads_usd_m:6.2f} | "
            f"{r.usd_ds_total_m:7.2f} | {r.idr_ds_usd_m:7.2f} | {r.total_ds_usd_m:6.2f} | "
            f"{r.dscr:4.2f}x | {r.monthly_burn_usd_m:7.2f} | {runway_str:>7s} | {r.verification_status}"
        )

    run_assertions(results)
    print("\nASSERTIONS: ALL 24 SCENARIO CHECKS PASSED (6 scenarios x 4 metrics within OD-05 tolerances).")


if __name__ == "__main__":
    main()

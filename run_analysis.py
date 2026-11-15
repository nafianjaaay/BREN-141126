"""
Unified Quantitative Financial Analysis Runner & Scenario Engine
==================================================================
Orchestrates all 5 institutional valuation engines for energy infrastructure:
- 01: Project Finance DCF & Hamada WACC Engine
- 02: Sobol Quasi-Monte Carlo & Student-t Copula Risk Engine
- 03: Multi-Stage Real Options Valuation Engine (BSM & LSMC)
- 04: Market Microstructure & Intrinsic Equity Accretion Engine
- 05: Finite-Horizon Gordon Growth Model & Residual Dividend Engine

Supports external YAML/JSON configuration files for multi-company benchmarking
(e.g., BREN, PGEO, Medco Energi, or custom corporate projects).

Usage:
    python run_analysis.py --config configs/bren_hamiding.yaml
    python run_analysis.py --config configs/pgeo_lumut_balai.yaml
    python run_analysis.py --scenario stress --tariff 85.0 --capex 800.0
"""

import sys
import os
import argparse
import json
from typing import Dict, Any, Optional
import yaml

# Ensure models directory is accessible
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODELS_DIR = os.path.join(BASE_DIR, "models")
if MODELS_DIR not in sys.path:
    sys.path.insert(0, MODELS_DIR)

import importlib
dcf_mod = importlib.import_module("01_project_finance_dcf")
mc_mod = importlib.import_module("02_monte_carlo_sobol_copula")
ro_mod = importlib.import_module("03_real_options_lsmc_bsm")
micro_mod = importlib.import_module("04_market_microstructure_float")
div_mod = importlib.import_module("05_finite_gordon_dividend")


def load_config_and_run(
    config_path: str,
    export_json: Optional[str] = None
) -> Dict[str, Any]:
    """
    Loads external YAML/JSON configuration file and executes all 5 valuation engines.
    Enables plug-and-play evaluation of alternative tickers/companies.
    """
    if not os.path.exists(config_path):
        raise FileNotFoundError(f"Configuration file not found: {config_path}")
        
    with open(config_path, "r", encoding="utf-8") as f:
        if config_path.endswith((".yaml", ".yml")):
            raw_cfg = yaml.safe_load(f) or {}
        else:
            raw_cfg = json.load(f) or {}
            
    company_name = raw_cfg.get("company_name", "Corporate Infrastructure Asset")
    project_title = raw_cfg.get("project_title", "Capital Investment Valuation")
    ticker = raw_cfg.get("ticker", "ASSET.JK")
    
    # 1. Project Finance Parameters
    proj_dict = raw_cfg.get("project", {})
    # Filter only valid dataclass fields
    valid_proj_keys = dcf_mod.ProjectParameters.__dataclass_fields__.keys()
    filtered_proj = {k: v for k, v in proj_dict.items() if k in valid_proj_keys}
    proj_params = dcf_mod.ProjectParameters(**filtered_proj)
    
    # 2. Monte Carlo Settings
    mc_dict = raw_cfg.get("monte_carlo", {})
    valid_mc_keys = mc_mod.MonteCarloConfig.__dataclass_fields__.keys()
    filtered_mc = {k: v for k, v in mc_dict.items() if k in valid_mc_keys}
    mc_config = mc_mod.MonteCarloConfig(**filtered_mc)
    
    # 3. Real Options Settings
    ro_dict = raw_cfg.get("real_options", {})
    valid_ro_keys = ro_mod.RealOptionsConfig.__dataclass_fields__.keys()
    filtered_ro = {k: v for k, v in ro_dict.items() if k in valid_ro_keys}
    ro_config = ro_mod.RealOptionsConfig(**filtered_ro)
    
    # 4. Market Microstructure Settings
    mkt_dict = raw_cfg.get("market", {})
    valid_mkt_keys = micro_mod.MarketDataConfig.__dataclass_fields__.keys()
    filtered_mkt = {k: v for k, v in mkt_dict.items() if k in valid_mkt_keys}
    mkt_config = micro_mod.MarketDataConfig(**filtered_mkt)
    
    # 5. Dividend Parameters
    div_dict = raw_cfg.get("dividend", {})
    valid_div_keys = div_mod.GordonParameters.__dataclass_fields__.keys()
    filtered_div = {k: v for k, v in div_dict.items() if k in valid_div_keys}
    div_params = div_mod.GordonParameters(**filtered_div)
    
    print("=" * 80)
    print(f"{company_name.upper()} ({ticker}) — {project_title.upper()}")
    print(f"Source Configuration: {os.path.basename(config_path)}")
    print("=" * 80)
    
    # Execute Model 01
    dcf_engine = dcf_mod.ProjectFinanceModel(params=proj_params)
    wacc_res = dcf_engine.calculate_wacc()
    sched = dcf_engine.build_cash_flow_schedule()
    val_res = dcf_engine.calculate_valuation(sched)
    wf_res = dcf_engine.calculate_waterfall_valuation()
    
    print("\n[1] PROJECT FINANCE DCF & CAPITAL STRUCTURE (ENGINE 01)")
    print("-" * 75)
    print(f"Cost of Capital (WACC)      : {wacc_res['wacc']*100:.2f}% (Ke: {wacc_res['cost_of_equity']*100:.2f}%, Kd: {wacc_res['cost_of_debt']*100:.2f}%)")
    print(f"Base Syllabus DCF (10.20%)  : USD {wf_res['base_syllabus_npv']:.2f} M")
    print(f"WACC Arbitrage Benefit      : +USD {wf_res['wacc_adjustment_benefit']:.2f} M -> Reconstructed: USD {wf_res['dcf_base_710']:.2f} M")
    print(f"Tax Holiday Benefit (PMK130): +USD {wf_res['tax_holiday_benefit']:.2f} M")
    print(f"Carbon Benefit (SPE-GRK)    : +USD {wf_res['carbon_monetization_benefit']:.2f} M")
    print(f"Mitigated Project NPV       : +USD {wf_res['dcf_mitigated']:.2f} M")
    print(f"Project Return Profile      : Project IRR {val_res['project_irr']*100:.2f}% | Equity IRR {val_res['equity_irr']*100:.2f}%")
    print(f"Payback Periods             : Simple {val_res['simple_payback']:.2f} yrs | Discounted {val_res['discounted_payback']:.2f} yrs")
    print(f"Banking Covenant DSCR       : Minimum {val_res['min_dscr']:.2f}x | Average {val_res['avg_dscr']:.2f}x")
    
    # Execute Model 02
    mc_engine = mc_mod.SobolCopulaSimulator(config=mc_config)
    mc_res = mc_engine.run_simulation()
    
    print(f"\n[2] STOCHASTIC SOBOL QMC & STUDENT-T COPULA SIMULATION (ENGINE 02, N={mc_config.n_simulations})")
    print("-" * 75)
    print(f"P(NPV > 0) Static Baseline  : {mc_res.p_success_baseline:.1f}%")
    print(f"P(NPV > 0) Mitigated Model  : {mc_res.p_success_mitigated:.1f}%")
    print(f"Tail Risk VaR (95% Equity)  : USD {mc_res.var_95_equity:.2f} M")
    print(f"Conditional VaR (CVaR 95%)  : USD {mc_res.cvar_95_equity:.2f} M (Expected Shortfall)")
    
    # Execute Model 03
    ro_engine = ro_mod.RealOptionsEngine(config=ro_config)
    ro_res = ro_engine.evaluate_all()
    bsm = ro_res["bsm"]
    lsmc = ro_res["lsmc"]
    ab = ro_res["abandonment"]
    
    print("\n[3] MULTI-STAGE REAL OPTIONS VALUATION (ENGINE 03)")
    print("-" * 75)
    print(f"BSM European Call Option C0 : +USD {bsm['C0']:.2f} M (Delta: {bsm['delta']:.3f}, Vega: {bsm['vega']:.3f})")
    print(f"American LSMC Option Value  : +USD {lsmc['lsmc_value']:.2f} M (Early Exercise Premium: +USD {lsmc['early_exercise_premium']:.2f} M)")
    print(f"Gate 1 Exploration Risk     : Max Loss USD {ab['max_equity_loss']:.2f} M | Downside Protection +USD {ab['abandonment_option_value']:.2f} M")
    print(f"Strategic Total ENPV        : +USD {wf_res['total_strategic_npv']:.2f} M (Mitigated DCF + Expansion Real Option)")
    
    # Execute Model 04
    micro_engine = micro_mod.MarketMicrostructureAnalyzer(config=mkt_config)
    breakdown = micro_engine.calculate_ownership_breakdown()
    accretion = micro_engine.calculate_equity_accretion(
        base_npv_usd_m=wf_res["dcf_base_710"],
        strategic_npv_usd_m=wf_res["total_strategic_npv"]
    )
    
    print("\n[4] MARKET MICROSTRUCTURE & VALUE ACCRETION (ENGINE 04)")
    print("-" * 75)
    print(f"Free Float Liquidity Ratio  : {breakdown['free_float_pct']:.2f}% ({breakdown['free_float_shares']:,} shares)")
    print(f"Index Eligibility Status    : {breakdown['index_status']} (MSCI: {breakdown['msci_compliant']}, FTSE: {breakdown['ftse_compliant']})")
    print(f"Direct Intrinsic Uplift/Sh  : +Rp {accretion['delta_base_idr_per_share']:.2f} / share (Base DCF) to +Rp {accretion['delta_strategic_idr_per_share']:.2f} / share (Strategic)")
    print(f"Parent Equity Dilution      : {accretion['parent_equity_dilution_pct']:.2f}% (Non-recourse SPV ring-fencing)")
    
    # Execute Model 05
    div_engine = div_mod.DividendPolicyModel(params=div_params)
    perp_div = div_engine.calculate_perpetual_ggm()
    finite_div = div_engine.calculate_finite_horizon_ggm()
    res_div = div_engine.calculate_residual_dividend_schedule(dcf_schedule=sched)
    covenant = div_engine.evaluate_covenant_dividend_lockup()
    
    print("\n[5] CONCESSION DIVIDEND POLICY & BANKING COVENANTS (ENGINE 05)")
    print("-" * 75)
    print(f"Perpetual Gordon Model PV   : USD {perp_div['equity_value_cod_perpetual']:.2f} M (at COD) | PV t=0: USD {perp_div['pv_perpetual_t0']:.2f} M")
    print(f"Finite 30-Year Model PV     : USD {finite_div['equity_value_cod_finite']:.2f} M (at COD) | PV t=0: USD {finite_div['pv_finite_t0']:.2f} M")
    print(f"Gestation Lock-up Policy    : Construction Dividend USD 0.00 (Standard: {covenant['accounting_standard']})")
    print(f"Post-COD Residual Dividend  : USD {res_div['dividend_distributed_annual']:.2f} M / year (Target Payout: {res_div['payout_ratio']*100:.0f}%)")
    print("=" * 80)
    
    dossier = {
        "company_name": company_name,
        "ticker": ticker,
        "config_file": config_path,
        "parameters": {
            "capex_total_usd_m": proj_params.capex_total_usd_m,
            "tariff_usd_per_mwh": proj_params.tariff_usd_per_mwh,
            "carbon_price_usd_per_ton": proj_params.carbon_price_usd_per_ton,
            "n_simulations": mc_config.n_simulations
        },
        "engine_01_dcf": {
            "wacc": wacc_res,
            "valuation": val_res,
            "waterfall": wf_res
        },
        "engine_02_monte_carlo": {
            "p_success_baseline": mc_res.p_success_baseline,
            "p_success_mitigated": mc_res.p_success_mitigated,
            "var_95_equity": mc_res.var_95_equity,
            "cvar_95_equity": mc_res.cvar_95_equity
        },
        "engine_03_real_options": ro_res,
        "engine_04_microstructure": {
            "ownership": breakdown,
            "accretion": accretion
        },
        "engine_05_dividends": {
            "perpetual_ggm": perp_div,
            "finite_ggm": finite_div,
            "residual_schedule": res_div,
            "covenants": covenant
        }
    }
    
    if export_json:
        with open(export_json, "w", encoding="utf-8") as out_f:
            json.dump(dossier, out_f, indent=2, default=str)
        print(f"\n[OK] Full quantitative dossier exported to: {export_json}")
        
    return dossier


def run_full_dossier(
    scenario: str = "base",
    capex: float = 720.0,
    tariff: float = 97.0,
    carbon_price: float = 8.0,
    n_simulations: int = 2048,
    export_json: Optional[str] = None
) -> Dict[str, Any]:
    """Fallback runner for predefined CLI scenario flags."""
    default_cfg = {
        "company_name": "PT Barito Renewables Energy Tbk",
        "project_title": f"Evaluasi Investasi PLTP Hamiding 60 MW ({scenario.upper()} SCENARIO)",
        "ticker": "BREN.JK",
        "project": {
            "capex_total_usd_m": capex,
            "tariff_usd_per_mwh": tariff,
            "carbon_price_usd_per_ton": carbon_price
        },
        "monte_carlo": {
            "n_simulations": n_simulations
        }
    }
    import tempfile
    with tempfile.NamedTemporaryFile("w", suffix=".yaml", delete=False) as tmp:
        yaml.dump(default_cfg, tmp)
        tmp_path = tmp.name
        
    try:
        res = load_config_and_run(tmp_path, export_json=export_json)
    finally:
        if os.path.exists(tmp_path):
            os.remove(tmp_path)
            
    res["scenario"] = scenario
    return res


def main():
    parser = argparse.ArgumentParser(description="Multi-Asset Quantitative Financial Valuation Engine")
    parser.add_argument("--config", type=str, default=None, help="Path to YAML or JSON configuration file")
    parser.add_argument("--scenario", choices=["base", "stress", "expansion", "bull"], default="base", help="Predefined scenario")
    parser.add_argument("--capex", type=float, default=720.0, help="Total project capital expenditure in USD Millions")
    parser.add_argument("--tariff", type=float, default=97.0, help="Electricity tariff in USD / MWh")
    parser.add_argument("--carbon-price", type=float, default=8.0, help="Carbon credit price in USD / ton")
    parser.add_argument("--simulations", type=int, default=2048, help="Number of Sobol QMC simulations")
    parser.add_argument("--export-json", type=str, default=None, help="Filepath to export quantitative JSON dossier")
    
    args = parser.parse_args()
    
    if args.config:
        load_config_and_run(args.config, export_json=args.export_json)
    else:
        capex = args.capex
        tariff = args.tariff
        carbon_price = args.carbon_price
        
        if args.scenario == "stress":
            tariff = 85.0
            capex = 800.0
            carbon_price = 0.0
        elif args.scenario == "bull":
            tariff = 110.0
            capex = 680.0
            carbon_price = 16.0
        elif args.scenario == "expansion":
            capex = 1100.0
            
        run_full_dossier(
            scenario=args.scenario,
            capex=capex,
            tariff=tariff,
            carbon_price=carbon_price,
            n_simulations=args.simulations,
            export_json=args.export_json
        )


if __name__ == "__main__":
    main()

"""
TDD Suite: Model 02 Quasi-Monte Carlo & Vectorized Copula Simulation
=====================================================================
Tests true vectorized trajectory valuation, absence of Gaussian forced mapping,
and empirical tail-risk metric integrity in SobolCopulaSimulator.
"""

import sys
import os
import pytest
import numpy as np

MODELS_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "models"))
if MODELS_DIR not in sys.path:
    sys.path.insert(0, MODELS_DIR)

import importlib
mc_mod = importlib.import_module("02_monte_carlo_sobol_copula")


def test_mc_vectorized_capacity_factor_sensitivity():
    """Verify that path NPVs respond dynamically to capacity factor shocks, not Gaussian forced ranking."""
    cfg = mc_mod.MonteCarloConfig(n_simulations=1024, random_seed=42)
    sim = mc_mod.SobolCopulaSimulator(config=cfg)
    
    u_copula = sim.generate_copula_draws()
    marginals = sim.transform_marginals(u_copula)
    
    npv_base, npv_mit = sim.evaluate_paths(marginals)
    
    # Artificially shock capacity factors by +5%
    shocked_marginals = dict(marginals)
    shocked_marginals["cf_real"] = np.clip(marginals["cf_real"] + 0.05, 0.50, 1.00)
    
    npv_base_shock, npv_mit_shock = sim.evaluate_paths(shocked_marginals)
    
    # Pathwise NPVs must be strictly higher with higher capacity factors
    mean_delta = np.mean(npv_mit_shock - npv_mit)
    assert mean_delta > 10.0, f"Expected mean delta > 10M from +5% CF, got {mean_delta:.2f}M"


def test_mc_tail_risk_empirical_monotonicity():
    """Verify that CVaR 95% is strictly more severe (more negative) than VaR 95% on equity losses."""
    cfg = mc_mod.MonteCarloConfig(n_simulations=2048, random_seed=42)
    sim = mc_mod.SobolCopulaSimulator(config=cfg)
    res = sim.run_simulation()
    
    # Under equity loss perspective (negative NPV), CVaR (expected shortfall) must be strictly <= VaR
    # If expressed as negative numbers: cvar <= var; if as positive losses: cvar >= var
    assert res.cvar_95_equity < res.var_95_equity, (
        f"Expected CVaR ({res.cvar_95_equity}) to be more severe than VaR ({res.var_95_equity})"
    )


def test_mc_simulation_reproducibility():
    """Verify that Scrambled Sobol quasi-random sampling is deterministic with fixed seed."""
    cfg1 = mc_mod.MonteCarloConfig(n_simulations=1024, random_seed=123)
    sim1 = mc_mod.SobolCopulaSimulator(config=cfg1)
    res1 = sim1.run_simulation()
    
    cfg2 = mc_mod.MonteCarloConfig(n_simulations=1024, random_seed=123)
    sim2 = mc_mod.SobolCopulaSimulator(config=cfg2)
    res2 = sim2.run_simulation()
    
    assert res1.p_success_mitigated == res2.p_success_mitigated
    assert res1.var_95_equity == res2.var_95_equity

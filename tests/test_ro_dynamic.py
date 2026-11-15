"""
TDD Suite: Model 03 Real Options BSM, LSMC & Downside Protection
=================================================================
Tests analytical BSM Greeks, dynamic American LSMC early exercise responsiveness,
and stage-gate abandonment option valuation.
"""

import sys
import os
import pytest
import numpy as np

MODELS_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "models"))
if MODELS_DIR not in sys.path:
    sys.path.insert(0, MODELS_DIR)

import importlib
ro_mod = importlib.import_module("03_real_options_lsmc_bsm")


def test_ro_bsm_greeks_and_asset_sensitivity():
    """Verify that BSM expansion option responds dynamically to asset value and volatility."""
    engine = ro_mod.BlackScholesExpansion()
    res_base = engine.evaluate()
    
    # Greeks sign verification
    assert 0.0 < res_base["delta"] < 1.0
    assert res_base["gamma"] > 0.0
    assert res_base["vega"] > 0.0
    assert res_base["theta"] < 0.0
    assert res_base["rho"] > 0.0
    
    # Higher underlying asset value S0 must strictly increase call option value
    cfg_high_s = ro_mod.RealOptionsConfig(asset_value_s0=550.0)
    res_high_s = ro_mod.BlackScholesExpansion(config=cfg_high_s).evaluate()
    assert res_high_s["C0"] > res_base["C0"] + 70.0


def test_ro_lsmc_asset_value_dynamic_responsiveness():
    """Verify that LSMC American option responds dynamically to underlying asset shifts."""
    cfg_base = ro_mod.RealOptionsConfig(asset_value_s0=450.0)
    lsmc_base = ro_mod.LongstaffSchwartzAmericanOption(config=cfg_base).evaluate()
    
    cfg_high = ro_mod.RealOptionsConfig(asset_value_s0=550.0)
    lsmc_high = ro_mod.LongstaffSchwartzAmericanOption(config=cfg_high).evaluate()
    
    # When asset value increases from 450 to 550 (+100M), American option value must increase
    assert lsmc_high["lsmc_value"] > lsmc_base["lsmc_value"] + 50.0, (
        f"Expected LSMC to scale dynamically with S0, but got {lsmc_high['lsmc_value']} vs {lsmc_base['lsmc_value']}"
    )


def test_ro_abandonment_failure_prob_scaling():
    """Verify that Gate 1 abandonment protection scales with geological failure probability."""
    cfg_low_fail = ro_mod.RealOptionsConfig(geological_failure_prob=0.10)
    ab_low = ro_mod.StageGateAbandonmentModel(config=cfg_low_fail).evaluate()
    
    cfg_high_fail = ro_mod.RealOptionsConfig(geological_failure_prob=0.30)
    ab_high = ro_mod.StageGateAbandonmentModel(config=cfg_high_fail).evaluate()
    
    # Higher dry hole probability increases value of abandonment flexibility
    assert ab_high["abandonment_option_value"] > ab_low["abandonment_option_value"] * 2.0

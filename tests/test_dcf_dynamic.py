"""
TDD Suite: Model 01 Dynamic DCF & Waterfall Valuation
======================================================
Tests the dynamic responsiveness and absence of hardcoded values in ProjectFinanceDCF.
"""

import sys
import os
import pytest
import numpy as np

MODELS_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "models"))
if MODELS_DIR not in sys.path:
    sys.path.insert(0, MODELS_DIR)

import importlib
dcf_mod = importlib.import_module("01_project_finance_dcf")


def test_dcf_carbon_price_dynamic_responsiveness():
    """Verify that carbon monetization benefit scales dynamically with carbon price, not hardcoded."""
    p_base = dcf_mod.ProjectParameters(carbon_price_usd_per_ton=8.0)
    m_base = dcf_mod.ProjectFinanceModel(params=p_base)
    wf_base = m_base.calculate_waterfall_valuation()
    
    p_double = dcf_mod.ProjectParameters(carbon_price_usd_per_ton=16.0)
    m_double = dcf_mod.ProjectFinanceModel(params=p_double)
    wf_double = m_double.calculate_waterfall_valuation()
    
    # In a dynamic model, doubling carbon price must approximately double the carbon benefit
    ratio = wf_double["carbon_monetization_benefit"] / wf_base["carbon_monetization_benefit"]
    assert abs(ratio - 2.0) < 0.05, f"Expected ratio ~2.0, got {ratio:.4f} (hardcoded indicator!)"


def test_dcf_tariff_sensitivity_dynamic():
    """Verify that project NPV responds dynamically to changes in PPA electricity tariff."""
    m_low = dcf_mod.ProjectFinanceModel(params=dcf_mod.ProjectParameters(tariff_usd_per_mwh=80.0))
    m_high = dcf_mod.ProjectFinanceModel(params=dcf_mod.ProjectParameters(tariff_usd_per_mwh=110.0))
    
    val_low = m_low.calculate_valuation()
    val_high = m_high.calculate_valuation()
    
    # Higher tariff must yield strictly higher Project NPV and Equity IRR
    assert val_high["project_npv"] > val_low["project_npv"] + 20.0
    assert val_high["equity_irr"] > val_low["equity_irr"] + 0.02


def test_dcf_valuation_matches_schedule_discounting():
    """Verify that calculate_valuation computes NPV directly from schedule PV_FCFF minus initial capex."""
    m = dcf_mod.ProjectFinanceModel()
    schedule = m.build_cash_flow_schedule()
    val = m.calculate_valuation(schedule)
    
    computed_npv = schedule["PV_FCFF"].sum() - m.params.capex_total_usd_m
    assert abs(val["project_npv"] - computed_npv) < 0.1, (
        f"Valuation project_npv ({val['project_npv']}) does not match schedule sum ({computed_npv})"
    )


def test_dcf_baseline_calibration_fidelity():
    """Verify that under baseline parameters, dynamic valuation matches institutional benchmarks."""
    m = dcf_mod.ProjectFinanceModel()
    wf = m.calculate_waterfall_valuation()
    
    # Base syllabus DCF at 10.20% WACC without incentives
    assert abs(wf["base_syllabus_npv"] - (-105.11)) < 2.0
    # WACC adjustment benefit (from 10.20% to 7.10%)
    assert wf["wacc_adjustment_benefit"] > 100.0
    # Carbon benefit at $8/ton
    assert 15.0 < wf["carbon_monetization_benefit"] < 25.0
    # Strategic NPV includes real option value
    assert wf["total_strategic_npv"] > wf["dcf_mitigated"]

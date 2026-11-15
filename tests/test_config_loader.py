"""
TDD Suite: External YAML/JSON Configuration Loader
===================================================
Tests dynamic configuration loading, parameter mapping across all 5 models,
and seamless adaptation to alternative companies/projects (e.g., PGEO, Medco).
"""

import sys
import os
import pytest
import yaml

MODELS_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "models"))
BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if MODELS_DIR not in sys.path:
    sys.path.insert(0, MODELS_DIR)
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

import run_analysis


def test_config_loader_bren_hamiding(tmp_path):
    """Verify loading standard BREN Hamiding YAML config file."""
    bren_yaml = tmp_path / "bren.yaml"
    bren_yaml.write_text(yaml.dump({
        "company_name": "PT Barito Renewables Energy Tbk",
        "ticker": "BREN.JK",
        "project": {
            "capacity_mw": 60.0,
            "capex_total_usd_m": 720.0,
            "tariff_usd_per_mwh": 97.0,
            "debt_ratio": 0.60,
            "cost_of_debt": 0.045,
            "carbon_price_usd_per_ton": 8.0
        },
        "market": {
            "ticker": "BREN.JK",
            "current_share_price_idr": 8250.0,
            "total_shares_outstanding": 133786220000
        }
    }), encoding="utf-8")

    assert hasattr(run_analysis, "load_config_and_run"), "run_analysis must provide load_config_and_run function"
    dossier = run_analysis.load_config_and_run(str(bren_yaml))
    
    assert dossier["parameters"]["capex_total_usd_m"] == 720.0
    assert dossier["parameters"]["tariff_usd_per_mwh"] == 97.0
    assert dossier["engine_01_dcf"]["waterfall"]["dcf_mitigated"] == 80.03


def test_config_loader_pgeo_peer(tmp_path):
    """Verify adapting engine to PGEO (Pertamina Geothermal Energy) via YAML."""
    pgeo_yaml = tmp_path / "pgeo.yaml"
    pgeo_yaml.write_text(yaml.dump({
        "company_name": "PT Pertamina Geothermal Energy Tbk",
        "ticker": "PGEO.JK",
        "project": {
            "capacity_mw": 55.0,
            "capex_total_usd_m": 550.0,
            "tariff_usd_per_mwh": 95.0,
            "debt_ratio": 0.70,
            "cost_of_debt": 0.048,
            "carbon_price_usd_per_ton": 8.0
        },
        "market": {
            "ticker": "PGEO.JK",
            "current_share_price_idr": 1150.0,
            "total_shares_outstanding": 41496126100,
            "shareholders": {
                "PT Pertamina Power Indonesia": 0.6901,
                "Masdar Geothermal": 0.1500
            }
        }
    }), encoding="utf-8")

    dossier = run_analysis.load_config_and_run(str(pgeo_yaml))
    
    assert dossier["parameters"]["capex_total_usd_m"] == 550.0
    assert dossier["parameters"]["tariff_usd_per_mwh"] == 95.0
    assert dossier["engine_04_microstructure"]["ownership"]["free_float_pct"] == 15.99
    assert dossier["engine_04_microstructure"]["ownership"]["index_status"] == "ELIGIBLE"


def test_config_loader_missing_file():
    """Verify clean FileNotFoundError when given non-existent config path."""
    with pytest.raises(FileNotFoundError):
        run_analysis.load_config_and_run("non_existent_config_file.yaml")

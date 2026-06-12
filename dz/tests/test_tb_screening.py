"""Tests for PNLAT TB screening algorithm."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))
from dz.tb_screening import screen_for_tb


def test_low_risk():
    result = screen_for_tb("P001", {"fatigue": True})
    assert result.category == "low"
    assert result.risk_score == 0.5


def test_suspect():
    result = screen_for_tb("P002", {"cough_gt_2weeks": True, "night_sweats": True})
    assert result.category == "suspect"


def test_probable():
    result = screen_for_tb("P003", {
        "cough_gt_2weeks": True, "expectoration": True, "weight_loss_gt_5pct": True
    })
    assert result.category == "probable"
    assert "crachat" in result.recommended_action.lower() or "expectorations" in result.recommended_action.lower()


def test_confirmed_refer_hemoptysis():
    result = screen_for_tb("P004", {
        "hemoptysis": True, "cough_gt_2weeks": True, "tb_contact": True
    })
    assert result.category == "confirmed_refer"
    assert result.pnlat_code == "PNLAT-04-REFER"


def test_hiv_tb_contact_combo():
    result = screen_for_tb("P005", {"hiv_positive": True, "tb_contact": True, "cough_gt_2weeks": True})
    assert result.risk_score == 9.0
    assert result.category == "confirmed_refer"

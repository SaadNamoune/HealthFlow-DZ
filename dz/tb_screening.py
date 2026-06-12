"""TB (Tuberculosis) screening algorithm following Algeria's PNLAT protocol."""
from __future__ import annotations
from dataclasses import dataclass


@dataclass
class TBScreeningResult:
    patient_id: str
    risk_score: float
    category: str  # "low", "suspect", "probable", "confirmed_refer"
    recommended_action: str
    pnlat_code: str


SYMPTOM_WEIGHTS = {
    "cough_gt_2weeks": 3.0,
    "expectoration": 2.0,
    "hemoptysis": 4.0,
    "night_sweats": 1.5,
    "weight_loss_gt_5pct": 2.0,
    "fatigue": 0.5,
    "fever_gt_2weeks": 2.5,
    "tb_contact": 3.0,
    "hiv_positive": 3.0,
    "diabetes": 1.0,
    "previous_tb": 2.0,
}


def screen_for_tb(patient_id: str, symptoms: dict[str, bool]) -> TBScreeningResult:
    """Compute TB risk score per PNLAT Algeria screening algorithm."""
    score = sum(
        SYMPTOM_WEIGHTS.get(symptom, 0) * (1 if present else 0)
        for symptom, present in symptoms.items()
    )

    if score >= 8:
        category = "confirmed_refer"
        action = "Référer immédiatement au CLAT — crachat + radio thorax urgents"
        pnlat_code = "PNLAT-04-REFER"
    elif score >= 5:
        category = "probable"
        action = "Examen des expectorations (2 prélèvements + Xpert MTB/RIF)"
        pnlat_code = "PNLAT-03-PROBABLE"
    elif score >= 3:
        category = "suspect"
        action = "Radiographie thoracique + IDR tuberculinique"
        pnlat_code = "PNLAT-02-SUSPECT"
    else:
        category = "low"
        action = "Suivi trimestriel si contact TB. Réévaluer si symptômes."
        pnlat_code = "PNLAT-01-LOW"

    return TBScreeningResult(
        patient_id=patient_id,
        risk_score=score,
        category=category,
        recommended_action=action,
        pnlat_code=pnlat_code,
    )

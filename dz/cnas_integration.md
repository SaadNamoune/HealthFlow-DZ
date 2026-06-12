# CNAS/CASNOS Integration — HealthFlow-DZ

## Overview

Algeria operates two national health insurance systems:
- **CNAS** (Caisse Nationale des Assurances Sociales) — for employed workers
- **CASNOS** (Caisse Nationale de Sécurité Sociale des Non-Salariés) — for self-employed

HealthFlow-DZ will integrate with both to automate patient eligibility verification and treatment reimbursement workflows.

## Current Status

- **Phase 1** (Completed): Manual NNI-based patient lookup via CNAS web portal
- **Phase 2** (In Progress): CNAS REST API integration (pending API access agreement)
- **Phase 3** (Planned): Automated prescription fulfillment and reimbursement

## CNAS API Integration Design

```
CHW/Nurse submits patient NNI
          │
          ▼
┌────────────────────────┐
│  HealthFlow-DZ API     │
│  eligibility_check()   │
└────────────┬───────────┘
             │ HTTPS (mTLS)
             ▼
┌────────────────────────┐
│  CNAS REST API         │
│  /patient/eligibility  │
│  /coverage/status      │
└────────────────────────┘
```

## Data Model

```json
{
  "nni": "199001234567890123",
  "cnas_number": "123456789",
  "affiliation": "CNAS",
  "coverage_type": "maladie",
  "taux_prise_en_charge": 0.80,
  "valid_until": "2026-12-31",
  "ald": false,
  "ald_code": null
}
```

## Privacy Considerations

Per Algeria's Law 18-07 on Personal Data Protection:
- Patient health data processed only on-premise (district/national MOH servers)
- No patient PII transmitted to third-party cloud services
- CNAS API calls use NNI only; clinical data never leaves the MOH infrastructure
- All data access logged with CHT audit trail

## Reimbursement Workflow

1. CHW registers patient with NNI
2. Nurse enters diagnosis + prescribed medications
3. HealthFlow-DZ calls CNAS API → retrieves coverage rate
4. Prescription PDF generated with CNAS pre-authorization code
5. Patient presents PDF to pharmacist
6. Monthly batch: EPSP submits reimbursement claim via CNAS portal

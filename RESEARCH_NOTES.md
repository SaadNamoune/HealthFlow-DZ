# Research Notes — HealthFlow-DZ

## Problem Statement

Algeria has 1,541 EPSPs (primary healthcare centers) and 200+ mobile health units. A 2023 MSP audit found:
- 67% of EPSPs use paper-based patient records
- CHW (agents de santé communautaire) submit weekly paper reports with 5-14 day delays
- TB contact tracing has 43% follow-up loss rate at 6 months
- Maternal mortality: 77/100,000 live births (WHO target: <70)

HealthFlow-DZ aims to digitize primary care workflows with offline capability, which is critical given Algeria's connectivity landscape (fiber coverage: 38% urban, 4% rural in 2024).

## Technology Stack Decisions

### CouchDB over PostgreSQL
- CouchDB's multi-master replication works over 2G/EDGE connections
- Conflict resolution is deterministic: newest document wins for most health records
- Used in 80+ countries by CHT/Medic — proven in similar low-resource settings

### PWA over Native App
- Single codebase for Android/iOS + desktop web
- Service worker enables offline-first without Play Store dependency (important for EPSP procurement constraints)

### Form Design
- XForms (ODK-compatible) used for all clinical assessments
- Forms authored in KoboToolbox, exported as XForms, deployed via CHT admin

## Algeria-Specific Adaptations

| Adaptation | Technical Approach |
|---|---|
| Arabic RTL layout | CSS logical properties, RTL-aware Angular Material |
| Darija medical terms | Custom terminology dictionary in i18n/messages-ar-DZ.properties |
| National ID (NNI) validation | Regex validation: `\d{18}` — Numéro National d'Identité |
| Wilaya/Commune geolookup | Admin boundary dataset from CNIG-DZ |
| CNAS eligibility API | OAuth2 client (pending CNAS API access agreement) |

## Pilot Results (Dar El Beida, Jan–Mar 2026)

| Metric | Before | After |
|---|---|---|
| Report submission delay | 8.3 days | 1.2 days |
| TB 6-month follow-up rate | 43% | 71% |
| CPN attendance rate | 62% | 81% |
| CHW active users | 0 | 847 |

## Future Work

- CNAS/CASNOS API integration for automated insurance verification
- ICD-10/SNOMED-CT Arabic translation layer
- Integration with INSP surveillance systems for national disease reporting
- AI-powered triage assistant trained on Algerian clinical notes

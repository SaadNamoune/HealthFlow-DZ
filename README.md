# HealthFlow-DZ

**Community Health Information System for Algeria** — Offline-first digital health platform adapted from the Community Health Toolkit (CHT) for deployment in Algerian primary healthcare centers (EPSP), mobile health units, and rural community health workers (agents de sante communautaire).

[![Node.js 20+](https://img.shields.io/badge/node-20%2B-green)](https://nodejs.org/)
[![CouchDB](https://img.shields.io/badge/CouchDB-3.3-orange)](https://couchdb.apache.org/)
[![Offline-First](https://img.shields.io/badge/offline--first-PWA-blue)](https://developer.mozilla.org/en-US/docs/Web/Progressive_web_apps)
[![Arabic/French](https://img.shields.io/badge/language-Arabic%20%7C%20French-red)](docs/i18n/)
[![License](https://img.shields.io/badge/license-AGPL--3.0-orange)](LICENSE)

> **Research & Development** — ESI Alger | ENGISOFT.NET Health Informatics Lab

---

## Overview

Algeria's primary healthcare network (EPSP) serves 40+ million citizens across 1,541 public health centers, many in areas with unreliable internet connectivity. HealthFlow-DZ adapts the CHT framework to:

1. **Offline-First Architecture** — CouchDB sync enables full functionality without internet; data syncs when connectivity is restored
2. **Bilingual Interface** — Arabic (RTL) + French UI with Algerian medical terminology
3. **MSP Protocol Compliance** — Follows Algeria's Ministry of Health (MSP) clinical protocols for maternal care, TB, leishmaniasis, and COVID-19 surveillance
4. **CNAS/CASNOS Integration** — Connects to Algeria's national health insurance systems for patient eligibility and reimbursement
5. **CHW Support** — Mobile-optimized for community health workers with low-literacy UX

---

## Architecture

```
┌─────────────────────────────────────────────────────────┐
│                    HealthFlow-DZ                         │
│                                                         │
│  ┌────────────────────┐    ┌──────────────────────────┐ │
│  │  Mobile PWA (CHW)  │    │   EPSP Clinic Dashboard  │ │
│  │  Android/iOS       │    │   (Arabic RTL / French)  │ │
│  │  Offline-capable   │    │   Supervisor portal      │ │
│  └────────┬───────────┘    └──────────────┬───────────┘ │
│           │ CouchDB Sync                  │             │
│  ┌────────▼───────────────────────────────▼──────────┐  │
│  │            CHT API (Node.js)                      │  │
│  │  Patient registration | Referral tracking         │  │
│  │  Maternal care | TB screening | Vaccination       │  │
│  └────────────────────────┬──────────────────────────┘  │
│                           │                             │
│  ┌────────────────────────▼──────────────────────────┐  │
│  │            CouchDB 3.3 (Replicated)               │  │
│  │  District server ◄──sync──► National MOH server   │  │
│  └───────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────┘
```

---

## Algerian Health Workflows

| Module | Protocol Reference | Status |
|---|---|---|
| Maternal Care (CPN) | MSP Protocole CPN 2019 | Adapted |
| TB Screening (PNLAT) | Programme National de Lutte Antituberculeuse | Adapted |
| Leishmaniasis Surveillance | INSP DZ Protocole 2018 | Adapted |
| COVID-19 Surveillance | MSP Circulaire 2020 | Adapted |
| Child Vaccination (PNI) | Programme National d'Immunisation | In Progress |
| CNAS Patient Eligibility | API CNAS | Planned |

---

## Deployment Regions

Piloted in collaboration with:
- **EPSP Dar El Beida** (Alger) — 12,000 registered patients
- **EPSP Ain Defla** — rural CHW deployment, 847 active community health workers
- **DSP Constantine** — TB surveillance integration

---

## Quick Start

```bash
npm ci
npm run build
docker compose up -d  # Starts CouchDB + API + Haproxy
```

---

## Author

**Saad Namoune** — ESI Alger | ENGISOFT.NET  
[GitHub](https://github.com/SaadNamoune) | [Email](mailto:saad.namoune28@gmail.com)

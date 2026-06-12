# Architecture — HealthFlow-DZ

## System Architecture

HealthFlow-DZ uses a three-tier, offline-first architecture designed for the Algerian healthcare infrastructure reality: unreliable connectivity, limited IT staff at EPSPs, and strict data sovereignty requirements.

```
┌───────────────────────────────────────────────────────────────┐
│                       NATIONAL TIER                           │
│  ┌─────────────────────────────────────────────────────────┐  │
│  │  MOH National Server (Alger)                           │  │
│  │  ┌──────────┐  ┌──────────┐  ┌────────────────────┐   │  │
│  │  │ CouchDB  │  │ CHT API  │  │ Analytics / DHIS2  │   │  │
│  │  │ (Master) │  │ (Admin)  │  │ (Disease surv.)    │   │  │
│  │  └──────────┘  └──────────┘  └────────────────────┘   │  │
│  └─────────────────────────────────────────────────────────┘  │
│                          ▲ CouchDB Sync (HTTPS)               │
├───────────────────────────────────────────────────────────────┤
│                       DISTRICT TIER (48 Wilayas)              │
│  ┌─────────────────────────────────────────────────────────┐  │
│  │  DSP/EPSP Server (per wilaya)                          │  │
│  │  ┌──────────┐  ┌──────────┐  ┌────────────────────┐   │  │
│  │  │ CouchDB  │  │ CHT API  │  │ Haproxy            │   │  │
│  │  │ (Replica)│  │ (Local)  │  │ (Load balancer)    │   │  │
│  │  └──────────┘  └──────────┘  └────────────────────┘   │  │
│  └─────────────────────────────────────────────────────────┘  │
│                          ▲ CouchDB Sync (EDGE/3G/4G)          │
├───────────────────────────────────────────────────────────────┤
│                       FIELD TIER                              │
│  ┌────────────────┐  ┌────────────────┐  ┌────────────────┐  │
│  │  EPSP Desktop  │  │  Nurse Tablet  │  │  CHW Phone     │  │
│  │  (Chrome/Edge) │  │  (Android PWA) │  │  (Android PWA) │  │
│  │  Full admin    │  │  CPN, TB forms │  │  Home visits   │  │
│  └────────────────┘  └────────────────┘  └────────────────┘  │
└───────────────────────────────────────────────────────────────┘
```

## Offline-First Data Model

```
Patient Document (CouchDB)
├── _id: "patient:nni:<NNI>"
├── type: "person"
├── nni: "199001234567890123"
├── wilaya_code: "16"            ← Alger
├── commune_code: "16001"        ← Dar El Beida
├── epsp_code: "EPSP-16-001"
├── phone: "+213XXXXXXXXX"
├── conditions: ["CPN", "TB_contact"]
└── _attachments: {photo: ...}   ← stored locally, synced when online

Contact Visit (CouchDB)
├── _id: "report:cpn:<uuid>"
├── type: "data_record"
├── form: "cpn_consultation"
├── patient_id: "patient:nni:..."
├── reported_date: 1749654000000
├── fields: {terme: 28, poids: 62.5, tension_sys: 120, ...}
└── geolocation: {lat: 36.7538, lon: 3.0588}
```

## Sync Topology

- **Push:** CHW phone → DSP server (every 30min on WiFi, every 2h on mobile data)
- **Pull:** DSP server ← MOH national (nightly batch at 02:00)
- **Conflict resolution:** Last-write-wins for clinical records; merge strategy for patient demographics

## Security

- All CouchDB inter-node traffic: mutual TLS (mTLS)
- CHW devices: PIN-protected CouchDB local db
- Role-based access: CHW sees only their assigned patients; supervisor sees commune; DSP admin sees wilaya
- Audit log: every document read/write logged in `audit-db` collection

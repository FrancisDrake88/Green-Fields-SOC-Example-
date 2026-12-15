---
title: "Workflow: ingestion"
nav_order: 31
---

# Workflow: telemetry ingestion and source onboarding

**Purpose:** get any new data source from "needed" to "searchable, normalised, covered by detections and health-monitored", and keep it that way.
**Owner:** F11 Data pipelines. **Contributors:** F10 Sensors and EDR, F09 Platform, F05 Detection, F01 Watch, F17 BU partners, F08 Discovery.
**Volume (estimate):** ~15–25 new source types a year; 10–30 instance onboardings a week (new accounts, sites, appliances); 25–60 TB/day steady state by tier. MITRE Strategy 7 (§7.1 planning for data collection).

## Work streams

| Stream | What it covers |
|---|---|
| S1 Demand | Requests from BU projects, IR gaps, CTI coverage gaps, discovery findings |
| S2 Build | Collection method, parser, schema mapping, enrichment, routing and tiering |
| S3 Validate | Data quality, volume and cost checks, detection coverage mapping |
| S4 Operate | Health monitoring, schema-drift handling, cost control, retirement |

## Flow

```mermaid
flowchart LR
  subgraph L1["Requesters"]
    R1["BU partner: new system"]
    R2["IR or hunt: visibility gap"]
    R3["CTI: coverage gap"]
    R4["Discovery: unmanaged asset"]
  end
  subgraph L2["F11 Pipelines"]
    Q1[["ING-REQ"]]
    T1{"Triage: known source type?"}
    B1["Instance onboarding: apply template"]
    Q2[["ING-BUILD"]]
    B2["New source type: collector, parser, OCSF mapping, enrichment, routing, retention tier"]
    V1["Validate: completeness, latency, volume vs budget"]
  end
  subgraph L3["F10 Sensors and F09 Platform"]
    S1["Deploy agent, sensor or cloud org export"]
    P1["Capacity and tenant: commercial, FedRAMP, OT"]
  end
  subgraph L4["F05 Detection"]
    D1["Map to ATT&CK data components; enable or build detections"]
  end
  subgraph L5["F01 Watch"]
    W1["Runbooks updated; source live"]
  end
  subgraph L6["Operate"]
    H1[["ING-HLTH"]]
    H2["Silence, drift or volume anomaly: fix or escalate"]
  end
  R1 --> Q1
  R2 --> Q1
  R3 --> Q1
  R4 --> Q1
  Q1 --> T1
  T1 -- "yes" --> B1
  T1 -- "no" --> Q2 --> B2
  B1 --> S1
  B2 --> S1
  S1 --> P1 --> V1
  V1 -- "fail" --> Q2
  V1 -- "pass" --> D1 --> W1 --> H1
  H1 --> H2
  H2 -- "needs rework" --> Q2
```

## Steps

| # | Step | Owner | Input | Output | Target |
|---|---|---|---|---|---|
| 1 | Submit request (system, owner, data class CUI/ITAR/classified/OT, volume estimate, use cases) | Requester | Form | ING-REQ ticket | — |
| 2 | Triage: priority, tenant, known or new type, cost estimate | F11 | Ticket | Decision | 2 business days |
| 3a | Instance onboarding from template | F11 + F10 | Known type | Live source | 5 business days |
| 3b | New source build: collector, parser, OCSF mapping, enrichment (asset, identity, geo, CTI), routing, retention | F11 | New type | Pipeline as code (PR) | 20 business days |
| 4 | Deploy collection: agent, sensor, API, org-level cloud export, OT passive tap with one-way gateway | F10 | Change approved | Data flowing | Within the step 3 window |
| 5 | Validate: field completeness ≥ 95%, latency < 5 min, volume within ±20% of estimate | F11 | Sample | Pass/fail | 2 days |
| 6 | Coverage: map to ATT&CK data components; enable or build detections | F05 | Live source | Coverage update; detections | 10 days |
| 7 | Watch readiness: runbooks updated, source in the health dashboard | F01 + F11 | — | Source "in service" | 2 days |
| 8 | Operate: health alerts (silence > 1 h for critical sources), schema drift, cost | F11 | Health signals | ING-HLTH tickets | Critical ack 30 min, 24x7 |
| 9 | Review: quarterly value vs cost; move tiers or retire | F11 + F05 | Usage stats | Decision | Quarterly |

## Queues

| Queue | Owner | Entry | Priorities | Exit | SLA | WIP limit |
|---|---|---|---|---|---|---|
| ING-REQ | F11 lead | Any request with a data owner | P1 incident-driven; P2 regulated (CUI, classified, OT safety); P3 standard | Triaged | 2 days (P1: 4 h) | — |
| ING-BUILD | F11 | New source type or rework | As above | Validated pipeline | 20 days (P1: 3 days) | 3 per engineer |
| ENG-SENS | F10 | Agent or sensor deployment | P1 IR; P2 discovery of unmanaged assets; P3 roll-out | Data flowing | P1 same day; P3 per plan | Wave-based |
| ING-HLTH | F11 on-call | Automated health alert | Critical source; standard | Restored or accepted | Critical 30 min ack, 4 h restore | — |

## Classified and OT variants

- **Classified (F13):** the same steps run inside each accreditation boundary, using standalone tools. Step 1 needs the ISSM's approval, and the parser and change go through the system's configuration management. No data leaves the boundary.
- **Isolated OT sites (F12):** collection is store-and-forward. Health thresholds allow for scheduled link windows; for the 3 air-gapped sites, "silence" means a missed monthly collection.

## Metrics

Sources in service vs planned; median days request → live; % critical sources healthy; ingest cost per TB; ATT&CK data-component coverage (MITRE §7.1, §10.3).

## Models and tiers

| | Model A | Model B |
|---|---|---|
| Who runs it | One pipeline team | The Global SOC runs the pipeline platform; the Government and OT SOCs each run onboarding for their own tenants with Global templates |

| | Poor | Sufficient | Platinum |
|---|---|---|---|
| Ingest | ~25 TB/day; crown jewels first | ~40 TB/day | ~60 TB/day; full |
| New-type build SLA | 30 days | 20 days | 10 days |
| Health monitoring | Business hours, critical sources only | 24x7 critical; business hours rest | 24x7 all |

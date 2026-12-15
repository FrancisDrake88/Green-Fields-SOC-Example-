---
title: "Workflow: 24x7 monitoring"
nav_order: 32
---

# Workflow: 24x7 monitoring (alert and report lifecycle)

**Purpose:** every alert and user report is triaged to a decision within SLA, around the clock.
**Owner:** F01 Watch (plus F12 OT watch and F13 Government watches). **Contributors:** F05 Detection, F02 IR, F03 CTI, IT ops.
**Volume (estimate, sufficient tier):** about 150k–250k raw alerts/day go into SOAR. Automation closes or groups about 99.5% of them. That leaves ~800–1,200 human-reviewed alerts a day, or ~35–50 per analyst-shift (takt ~11 min per on-shift analyst). MITRE §4.5 and §8.5 (staffing depends on automation).

## Work streams

| Stream | What it covers |
|---|---|
| S1 Intake | Detections, EDR, email, user reports (phish button, portal, phone), third-party and government notifications |
| S2 Automate | SOAR enrichment, deduplication, auto-close of known-benign, auto-containment of commodity threats |
| S3 Triage | Human review, classification, escalation |
| S4 Feedback | Tuning requests, detection quality, shift handover |

## Flow

```mermaid
flowchart LR
  subgraph IN["Intake"]
    A1["Detections and EDR alerts"]
    A2["User reports: phish button, portal, phone"]
    A3["External: ISAC, government, vendor"]
  end
  subgraph AU["SOAR automation"]
    E1["Enrich: asset, identity, CTI, history"]
    E2{"Known benign or duplicate?"}
    E3{"Commodity threat with pre-approved playbook?"}
    E4["Auto-contain: quarantine email, isolate host"]
  end
  subgraph Q["Queues by severity and domain"]
    P1[["MON-P1"]]
    P2[["MON-P2"]]
    P3[["MON-P3/P4"]]
    PR[["MON-RPT"]]
    OT[["MON-OT"]]
    GV[["MON-GOV / MON-CLS"]]
  end
  subgraph TR["Analyst triage"]
    T1["L1 triage: validate, scope, classify"]
    T2{"Incident?"}
    T3["L2 shift lead review"]
  end
  subgraph OUT["Outcomes"]
    O1["Close: benign or false positive"]
    O2[["DET-TUNE"]]
    O3[["IR-CASE"]]
    O4["IT ops ticket: hygiene issue"]
  end
  A1 --> E1
  A2 --> PR --> T1
  A3 --> P2
  E1 --> E2
  E2 -- "yes" --> O1
  E2 -- "no" --> E3
  E3 -- "yes" --> E4 --> P3
  E3 -- "no" --> P1 & P2 & P3 & OT & GV
  P1 --> T1
  P2 --> T1
  P3 --> T1
  OT --> T1
  GV --> T1
  T1 --> T2
  T2 -- "no" --> O1
  T2 -- "no, hygiene" --> O4
  T2 -- "likely" --> T3 --> O3
  O1 -. "noisy rule" .-> O2
```

## Steps

| # | Step | Owner | Output | Target |
|---|---|---|---|---|
| 1 | Alert generated or report received | Platform / user | Alert in SOAR | — |
| 2 | Enrichment, dedupe, auto-close of known-benign | SOAR (F09 maintains) | Reduced queue | < 1 min |
| 3 | Auto-containment for pre-approved playbooks (phish, commodity malware) | SOAR | Action logged; P3 review item | < 5 min |
| 4 | Route to queue by severity, data domain (Gov, classified, OT) and BU | SOAR | Queued alert | — |
| 5 | L1 triage: validate, scope, classify against the ATT&CK-tagged runbook | F01 L1 | Decision | Per queue SLA |
| 6 | Escalate likely incidents; shift lead confirms severity | F01 L2/L3 | IR-CASE | P1 < 15 min |
| 7 | Close with reason code; tuning request if noisy | F01 | Closure; DET-TUNE | — |
| 8 | Shift handover: open items, watch list, verbal plus written log (MITRE §3.6) | Shift lead | Handover record | Every shift |

## Queues

| Queue | Owner | Entry | Ack / triage SLA | Notes |
|---|---|---|---|---|
| MON-P1 | F01 shift lead | Critical: crown jewels, ransomware precursors, privileged identity, Gov/OT safety | 5 min / 15 min | Pager; 24x7 |
| MON-P2 | F01 | High | 15 min / 60 min | 24x7 |
| MON-P3/P4 | F01 L1 | Medium/low; post-auto-containment review | 4 h / 24 h | Batched; daytime-weighted |
| MON-RPT | F01 L1 | User and third-party reports | 30 min / 4 h | Reporter gets acknowledgement |
| MON-OT | F12 | OT and BMS alerts | P1 5 min, with site operator on the call | Safety-first runbooks (SP 800-82r3) |
| MON-GOV | F13 | CUI/ITAR tenant alerts | As P1–P4 | US persons only |
| MON-CLS | F13 classified pool | Classified system alerts and ISSO audit findings | Per system security plan; P1 15 min | Inside the boundary; DC SCIF |
| DET-TUNE | F05 | Rule over its false-positive budget | 5 business days | Feeds detection quality metric |

## Shift model

| Site | Coverage | Seats at sufficient tier |
|---|---|---|
| Texas | 24x7 | 4 enterprise + 1 OT |
| West Coast | 14:00–24:00 ET | 2 enterprise |
| DC SCIF cluster | 24x7 | 2 CUI + 2–3 classified |
| OT | 24x7 | 3 total (Texas-based) |

Minimum 2 analysts on shift per pool; ~4.8 FTE per 24x7 seat (MITRE §3.6, §4.5).

## Metrics

Alerts per analyst-hour; time to triage by priority; escalation accuracy (escalations that became incidents); auto-close rate; false-positive rate per rule; reporter satisfaction (MITRE §10.3).

## Models and tiers

| | Model A | Model B |
|---|---|---|
| Queues | One watch floor manages all queues; Gov and OT pools inside it | Each SOC owns its queues; Global sees summary status of all |

| | Poor | Sufficient | Platinum |
|---|---|---|---|
| Automation | Enrichment and phish only | Plus commodity auto-containment | Plus ML triage assist |
| P3/P4 | Next business day | Same day | 4 h |

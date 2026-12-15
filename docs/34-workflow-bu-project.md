---
title: "Workflow: new BU project"
nav_order: 34
---

# Workflow: bringing on a new BU project

**Purpose:** any BU-led project (IT system, OT installation, new construction site, R&D lab, training platform, government programme) is secure by design, accredited (ATC/ATO), monitored from day one, and handed to operations cleanly.
**Owner:** F17 BU security partners. **Contributors:** F18 Accreditation, F14 GRC, F11 Pipelines, F10 Sensors, F15 IAM, F16 Network, F08 VM, F06 Offensive, F12 OT, F13 Government.
**Volume (estimate):** ~600 projects a year enter intake. About 60% go light-touch, 30% standard and 10% full assurance. That produces ~150 ATCs and ~20 internal ATOs, plus government ATOs ([accreditation](13-accreditation.md)).

## Assurance tiers

| Tier | Criteria | Path |
|---|---|---|
| Light | Low impact (FIPS 199), no CUI/ITAR/classified, no OT, uses standard platforms | Self-assessment checklist; partner sign-off; standard ATC |
| Standard | Moderate impact, or new external connection, or BMS/OT at a site | Security design review, standard controls, ATC with assessor test |
| Full | High impact, CUI/ITAR, classified, safety-relevant OT, or government-deliverable system | Full RMF: SSP, independent assessment, ATO (internal or government AO) |

## Work streams

| Stream | What it covers |
|---|---|
| S1 Intake and triage | Register, classify data and impact, set the assurance tier |
| S2 Design | Security requirements, architecture review, control selection |
| S3 Build integration | IAM roles, network rules, sensors and logs, vulnerability scans |
| S4 Assure | Testing (scan, pen test, OT review), assessment, POA&M |
| S5 Authorise | ATC/ATO decision |
| S6 Transition | Monitoring live, runbooks, handover to the watch and IT ops; continuous monitoring |

## Flow

```mermaid
flowchart LR
  subgraph BU["BU project team"]
    B1["Project gate 0: idea or bid"]
    B2["Build"]
    B3["Go-live"]
  end
  subgraph BP["F17 BU security partner"]
    I1[["BU-INT"]]
    I2{"Assurance tier"}
    D1[["BU-SDR"]]
    D2["Requirements and design review"]
  end
  subgraph EN["Protect and engineering"]
    E1[["IAM-REQ"]]
    E2[["NET-CHG"]]
    E3[["ING-REQ / ENG-SENS"]]
    E4["VM scan; pen test for Standard and Full"]
  end
  subgraph AC["F18 Accreditation"]
    A1[["ACC-ATC"]]
    A2[["ACC-ATO"]]
    A3{"AO decision"}
  end
  subgraph OPS["Operations"]
    O1["Watch: runbooks, assets tagged"]
    O2[["POAM / ConMon"]]
  end
  B1 --> I1 --> I2
  I2 -- "Light" --> A1
  I2 -- "Standard / Full" --> D1 --> D2 --> B2
  B2 --> E1 & E2 & E3 & E4
  E4 --> A1
  E4 -- "Full" --> A2
  A1 --> A3
  A2 --> A3
  A3 -- "approve" --> B3 --> O1 --> O2
  A3 -- "conditions" --> O2
  A3 -- "deny" --> D2
```

## Steps

| # | Step | Owner | Output | Target |
|---|---|---|---|---|
| 1 | Register project at gate 0: data classes, users, connections, OT, sites, government contract | BU PM | BU-INT ticket | Project gate 0 |
| 2 | Triage: FIPS 199 impact; assurance tier; government path (DCSA, agency, IC) | F17 | Tier + plan | 5 business days |
| 3 | Security requirements and design review: reference architectures, control baseline from F14, OT zone/conduit design (IEC 62443-3-2); Full tier: LASR walk from 1–2 starting points | F17 project engineer | Design approval | 10 business days |
| 4 | Build integration: IAM roles (IAM-REQ), firewall rules (NET-CHG), sensors and log sources (ING-REQ, ENG-SENS) | F15, F16, F10, F11 | Controls in place | Before test |
| 5 | Assure: vuln scan; pen test (Standard/Full); OT safety review | F08, F06, F12 | Findings | 10 days (Full: 20) |
| 6 | Assessment and package: SSP, assessment report, POA&M | F18 (independent of F17) | AO recommendation | ATC 10 days; ATO 60–90 days |
| 7 | Decision: internal AO, or government AO for government systems | AO | ATC/ATO with conditions | — |
| 8 | Transition: assets in inventory, sources live, runbooks, watch briefed | F17 + F01 + F11 | "In service" | Before go-live |
| 9 | Continuous monitoring and reauthorisation (3 years or on significant change) | F18 + F14 | ConMon reports | Ongoing |

## Queues

| Queue | Owner | Entry | SLA | Notes |
|---|---|---|---|---|
| BU-INT | F17 BISO per BU | Gate 0 registration | Ack 5 days | Mandatory in BU project governance |
| BU-SDR | F17 project engineers | Standard/Full projects | Review 10 days | WIP limit 6 per engineer |
| IAM-REQ | F15 | Role and access builds | 5 days | Standard catalogue |
| NET-CHG | F16 | Firewall, proxy, WAF changes | 5 days (standard change 2 days) | Policy-as-code at sufficient tier |
| ACC-ATC | F18 | Light/Standard packages | 10 days | Delegated AO for low impact |
| ACC-ATO | F18 | Full packages | 60–90 days | Government AO timelines vary |
| POAM | F14 | Conditions and findings | Per risk: high 30 days, moderate 90 days | Tracked to closure |

## Domain variants

| Project type | Differences |
|---|---|
| New construction site | Standard tier by default. Site network template, BMS/OT sensor kit, satellite or cellular backhaul; ATC before connecting to the WAN |
| Isolated utility site (power, water) | Full tier. Store-and-forward monitoring; local responder training; IEC 62443 zones |
| Government programme | Full tier. Government AO; CUI tenant or classified system in an existing SCIF; ISSM appointed at gate 0 |
| R&D lab | Standard or Full depending on ITAR and IP sensitivity; segmented lab network |

## Metrics

Projects registered at gate 0 (target 100%); median days intake → ATC/ATO; go-lives without ATC (target 0); % of new systems monitored at go-live; POA&M aging.

## Models and tiers

| | Model A | Model B |
|---|---|---|
| Partners | BISOs and engineers in one central pool, aligned to BUs | Same, but government and OT projects route to partners embedded in the Government and OT SOCs |

| | Poor | Sufficient | Platinum |
|---|---|---|---|
| Coverage | Full-tier projects only get engineer time | All Standard and Full projects | Engineer embedded per large programme |
| ATC SLA | 20 days | 10 days | 5 days (automated evidence) |

---
title: Tech map
nav_order: 35
---

# Tech map

Vendor-neutral. Component detail and sizing are in [technology](05-technology.md); data centres, the virtualisation layer and the cyber WAN are in [SOC infrastructure](37-soc-infrastructure.md). Shown at the sufficient tier for both models; [model differences](#model-differences) are below.

## Architecture and data flow

```mermaid
flowchart LR
  subgraph SRC["Sources"]
    S1["350k endpoints, 50k servers"]
    S2["20k+ cloud accounts, SaaS"]
    S3["Identity: IdP, AD, PAM"]
    S4["Email, web, DNS, network"]
    S5["OT: 75 major sites, 100 BMS sites"]
    S6["Isolated sites: 15"]
  end
  subgraph COL["Collection"]
    C1["EDR/XDR agents"]
    C2["Cloud org-level log export"]
    C3["Log forwarders, API pollers"]
    C4["NDR sensors"]
    C5["Passive OT sensors + one-way gateway"]
    C6["Store-and-forward collector over satellite or cellular"]
  end
  subgraph PIPE["Pipeline"]
    P1["Routing, filtering, OCSF normalisation"]
    P2["Enrichment: asset inventory, identity, CTI, geo"]
    P3["Tiering: hot, warm, cold"]
  end
  subgraph PLAT["Data platform: on-prem, 3 data centres"]
    D1["Enterprise domain"]
    D2["CUI/ITAR domain"]
    D3["OT partition"]
  end
  subgraph ANA["Analytics"]
    A1["Detections as code: CI tested, ATT&CK-mapped"]
    A2["UEBA"]
    A3["Threat intelligence platform"]
    A4["Hunting notebooks, data science"]
  end
  subgraph ACT["Orchestrate and act"]
    O1["SOAR"]
    O2["Case management"]
    O3["EDR isolation"]
    O4["IGA / PAM: disable, reset"]
    O5["Firewall and proxy policy manager"]
    O6["Email quarantine"]
  end
  subgraph GOVN["Govern and expose"]
    G1["Asset inventory: source of truth"]
    G2["Vuln scanning, EASM, CNAPP"]
    G3["GRC platform: SSP, POA&M, ATO/ATC"]
    G4["ITSM: tickets to IT ops"]
    G5["Metrics warehouse and dashboards"]
  end
  subgraph CLS["Classified: 50 SCIFs, about 150 systems"]
    K1["Standalone audit and monitoring per accreditation boundary"]
    K2["Classified ops centre in DC SCIF"]
  end
  S1 --> C1
  S2 --> C2
  S3 --> C3
  S4 --> C3 & C4
  S5 --> C5
  S6 --> C6
  C1 & C2 & C3 & C4 & C5 & C6 --> P1 --> P2 --> P3
  P3 --> D1 & D2 & D3
  D1 & D2 & D3 --> A1 & A2
  A3 --> A1
  A3 --> P2
  A1 & A2 --> O1
  O1 --> O2
  O1 --> O3 & O4 & O5 & O6
  G1 --> P2
  G2 --> G1
  O2 --> G4
  O2 --> G5
  G3 --> G5
  K1 --> K2
```

The classified enclave has no connection to the rest. Summaries leave only through approved transfer.

## SOC enclave and security of the SOC

```mermaid
flowchart TB
  subgraph ENC["SOC enclave, out of band from corporate (MITRE 8.6)"]
    E1["Separate identity realm, phishing-resistant MFA"]
    E2["PAM for platform admins"]
    E3["Analyst VDI"]
    E4["Out-of-band comms: chat, voice, bridge"]
    E5["Break-glass accounts and offline runbooks"]
  end
  CORP["Corporate IT"] -. "one-way: telemetry in, actions via SOAR API with approval" .-> ENC
```

## Tool-to-function and workflow map

| Tool | Primary owner | Used by | Workflows |
|---|---|---|---|
| EDR/XDR | F10 | F01, F02, F04 | Ingestion, Monitoring, IR |
| Cloud org-level logging, CNAPP | F10 / F08 | F01, F05, F08 | Ingestion, Monitoring, BU project |
| NDR | F10 | F01, F02, F04 | Ingestion, Monitoring, IR |
| Passive OT sensors, one-way gateway, store-and-forward | F12 / F10 | F12, F02 | Ingestion, Monitoring, IR, BU project (sites) |
| OT resilience kit (CI Fortify): offline gold backups, pre-positioned spares, site-local monitoring for isolated running | F12 | F02, site operators | IR, OT continuity |
| Pipeline (routing, OCSF, enrichment) | F11 | F05, F09 | Ingestion |
| SIEM / data lake (on-prem, 3 DCs, 3 workload domains) | F09 | F01–F07 | All |
| SOAR | F09 | F01, F02 | Monitoring, IR |
| Case management | F09 | F01, F02, F07 | Monitoring, IR |
| TIP (ingests Mandiant intelligence via API) | F03 | F05, F04, F02 | Monitoring, IR |
| UEBA | F05 / F07 | F07, F04 | Monitoring, insider cases |
| Detection-as-code repo and CI | F05 | F04, F06, F12, F13 | Ingestion (coverage), Monitoring |
| BAS, red team infrastructure | F06 | F05 | Assurance, BU project (pen test) |
| Forensics and malware lab | F02 | F04 | IR |
| Deception and honeytokens | F05 | F01 | Monitoring |
| Asset inventory (single source of truth) | F08 | All | Ingestion, BU project, IR |
| Vulnerability scanning, EASM | F08 | F17, F02 | BU project, IR |
| LASR map and workshop template (MIT); shortlist tracking in ITSM | F08 | F15, F16, F10, F17, F06 | ASR programme, IR, BU project |
| IGA / PAM | F15 | F02, F17 | IR (IAM-URG), BU project (IAM-REQ) |
| Firewall and proxy policy management | F16 | F02, F17 | IR (NET-URG), BU project (NET-CHG) |
| GRC platform (SSP, POA&M, OSCAL) | F14 / F18 | F17, F13 | BU project, accreditation |
| ITSM | IT ops | F01, F08, F17 | Monitoring, VM, BU project |
| Classified standalone monitoring | F13 | F13, ISSMs | Monitoring (MON-CLS), IR (classified) |
| Metrics warehouse | F19 | All | All |

## Key integrations

| From | To | Purpose | Mode |
|---|---|---|---|
| Asset inventory | Pipeline enrichment, SOAR | Asset owner, criticality, data class, unit (Gov/OT) | API, hourly sync |
| SOAR | EDR, IGA/PAM, firewall manager, email gateway | Containment actions | API with approval gates; pre-approved for commodity |
| SOAR / case | ITSM | Tickets to IT ops and BUs | Bi-directional |
| Mandiant | TIP | Finished intelligence, IOCs, actor profiles | API |
| TIP | SIEM, EDR, firewall, email | IOC distribution | API; expiry policy |
| Detection repo | SIEM, EDR | Rule deployment | CI/CD |
| GRC platform | SIEM / metrics | Control evidence for ConMon | Scheduled pull |
| OT gateway | OT partition | OT telemetry | One-way only |
| Classified systems | (none) | — | No connection |

## Model differences

| | Model A | Model B |
|---|---|---|
| Platform | One on-prem platform across 3 DCs, three workload domains, one admin team | Same platform; Government and OT SOCs administer their own partitions; Global owns the core and licensing |
| SOAR playbooks | One library | Shared library plus unit-specific playbooks, tenant-scoped |
| Case management | One instance; Gov cases restricted by attribute | One instance, separate workspaces per SOC |

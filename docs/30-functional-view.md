---
title: Functional view
nav_order: 30
---

# Functional view: functions and interactions

Applies to both models. Model A runs these functions as teams inside one SOC. Model B splits monitoring, IR, engineering and GRC across the Global, Government and OT units: same functions, different lines (see [Model A](10-model-a-centralised.md), [Model B](11-model-b-hierarchical.md)).

## Function inventory

| ID | Function | Group | Purpose | Owns queues |
|---|---|---|---|---|
| F01 | 24x7 watch (triage) | Detect and respond | Triage alerts and reports; escalate | MON-* |
| F02 | Incident response, MIM, forensics, malware | Detect and respond | Investigate, contain, recover, report | IR-* |
| F03 | Threat intelligence (contextualisation) | Intelligence and assurance | Set PIRs; task Mandiant; contextualise its intelligence against our assets, BUs and telemetry; sharing | CTI-RFI |
| F04 | Threat hunting | Intelligence and assurance | Hypothesis-led searches for undetected activity | HUNT-BKLG |
| F05 | Detection engineering and data science | Intelligence and assurance | Build, test and tune detections | DET-BKLG, DET-TUNE |
| F06 | Offensive and assurance | Intelligence and assurance | Red, purple, BAS; validate detections | OFF-REQ |
| F07 | Insider threat | Intelligence and assurance | UEBA cases, with HR, Legal and the ITPSO | INS-CASE |
| F08 | Vulnerability, exposure and attack surface reduction | Expose | Asset discovery, scanning, risk-based remediation; LASR workshops and shortlists | VM-REM, DISC-NEW, ASR-SHORT |
| F09 | Security engineering: platform | Engineering | Build and run the SOC environment, SIEM, SOAR, case system | ENG-PLAT |
| F10 | Security engineering: sensors and EDR | Engineering | Deploy and maintain agents and sensors (IT and OT) | ENG-SENS |
| F11 | Security engineering: data pipelines | Engineering | Onboard sources, parse, normalise, route, monitor health | ING-REQ, ING-BUILD, ING-HLTH |
| F12 | OT security unit | Detect and respond (OT) | OT watch, OT IR, site teams; CI Fortify isolation plans, offline gold backups, rebuild drills | MON-OT, IR-OT, OT-ISO |
| F13 | Government unit (classified watch) | Detect and respond (Gov) | CUI and classified watch, cleared IR | MON-GOV, MON-CLS |
| F14 | GRC (incl. ISSM/ISSO) | Govern | Policy, control baselines, compliance evidence | GRC-EXC, POAM |
| F15 | IAM operations | Protect | Joiner-mover-leaver, PAM, access reviews, emergency disable | IAM-REQ, IAM-URG |
| F16 | Network security operations | Protect | Firewall, proxy and WAF changes; emergency blocks | NET-CHG, NET-URG |
| F17 | BU security partners | Business interface | BISO per BU; project security engineers | BU-INT, BU-SDR |
| F18 | Accreditation | Govern | Independent assessment; ATO/ATC recommendation | ACC-ATC, ACC-ATO |
| F19 | Governance, metrics, training, comms | Govern | Charter, metrics, reporting, exercises | GOV-RPT |

## Interaction map

Arrows show the main artefact that flows from one function to another. External parties are in grey.

```mermaid
flowchart LR
  subgraph EXT["External and enterprise"]
    BU["BU and project teams"]
    ITOPS["IT operations and service desk"]
    LEGAL["Legal, Privacy, Comms, HR"]
    GOV["Government: DC3, DCSA, agencies"]
    EXEC["Executives and SEC disclosure committee"]
    VEND["Mandiant, vendors, ISACs"]
  end
  subgraph DR["Detect and respond"]
    F01["F01 24x7 watch"]
    F02["F02 Incident response"]
    F12["F12 OT unit"]
    F13["F13 Government unit"]
  end
  subgraph IA["Intelligence and assurance"]
    F03["F03 CTI"]
    F04["F04 Hunting"]
    F05["F05 Detection engineering"]
    F06["F06 Offensive"]
    F07["F07 Insider threat"]
  end
  subgraph EN["Engineering"]
    F09["F09 Platform"]
    F10["F10 Sensors and EDR"]
    F11["F11 Data pipelines"]
  end
  subgraph PG["Protect and govern"]
    F08["F08 Exposure and ASR (LASR)"]
    F14["F14 GRC"]
    F15["F15 IAM ops"]
    F16["F16 Network sec ops"]
    F18["F18 Accreditation"]
    F19["F19 Governance and metrics"]
  end
  F17["F17 BU security partners"]

  F11 -- "normalised telemetry" --> F01
  F05 -- "detections" --> F01
  F01 -- "escalated incidents" --> F02
  F12 -- "OT incidents" --> F02
  F13 -- "Gov incidents" --> F02
  F02 -- "containment requests" --> F15
  F02 -- "block requests" --> F16
  F02 -- "isolation via EDR" --> F10
  F02 -- "fact packs" --> LEGAL
  F02 -- "materiality facts" --> EXEC
  F13 -- "DFARS and DCSA reports" --> GOV
  F03 -- "intel requirements and IOCs" --> F05
  F03 -- "hypotheses" --> F04
  F04 -- "new detections" --> F05
  F06 -- "detection gaps" --> F05
  F02 -- "lessons learned" --> F05
  F07 -- "insider cases" --> LEGAL
  VEND -- "Mandiant finished intelligence" --> F03
  F03 -- "PIRs and RFIs" --> VEND
  F08 -- "new assets found" --> F10
  F08 -- "remediation tickets" --> ITOPS
  F12 -- "isolation level advice" --> EXEC
  F08 -- "LASR shortlists" --> F15
  F08 -- "LASR shortlists" --> F16
  F02 -- "attacker starting point" --> F08
  F10 -- "new sources" --> F11
  F09 -- "platform capacity" --> F11
  BU -- "projects" --> F17
  F17 -- "packages" --> F18
  F18 -- "ATO and ATC decisions" --> BU
  F17 -- "new systems to monitor" --> F11
  F14 -- "control baselines" --> F17
  F18 -- "POA&M items" --> F14
  F19 -- "metrics and briefings" --> EXEC
  F01 -- "tickets" --> ITOPS
```

## Handoff matrix

The main handoffs between functions. Each one has a named queue, so work is never passed by email or chat alone.

| From | To | Artefact | Trigger | Queue | Target |
|---|---|---|---|---|---|
| F11 Pipelines | F01 Watch | Normalised, enriched events | Source live | — (platform) | Ingest-to-searchable < 5 min |
| F05 Detection | F01 Watch | Detection rule + runbook | Rule passes CI and is promoted | DET-BKLG → prod | Runbook ships with the rule |
| F01 Watch | F02 IR | Escalated case | Triage confirms likely incident | IR-CASE | Sev1 accepted < 15 min |
| F01 Watch | F05 Detection | Tuning request | False-positive rate above threshold | DET-TUNE | 5 business days |
| F02 IR | F15 IAM | Disable or reset account | Containment decision | IAM-URG | < 15 min, 24x7 |
| F02 IR | F16 Network | Block IP/domain, isolate segment | Containment decision | NET-URG | < 30 min, 24x7 |
| F02 IR | F10 Sensors | Isolate host / deploy agent | Containment; visibility gap | ENG-SENS (urgent) | Isolation via EDR < 5 min |
| F02 IR | Legal / Exec | Fact pack: scope, data, systems, timeline | Sev1/Sev2 or regulated data | IR-REG | Draft < 24 h |
| F02 IR | F05 Detection | Post-incident detection actions | PIR complete | DET-BKLG | Within 10 days of PIR |
| F03 CTI | F05 / F04 | PIR-driven IOCs, TTPs, hunt hypotheses | New intelligence | DET-BKLG, HUNT-BKLG | Critical IOCs < 4 h |
| F04 Hunting | F02 IR | Hunt finding (true positive) | Malicious activity found | IR-CASE | Immediately |
| F06 Offensive | F05 Detection | Missed technique list | Exercise report | DET-BKLG | Report < 10 days after exercise |
| F08 Vuln/discovery | F10 Sensors | Unmanaged asset | Discovery finds an asset without EDR or sensor | DISC-NEW | Triage < 2 days |
| F08 Exposure/ASR | F15, F16, F10, F17 owners | LASR shortlist item | Workshop or post-incident re-walk | ASR-SHORT | Owner target date; median < 90 days to effect |
| F08 Vuln/discovery | IT ops / BU | Remediation ticket | Risk score above threshold; KEV | VM-REM | KEV per CISA dates; critical 15 days |
| F10 Sensors | F11 Pipelines | New source request | New sensor or agent class | ING-REQ | Standard source 10 days |
| BU / project | F17 Partners | Project intake | Project at first gate | BU-INT | Acknowledge < 5 days |
| F17 Partners | F18 Accreditation | ATC/ATO package | Design complete | ACC-ATC / ACC-ATO | ATC 10 days; ATO 60–90 days |
| F17 Partners | F11 Pipelines | Monitoring requirements | System approved to build | ING-REQ | Before go-live |
| F18 Accreditation | F14 GRC | POA&M items | Assessment complete | POAM | Logged < 5 days |
| F13 Government | DC3 / DCSA / agency | Incident report | Reportable incident | IR-REG | DFARS 72 h; per contract or DCSA |

## Model differences

| Interaction | Model A | Model B |
|---|---|---|
| Watch → IR | Same organisation; one IR pool | The Global SOC escalates enterprise cases; Government and OT SOCs run their own IR and pull in Global specialists |
| Detection engineering | One team for all units | Global owns the pipeline and standards; each unit writes its own detections in the shared repo |
| Pipelines and sensors | One engineering team | Global builds the platform; Government and OT run their own tenants and sensors |
| GRC and accreditation | One team | Government has its own cleared GRC and accreditation |

---
title: "Workflow: incident response"
nav_order: 33
---

# Workflow: incident response

**Purpose:** contain, eradicate and recover from incidents, meet every reporting clock, and feed lessons back.
**Owner:** F02 Incident response (incident commander), with F12 for OT and F13 for Government/classified. **Contributors:** F15 IAM, F16 Network, F10 Sensors, F03 CTI, F05 Detection, Legal, Comms, HR, BU and IT ops, executives.
**Lifecycle basis:** NIST SP 800-61r3 mapped to CSF 2.0 (Detect, Respond, Recover); MITRE Strategy 5.
**Volume (estimate):** ~2,500 cases a year; ~150 Sev3+, ~25 Sev2, ~2–4 Sev1.

## Severity

| Sev | Definition | Commander | Executive notification |
|---|---|---|---|
| 1 | Material business impact likely: ransomware spread, CUI/classified exfiltration, OT safety impact, crown-jewel compromise | Major incident manager (L4) | CISO < 30 min; disclosure committee < 24 h |
| 2 | Confirmed compromise, contained scope | Senior IR (L3) | CISO < 4 h |
| 3 | Confirmed incident, single asset or user | IR analyst (L2) | Weekly report |
| 4 | Policy violation or minor event | IR analyst | Monthly report |

## Work streams (run in parallel for Sev1/Sev2)

| Stream | Lead | Purpose |
|---|---|---|
| S1 Command | Incident commander | Decisions, tasking, battle rhythm, single timeline |
| S2 Investigate | IR lead + forensics/malware | Scope, root cause, IOCs, evidence |
| S3 Contain and eradicate | IR + F15/F16/F10 + IT ops | Stop the spread; remove the adversary |
| S4 Recover | IT ops / BU + IR | Restore, monitor for recurrence |
| S5 Legal and reporting | Legal + F14/F13 | DFARS 72 h, DCSA, agency, SEC materiality, state/GDPR, insurer |
| S6 Communications | Comms + F19 | Staff, customers, executives, board |
| S7 Intelligence | F03 | Attribution context, related campaigns, sharing |

## Flow

```mermaid
flowchart TB
  IN[["IR-CASE"]] --> TRI["Accept, assign commander, set Sev"]
  TRI --> SEV{"Sev 1 or 2?"}
  SEV -- "Sev 3/4" --> STD["Standard playbook: analyst investigates and contains"]
  SEV -- "Sev 1/2" --> MIM["Major incident: bridge opened, streams S1-S7 started"]
  subgraph PAR["Parallel streams"]
    INV["S2 Investigate: triage evidence, forensics, malware"]
    CON["S3 Contain: IAM-URG, NET-URG, EDR isolate"]
    LEG["S5 Legal: clocks started, fact packs"]
    COM["S6 Comms"]
    CTI["S7 CTI enrichment"]
  end
  MIM --> INV & CON & LEG & COM & CTI
  INV -- "new IOCs and scope" --> CON
  CTI -- "TTPs" --> INV
  INV -- "facts" --> LEG
  CON --> ERA["Eradicate: rebuild, credential resets, patch"]
  STD --> ERA
  ERA --> REC["S4 Recover: restore, heightened monitoring 30 days"]
  REC --> PIR["Post-incident review"]
  PIR --> ACT[["DET-BKLG / VM-REM / POAM"]]
  LEG --> RPT[["IR-REG: DFARS, DCSA, agency, SEC, state"]]
```

## Steps and clocks

| # | Step | Owner | Target |
|---|---|---|---|
| 1 | Accept case from IR-CASE; set Sev; assign commander | IR duty lead | Sev1 < 15 min; Sev2 < 1 h |
| 2 | Sev1/2: open bridge; notify CISO, Legal, BU owner; start the incident record | Commander | < 30 min |
| 3 | Preserve evidence: memory, disk, logs; chain of custody. CUI images kept ≥ 90 days (DFARS 7012(e)) | Forensics | Before eradication |
| 4 | Contain via urgent queues | IR + F15/F16/F10 | Account disable < 15 min; block < 30 min; host isolate < 5 min |
| 5 | Scope: affected assets, identities, data classes (CUI, ITAR, classified, personal data) | IR | Sev1 initial scope < 24 h |
| 6 | Regulatory assessment (plus SOCI 12 h / 72 h if an Australian CI asset is affected). OT Sev1: decide the CI Fortify isolation level with the site operator ([OT continuity](41-ot-continuity-ci-fortify.md)) | Legal + F14/F13; CISO + site operator for isolation | DFARS report < 72 h from discovery; materiality determination "without unreasonable delay", then 8-K < 4 business days |
| 7 | Eradicate and recover | IT ops / BU with IR | Per plan |
| 8 | Post-incident review (blameless) | Commander + F19 | Sev1/2 < 10 business days after closure |
| 9 | Actions into backlogs; track to closure. Re-walk the LASR layers from the attacker's actual starting point and add the shortlist ([ASR](40-attack-surface-reduction.md)) | F05, F08, F14 | Per action; LASR re-walk in the review |

## Queues

| Queue | Owner | Entry | SLA |
|---|---|---|---|
| IR-CASE | IR duty lead | Escalations from watch, hunts, reports, government notices | Accept: Sev1 15 min, Sev2 1 h, Sev3 1 day |
| IR-FOR | Forensics lead | Imaging and analysis requests | Sev1 start < 2 h |
| IR-MAL | Malware lead | Samples | Sev1 initial report < 8 h; DC3 submission for DFARS cases |
| IAM-URG | F15 on-call | Disable, reset, revoke tokens | 15 min, 24x7 |
| NET-URG | F16 on-call | Block, isolate segment | 30 min, 24x7 |
| IR-REG | Legal + GRC | Reporting obligations | Clock-driven; tracked to the minute |
| IR-PIR | F19 | Closed Sev1/2 | 10 days |

## Domain variants

| Domain | Differences |
|---|---|
| OT (F12) | The site operator is co-commander. Safety beats containment, so no isolation without operator agreement. Manual fallback at isolated sites. SP 800-82r3, IEC 62443 |
| CUI (F13) | US persons only; DFARS 72 h report to DIBNet; malware to DC3; media preserved 90 days |
| Classified (F13) | Handled inside the SCIF under the ISSM, programme security officer and customer procedures; DCSA or customer reporting; no unclassified records of classified details |
| Insider (F07) | HR and Legal lead; need-to-know case; ITPSO informed (32 CFR 117) |

## Metrics

Time to contain by Sev; clocks met (%); repeat incidents; PIR actions closed on time (MITRE §10.3).

## Models and tiers

| | Model A | Model B |
|---|---|---|
| Command | One IR organisation; Gov and OT specialists join the bridge | The Government or OT SOC commands incidents in its own domain; the Global SOC commands cross-domain incidents and supplies forensics, malware and CTI |

| | Poor | Sufficient | Platinum |
|---|---|---|---|
| Major incident managers | Business hours + on-call | 24x7 on-call rota | 24x7 on shift |
| Forensics start (Sev1) | < 8 h | < 2 h | < 1 h |
| Exercises | Annual tabletop | Quarterly tabletop; annual functional exercise | Plus live red-team-driven exercises (MITRE §11.8) |

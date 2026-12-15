---
title: "Model A: Centralised"
nav_order: 10
---

# Model A: large centralised SOC, follow-the-sun

**Basis:** MITRE §3.3.3 (Large Centralized SOC), §3.6 (24x7 options), §3.7 (location).
**Summary:** One SOC organisation under one director, with one toolset. Three regional ops floors (Americas, EMEA, APAC) each work their daytime and hand off the watch. A US-persons Government Cell inside the SOC runs its own 24x7 seat for CUI and ITAR systems.

## Structure

```
                       CISO
                         |
                   SOC Director
                         |
  +---------+---------+--+------+----------+----------+----------+
  |         |         |         |          |          |          |
Cyber     Threat   Detection  Offensive  Platform    Vuln &    Governance,
Defence   Intel &  & Analytics & Assurance Engineering Exposure  Metrics &
Ops       Hunting  Eng                                  Mgmt      Training
  |
  +-- Americas floor (US, primary, 24x7 backstop)
  +-- EMEA floor (daytime)
  +-- APAC floor (daytime)
  +-- Government Cell (US persons, 24x7)
  +-- OT / Construction Cell
  +-- Forensics & Malware
  +-- Major Incident Mgmt
```

## Capability delivery

All 36 capabilities ([catalogue](03-capabilities.md)) are delivered by the one SOC. The Government Cell does C1–C6 for CUI and ITAR scope. Specialist functions (C6–C7, C9–C18) are shared from the centre for that scope, and only US-person staff work on government cases.

## Functions and people

| Function | FTE | L1 | L2 | L3 | L4 | L5 | Notes |
|---|---|---|---|---|---|---|---|
| Leadership | 9 | | | | | 9 | Director, deputy, 7 heads |
| Governance, metrics, training, comms, BU liaison | 8 | | 3 | 3 | 2 | | MITRE S9, S10 |
| Triage (3 floors, follow-the-sun) | 30 | 14 | 10 | 6 | | | 6 seats × 1.6 FTE × 3 hubs ≈ 29 |
| Incident response (T2–T3) | 22 | | 8 | 10 | 4 | | Spread across hubs |
| Major incident management | 5 | | | 2 | 3 | | Regulatory clocks |
| Forensics and malware | 8 | | 2 | 4 | 2 | | Lab in the US |
| CTI | 10 | | 3 | 5 | 2 | | BU intelligence requirements |
| Threat hunting | 8 | | 2 | 4 | 2 | | |
| Detection engineering and data science | 16 | 2 | 6 | 6 | 2 | | |
| Offensive and assurance (red, purple, BAS) | 12 | | 3 | 6 | 3 | | |
| Insider threat | 5 | | 2 | 2 | 1 | | Separate access controls |
| Deception | 2 | | | 2 | | | |
| Vulnerability and exposure management | 16 | 5 | 6 | 4 | 1 | | Includes pen testing |
| Platform engineering (SIEM, SOAR, EDR, NDR, cloud) | 24 | 2 | 9 | 9 | 4 | | |
| OT / Construction cell | 8 | | 3 | 4 | 1 | | |
| Government Cell (US persons) | 17 | 4 | 6 | 5 | 2 | | 2 seats × 4.8 ≈ 10 on watch, plus IR and engineering |
| **Total** | **200** | 27 | 63 | 72 | 29 | 9 | |

Mix check: L1 14%, L2 32%, L3 36%, L4 15%, L5 5%. That is senior-heavy for Year 1, which suits a greenfield build. The mix shifts toward L1/L2 as internal growth kicks in.

## Locations and hours

| Site | Hours | Scope | FTE (approx.) |
|---|---|---|---|
| US primary (e.g. East Coast) | 24x7 backstop; daytime lead | All; leadership; labs | ~120 |
| US secondary (other region) | Continuity; Government Cell | Government; continuity | ~25 |
| EMEA hub | 08:00–16:00 local, 7 days | Non-ITAR | ~28 |
| APAC hub | 08:00–16:00 local, 7 days | Non-ITAR | ~27 |

## Technology deployment

- One SIEM/data lake: a commercial tenant plus a GovCloud/FedRAMP tenant for CUI.
- One SOAR, one case-management system, one EDR and one TIP. Lowest licence and integration cost.
- OT sensors at sites report into the central platform. The OT cell owns the playbooks.

## Assessment

| Strengths | Weaknesses |
|---|---|
| Strongest unity of command and incident authority (MITRE §3.3) | Furthest from BU context; risk that sites run "shadow SOCs" (MITRE Table 5) |
| Lowest duplication and tooling cost | Government Cell is a sub-team and may be under-weighted |
| Follow-the-sun cuts night-shift fatigue (MITRE §3.6) | Handoffs across three floors need strict procedure |
| Simplest to stand up | Single point of organisational failure; relies on a continuity site |

**Choose A if:** the BUs share corporate IT, the government footprint is small and well-bounded, and leadership wants one throat to choke.

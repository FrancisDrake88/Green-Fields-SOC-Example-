---
title: "Model B: Hierarchical (recommended)"
nav_order: 11
---

# Model B: hierarchical hub and spoke (recommended)

**Basis:** MITRE §3.3.5 (Hierarchical SOCs) and Table 3 (Differences in Roles for Hierarchical SOCs).
**Summary:** A **Global SOC** is the parent. It monitors enterprise IT for corporate, R&D and Training, and provides shared specialist services to two **subordinate SOCs**:
- **Government SOC.** US persons only. Runs CUI and ITAR systems and DoD reporting.
- **OT/Construction SOC.** Covers job sites, plants, labs and building systems.

All three report to one SOC Director, which keeps the authority that MITRE §3.3 credits to centralisation. Subordinate SOC leads have operational autonomy within their constituency.

## Structure

```
                              CISO
                                |
                          SOC Director
                                |
        +-----------------------+------------------------+
        |                       |                        |
   Global SOC              Government SOC          OT/Construction SOC
  (parent, follow-the-sun)  (US persons, 24x7)       (12x7 + on-call; site-forward)
   - Enterprise ops          - Monitoring & triage     - OT monitoring & triage
   - CTI (strategic)         - IR & DFARS reporting    - OT IR & site fly-away
   - Hunting                 - CUI enclave engineering - OT sensor engineering
   - Detection eng           - Tactical CTI / hunting  - Safety liaison
   - Offensive & assurance
   - Forensics & malware
   - Platform eng (enterprise)
   - Vuln & exposure mgmt
   - Governance & metrics
```

## Division of roles (after MITRE Table 3)

| Responsibility | Global SOC | Government SOC | OT/Construction SOC |
|---|---|---|---|
| Alert monitoring and triage | Enterprise IT, internet edge, email, identity, cloud | CUI enclave, GovCloud, programme networks | OT networks, site IT, building systems |
| Incident analysis and response | Enterprise IR; cross-SOC coordination; fly-away surge | Intra-enclave IR; DFARS 72h; DC3 malware submission | OT IR with plant and site operators |
| CTI | Strategic, enterprise; PIRs; ISAC liaison | Tactical; DIB-focused; ND-ISAC; DIBNet | Tactical; ICS threat groups |
| Hunting, red team, malware | Central cadre serves all three | Cleared sub-cadre for enclave hunts | Uses the central cadre with OT supervision |
| Detection engineering | Owns pipeline and standards; builds enterprise detections | Builds enclave-specific detections in the shared repo | Builds OT detections in the shared repo |
| Platform | Enterprise SIEM, SOAR, EDR; licensing; architecture | Runs the FedRAMP tenant and enclave sensors | Places and runs OT sensors |
| Situational awareness | Enterprise, board, external | Programme and contracting officers | Site and operations leadership |
| Training | One coherent programme | Executes it plus clearance-specific training | Executes it plus OT safety training |
| Reports to | SOC Director → CISO | SOC Director (dotted line to Government BU president) | SOC Director (dotted line to Construction COO) |

## Functions and people

| Function | Global | Gov | OT | Total |
|---|---|---|---|---|
| Leadership | 8 | 2 | 1 | 11 |
| Governance, metrics, training, comms, liaison | 7 | 2 | 1 | 10 |
| Triage | 26 | 10 | 7 | 43 |
| Incident response (T2–T3) | 18 | 6 | 4 | 28 |
| Major incident management | 4 | 1 | — | 5 |
| Forensics and malware | 7 | 2 | — | 9 |
| CTI | 8 | 3 | 1 | 12 |
| Threat hunting | 7 | 2 | — | 9 |
| Detection engineering and data science | 13 | 2 | 2 | 17 |
| Offensive and assurance | 11 | 1 | 1 | 13 |
| Insider threat | 5 | — | — | 5 |
| Deception | 2 | — | — | 2 |
| Vulnerability and exposure management | 13 | 2 | 1 | 16 |
| Platform engineering | 21 | 4 | 3 | 28 |
| OT engineering and site support | — | — | 7 | 7 |
| **Total** | **150** | **37** | **28** | **215** |

Band mix target is as for Model A (see [roles and levels](04-roles-and-levels.md)). Government SOC triage runs 2 seats 24x7, about 10 FTE (MITRE §3.6). OT SOC triage runs 1 to 2 seats 12x7. Overnight, the OT SOC is on call and the Global SOC watches OT alerts on a shared console.

## Locations

| SOC | Sites | Hours |
|---|---|---|
| Global | US primary, EMEA hub, APAC hub | Follow-the-sun 24x7 |
| Government | US secure facility (separate room or building), continuity at the US secondary site | 24x7 |
| OT/Construction | US hub plus forward analysts at the largest sites and regional construction offices | 12x7, on-call overnight |

## Technology deployment

- **Shared core:** one SIEM platform with separate tenants (commercial, GovCloud/FedRAMP, OT partition); one SOAR with tenant-scoped playbooks; one detection-as-code repository with per-SOC folders and shared CI.
- The **Government tenant** is a separate identity realm. Access is limited to US persons. Summaries go up to the Global SOC through an approved cross-domain process; raw CUI does not.
- The **OT partition** gets passive sensors per site. Data flows one way out of the OT network through a data diode or one-way gateway where the risk justifies it (MITRE §7.7).
- Licensing and architecture are owned by the Global SOC (MITRE Table 3).

## Assessment

| Strengths | Weaknesses |
|---|---|
| Matches the regulatory boundary (ITAR, CUI, DFARS) to an organisational boundary; easier to evidence for CMMC | ~15 FTE more than Model A |
| OT handled by people who know OT safety and operations (MITRE §3.1.5) | Three SOC leads to align; needs strong governance |
| Shared specialist cadre avoids duplicating scarce skills (MITRE §3.1.4) | Data-sharing friction across the government boundary |
| Scales: new acquisitions become new subordinate SOCs | Risk of the parent drifting "into the weeds" (MITRE §3.3.5) |

**Choose B if:** government and OT work are material, ring-fenced, and growing, and the organisation wants one authority with local depth.

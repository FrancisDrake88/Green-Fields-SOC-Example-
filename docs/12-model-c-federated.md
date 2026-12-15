---
title: "Model C: Federated"
nav_order: 12
---

# Model C: coordinating SOC with federated BU SOCs

**Basis:** MITRE §3.3.6 (Unique Value for Coordinating SOCs), §3.3.7 (data flows), §3.3.8 (Federated SOCs).
**Summary:** Four business-line SOCs each deliver the core SOC services for their own constituency, under their BU's management. A small **Coordinating SOC** under the CISO keeps enterprise situational awareness, coordinates cross-BU incidents, sets standards, negotiates enterprise licences and runs scarce shared services. It does not direct day-to-day operations of the BU SOCs (MITRE Table 2).

## Structure

```
                                 CISO
                                   |
                           Coordinating SOC
          (SA, incident coordination, standards, strategic CTI, red team, licensing)
                                   |   (governance, not line management)
     +----------------+------------+-----------+----------------+
     |                |                        |                |
Corporate & R&D   Government SOC         Construction SOC    Training SOC
SOC (24x7)        (US persons, 24x7)     (IT + OT, 24x7)     (12x5 + on-call)
 BU CIO line       Gov BU line            Construction BU     Training BU
```

## Division of roles

| Responsibility | Coordinating SOC | BU SOCs |
|---|---|---|
| Monitoring and triage | Enterprise-wide services (email, identity, internet edge) only | Own constituency |
| Incident response | Cross-BU major incidents; regulatory fact packs | Own constituency |
| CTI | Strategic; sharing hub; ISAC membership | Tactical |
| Hunting | Enterprise-wide hunts across BU data, where access allows | Own constituency |
| Red team and malware | Central cadre, booked by BUs | — |
| Detection standards | Detection library; ATT&CK coverage reporting | Build and run their own content |
| Tools | Enterprise licensing; minimum standards; shared asset inventory (MITRE §3.3.8) | Run their own instances |
| Governance | Deconfliction rules; monthly forum (MITRE §3.3.8) | Comply |

## Functions and people

| Function | Coord | Corp & R&D | Gov | Constr | Training | Total |
|---|---|---|---|---|---|---|
| Leadership and governance | 8 | 4 | 3 | 3 | 2 | 20 |
| Triage | 5 | 24 | 10 | 12 | 6 | 57 |
| Incident response and major incidents | 6 | 14 | 7 | 6 | 4 | 37 |
| Forensics and malware | 5 | 2 | 2 | — | — | 9 |
| CTI and hunting | 6 | 6 | 4 | 3 | 1 | 20 |
| Detection engineering | 2 | 7 | 3 | 3 | 2 | 17 |
| Offensive and assurance | 8 | — | 2 | 1 | — | 11 |
| Insider threat and deception | 2 | 3 | 2 | — | — | 7 |
| Vulnerability management | — | 7 | 3 | 4 | 3 | 17 |
| Platform engineering | 3 | 9 | 5 | 6 | 4 | 27 |
| OT engineering | — | — | — | 8 | — | 8 |
| **Total** | **45** | **76** | **41** | **46** | **22** | **230** |

The extra headcount against Models A and B comes from triage minimums: each 24x7 SOC needs about 10 FTE whatever its load (MITRE §3.6). Platform teams are also duplicated.

## Locations

Each BU SOC sits with its BU: Corporate & R&D at HQ with an EMEA/APAC overlay; Government at a US secure facility; Construction at the regional operations HQ; Training at a training campus. The Coordinating SOC sits at HQ.

## Technology deployment

- Each BU SOC runs its own SIEM/SOAR instance (or tenant). The Coordinating SOC sets minimum standards and a shared schema, and gets summary and federated-search access (MITRE §3.3.7, Figure 10).
- One shared asset inventory is mandatory, so every asset has exactly one owning SOC (MITRE §3.3.8).
- Highest licence and integration cost; possible tool divergence.

## Assessment

| Strengths | Weaknesses |
|---|---|
| Closest to BU mission and context (MITRE §3.1.1) | Highest headcount and tooling cost |
| BU accountability; fits divestment or acquisition | Weak authority in cross-BU incidents; risk of conflict (MITRE §3.3.1, §3.3.8) |
| Regulatory boundary built in | Inconsistent maturity across BUs |
| | Scarce skills spread thin; retention harder in small SOCs |

**Choose C if:** the BUs are separate legal entities with separate IT, are likely to be divested, or contracts require organisational independence.

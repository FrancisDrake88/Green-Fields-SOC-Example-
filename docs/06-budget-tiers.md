---
title: Budget tiers
nav_order: 7
---

# Budget tiers: poor, sufficient, platinum

Every model is costed at three tiers. The figures are **steady-state annual run cost**. Capital build (ops floors, initial deployment and data migration; no SCIF construction since 50 SCIFs exist) is excluded: allow roughly 30 to 50% of one year's run cost over the first two years (estimate).

## What each tier buys

| Area | Poor | Sufficient | Platinum |
|---|---|---|---|
| Intent | Meets legal and contract minimums; accepts detection gaps | Target design: MITRE Table 1 at the maturity set in [capabilities](03-capabilities.md) | Advanced across Table 1; redundancy everywhere |
| 24x7 watch | Minimum 2 seats per pool (MITRE §3.6); heavy reliance on SOAR | 3–4 seats enterprise; 2 per Government pool; 3 OT | Extra seats; dedicated OT seats per region |
| Telemetry | ~25 TB/day; crown jewels, identity, EDR, edge | ~40 TB/day; broad coverage | ~60 TB/day; full coverage |
| Shadow IT/OT discovery | Passive and EASM only | Active programme with BU attestations | Continuous, with automated quarantine of unknown assets |
| CTI and hunting | Consumes feeds; ad hoc hunts | Own PIRs; hunt programme | Dedicated adversary-tracking cells; classified CTI |
| Offensive | Annual third-party-style pen tests run in-house | Red + purple team; BAS | Full-time adversary emulation per BU; OT red team |
| Deception, data science | None | Targeted | Enterprise-wide |
| Classified monitoring (50 existing SCIFs) | SOC classified ops centre in 1 DC-cluster SCIF; other SCIFs rely on local ISSO audit review sent to the SOC weekly | SOC presence in 2 SCIFs (DC cluster + Texas); classified WAN collection from all SCIFs where approved; cleared forward analysts per cluster | 3 SOC SCIFs (adds West Coast); near-real-time collection from all SCIFs; SAP-dedicated cell |
| OT sites monitored | ~50 major | ~100 major + ~100 BMS | All, with redundant links to isolated sites |
| BU security partners | 1 BISO per BU; reviews of major projects only | BISO per BU + project security engineers in every major project | Embedded engineer per large programme |
| Accreditation (ATO/ATC) | Government ATOs first; internal ATC backlog accepted | All ATOs and ATCs on cycle | Continuous ATO with automated evidence |
| GRC, IAM ops, network security ops | Compliance minimum; manual access reviews | Automated IGA, PAM everywhere; policy-as-code firewalls | Continuous control monitoring |
| Risk accepted | Slow detection of advanced actors; OT blind spots; key-person risk | Residual OT and shadow-IT gaps | Lowest |
| CMMC / DCSA fit | Pass is achievable but fragile; ISSO coverage thin across 50 SCIFs | Comfortable | Comfortable, with margin |

<!-- BEGIN:tiers -->
## Summary (run cost, USD millions per year, steady state)

| Model | Poor FTE | Poor $M/yr | Sufficient FTE | Sufficient $M/yr | Platinum FTE | Platinum $M/yr |
|---|---|---|---|---|---|---|
| A: Centralised, US multi-site | 439 | 134 | 634 | 221 | 851 | 333 |
| B: Hierarchical hub and spoke | 444 | 138 | 645 | 228 | 869 | 345 |
| C: Coordinating + federated BU SOCs | 480 | 154 | 691 | 253 | 929 | 382 |

## Breakdown by model and tier

| Model | Tier | FTE | Cleared | People | Training | Technology | Facilities and SCIF | Total |
|---|---|---|---|---|---|---|---|---|
| A | Poor | 439 | 97 | 86 | 2.6 | 43 | 2.4 | **134** |
| A | Sufficient | 634 | 138 | 142 | 7.6 | 68 | 3.6 | **221** |
| A | Platinum | 851 | 182 | 215 | 15.3 | 98 | 5.1 | **333** |
| B | Poor | 444 | 103 | 87 | 2.7 | 45 | 3.0 | **138** |
| B | Sufficient | 645 | 149 | 145 | 7.7 | 71 | 4.4 | **228** |
| B | Platinum | 869 | 198 | 221 | 15.6 | 103 | 6.2 | **345** |
| C | Poor | 480 | 103 | 94 | 2.9 | 54 | 4.2 | **154** |
| C | Sufficient | 691 | 149 | 154 | 8.3 | 84 | 6.0 | **253** |
| C | Platinum | 929 | 198 | 235 | 16.7 | 122 | 8.4 | **382** |

## Key parameters

| Parameter | Poor | Sufficient | Platinum | Basis |
|---|---|---|---|---|
| Loaded cost per FTE | $185,000 | $210,000 | $235,000 | BLS median $129,180 (May 2025), seniority and metro uplift, x1.35 overhead |
| Cleared-staff premium | 25% | 30% | 35% | Estimate; rises with TS/SCI share |
| SCIFs | 1 | 2 | 3 | $0.6M/yr each, amortised |
| Data platform (SIEM/lake) ($M/yr) | 3.8 | 6.0 | 9.0 | See comment in script |
| EDR/XDR (400k endpoints+servers) ($M/yr) | 18.0 | 22.0 | 28.0 | See comment in script |
| NDR + OT monitoring ($M/yr) | 4.0 | 10.0 | 16.0 | See comment in script |
| IAM, GRC and network security management tooling ($M/yr) | 5.0 | 8.0 | 12.0 | See comment in script |
| Outsourced CTI: Mandiant intelligence subscription + analyst services (estimate, not a quote) ($M/yr) | 2.0 | 3.5 | 5.0 | See comment in script |
| Classified enclave monitoring tooling (~150 systems in 50 SCIFs) ($M/yr) | 2.0 | 4.0 | 6.0 | See comment in script |
| Other tooling (SOAR, TIP, CNAPP, ITDR, VM, EASM, BAS, UEBA, deception) ($M/yr) | 8.0 | 14.0 | 22.0 | See comment in script |
| Tech multiplier by model | A 1.00 | B 1.05 | C 1.25 | Extra instances and tenants |
<!-- END:tiers -->

Change the parameters in `model/soc_model.py` and re-run `python3 model/soc_model.py` to update every page.

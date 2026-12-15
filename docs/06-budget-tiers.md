---
title: Budget tiers
nav_order: 7
---

# Budget tiers: poor, sufficient, platinum

Every model is costed at three tiers. The figures are **steady-state annual run cost**. Capital build (SCIF construction, ops floors, initial deployment and data migration) is excluded: allow roughly 30 to 50% of one year's run cost over the first two years (estimate).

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
| Classified level | Secret, 1 closed area or SCIF (NoVA) | TS, then TS/SCI; 2 SCIFs (NoVA, Texas) | TS/SCI + SAP-ready; 3 SCIFs (adds West Coast) |
| OT sites monitored | ~50 major | ~100 major + ~100 BMS | All, with redundant links to isolated sites |
| GRC, IAM ops, network security ops | Compliance minimum; manual access reviews | Automated IGA, PAM everywhere; policy-as-code firewalls | Continuous control monitoring |
| Risk accepted | Slow detection of advanced actors; OT blind spots; key-person risk | Residual OT and shadow-IT gaps | Lowest |
| CMMC / DCSA fit | Pass is achievable but fragile | Comfortable | Comfortable, with margin |

<!-- BEGIN:tiers -->
## Summary (run cost, USD millions per year, steady state)

| Model | Poor FTE | Poor $M/yr | Sufficient FTE | Sufficient $M/yr | Platinum FTE | Platinum $M/yr |
|---|---|---|---|---|---|---|
| A: Centralised, US multi-site | 369 | 114 | 524 | 185 | 704 | 280 |
| B: Hierarchical hub and spoke | 375 | 118 | 537 | 192 | 724 | 292 |
| C: Coordinating + federated BU SOCs | 411 | 134 | 582 | 215 | 783 | 326 |

## Breakdown by model and tier

| Model | Tier | FTE | Cleared | People | Training | Technology | Facilities and SCIF | Total |
|---|---|---|---|---|---|---|---|---|
| A | Poor | 369 | 62 | 70 | 2.2 | 39 | 3.0 | **114** |
| A | Sufficient | 524 | 85 | 114 | 6.3 | 60 | 4.8 | **185** |
| A | Platinum | 704 | 115 | 174 | 12.7 | 87 | 6.9 | **280** |
| B | Poor | 375 | 68 | 71 | 2.2 | 41 | 3.6 | **118** |
| B | Sufficient | 537 | 97 | 117 | 6.4 | 63 | 5.6 | **192** |
| B | Platinum | 724 | 132 | 179 | 13.0 | 91 | 8.0 | **292** |
| C | Poor | 411 | 68 | 78 | 2.5 | 48 | 4.8 | **134** |
| C | Sufficient | 582 | 97 | 126 | 7.0 | 75 | 7.2 | **215** |
| C | Platinum | 783 | 132 | 193 | 14.1 | 109 | 10.2 | **326** |

## Key parameters

| Parameter | Poor | Sufficient | Platinum | Basis |
|---|---|---|---|---|
| Loaded cost per FTE | $185,000 | $210,000 | $235,000 | BLS median $129,180 (May 2025), seniority and metro uplift, x1.35 overhead |
| Cleared-staff premium | 15% | 20% | 30% | Estimate; rises with TS/SCI share |
| SCIFs | 1 | 2 | 3 | $1.2M/yr each, amortised |
| Data platform (SIEM/lake) ($M/yr) | 3.8 | 6.0 | 9.0 | See comment in script |
| EDR/XDR (400k endpoints+servers) ($M/yr) | 18.0 | 22.0 | 28.0 | See comment in script |
| NDR + OT monitoring ($M/yr) | 4.0 | 10.0 | 16.0 | See comment in script |
| IAM, GRC and network security management tooling ($M/yr) | 5.0 | 8.0 | 12.0 | See comment in script |
| Other tooling (SOAR, TIP, CNAPP, ITDR, VM, EASM, BAS, UEBA, deception) ($M/yr) | 8.0 | 14.0 | 22.0 | See comment in script |
| Tech multiplier by model | A 1.00 | B 1.05 | C 1.25 | Extra instances and tenants |
<!-- END:tiers -->

Change the parameters in `model/soc_model.py` and re-run `python3 model/soc_model.py` to update every page.

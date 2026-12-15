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
| BU security partners | 1 BISO per BU; reviews of major projects only | BISO per BU + project security engineers in every major project | Embedded engineer per large programme |
| GRC, IAM ops, network security ops | Compliance minimum; manual access reviews | Automated IGA, PAM everywhere; policy-as-code firewalls | Continuous control monitoring |
| Risk accepted | Slow detection of advanced actors; OT blind spots; key-person risk | Residual OT and shadow-IT gaps | Lowest |
| CMMC / DCSA fit | Pass is achievable but fragile | Comfortable | Comfortable, with margin |

<!-- BEGIN:tiers -->
## Summary (run cost, USD millions per year, steady state)

| Model | Poor FTE | Poor $M/yr | Sufficient FTE | Sufficient $M/yr | Platinum FTE | Platinum $M/yr |
|---|---|---|---|---|---|---|
| A: Centralised, US multi-site | 400 | 120 | 578 | 197 | 781 | 300 |
| B: Hierarchical hub and spoke | 405 | 124 | 589 | 204 | 799 | 312 |
| C: Coordinating + federated BU SOCs | 441 | 140 | 636 | 228 | 861 | 347 |

## Breakdown by model and tier

| Model | Tier | FTE | Cleared | People | Training | Technology | Facilities and SCIF | Total |
|---|---|---|---|---|---|---|---|---|
| A | Poor | 400 | 66 | 76 | 2.4 | 39 | 3.0 | **120** |
| A | Sufficient | 578 | 93 | 125 | 6.9 | 60 | 4.8 | **197** |
| A | Platinum | 781 | 126 | 192 | 14.1 | 87 | 6.9 | **300** |
| B | Poor | 405 | 72 | 77 | 2.4 | 41 | 3.6 | **124** |
| B | Sufficient | 589 | 104 | 128 | 7.1 | 63 | 5.6 | **204** |
| B | Platinum | 799 | 142 | 198 | 14.4 | 91 | 8.0 | **312** |
| C | Poor | 441 | 72 | 84 | 2.6 | 48 | 4.8 | **140** |
| C | Sufficient | 636 | 104 | 138 | 7.6 | 75 | 7.2 | **228** |
| C | Platinum | 861 | 142 | 212 | 15.5 | 109 | 10.2 | **347** |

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

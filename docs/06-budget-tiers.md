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
| Telemetry | ~25 TB/day; crown jewels, identity, EDR, edge; OT at ~100 priority sites | ~40 TB/day; broad coverage; OT at ~300 sites | ~60 TB/day; full coverage; OT at 500+ sites |
| Shadow IT/OT discovery | Passive and EASM only | Active programme with BU attestations | Continuous, with automated quarantine of unknown assets |
| CTI and hunting | Consumes feeds; ad hoc hunts | Own PIRs; hunt programme | Dedicated adversary-tracking cells; classified CTI |
| Offensive | Annual third-party-style pen tests run in-house | Red + purple team; BAS | Full-time adversary emulation per BU; OT red team |
| Deception, data science | None | Targeted | Enterprise-wide |
| SCIFs | 1 (NoVA) | 2 (NoVA, Texas) | 3 (adds West Coast) |
| Risk accepted | Slow detection of advanced actors; OT blind spots; key-person risk | Residual OT and shadow-IT gaps | Lowest |
| CMMC / DCSA fit | Pass is achievable but fragile | Comfortable | Comfortable, with margin |

<!-- BEGIN:tiers -->
## Summary (run cost, USD millions per year, steady state)

| Model | Poor FTE | Poor $M/yr | Sufficient FTE | Sufficient $M/yr | Platinum FTE | Platinum $M/yr |
|---|---|---|---|---|---|---|
| A: Centralised, US multi-site | 271 | 89 | 392 | 145 | 536 | 220 |
| B: Hierarchical hub and spoke | 276 | 93 | 405 | 152 | 557 | 231 |
| C: Coordinating + federated BU SOCs | 312 | 107 | 450 | 174 | 616 | 263 |

## Breakdown by model and tier

| Model | Tier | FTE | Cleared | People | Training | Technology | Facilities and SCIF | Total |
|---|---|---|---|---|---|---|---|---|
| A | Poor | 271 | 50 | 52 | 1.6 | 33 | 2.8 | **89** |
| A | Sufficient | 392 | 68 | 85 | 4.7 | 51 | 4.4 | **145** |
| A | Platinum | 536 | 93 | 130 | 9.6 | 74 | 6.3 | **220** |
| B | Poor | 276 | 56 | 53 | 1.7 | 34 | 3.4 | **93** |
| B | Sufficient | 405 | 80 | 88 | 4.9 | 54 | 5.2 | **152** |
| B | Platinum | 557 | 110 | 136 | 10.0 | 78 | 7.4 | **231** |
| C | Poor | 312 | 56 | 60 | 1.9 | 41 | 4.6 | **107** |
| C | Sufficient | 450 | 80 | 98 | 5.4 | 64 | 6.8 | **174** |
| C | Platinum | 616 | 110 | 150 | 11.1 | 92 | 9.6 | **263** |

## Key parameters

| Parameter | Poor | Sufficient | Platinum | Basis |
|---|---|---|---|---|
| Loaded cost per FTE | $185,000 | $210,000 | $235,000 | BLS median $129,180 (May 2025), seniority and metro uplift, x1.35 overhead |
| Cleared-staff premium | 20% | 20% | 20% | Estimate |
| SCIFs | 1 | 2 | 3 | $1.0M/yr each, amortised |
| Data platform (SIEM/lake) ($M/yr) | 3.8 | 6.0 | 9.0 | See comment in script |
| EDR/XDR (400k endpoints+servers) ($M/yr) | 18.0 | 22.0 | 28.0 | See comment in script |
| NDR + OT monitoring ($M/yr) | 3.0 | 9.0 | 15.0 | See comment in script |
| Other tooling (SOAR, TIP, CNAPP, ITDR, VM, EASM, BAS, UEBA, deception) ($M/yr) | 8.0 | 14.0 | 22.0 | See comment in script |
| Tech multiplier by model | A 1.00 | B 1.05 | C 1.25 | Extra instances and tenants |
<!-- END:tiers -->

Change the parameters in `model/soc_model.py` and re-run `python3 model/soc_model.py` to update every page.

---
title: Open questions
nav_order: 30
---

# Open questions

## Answered (v0.2, 15 Dec 2026)

| # | Question | Answer |
|---|---|---|
| O1 | Scale | 350k+ endpoints, 50k+ servers, 20k+ cloud accounts |
| O2 | Shared or separate IT | All shared; unknown shadow IT and OT |
| G1/G3 | Government work | DoD and civilian; classified on some projects and BUs |
| G4 | ITAR outside Government BU | Yes |
| T1/T2 | OT | Large: BMS on every site, fuel and more; many unknowns |
| O3/P2 | Staff locations | 80% US, roughly even across West Coast, Texas, Florida, Washington, Northeast |
| O5 | SOC scope | All cyber security functions |
| P1 | Budget | Cost at poor / sufficient / platinum |

| Q1 | Washington | DC/NoVA |
| Q3 | GRC, IAM admin, firewall ops in scope | Yes |
| Q4 | Classification | Top-level US government work is the aspiration (path to TS/SCI, SAP) |
| Q5 | OT sites | 50–100 major + ~100 BMS-only; some isolated with power and water treatment |

## Estimated (Andrew, 15 Dec: "throw numbers at it")

These are sized to the enterprise and treated as working assumptions. Correct any that are wrong. Future quantitative gaps are filled the same way and logged here.

| # | Question | Estimate | Reasoning | Model effect |
|---|---|---|---|---|
| Q2 | Where are the other 20% of staff? | ~20k: UK/EU 10%, Middle East 4% (construction), India/APAC 6% | Typical footprint for US engineering, construction and government contractors | 4 forward responders (UK, Gulf, APAC) within Global IR; GDPR and local monitoring law |
| Q6 | US-listed? | Yes | Size and federal contracting profile | SEC 8-K Item 1.05 process |
| Q7 | Contractor-operated federal systems? | ~15 systems, NIST 800-53 Moderate, agency ATOs | Civilian agency work at this scale usually includes some hosted systems | Covered by Government GRC (10 FTE) |
| Q8 | Preferred tier | Sufficient | Matches the risk profile (CUI, classified, OT) | Base case |
| Q9 | Facility clearance and TS/SCI sponsor | Secret FCL held; a few TS programmes worked at customer sites; no TS/SCI sponsor yet, one expected within 24 months | "Classified on some projects" today, TS/SCI as an aspiration | Classified phases 1–2 in plan; phase 3 gated |
| Q10 | Isolated sites and backhaul | 75 major OT sites, of which 15 isolated: 10 on LEO satellite, 5 cellular-only; 3 effectively air-gapped (manual collection monthly) | ~20% of major sites remote; LEO satellite now standard for remote sites | Store-and-forward pattern; ~$0.5M/yr backhaul inside OT tooling line |
| Q11 | Public water or grid-connected generation? | No community water systems; generation islanded (not part of the bulk electric system) | Site systems serve the site only | AWIA §2013 and NERC CIP not applicable; follow IEC 62443 / SP 800-82r3 |
| Q12 | IAM and firewall staff to transfer in | IT today holds ~25 IAM and ~20 network-security staff; ~60% transfer (21 IAM, 15 network) | Typical IT security admin ratio at 100k users | External hiring falls by ~36 FTE; run cost unchanged |

## Decisions only Andrew can make

| # | Decision | Default until told otherwise |
|---|---|---|
| D1 | Scorecard weights | **Answered: no A vs B choice.** Criteria are kept only as an explanatory profile ([how they differ](20-comparison.md)) |
| D2 | Model choice | **Answered: both A and B in full at all three tiers; C rejected** |
| D3 | BU security partner reading | **Answered: yes, plus the accreditation function** ([accreditation](13-accreditation.md)) |

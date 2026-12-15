---
title: Open questions
nav_order: 30
---

# Open questions

Answer inline or by issue. Each answer replaces an assumption, and the affected pages are listed against it.

## Scope and organisation

| # | Question | Current guess | Affects |
|---|---|---|---|
| O1 | Employees, managed endpoints, servers and cloud accounts? | 110k / 150k / 8k / 2k | Sizing, all models |
| O2 | Are the four BUs on shared corporate IT, or separate IT estates and legal entities? | Shared corporate IT | Model choice |
| O3 | Headcount split by BU and by region (US / EMEA / APAC / other)? | 65% US, 35% non-US | Locations, follow-the-sun |
| O4 | Where does the SOC report: CISO, CIO, or a CSO with physical security as well? | CISO | Authority (MITRE S2) |
| O5 | Inside the SOC or outside: vulnerability management, pen testing, insider threat, IAM operations, firewall operations? | VM, pen test, insider threat in; IAM and firewalls out | Functions, headcount |

## Government

| # | Question | Current guess | Affects |
|---|---|---|---|
| G1 | Which contract types: DoD (CUI), civilian agencies (FedRAMP/FISMA), DOE, other? | DoD CUI | Regulatory table |
| G2 | Required CMMC level(s), and current certification status? | Level 2, not yet certified | Phasing |
| G3 | Any classified programmes? Does the SOC have any role in them, or does a separate ISSM team run them? | Yes; separate ISSM | Government SOC scope |
| G4 | Is ITAR or EAR technical data present outside the government BU, e.g. R&D? | Yes, in R&D | US-persons scope |
| G5 | Any contract requirement for an organisationally separate SOC? | No | Model C weight |

## OT and construction

| # | Question | Current guess | Affects |
|---|---|---|---|
| T1 | Number of active construction sites and permanent OT sites? | 30–80 | OT sizing |
| T2 | OT in scope: site control systems, BMS, lab rigs, client-owned systems? | Own systems only | Scope, liability |
| T3 | Is any work for critical-infrastructure clients that would bring CIRCIA into play? | Possibly | Reporting |

## Operating parameters

| # | Question | Current guess | Affects |
|---|---|---|---|
| P1 | Budget envelope (opex and capex) and fully loaded cost per FTE by region? | Not set | Cost comparison |
| P2 | Hiring constraints: US-only roles, offshore allowed, union or works-council rules in the EU? | Offshore allowed except government work | Locations |
| P3 | Existing tooling contracts to keep (EDR, SIEM, cloud)? | None | Technology |
| P4 | Target date for initial operating capability? | 12 months | Phasing |
| P5 | Any IR retainer or insurer conditions? | Insurer requires a retainer | Suppliers |

## Decision weighting

| # | Question | Current guess | Affects |
|---|---|---|---|
| D1 | Confirm the scorecard weights in [comparison](20-comparison.md) | As shown | Recommendation |
| D2 | Appetite for follow-the-sun versus US-only 24x7? | Follow-the-sun | Locations, cost |

---
title: Assumptions and drivers
nav_order: 2
---

# Assumptions and drivers

v0.3 (15 Dec 2026): updated with Andrew's second set of answers. "Confirmed" means stated by Andrew. "Assumed" is still a guess and is tracked in [open questions](08-open-questions.md).

## Organisation

| # | Item | Status | Value | Design impact |
|---|---|---|---|---|
| A1 | Scale | Confirmed | **350k+ endpoints, 50k+ servers, 20k+ cloud accounts**; 100k+ employees | Ingest roughly 30 to 60 TB/day; ~400 FTE at the sufficient tier |
| A2 | IT estate | Confirmed | **All corporate IT shared** across BUs; **unknown shadow IT and OT** | Favours central models; asset discovery is a Day-1 capability |
| A3 | Government work | Confirmed | **DoD and civilian agencies; classified work** on some projects in several BUs | Cleared staff, SCIF(s), two watch pools in the Government unit |
| A4 | Export control | Confirmed | **ITAR data present across BUs**, not only in Government | US-persons-only SOC for most scope; offshore hubs dropped |
| A5 | OT | Confirmed | **50–100 major OT sites + ~100 BMS-only sites**; some isolated with their own power and water treatment | Dedicated OT unit; disconnected-monitoring pattern ([design](09-government-and-ot.md)) |
| A6 | Staff locations | Confirmed | **80% US**, split roughly evenly across West Coast, Texas, Florida, Washington and Northeast | US multi-site SOC |
| A6a | "Washington" | Confirmed | Washington, DC / Northern Virginia | Government SOC and primary SCIF in NoVA |
| A6b | Remaining 20% | Assumed | Outside the US, location unknown | Forward IR presence only |
| A7 | Scope | Confirmed | **All cyber security functions** in the SOC, i.e. all of MITRE Table 1 including VM, pen test and insider threat | Full function set |
| A7a | GRC, IAM administration, firewall rule operations | Confirmed | **Inside** the organisation (about +100 FTE at the sufficient tier) | Separation of duties needed (see [roles](04-roles-and-levels.md)) |
| A10 | Classification | Confirmed | **50 existing SCIFs across the full profile** (collateral Secret/TS, TS/SCI, SAP), **clustered around DC**. Estimated split: ~30 DC/NoVA/MD, 6 Texas, 5 West Coast, 4 Florida, 3 Northeast, 2 other; ~150 classified systems (~3 per SCIF) | No SCIF builds; large cleared Government unit; classified monitoring federated across SCIFs ([design](09-government-and-ot.md)) |
| A11 | Engineering and BU partnering | Confirmed scope; reading assumed | The organisation builds and runs its own SOC environment, deploys sensors and EDR, and runs ingestion pipelines. "Steward projects of a non-cyber nature from the BUs" is read as **embedded BU security partners (BISO pattern) and project security engineers** who give security-by-design and assurance on BU-led IT, OT, construction and R&D projects | +~50 FTE at the sufficient tier |
| A12 | Estimated parameters | Estimated | Non-US footprint, FCL, isolated sites, transfers and more: see the [estimates table](08-open-questions.md) | Logged per item |
| A13 | Accreditation | Confirmed | Internal ATO/ATC sign-off (RMF); package preparation for government AOs | ~25 FTE ([accreditation](13-accreditation.md)) |
| A14 | Options | Confirmed | Develop A and B; C rejected | [Comparison](20-comparison.md) |
| A15 | CTI sourcing | Confirmed | **CTI collection and finished intelligence outsourced to Mandiant.** Internal CTI (PIRs, contextualisation, fusion with internal telemetry, sharing) and threat hunting stay in-house | Internal CTI ~40% smaller; hunting +2; ~$3.5M/yr subscription (estimate) |
| A16 | Attack surface reduction | Confirmed (Andrew, 15 Dec: "roll LASR in") | Standing LASR programme in the exposure function; workshops ~60/yr; post-incident re-walks; Full-tier project gate | +~10 FTE at sufficient tier (estimate); [ASR](40-attack-surface-reduction.md) |
| A17 | OT continuity | Confirmed (Andrew, 16 Dec: "roll CI Fortify in") | ASD CI Fortify used as good practice: 3-month isolation and rapid rebuild for ~25 vital sites (estimate); no SOCI-registered Australian assets (estimate, confirm with Legal) | +6 FTE, ~$1.4M/yr kit ([OT continuity](41-ot-continuity-ci-fortify.md)) |
| A8 | Budget | Confirmed | Cost each model at **poor / sufficient / platinum** tiers | [Budget tiers](06-budget-tiers.md) |
| A9 | US-listed public company | Assumed | SEC 8-K Item 1.05 applies | Disclosure process |

## Regulatory drivers (verify with Legal)

| Driver | Requirement relevant to the SOC | Source |
|---|---|---|
| CMMC 2.0 Level 2 | NIST SP 800-171 r2 incident response (3.6) and monitoring (3.14). C3PAO certification is required in new DoD contracts from Phase 2, 10 Nov 2026. | 32 CFR Part 170; DFARS 252.204-7021 |
| DFARS 252.204-7012 | Report cyber incidents affecting covered defense information to DoD within **72 hours**; keep images for 90 days; submit malware to DC3 | DFARS 252.204-7012(c)–(e) |
| NISPOM | Cleared contractor obligations: insider threat programme, reporting to DCSA, classified information system authorisation under the DCSA process | 32 CFR Part 117 |
| Civilian agency contracts | Agency-specific clauses. For contractor-operated federal systems: NIST SP 800-53 controls, an agency ATO, and incident reporting on agency timelines | FISMA; contract clauses |
| ICD 705 / ICD 503 / JSIG | SCIF accreditation upkeep; IC system authorisation; SAP systems | ODNI; DoD |
| NIST SP 800-82r3, ISA/IEC 62443 | OT security practice for power, water and BMS | NIST; ISA |
| SDWA §1433 (AWIA 2018) | Risk and resilience assessment if a site is a community water system (likely not; confirm) | 42 U.S.C. 300i-2 |
| ITAR | Only US persons may access export-controlled technical data | 22 CFR 120–130 |
| SEC | Form 8-K Item 1.05 within 4 business days of a materiality determination; 10-K Item 1C | 17 CFR 229.106; Release 33-11216 |
| ASD CI Fortify; CISA/ASD/FBI isolation advice | Good practice (not mandatory in the US): isolate vital OT for 3 months, rebuild from offline backups | ASD, Oct 2025; joint advice 2026 |
| SOCI Act (Australia) | Only if an Australian BU is the responsible entity for a CI asset: 12 h / 72 h reports to ASD's ACSC; risk management programme. Defence industry assets excluded from mandatory reporting | Security of Critical Infrastructure Act 2018 |
| CIRCIA | 72-hour incident and 24-hour ransom-payment reporting for covered entities; final rule pending | 6 U.S.C. 681b |
| FedRAMP | Cloud services holding CUI need FedRAMP Moderate or an equivalent authorisation | DFARS 7012(b)(2)(ii)(D) |

## What v0.5 changed (50 existing SCIFs)

1. **No SCIF construction.** The SOC occupies space in existing DC-area SCIFs; SCIF cost falls to $0.6M/yr each for allocation and upkeep.
2. **The Government unit grows to ~140–150 FTE** at the sufficient tier: ~150 classified systems need more ISSM/ISSO (25), accreditation (20), classified watch (25) and cleared IR (16).
3. **Cleared premium is now 25–35%** because the workforce is TS/SCI-heavy.

## What the v0.3 answers changed

0. **Security Engineering split into three teams** (SOC platform; sensor and EDR deployment; data ingestion and pipelines), plus **BU security partners** embedded in BU projects.
1. **Scope now includes GRC, IAM operations and network security operations:** about +100 FTE and +$8M/yr tooling at the sufficient tier. The organisation is now a cyber security operations function with the SOC at its core.
2. ~~Classified path to TS/SCI and SAP in four gated phases.~~ Superseded in v0.5: 50 SCIFs already exist.
3. **OT sized:** ~200 monitored sites; isolated utility sites need store-and-forward monitoring and trained local responders.

## What the v0.2 answers changed

1. **Size roughly doubled.** Sufficient-tier headcount is now about 390 to 450, up from 200 to 230.
2. **Offshore follow-the-sun is out.** ITAR across BUs means nearly all scope needs US persons. 24x7 runs from US sites in three time zones.
3. **The Government unit needs cleared staff and SCIF space** in every model. It runs two watch pools, unclassified/CUI and classified, because classified systems are monitored inside their accredited boundary (32 CFR 117).
4. **Discovery comes before detection.** Unknown shadow IT and OT make asset discovery (MITRE Table 1 C19) the first workstream.
5. **Shared IT weakens Model C.** Federating SOCs over one shared estate creates the asset-ownership ambiguity MITRE warns about (§3.3.8).

---
title: Chargeback option
nav_order: 38
---

# Chargeback for BU projects: option paper for the C-suite

## Decision sought

Whether to charge business units for the security work their projects create, and if so, how. This paper sets out four funding options and a rate card. The rates are generated from the cost model (`model/chargeback.py`) and are estimates.

## The principle

**Charge for demand that BUs control; fund centrally the protection that everyone gets.** Never charge for incidents, alerts or monitoring of the existing estate. Charging for those makes BUs less willing to report and more likely to hide assets, which is the behaviour the SOC most needs to avoid (MITRE §1, Strategy 1).

## Options

| | 1. Central funding | 2. Showback | 3. Hybrid: charge projects (suggested) | 4. Full chargeback |
|---|---|---|---|---|
| What BUs pay | Nothing | Nothing; they see a monthly bill of what they consumed | Fixed prices for project services and recurring charges for the scope projects add; the core SOC stays central | All SOC costs, allocated by drivers (endpoints, users, ingest, sites) |
| Share of SOC cost recovered | 0% | 0% | 7–13% by tier (see rate card) | 100% |
| Incentive effect | No price signal; demand is unmanaged | Visibility, with no pressure | BUs weigh security cost in project business cases; registration stays free | Strong price signal, but BUs may under-report assets or avoid the SOC |
| Admin overhead | None | Low | Moderate: fixed prices, project codes | High: metering, disputes, true-ups |
| Fit with government contracts | Simple: security cost sits in the indirect (overhead/G&A) pools | Simple | Needs alignment with the CAS Disclosure Statement (below) | Highest CAS and DCAA exposure |
| Main risk | Budget fights every year; project demand grows unchecked | Ignored after six months | BUs bypass the gate to save money, so gate 0 registration must be mandatory and Light tier free | Gaming the drivers; the SOC becomes a vendor, not a defender |

## Recommendation for discussion

Option 3, hybrid:
1. **Central:** 24x7 watch, IR, CTI, hunting, platform, GRC, IAM and network security operations for the existing estate. These are enterprise risk and regulatory baseline costs.
2. **Charged to the project:** security design and engineering, accreditation (ATO/ATC), pen tests, monitoring onboarding, OT site kits, and the recurring monitoring of scope the project adds.
3. **Free:** project registration and the Light tier, so there is no reason to skip the gate.
4. **Never charged:** LASR attack surface reduction workshops and verification ([ASR](40-attack-surface-reduction.md)).
5. **Showback** of all central costs to BUs quarterly, so they can see the full picture.

## Rate card

<!-- BEGIN:cb -->
### Labour rates

| Tier | Standard rate ($/h) | Cleared rate ($/h) | Basis |
|---|---|---|---|
| Poor | 139 | 173 | Loaded $185,000 × (1 + 20% overhead) ÷ 1600 h; cleared +25% |
| Sufficient | 158 | 205 | Loaded $210,000 × (1 + 20% overhead) ÷ 1600 h; cleared +30% |
| Platinum | 176 | 238 | Loaded $235,000 × (1 + 20% overhead) ÷ 1600 h; cleared +35% |

### Service catalogue (one-off prices)

| Service | Hours (std / cleared) | Poor | Sufficient | Platinum | Charging rule |
|---|---|---|---|---|---|
| Light-tier project (self-assessment + ATC) | 24 / 0 | $0 | $0 | $0 | Funded centrally (charged at $0) so BUs never skip registration |
| Standard-tier project (design review, build support, test, ATC) | 200 / 0 | $27,750 | $31,500 | $35,250 | Fixed price per project |
| Full-tier project, commercial (RMF, independent assessment, internal ATO) | 900 / 0 | $124,875 | $141,750 | $158,625 | Fixed price per project |
| Full-tier project, government CUI (agency or DoD ATO support) | 400 / 600 | $159,562 | $185,850 | $213,263 | Fixed price; see CAS note |
| Full-tier project, classified system (DCSA / IC / SAP ATO support) | 100 / 1000 | $187,312 | $220,500 | $255,563 | Fixed price; cleared staff; see CAS note |
| Penetration test, application or cloud (per test) | 120 / 0 | $16,650 | $18,900 | $21,150 | Per test |
| Penetration test, OT / site (per test) | 160 / 0 | $22,200 | $25,200 | $28,200 | Per test; includes safety review |
| Monitoring onboarding, known source type (per system) | 16 / 0 | $2,220 | $2,520 | $2,820 | One-off |
| Monitoring onboarding, new source type | 200 / 0 | $27,750 | $31,500 | $35,250 | One-off |
| New construction or OT site kit (sensors, install, ATC) | 160 / 0 | $67,200 | $70,200 | $73,200 | One-off; hardware passed through at cost |
| New BMS-only site kit | 40 / 0 | $14,550 | $15,300 | $16,050 | One-off; hardware passed through at cost |
| Additional security engineer embedded in a programme (per month) | 133 / 0 | $18,454 | $20,948 | $23,441 | Time and materials |

### Recurring charges (per year, for scope a project adds)

| Charge | Poor | Sufficient | Platinum |
|---|---|---|---|
| Monitoring of project-added log volume, per GB/day | $794 | $748 | $719 |
| OT site monitoring, major site | $25,000 | $25,000 | $25,000 |
| OT site monitoring, BMS-only site | $6,000 | $6,000 | $6,000 |

### Estimated annual recovery (one-off services, at the volumes below)

| Tier | Recovered $M/yr | Share of Model B run cost |
|---|---|---|
| Poor | 19.4 | 13% |
| Sufficient | 22.1 | 9% |
| Platinum | 24.7 | 7% |

Volumes assumed per year: Light-tier project: 360; Standard-tier project: 180; Full-tier project, commercial: 36; Full-tier project, government CUI: 16; Full-tier project, classified system: 8; Penetration test, application or cloud: 60; Penetration test, OT / site: 15; Monitoring onboarding, known source type: 900; Monitoring onboarding, new source type: 15; New construction or OT site kit: 20; New BMS-only site kit: 25; Additional security engineer embedded in a programme: 24.
<!-- END:cb -->

## Staffing for project demand

Chargeback only works if the SOC can deliver what it sells. This section sizes the FTE that new projects consume, by volume, assurance tier and complexity, and shows how chargeback funds the part above the central baseline. Generated by `model/project_demand.py`; all figures are estimates.

**Design: central baseline plus a charge-funded flex pool.**
- The cost model already funds a project-facing baseline: a share of BU partners, accreditation, offensive, sensor, pipeline, detection and GRC staff.
- Project demand above that baseline is met by a flex pool (contractors first, then permanent hires once demand holds for two quarters), paid for out of chargeback revenue.
- At base intake, the gap is about 21 FTE ($5.4M) against about $23M of revenue, so chargeback covers the flex pool roughly four times over. The rest offsets central cost.
- Biggest pressure point: **BU security partners/architects** (17 of the 21 FTE gap). Accreditation and pipeline engineering are close to capacity.
- **Hidden cost:** each Full-tier system leaves 0.1–0.25 FTE of permanent run load (ISSO, annual reviews, reassessment). Three years of base intake adds about 36 FTE to the central baseline. This must be in each year's budget, or the backlog grows.

**Hiring triggers (proposed):**

| Signal | Action |
|---|---|
| Gate 1 design reviews waiting > 10 working days for two months | Add contract architects from the flex pool |
| Accreditation queue > 25 packages, or ATO decisions > 60 days | Add assessors (cleared if government) |
| Flex pool contractors used > 2 quarters in the same role | Convert to permanent hire, funded from chargeback |
| New contract award > $500M or an acquisition | Run the demand model on the High or Surge scenario before signature |

<!-- BEGIN:pd -->
### A. Effort per project archetype (hours at Medium complexity)

| Archetype | BU security partner / architect | Accreditation assessor | Pen tester | Sensor / OT engineer | Pipeline engineer | Detection engineer | ISSO / GRC analyst | Total | Base intake / yr |
|---|---|---|---|---|---|---|---|---|---|
| Light | 16 | 8 | 0 | 0 | 0 | 0 | 0 | 24 | 360 |
| Standard | 110 | 40 | 20 | 0 | 20 | 10 | 0 | 200 | 180 |
| Full: commercial | 400 | 250 | 120 | 0 | 60 | 40 | 30 | 900 | 36 |
| Full: government CUI | 350 | 300 | 120 | 0 | 60 | 40 | 130 | 1,000 | 16 |
| Full: classified | 300 | 450 | 100 | 0 | 60 | 40 | 150 | 1,100 | 8 |
| OT / construction site | 40 | 24 | 40 | 160 | 16 | 16 | 0 | 296 | 45 |

### B. Complexity

Each project is scored at gate 0 (BU-INT). The score sets both the hours planned and the price charged (price = archetype price × multiplier).

| Band | Multiplier | Assumed share of intake |
|---|---|---|
| Low | 0.8× | 30% |
| Medium | 1.0× | 45% |
| High | 1.4× | 20% |
| Very high | 1.9× | 5% |

Weighted mix factor: **1.06×**. Score = 1.0 + sum of the drivers below; band = Low < 0.9, Medium 0.9–1.2, High 1.2–1.6, Very high > 1.6.

| Complexity driver | Adds |
|---|---|
| Safety-critical OT or utilities (power, water, fuel) | +0.30 |
| New technology or new log source type | +0.20 |
| Multi-site or international (non-US data, export control) | +0.15 |
| Third-party, JV or customer network connection | +0.15 |
| ITAR or CUI data with foreign-person access questions | +0.10 |
| M&A integration of an acquired estate | +0.40 |
| Reuse of an approved reference architecture | −0.20 |

### C. FTE needed for base intake vs Model B (sufficient) capacity

Delivery FTE = intake × hours × 1.06 ÷ 1600 h. Capacity = the cost model's FTE for that function × the share available for project work. Plus 15% surge buffer.

| Role | Project demand FTE | + surge | Baseline capacity FTE | Gap (flex pool) |
|---|---|---|---|---|
| BU security partner / architect | 33.1 | 38.1 | 21.0 (70% of bisp) | 17.1 |
| Accreditation assessor | 19.0 | 21.9 | 20.4 (60% of acc) | 1.5 |
| Pen tester | 8.3 | 9.5 | 8.8 (35% of off) | 0.8 |
| Sensor / OT engineer | 4.8 | 5.5 | 6.8 (25% of sens) | — |
| Pipeline engineer | 5.3 | 6.1 | 4.8 (25% of pipe) | 1.3 |
| Detection engineer | 3.3 | 3.8 | 3.0 (10% of det) | 0.8 |
| ISSO / GRC analyst | 2.9 | 3.3 | 11.6 (20% of grc) | — |
| **Total** | **76.7** | **88.2** | **76.2** | **21.4** |

### D. Scaling with intake volume (year 1 delivery FTE, incl. surge)

| Scenario | Projects / yr | Delivery FTE | Above baseline capacity | Chargeback revenue $M | Flex pool cost $M |
|---|---|---|---|---|---|
| Low (0.7×) | 451 | 61.7 | 5.7 | 16.1 | 1.4 |
| Base | 645 | 88.2 | 21.4 | 23.1 | 5.4 |
| High (1.5×, major contract wins) | 968 | 132.2 | 62.6 | 34.6 | 15.8 |
| Surge (2×, M&A year) | 1,290 | 176.3 | 105.0 | 46.1 | 26.5 |

### E. The run load projects leave behind

Every Full-tier system needs an ISSO, annual control reviews and reassessment every three years; every new OT site needs sensor care. This load accumulates. It is funded centrally once the system is live, so it must be added to the baseline each year.

| Years of base intake | Recurring FTE added | Of which ISSO / GRC | Of which accreditation |
|---|---|---|---|
| 1 | 11.9 | 4.0 | 3.9 |
| 2 | 23.8 | 7.9 | 7.7 |
| 3 | 35.6 | 11.8 | 11.6 |
| 5 | 59.4 | 19.8 | 19.2 |

Rule of thumb: **each Full-tier system adds about 0.1–0.25 FTE of permanent run load; each new OT site about 0.03 FTE.** Retiring systems offsets this only if decommissioning is enforced.

### F. FTE per 10 extra projects (for business cases)

| Archetype | Delivery FTE per 10 projects (Medium) | Recurring FTE per 10 (after go-live) | Price per project (Medium, sufficient tier) |
|---|---|---|---|
| Light | 0.15 | 0.00 | $0 |
| Standard | 1.25 | 0.00 | $31,500 |
| Full: commercial | 5.62 | 1.40 | $141,750 |
| Full: government CUI | 6.25 | 2.12 | $185,850 |
| Full: classified | 6.88 | 2.62 | $220,500 |
| OT / construction site | 1.85 | 0.30 | $70,200 |
<!-- END:pd -->

## Government contracts: cost accounting caveat

Charging security services to government programmes changes how costs flow through the company's accounting system. **Before adopting Option 3 or 4, Finance and Government Contracts must confirm:**
- consistency with the company's **CAS Disclosure Statement** and **CAS 402** (consistency in allocating costs incurred for the same purpose), so costs are not charged both directly and through indirect pools;
- allowability and allocability under **FAR 31.201-2 / 31.201-4**;
- whether a change notice to the cognisant administrative contracting officer (ACO) is needed, and the DCAA audit impact.

One common answer is to recover government-programme security costs through an existing indirect pool rather than direct-charging the programme.

## Mechanics

| Item | Design |
|---|---|
| Billing unit | BU project code, captured at gate 0 (BU-INT) |
| Pricing | Fixed price per assurance tier × complexity multiplier (0.8–1.9×); time and materials only for embedded engineers |
| Rate setting | Annually, from the cost model, approved by the CFO; rates frozen for the year |
| Disputes | BISO first, then the CISO and BU CFO; quarterly true-up only for time and materials |
| Reporting | Quarterly showback of central costs plus project charges per BU |
| Tooling | Project code in the case system and GRC platform; monthly export to Finance |

## Effect by model

| | Model A | Model B |
|---|---|---|
| Who bills | Central SOC finance partner | Global SOC bills enterprise projects; the Government SOC bills government projects through the agreed indirect-pool route |

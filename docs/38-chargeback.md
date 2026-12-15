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
4. **Showback** of all central costs to BUs quarterly, so they can see the full picture.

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
| Pricing | Fixed price per assurance tier; time and materials only for embedded engineers |
| Rate setting | Annually, from the cost model, approved by the CFO; rates frozen for the year |
| Disputes | BISO first, then the CISO and BU CFO; quarterly true-up only for time and materials |
| Reporting | Quarterly showback of central costs plus project charges per BU |
| Tooling | Project code in the case system and GRC platform; monthly export to Finance |

## Effect by model

| | Model A | Model B |
|---|---|---|
| Who bills | Central SOC finance partner | Global SOC bills enterprise projects; the Government SOC bills government projects through the agreed indirect-pool route |

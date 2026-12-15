---
title: Classified and OT design
nav_order: 8
---

# Classified path and OT/utility sites

Applies to all models. In Model B it is delivered by the Government SOC and the OT/Construction SOC.

## Classified: phased path to TS/SCI and SAP

Assumes a **Secret facility clearance today**, a few TS programmes worked at customer sites, **no SCIFs of its own**, and a goal to support **top-level US government work** (TS/SCI and SAP). Each step needs a government sponsor: SCIFs and SCI access are accredited against contracts, not built speculatively.

| Phase | Level | Facilities | Systems authorisation | Workforce | Gate |
|---|---|---|---|---|---|
| 1 (0–12 m) | Secret (collateral) | Closed area / secure room in NoVA | DCSA, under the DAAPM process (32 CFR 117) | ISSM, ISSOs, Secret-cleared watch | Facility clearance (FCL) at Secret and a DD 254 on the contract |
| 2 (12–24 m) | Top Secret | NoVA SCIF built to ICD 705 (Tech Spec) | DCSA / customer AO | TS-cleared watch and IR | TS FCL; sponsoring contract |
| 3 (24–36 m) | TS/SCI | SCIF accredited by the cognisant security authority; second SCIF in Texas for continuity | ICD 503 for IC systems, under the customer | SCI-indoctrinated cadre with polygraph where the programme requires it | Sponsoring IC/DoD contract |
| 4 (36 m+) | SAP | SAPF (SAP facility) as required | JSIG | Programme-briefed staff only | Per-programme approval |

**SOC implications**
- Classified systems are monitored **inside** their accredited boundary with standalone tooling. The SOC cannot pull classified logs into the enterprise SIEM.
- Incident handling on classified systems follows the customer's and DCSA's procedures. The ISSM is accountable; the Government SOC provides the cleared analysts.
- The NISPOM requires an insider threat programme (32 CFR 117.7(d)). The SOC's insider threat function supports the Insider Threat Program Senior Official (ITPSO).
- Clearances: TS takes months and SCI with polygraph longer. Hire cleared staff first and use the platinum tier's 30% premium as the planning case for TS/SCI-heavy teams.

## OT and utility sites

Scope (confirmed): **50–100 major OT sites** and **about 100 BMS-only sites**. Some major sites are **isolated** and run their own **power generation and water treatment**.

### Site classes

| Class | Count | Examples | Monitoring pattern | Response |
|---|---|---|---|---|
| Major, connected | ~60 (estimate) | Plants, large job sites, fuel | Passive sensor at Purdue levels 1–3; one-way egress to the OT SOC; 24x7 alerting | OT SOC remote, plus forward team |
| Major, isolated | ~15 (estimate: 10 LEO satellite, 5 cellular; 3 effectively air-gapped) | Remote sites with power and water treatment | Local sensor with on-site storage and **store-and-forward** over satellite or cellular; local alarm panel; periodic full collection | Trained site OT engineer as first responder; fly-away team; local manual fallback |
| BMS-only | ~100 | Offices, campuses | Lightweight sensor or BMS vendor logs via gateway; business-hours triage, 24x7 for critical alarms | Remote; facilities team on site |

### Requirements

- **Safety first.** Containment on OT needs the site operator's agreement. Playbooks follow NIST SP 800-82r3 and ISA/IEC 62443.
- **Water treatment.** Estimated: no site is a community water system, so SDWA §1433 (AWIA 2018) does not apply. Follow EPA/CISA water-sector guidance anyway.
- **Power generation.** Estimated: generation is islanded and not part of the bulk electric system, so NERC CIP does not apply.
- **Discovery first.** Passive asset discovery at every major site in Phase 1; no active scanning without the asset owner.
- **Disconnected operations.** Isolated sites must be able to detect, alarm and recover without the SOC. They keep a local copy of their playbooks and offline backups of configurations.

### Headcount effect (Model B, sufficient tier)

OT/Construction SOC: 30 OT engineering and site-support staff, enough for a forward team per region plus isolated-site rotation, and 12 OT incident responders. Figures are in [Model B](11-model-b-hierarchical.md).

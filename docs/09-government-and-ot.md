---
title: Classified and OT design
nav_order: 8
---

# Classified path and OT/utility sites

Applies to all models. In Model B it is delivered by the Government SOC and the OT/Construction SOC.

## Classified: 50 existing SCIFs (v0.5)

**Given (Andrew, 15 Dec 2026):** 50 existing SCIFs across the full profile (collateral Secret/TS, TS/SCI, SAP), clustered around DC. The phased build path in v0.4 is withdrawn: facilities and accesses already exist. The SOC's job is to bring the classified estate under consistent monitoring, response and accreditation.

### Estimated estate

| Cluster | SCIFs | Classified systems (~3 per SCIF) | SOC presence |
|---|---|---|---|
| DC / NoVA / MD | ~30 | ~90 | Classified ops centre (all tiers) |
| Texas | 6 | ~18 | Continuity and second ops position (sufficient and above) |
| West Coast | 5 | ~15 | Third SOC SCIF (platinum) |
| Florida | 4 | ~12 | Forward cleared analyst |
| Northeast | 3 | ~9 | Forward cleared analyst |
| Other | 2 | ~6 | Remote via ISSO |
| **Total** | **50** | **~150** | |

### Operating pattern

- **Hub in the DC cluster.** A classified operations centre in an existing SCIF runs the classified watch: 25 FTE at the sufficient tier, about 2–3 seats 24x7.
- **Collection.** Logs come over approved classified WANs where they exist; audit-log review by local ISSOs where they do not (DAAPM audit requirements). Tooling is standalone per accreditation boundary, and nothing crosses domains without approval.
- **Response.** Cleared IR (16 FTE) is deployable to any cluster. Programme security officers and customer procedures govern each incident; the SOC supplies analysts and evidence.
- **Accreditation.** ~150 classified systems on a 3-year cycle, plus ConMon, so Government accreditation rises to 20 FTE and ISSM/ISSO to 25 FTE ([accreditation](13-accreditation.md)).
- **Insider threat.** NISPOM insider threat programme (32 CFR 117.7(d)) at this scale: 5 cleared analysts working with the ITPSO.
- **Workforce.** Mostly TS/SCI; the cleared premium is set at 25 / 30 / 35% by tier.

## OT and utility sites

Isolation and rebuild for vital sites follow ASD's CI Fortify: see [OT continuity](41-ot-continuity-ci-fortify.md).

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

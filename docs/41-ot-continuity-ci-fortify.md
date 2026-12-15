---
title: OT continuity (CI Fortify)
nav_order: 16
---

# OT continuity and isolation: CI Fortify applied

**Decision embedded:** the SOC, the OT unit and the site operators build and test the ability to **isolate vital OT and enabling systems for 3 months while keeping critical services running**, and to **rebuild them completely** from offline known-good backups. This follows ASD's *CI Fortify* guidance ([ASD, Oct 2025](https://www.cyber.gov.au/publication/ci-fortify-guidance-for-australian-critical-infrastructure-service-continuity-and-resilience)), which CISA, the FBI and partners have since backed in joint advice on isolating vital systems ([BleepingComputer, Jul 2026](https://bleepingcomputer.com/news/security/cisa-shares-advice-on-isolating-vital-systems-during-cyberattacks)).

## Why it applies to a US enterprise

- **The threat is the same.** CI Fortify is aimed at state actors pre-positioning in critical infrastructure (Volt Typhoon, Salt Typhoon, APT40) for disruption in a crisis. CISA's Volt Typhoon advisory describes the same activity against US infrastructure ([CISA AA24-038A](https://www.cisa.gov/news-events/cybersecurity-advisories/aa24-038a)). A defence contractor that runs its own power, water and fuel at isolated sites is an obvious target.
- **IT incidents shut down OT.** Colonial Pipeline (2021) stopped OT as a precaution after an IT breach (CI Fortify p.3). Planned isolation lets OT keep running when IT can't be trusted.
- **Most of our estate is US-based.** CI Fortify is used here as **good practice**. Mandatory obligations come from the US documents in the table below. For Australian operations (part of the estimated 6% APAC footprint), see [Australian operations](#australian-operations).

## The CI Fortify model mapped to this design

| CI Fortify element | What it asks | How this design meets it | Owner |
|---|---|---|---|
| Prep 1: OT asset inventory | Current inventory of OT assets and enabling systems, with function, criticality, location and dependencies | Passive OT discovery at all 75 major and ~100 BMS sites feeds the single asset inventory; classified by site class and criticality | OT unit (F12) with Exposure (F08) |
| Prep 2: Vital OT and enabling systems | Define critical services, then the systems that must keep working to deliver them | Critical services defined below; ~25 vital sites (estimate) | OT unit + BU site operators; CISO signs off |
| Prep 3: Isolation points | Where each vital system can be cut off from corporate, third-party and internet networks | IT/OT DMZ (Purdue level 3.5), vendor remote access, carrier and satellite links, cloud historians; recorded per site | OT unit + Network security ops (F16) |
| Action 1: Isolate for 3 months | Graduated plan with thresholds; manual processes for anything that crosses the boundary | Four-level isolation plan (below); manual-operations runbooks per site; tested yearly | Site operator runs; CISO with site operator decides |
| Action 2: Rapid rebuild | Offline known-good, tested backups of firmware, configuration and processes; spares pre-positioned | Offline gold backups per vital site; spares at regional hubs; rebuild drills | OT unit (F12) |

## Critical services and vital systems (estimate)

| Critical service | Vital OT and enabling systems | Sites (est.) |
|---|---|---|
| Power and water at isolated sites | Generation and distribution control, water treatment PLC/SCADA, safety instrumented systems | 15 isolated sites |
| Fuel storage and dispensing | Tank gauging, pump control, leak detection | 6 major sites |
| Life safety in buildings | Fire, access control and BMS for occupied labs, SCIFs and data centres | Within the 25 |
| Classified operations | SCIF environmental control and access systems (with the Government unit) | DC cluster |
| The SOC itself | The 3 SOC data centres, cyber WAN and on-prem tooling | 3 DCs |

About 25 vital sites in total at the sufficient tier (10 at poor, all 75 major sites at platinum).

**The SOC is a vital enabling system.** The [SOC infrastructure](37-soc-infrastructure.md) already has no route into corporate systems. To survive 3 months isolated, cloud-only tools (EDR consoles, email security) need an on-prem or offline fallback. The EDR and other tooling budget lines assume that option.

## Graduated isolation plan

| Level | Trigger (examples) | Action | Who decides |
|---|---|---|---|
| 0 Normal | Business as usual | Boundary monitoring; quarterly backup checks | — |
| 1 Heightened | National advisory (CISA/ASD) on pre-positioning; sector peer compromised | Cut non-essential links; vendor remote access becomes on-request only; refresh offline backups; staff the manual-operations roster | CISO |
| 2 Partial isolation | Suspicious activity near OT; IT incident that touches IT/OT shared services | Isolate vital sites from corporate IT; keep one-way telemetry to the SOC where the site plan allows | CISO with site operator |
| 3 Full isolation (up to 3 months) | Confirmed OT intrusion; crisis or conflict; IT compromise we can't scope | Physically disconnect vital systems; run manual operations; site-local monitoring and forward team on rotation | CEO on CISO and site operator advice (pre-approved for safety cases) |

**During isolation, monitoring must not go dark.** Each vital site has a local monitoring kit (sensor and storage). OT forward teams rotate on site. Logs come out on controlled removable media, scanned at the boundary. The joint isolation advice flags reduced monitoring and more removable-media transfers as the main risks while isolated.

## Rebuild

- **Offline gold backups** of firmware, PLC logic, configurations, HMI projects and engineering workstation images. They are kept offline per site with a second copy at the regional hub, and checked against the live system every quarter.
- **Pre-positioned spares:** controllers, HMIs, network gear and engineering laptops at regional hubs (Texas, West Coast, East Coast). Isolated sites hold critical spares on site.
- **Minimum operating state** per critical service, written down, including manual steps.
- **Tests:** one full isolation exercise per site class each year (per the joint advice, the whole isolation is tested, not single systems), and a rebuild drill on at least one vital site per quarter. A printed copy of the plan is kept at each site.

## Australian operations

- **SOCI Act:** applies only if a business unit is the responsible entity for an Australian critical infrastructure asset (for example energy, water or data storage). Then there are 12-hour (significant impact) and 72-hour (relevant impact) incident reports to ASD's ACSC, plus a risk management programme ([CISC guidance](https://www.cisc.gov.au/resources-subsite/Documents/mcir-guidance.pdf)). Defence industry assets are excluded from mandatory incident reporting.
- **Estimate:** no SOCI-registered assets in the Australian footprint. Legal must confirm, and if any exist, the reporting clocks are added to the IR regulatory step.
- **Australian defence work:** handled through the Government unit's foreign government programme process.

## US equivalents and cross-references

| Topic | US or joint guidance | Relationship to CI Fortify |
|---|---|---|
| Isolating vital systems | CI Fortify: Advice for isolating vital systems (CISA, ASD, FBI and partners, 2026) | Joint version of the same idea; adds testing the full isolation and printed plans |
| OT baseline mitigations | [CISA Primary Mitigations to Reduce Cyber Threats to OT](https://www.cisa.gov/resources-tools/resources/primary-mitigations-reduce-cyber-threats-operational-technology) (May 2025) | Remove OT from the internet, change default passwords, secure remote access, segment IT/OT, practise manual operations |
| State pre-positioning | [CISA AA24-038A, Volt Typhoon](https://www.cisa.gov/news-events/cybersecurity-advisories/aa24-038a) | The threat CI Fortify responds to |
| OT asset inventory | *Foundations for OT cybersecurity: Asset inventory guidance* (CISA, ASD and partners, 2025) | CI Fortify prep step 1 points to it |
| OT security practice | NIST SP 800-82r3; ISA/IEC 62443; *Principles of OT cyber security* (ASD-led, joint) | Zones, conduits and isolation points |
| Reporting | CIRCIA (final rule pending); DFARS 7012 | US reporting clocks; SOCI for Australia |

## Links to the rest of the design

- **LASR:** isolation is the LASR *Isolate* and *Limit Time* strategies at the Network & Service and Management & Control layers. The OT vendor starting point is walked first at every vital site ([ASR](40-attack-surface-reduction.md)).
- **Incident response:** an OT Sev1 includes the isolation-level decision, with the site operator in the room ([IR workflow](33-workflow-incident-response.md)).
- **Executive decision rights:** pre-approved isolation authority is one of the asks in the [pitch](https://claude.ai/artifact/42emfVBg5bXupybkM7CLyk) and the [IR explainer](https://claude.ai/artifact/YYfXfs3YxMdGdJMaMuWbwj).

## People and cost (estimate, sufficient tier)

| Item | Amount |
|---|---|
| OT resilience engineers (isolation plans, gold backups, rebuild drills) | +6 FTE in the OT unit |
| Offline backups, spares and site-local monitoring kits | ~$1.4M a year (~25 vital sites, about $250k a site over 5 years, plus upkeep); $0.6M poor, $2.5M platinum |
| Effect on totals | About +$3M a year per model |

## Caveats

- Full isolation **will break business processes** (CI Fortify p.5). Each BU must accept the manual workload and the loss of non-critical services during isolation.
- Some isolated sites depend on satellite or cellular links, so for them "isolation" means cutting everything except a hardened, dedicated link. The joint advice accepts this where physical isolation isn't practical.
- The site counts and costs are estimates. The vital-site list must come from BU site operators.

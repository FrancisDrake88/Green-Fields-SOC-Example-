---
title: Attack surface reduction (LASR)
nav_order: 15
---

# Attack surface reduction with LASR

**Decision embedded:** the SOC does not just detect and respond. It runs a standing programme that **removes attack paths** before they are used, using **LASR (Layered Attack Surface Reduction)** from Nextron Labs ([map](https://nextron-labs.github.io/LASR/), [repository](https://github.com/Nextron-Labs/LASR), MIT licence, working draft Dec 2026).

## Why it belongs in the SOC design

- **Agentic offensive frameworks change the economics.** Tools such as ARTEX give every exposed system the close attention that used to be reserved for a few targets: custom apps, old APIs, forgotten staging systems, build logs and repository history ([Microsoft Threat Intelligence, Nov 2026](https://www.microsoft.com/en-us/security/blog/2026/11/25/what-defenders-need-to-know-artex-agentic-ai-framework-threat-actors-abuse/); [FBI ARTEX overview, Nov 2026](https://www.ic3.gov/CSA/2026/261113.pdf)).
- **What we expose decides what an agent can do.** Investigations of these attacks find that the techniques reflect the victim's environment more than the attacker's tradecraft (LASR README, citing [Gambit Security, Dec 2026](https://gambit.security/blog-posts/ai-cyberattacks-autonomous-agents)).
- **Scale makes hardening everything impossible.** 350k endpoints, 50k servers, 20k cloud accounts and unknown shadow IT/OT can't all be hardened in time. LASR targets the changes that remove many ways in, quickly, with moderate effort.
- **It complements, not replaces, the basics.** Patching, configuration baselines (CIS), detection, response and backups remain. LASR adds the questions that find structural reductions.
- **It lowers the starting point of the IR risk curve.** Every removed path is one fewer incident the watch has to catch ([IR risk explainer](https://claude.ai/artifact/YYfXfs3YxMdGdJMaMuWbwj)).

## The model in one table

Nine layers (a map, not an attack sequence) × six strategies: **Eliminate, Restrict, Isolate, Choke Points, Substitute, Limit Time**. The table maps each layer to the team in this design that usually does the work, so a workshop shortlist goes straight to an owner.

| LASR layer | Question | Owner in this design | SOC input | Examples for this enterprise |
|---|---|---|---|---|
| Knowledge | What can I learn? | Data owners via BU partners (F17); GRC (F14) | CTI (F03) finds public and archived leaks | Remove obsolete runbooks and network diagrams from shares; need-to-know on programme wikis; expire guest access for JV partners |
| Data | What data can I read, change or export? | Data owners; GRC (F14) | Insider threat (F07) flags bulk exports | Limit bulk exports of CUI and ITAR data; keep backups off file shares; shorten retention |
| Management & Control | What systems can I control? | IAM ops (F15); Platform and infrastructure (F09) | Hunting (F04) looks for console abuse | One PAM gateway for hypervisors, MDM, RMM and cloud control planes; just-in-time admin; remove unused consoles |
| Trust & Dependencies | Who or what can affect this system? | BU partners (F17); Platform engineering (F09) | CTI (F03) on supply-chain campaigns | Narrow CI and integration token scopes; package proxy; isolate build runners; short-lived credentials for OT vendor access |
| Execution | What code can run? | Sensors and EDR (F10) | Detection (F05) | Application allow-listing on admin and engineering workstations; remove interpreters from servers that don't need them; browser-only endpoints for kiosk and training users |
| Operating System | What can running code reach on its host? | Sensors and EDR (F10) with IT ops | Detection (F05) | Minimal OS images; isolate credential stores; expire local admin rights |
| Identity & Session | Who gets access, from where and for how long? | IAM ops (F15) | Watch (F01) on identity alerts | Remove stale and orphaned accounts across 20k cloud accounts; separate admin identities; FIDO2; shorter sessions |
| Application | What functions can I use? | BU partners (F17); Offensive (F06) tests | Pen test findings | Remove unused features from external portals; auth proxy in front of legacy apps; enable admin functions on demand |
| Network & Service | What can I reach, and what answers? | Network security ops (F16); OT (F12) at sites | Exposure (F08) EASM findings | Disable unused services; egress gateway; expire firewall rules; OT conduits per IEC 62443 |

## Starting points we walk from

LASR starts from an attacker's position. These are the defaults for this enterprise; each workshop picks one or two.

| Starting point | Why it matters here |
|---|---|
| Anonymous internet user (with an agentic framework) | 20k cloud accounts, external portals, archived pages and shadow IT |
| Compromised employee account | 100k+ users; phishing and token theft remain the main initial access |
| Compromised build runner or CI token | R&D and software delivery; supply-chain route into customers |
| Compromised OT vendor remote session | BMS, fuel and utilities at 175 sites; isolated sites with their own power and water |
| Foreign-person or JV partner access | ITAR exposure across all BUs |
| Cleared insider | Classified programmes across 50 SCIFs (NISPOM insider threat programme) |

## How it runs in the operating model

| Trigger | What happens | Owner | Cadence or SLA |
|---|---|---|---|
| Planned programme | LASR workshop per BU and per crown-jewel system, from 1–2 starting points; shortlist goes to owners | Exposure and ASR team (F08) facilitates | Each BU twice a year; crown jewels quarterly (~60 workshops a year) |
| After a Sev1/Sev2 incident | Re-walk the layers from the attacker's **actual** starting point; the shortlist joins the post-incident actions | IR commander + F08 | In the post-incident review, < 10 business days |
| Full-tier BU project | LASR walk at the design review (gate 3), so reductions are designed in, not bolted on | F17 with F08 | Within the design review SLA |
| Hunting and CTI | New campaigns (e.g. ARTEX techniques) trigger a targeted walk of the layers they abuse | F03/F04 with F08 | Within 30 days of a relevant advisory |
| Verification | Re-test from the same starting point after changes land; offensive team or breach-and-attack simulation | F06 | Per shortlist item |
| Government and OT | Separate cleared and OT-safe workshops; OT changes go through site safety review | Government unit / OT unit | Annually per enclave and per major site class |

**Funding rule:** LASR workshops and verification are centrally funded and never charged back. A price on removing attack paths would discourage exactly the behaviour we want ([chargeback principle](38-chargeback.md)).

## People

The exposure function (F08) is renamed **Vulnerability, exposure and attack surface reduction** and grows by about 10 FTE at the sufficient tier (estimate):

| Role | Level | Global / Core | Government | OT | One-liner |
|---|---|---|---|---|---|
| ASR programme lead | L4 | 1 | — | — | Owns the LASR programme, starting-point library, high-leverage picks and the board metric. |
| ASR analyst / workshop facilitator | L3 | 4 | 1 | 1 | Runs workshops, builds shortlists, estimates routes removed, cost and time to effect. |
| ASR analyst, owner tracking | L2 | 3 | — | — | Tracks shortlist items to closure with owners and records verification. |

Cleared and OT analysts sit in the Government and OT units. Full counts at every level are on [headcount by level](39-headcount-by-level.md).

Cost impact: about +$2–3M a year per model at the sufficient tier, mostly people. The LASR material and workshop template are free (MIT).

## Metrics

| Metric | Target (sufficient tier) |
|---|---|
| Reachable routes per starting point, before and after (re-tested) | Falling quarter on quarter for each crown jewel |
| Shortlist items delivered by owner within target date | ≥ 70% |
| Share of high-leverage measures delivered (LASR's "removes a class" or "holds against persistence") | ≥ 50% of the shortlist |
| Median time to effect | < 90 days |
| Stale accounts, unused consoles, expired-but-open firewall rules | Trending to zero |

## Caveats

- LASR is a **working draft**. Names, layers and boundaries may change; the measures were drafted with AI help and must be checked against our environment (LASR README).
- It is **a map, not a standard**. It doesn't replace NIST SP 800-53, CMMC or CIS; findings that are compliance gaps still go through GRC (F14).
- OT changes need site safety sign-off before anything is removed or isolated (NIST SP 800-82r3).

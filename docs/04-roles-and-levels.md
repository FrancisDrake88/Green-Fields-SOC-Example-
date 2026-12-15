---
title: Roles and levels
nav_order: 5
---

# Roles, skills and levels

The role catalogue is common to all models. Work-role names follow the NICE Framework Components v2.0.0 (NIST, March 2025).

## Seniority bands

| Band | Title pattern | Experience | Scope | Target mix |
|---|---|---|---|---|
| L1 | Associate analyst / engineer | 0–2 yrs | Runbook execution; triage | ~13% |
| L2 | Analyst / engineer | 2–5 yrs | Independent investigation and build work | ~30% |
| L3 | Senior | 5–8 yrs | Complex cases; mentors; owns a domain | ~28% |
| L4 | Lead / principal | 8+ yrs | Technical authority; cross-team design | ~16% |
| L5 | Manager / head | Leadership | People, budget, stakeholders | ~13% incl. Directors, EDs, CISO |

MITRE §4.1–4.2 advises hiring for aptitude and growing staff internally. L1 is the main intake, and promotion to L2 is expected within 18–24 months. Rotation between ops, hunting and engineering supports retention (MITRE §4.3).

Mix is from the [headcount by level](39-headcount-by-level.md) model at the sufficient tier. It is more senior than a pure SOC because BU partnering, accreditation, GRC and offensive work need experienced staff.

## Role catalogue

| Role | Function | NICE work role | Bands | Core skills | Example certifications |
|---|---|---|---|---|---|
| SOC Director | Leadership | Executive Cybersecurity Leadership | L5+ | Ops leadership, crisis management, board communication | CISSP, CISM |
| Function head | Leadership | Program Management; Cybersecurity Policy and Planning | L5 | Function delivery, budget | — |
| Shift / watch lead | Ops | Defensive Cybersecurity | L3–L4 | Queue management, escalation judgement, handover | GCIH |
| Triage analyst (T1) | Ops | Defensive Cybersecurity | L1–L2 | SIEM/EDR use, phishing analysis, ATT&CK basics | Security+, GCIA, BTL1 |
| Incident analyst / responder (T2–T3) | Ops | Incident Response | L2–L4 | Host and network forensics, cloud IR, scripting | GCIH, GCFA, GCFE |
| Major incident manager | Ops | Incident Response | L4 | Coordination, regulatory clocks, executive comms | — |
| Forensic analyst | Ops | Digital Forensics | L2–L4 | Disk and memory forensics, chain of custody | GCFA, GCFE, EnCE |
| Malware analyst | Ops | Threat Analysis | L3–L4 | Reverse engineering, sandboxing | GREM |
| CTI analyst | CTI | Threat Analysis | L2–L4 | Intelligence cycle, adversary tracking, writing | GCTI |
| Threat hunter | Hunting | Defensive Cybersecurity; Threat Analysis | L3–L4 | Hypothesis design, query languages, data analysis | GCIA, GCFA |
| Detection engineer | Detection | Defensive Cybersecurity | L2–L4 | Sigma/KQL/SPL, detection-as-code, testing | — |
| Data scientist | Detection | Data Science (Data/AI category) | L3–L4 | Anomaly detection, Python, feature engineering | — |
| SOAR / automation engineer | Platform | Software Development | L2–L4 | Python, APIs, playbook design | — |
| Platform / SIEM engineer | Platform | Infrastructure Support | L2–L4 | Data pipelines, SIEM administration, cloud infrastructure | Vendor certifications |
| Security architect (SOC) | Platform | Cybersecurity Architecture | L4 | Sensing architecture, enclave design | — |
| OT security analyst / engineer | OT cell | Defensive Cybersecurity (OT) | L2–L4 | ICS protocols, Purdue model, safety culture | GICSP, GRID |
| Red team operator | Offensive | Vulnerability Analysis; Exploitation Analysis | L3–L4 | Adversary emulation, C2, evasion | OSCP, OSEP, CRTO |
| Purple team / BAS engineer | Offensive | Vulnerability Analysis | L2–L3 | Emulation plans, detection validation | — |
| Vulnerability analyst | VM | Vulnerability Analysis | L1–L3 | Scanning, risk scoring (CVSS/EPSS/KEV) | — |
| Pen tester | VM / Offensive | Vulnerability Analysis | L2–L4 | Web, application, cloud and OT testing | OSCP, GPEN |
| Insider threat analyst | Insider | Insider Threat Analysis | L2–L4 | UEBA, HR/Legal process, privacy | — |
| Deception engineer | Expanded ops | Defensive Cybersecurity | L3 | Decoy design | — |
| GRC analyst | GRC | Cybersecurity Policy and Planning; Security Control Assessment | L2–L4 | NIST 800-171/800-53, CMMC, evidence management | CISA, CGRC |
| ISSM / ISSO | GRC (Government) | Systems Security Management | L3–L4 | DCSA DAAPM, ICD 503, JSIG | CGRC, Security+ (DoD 8140) |
| IAM engineer / administrator | IAM ops | Identity and Access Management | L1–L4 | IGA, PAM, directory, federation | Vendor certifications |
| Network security engineer | Network security ops | Network Operations; Cybersecurity Architecture | L2–L4 | Firewall, proxy, WAF, segmentation, OT firewalls | Vendor certifications, GICSP |
| Sensor / EDR deployment engineer | Security Engineering | Infrastructure Support | L1–L3 | EDR rollout at scale, network and OT sensor installation, health monitoring | Vendor certifications |
| Data pipeline engineer | Security Engineering | Data Analysis; Software Development | L2–L4 | Log routing, parsing, schema (OCSF/ECS), streaming, cost control | — |
| BU security partner (BISO) | BU partnering | Cybersecurity Policy and Planning; Executive Cybersecurity Leadership | L4–L5 | Business translation, risk, programme governance | CISSP, CISM |
| Project security engineer | BU partnering | Secure Project Management; Cybersecurity Architecture | L2–L4 | Security-by-design, requirements, assurance in project gates | — |
| Security control assessor | Accreditation | Security Control Assessment | L2–L4 | RMF, SP 800-53A testing, independent of designers | CGRC, CISA |
| Accreditation lead / AO adviser | Accreditation | Authorizing Official / Designating Representative support | L4–L5 | Risk recommendation, POA&M governance | CGRC, CISSP |
| SOC governance / metrics analyst | Governance | Program Management | L2–L3 | Metrics, reporting, audit evidence | — |
| SOC trainer / exercise lead | Governance | Cybersecurity Curriculum Development / Instruction | L3 | Cyber range, tabletops | — |
| BU liaison | Governance | Cybersecurity Policy and Planning | L3–L4 | Business context, risk translation | — |

## Workforce constraints (v0.2)

- **US persons for nearly every SOC role.** ITAR data sits across the BUs (A4).
- **Government unit (~80 FTE at the sufficient tier): all cleared.** The classified pool needs clearances at the level of the programmes it supports. The CUI pool needs US persons and favourable suitability checks. Sponsorship takes months, so hire cleared people first and sponsor in parallel.
- Cross-train on NIST SP 800-171 r2 evidence, DFARS 7012 reporting, and NISPOM (32 CFR 117) reporting to DCSA.
- OT staff need site-safety induction and familiarity with BMS and fuel systems.

## Separation of duties

Now that GRC, IAM administration and firewall operations sit in the same organisation as the SOC:
- IAM and network-security administrators have **no administrative access to the SOC enclave**, SIEM or EDR consoles, and the SOC monitors their privileged actions like anyone else's (MITRE §3.3.4, §8.6).
- GRC reports on SOC performance independently, and the annual maturity assessment stays external to the line (MITRE §10.2).
- In Model B these functions sit in a **Security Services** division under the Director, not in the watch floors.

## Staffing rules used

- One 24x7 seat ≈ **4.8 FTE**; minimum **2 analysts on shift** (MITRE §3.6, §4.5).
- Follow-the-sun daytime seat (8h × 7d per hub) ≈ **1.6 FTE per hub**.
- Triage to advanced-analysis ratio of about **3:1 to 5:1** in headcount (MITRE §4.5).
- Automation reduces triage headcount but adds engineering headcount (MITRE §4.5, §8.5).

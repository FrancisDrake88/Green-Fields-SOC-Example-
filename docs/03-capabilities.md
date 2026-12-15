---
title: Capability requirements
nav_order: 4
---

# Capability requirements

The catalogue is MITRE Table 1 (SOC functional categories). Each capability maps to NIST CSF 2.0. "Target" is the maturity level expected 36 months in: B = baseline, I = intermediate, A = advanced (after MITRE Table 4 and §3.4.2). The same capabilities apply to all three models; [the model pages](02-model-selection.md#the-three-models) show who delivers them.

| # | Capability (MITRE Table 1) | CSF 2.0 | Target | Requirement summary |
|---|---|---|---|---|
| **Incident triage, analysis and response** |||||
| C1 | Real-time alert monitoring and triage | DE.AE, DE.CM | A | 24x7, US persons; SOAR enrichment on 100% of alerts; separate classified watch in the DC SCIF cluster covering ~150 systems in 50 SCIFs |
| C2 | Incident reporting acceptance | DE.AE-06, RS.MA | A | Phone, portal and email intake from staff, BUs, government customers and third parties |
| C3 | Incident analysis and investigation | RS.AN | A | Scope, root cause and confidence statements; ATT&CK-tagged |
| C4 | Containment, eradication and recovery | RS.MI, RC.RP | A | Pre-authorised containment actions in the charter (MITRE §2.1) |
| C5 | Incident coordination | RS.MA, RS.CO | A | Major-incident management; DFARS 72h, SEC and CIRCIA fact packs |
| C6 | Forensic artifact analysis | RS.AN-03 | A | Chain of custody; 90-day image retention for DFARS |
| C7 | Malware analysis | RS.AN | I | Static and dynamic analysis; DC3 submission |
| C8 | Fly-away incident response | RS.MA | I | Deployable kits for construction sites, labs and training centres |
| **CTI, hunting and analytics** |||||
| C9 | CTI collection, processing and fusion | ID.RA-02 | A | **Collection outsourced to Mandiant**; the internal team fuses it with internal telemetry in the TIP, integrated with SIEM, SOAR and EDR |
| C10 | CTI analysis and production | ID.RA-03 | A | Mandiant supplies finished intelligence; the internal team owns PIRs per BU and turns external intelligence into enterprise-specific assessments, detections and hunt hypotheses |
| C11 | CTI sharing and distribution | ID.RA-02 | I | ND-ISAC, DIBNet, CISA, TLP-governed |
| C12 | Threat hunting | DE.AE | A | Hypothesis-driven, ATT&CK-mapped hunts; results become detections |
| C13 | Sensor and analytics tuning | DE.CM | A | Detection lifecycle with false-positive budget |
| C14 | Custom analytics and detection creation | DE.AE | A | Detection-as-code, CI-tested, versioned |
| C15 | Data science and machine learning | DE.AE | I | Anomaly models for insider threat and OT |
| **Expanded SOC operations** |||||
| C16 | Attack simulation and assessments | ID.IM-02 | A | Red team, purple team, BAS, adversary emulation |
| C17 | Deception | DE.CM | I | Honeytokens and decoys in R&D and government enclaves |
| C18 | Insider threat | DE.CM-03 | A | Required for cleared contractors (32 CFR 117); UEBA; joint with HR, Legal, FSO; separated team (MITRE §3.3.3) |
| **Vulnerability management** |||||
| C19 | Asset mapping and composite inventory | ID.AM | A | **Day-1 priority (shadow IT and OT unknown).** Passive network, cloud-API, EASM and OT discovery feed one asset source of truth that assigns a SOC owner to every asset (MITRE §3.3.8) |
| C20 | Vulnerability scanning | ID.RA-01 | A | Authenticated scanning, EASM, cloud and container scanning |
| C21 | Vulnerability assessment | ID.RA | I | Pen testing of applications and OT |
| C22 | Vulnerability report intake | ID.RA-08 | I | Coordinated vulnerability disclosure (CVD) programme |
| C23 | Vulnerability research and disclosure | ID.RA | B | Limited; R&D product security only |
| C24 | Patching and mitigation tracking | PR.PS-02 | I | SOC tracks and escalates; IT owners patch |
| **Tools, architecture and engineering** |||||
| C25 | Sensing and SOC enclave architecture | PR.IR | A | Segregated SOC enclave (MITRE §8.6) |
| C26 | Network security capability engineering | DE.CM-01 | A | NDR, DNS, proxy and email telemetry |
| C27 | Endpoint security capability engineering | DE.CM-09 | A | EDR on 100% of endpoints and servers |
| C28 | Cloud security capability engineering | DE.CM | A | CNAPP; cloud-native logs |
| C29 | Mobile security capability engineering | DE.CM | I | MDM/MTD telemetry |
| C30 | OT security capability engineering | DE.CM | A | Passive OT monitoring for BMS, fuel and site control systems; no active scanning without the asset owner |
| C31 | SOC infrastructure O&M | PR.PS | A | Build and run the SOC environment: SIEM, SOAR, data platform SRE. Separate teams for sensor/EDR deployment and ingestion pipelines |
| C32 | Custom tool development | — | I | Automation engineering |
| **Situational awareness, communications, training** |||||
| C33 | Situational awareness and communications | GV.RR, RS.CO | A | Daily summary; BU dashboards; board reporting (MITRE S9) |
| C34 | Metrics | GV.OV | A | MITRE §10.3 metric set |
| C35 | Training and exercises | PR.AT | A | Tabletop exercises with executives and BUs (MITRE §11.8) |
| C36 | Process improvement | ID.IM | A | Post-incident reviews and maturity assessment |

**Scope extensions (outside MITRE Table 1, confirmed in v0.3)** |||||
| C37 | Governance, risk and compliance | GV.OC, GV.RM, GV.PO | A | CMMC, NISPOM, FedRAMP/agency ATOs; ISSM/ISSO for classified systems; audit evidence |
| C38 | IAM operations | PR.AA | A | Joiner-mover-leaver, IGA, PAM and access reviews for 100k+ users and 20k+ cloud accounts |
| C40 | BU security partnering and project assurance | GV.RR, GV.SC, PR.PS | I | BISO per BU; security-by-design reviews and assurance on BU-led IT, OT, construction and R&D projects; security requirements in project gates |
| C41 | Security accreditation (ATO/ATC) | GV.RM, ID.RA, GV.OV | A | Independent assessment; internal AO sign-off; packages for DCSA, agency and IC AOs ([details](13-accreditation.md)) |
| C42 | Attack surface reduction (LASR) | ID.AM, ID.RA, PR.PS, PR.AA | A | Standing programme that walks the nine LASR layers from defined attacker starting points and removes paths via owners ([details](40-attack-surface-reduction.md)) |
| C43 | OT isolation and rebuild (CI Fortify) | PR.IR, RC.RP, ID.AM | A | Graduated plan to isolate vital OT for 3 months with manual operations; offline gold backups, spares and tested rebuilds ([details](41-ot-continuity-ci-fortify.md)) |
| C39 | Network security operations | PR.IR, PR.PS | A | Firewall, proxy and WAF rule operations, including OT firewalls at sites |

ATT&CK coverage is measured against the Enterprise and ICS matrices. Coverage priorities are set by CTI, not by matrix completeness.

---
title: Assumptions and drivers
nav_order: 2
---

# Assumptions and drivers

Each assumption is a guess. Each has a matching question in [open questions](08-open-questions.md).

## Organisation

| # | Assumption | Design impact |
|---|---|---|
| A1 | ~110k employees; ~150k managed endpoints; ~8k servers; ~2k cloud accounts/subscriptions across AWS, Azure and GCP | Telemetry volume, roughly 8 to 15 TB/day ingest; triage staffing |
| A2 | Four business lines: R&D, Construction, Training, Government programmes. Corporate IT is shared. | Model choice (MITRE §3.1.1) |
| A3 | Government work includes DoD contracts that handle CUI; some ITAR-controlled technical data; possibly classified programmes on separately accredited systems | US-persons cell, GovCloud tenancy, DFARS reporting |
| A4 | US-listed public company | SEC 8-K Item 1.05 materiality process |
| A5 | ~35% of staff outside the US, mostly in EMEA and APAC | Follow-the-sun option, GDPR |
| A6 | Construction sites and labs run OT/ICS: building management, site control systems, test rigs | OT monitoring cell (MITRE §7.7) |
| A7 | SOC reports to the CISO with a written charter (MITRE §2.1). VM and red teaming sit inside the SOC. | Scope of functions |
| A8 | No existing SOC; greenfield; 24 to 36 month build to target state | Phasing |

## Regulatory drivers (verify with Legal)

| Driver | Requirement relevant to the SOC | Source |
|---|---|---|
| CMMC 2.0 Level 2 | NIST SP 800-171 r2 controls including 3.6 Incident Response and 3.14 System Integrity. C3PAO certification is required in new DoD contracts from Phase 2, 10 Nov 2026. | 32 CFR Part 170; 48 CFR rule (DFARS 252.204-7021) |
| DFARS 252.204-7012 | Report cyber incidents affecting covered defense information to DoD within **72 hours**; keep images for 90 days; submit malware to DC3 | DFARS 252.204-7012(c)–(e) |
| ITAR | Only US persons may access export-controlled technical data. This rules out offshore analysts for those systems. | 22 CFR 120–130 |
| SEC | Disclose a material cybersecurity incident on Form 8-K Item 1.05 within 4 business days of determining it is material; annual 10-K Item 1C | 17 CFR 229.106; SEC Release 33-11216 (2023) |
| CIRCIA | 72-hour incident and 24-hour ransom-payment reporting for covered critical infrastructure entities. CISA's final rule is still pending; it was targeted for 2026. | 6 U.S.C. 681b; CISA |
| FedRAMP | Cloud services storing federal or CUI data need FedRAMP Moderate or an equivalent authorisation | DFARS 7012(b)(2)(ii)(D) |
| GDPR / state breach laws | Personal-data breach notification (72h to the EU supervisory authority) and lawful-basis rules for monitoring EU staff | GDPR Art. 33, Art. 88 |

The SOC has to deliver the facts for each of these clocks. Legal owns the notification decisions.

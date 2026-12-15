---
title: Technology map (ATT&CK)
nav_order: 6
---

# Technology map against MITRE ATT&CK attack paths

An interactive view of the [technology and systems](05-technology.md) stack. Each component is a block, and the lines show how data and actions flow between blocks: sensors feed the pipeline, the pipeline feeds the SIEM, the SIEM triggers SOAR, and SOAR acts back on EDR, identity and the network. The [Technology and systems](05-technology.md) page is unchanged.

Laid over it are the 14 ATT&CK Enterprise tactics plus two ICS tactics. Six attack paths for this enterprise are each broken into ATT&CK techniques. Each step shows which blocks **prevent (P)**, **detect (D)** or **respond (R)**, and where the gaps are. Technique IDs link to [attack.mitre.org](https://attack.mitre.org/).

ATTACKMAP

**Gaps the paths expose (estimates, for the roadmap)**
- **Edge appliances** (VPN, firewalls) have no EDR. Add firmware integrity checks and full log forwarding for edge devices (Volt Typhoon path).
- **Living off the land** is the lowest-confidence detection. It depends on hunting over UEBA baselines.
- **Software supply chain**: SCA and code signing sit outside the SOC stack, with BU partners and AppSec.
- **Classified systems** are monitored per SCIF through local ISSO audit, not in real time.
- **Machine-speed attacks**: only SOAR auto-containment and deception act fast enough, so containment authority must be pre-approved.

The coverage counts show how many blocks are mapped to each tactic, not how well each block detects it. Validate coverage with BAS and red team exercises (F06) before relying on it.

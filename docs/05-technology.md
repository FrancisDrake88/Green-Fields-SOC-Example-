---
title: Technology and systems
nav_order: 6
---

# Reference technology stack

Vendor-neutral. The same stack serves all models; [model pages](02-model-selection.md#the-three-models) set out how it is deployed (one instance, federated tenants, and so on). MITRE Strategy 8 is the reference.

## Layers

| Layer | Component | Purpose | Capabilities | MITRE ref |
|---|---|---|---|---|
| Collect | Log pipeline (routing, filtering, normalisation) | Controls ingest cost; one schema (e.g. OCSF/ECS) | C25, C31 | §7.1 |
| Collect | EDR/XDR | Endpoint and server telemetry and response | C27, C4 | §7.3 |
| Collect | NDR + DNS + proxy | Network visibility at egress, data centres and cloud | C26 | §7.4 |
| Collect | Passive OT monitoring | ICS asset discovery and anomaly detection | C30 | §7.7 |
| Collect | Cloud-native logs + CNAPP | Cloud control-plane and workload telemetry | C28 | §7.5 |
| Collect | Identity (IdP, AD, PAM logs) + ITDR | Identity-based attack detection | C14 | §7.6 |
| Collect | Email security | Phishing and BEC detection | C1 | — |
| Analyse | SIEM / security data lake | Correlation, search, retention | C1, C12–C14 | §8.2 |
| Analyse | UEBA | Behavioural baselines, insider threat | C15, C18 | §8.3 |
| Analyse | TIP | CTI fusion and distribution | C9–C11 | §6.6 |
| Act | SOAR | Enrichment, automated containment | C1, C4 | §8.5 |
| Act | Case management | System of record, evidence, metrics | C3, C5, C34 | §8.4 |
| Assure | BAS + red team infrastructure | Detection validation | C16 | §11.2–11.4 |
| Assure | Deception platform / honeytokens | High-fidelity tripwires | C17 | §11.5 |
| Assure | Forensics and malware lab (isolated) | Imaging, memory and reverse engineering | C6, C7 | §11.6–11.7 |
| Expose | Vulnerability scanner + EASM + asset inventory | Exposure and asset source of truth | C19–C24 | Table 1 |
| Protect SOC | SOC enclave, PAM, MFA, out-of-band comms | Protect SOC tools from the adversary | C25 | §8.6 |

## Design principles

0. **Classified systems are monitored inside their accredited boundary** with standalone tooling, operated by cleared Government SOC staff. Data does not leave except through approved transfer.
1. **On-prem data platform across three data centres** on a shared virtualisation layer ([SOC infrastructure](37-soc-infrastructure.md)). It is partitioned into workload domains: enterprise, CUI/ITAR (US-person admins) and OT. SaaS-only tools that hold CUI must be FedRAMP Moderate or equivalent.
2. **Detection-as-code.** Rules live in git, are tested in CI against emulation data, and are mapped to ATT&CK.
3. **Tiered retention.** Indicative: 90 days hot, 12 months warm, 3+ years cold/archive. CUI forensic images are kept for at least 90 days (DFARS 7012(e)). Contract terms may extend this.
4. **Automate before hiring.** Run SOAR enrichment on every alert. Pre-approved containment for commodity incidents (MITRE §8.5).
5. **The SOC enclave is out of band** from corporate AD and email, so the SOC keeps working when the enterprise is compromised (MITRE §8.6).
6. **Integrated IT/OT** in one pane, with OT-specific playbooks owned by the OT cell (MITRE §3.1.5).

## Indicative sizing (to validate)

| Item | Estimate | Basis |
|---|---|---|
| Daily ingest | 25 / 40 / 60 TB/day (poor / sufficient / platinum) | 350k endpoints, 50k servers, 20k cloud accounts; industry rule of thumb, not MITRE |
| Endpoints with EDR | ~350k + 50k servers | A1 (confirmed) |
| Cloud accounts | 20k+ | Org-level log aggregation per provider is mandatory; per-account onboarding does not scale |
| OT monitored sites | 100 / 300 / 500+ | A5: BMS on every site; site count unknown |
| SOAR playbooks at Year 1 | 40–60 | Top alert types |

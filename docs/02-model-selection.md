---
title: Model selection
nav_order: 3
---

# Selecting three SOC models

## Candidate models (MITRE Table 2, §3.2.1)

| MITRE model | Eligible? | Reason |
|---|---|---|
| Ad hoc security response | No | Not a standing capability |
| Security as additional duty | No | Small organisations only |
| Distributed SOC | No | Fits small and mid-sized organisations; staff have other duties |
| **Centralised SOC** | **Yes, Model A** | MITRE's most common model; scales to large businesses with a full division of roles (§3.3.3) |
| Federated SOC | **Yes, as Model C** (with a coordinating SOC) | Suited to independent operating units (§3.3.8) |
| Coordinating SOC | Part of Model C | Coordinates situational awareness and incidents; does not direct day-to-day operations of other SOCs (Table 2, §3.3.6) |
| **Hierarchical SOC** | **Yes, Model B** | MITRE cites large multinationals and DoD/DHS-style departments (§3.3.5) |
| National SOC | No | Nation-state level |
| MSSP | No | Excluded: everything is in-house |

MITRE Figure 6 places organisations of this size (100k+ users) in the centralised, hierarchical or coordinating/federated range.

## Selection drivers (MITRE §3.1)

| Driver | This organisation | Pushes toward |
|---|---|---|
| Size and structure (§3.1.1) | 100k+ users, four distinct business lines | Large centralised or hierarchical |
| Risk posture (§3.1.1) | IP, CUI, ITAR, possibly classified | Formal SOC; segregated government cell |
| Constituency closeness (§3.1.1) | Construction sites and labs are remote from IT HQ | Forward-deployed or subordinate SOCs |
| Accountability (§3.1.2) | Needs one authority in incidents | Centralised or hierarchical |
| Services (§3.1.3) | All in-house, including CTI, hunting, red team, VM | Large SOC with specialist sections |
| Efficiency (§3.1.4) | Skills market is tight | Consolidate scarce specialists centrally |
| Scope (§3.1.5) | IT, cloud, mobile and OT | Integrated IT/OT monitoring |

## The three models

| | Model A | Model B | Model C |
|---|---|---|---|
| Name | Large centralised, follow-the-sun | Hierarchical hub and spoke | Coordinating SOC with federated BU SOCs |
| MITRE basis | §3.3.3, §3.6, §3.7 | §3.3.5, Table 3 | §3.3.6, §3.3.8 |
| One-line description | One SOC organisation; three regional ops floors hand off the watch; a US-persons government cell inside it | Global SOC runs enterprise IT and shared specialist services; subordinate SOCs run Government and OT/Construction | Each business line runs its own full SOC; a thin coordinating SOC sets standards and coordinates major incidents |
| Pages | [Model A](10-model-a-centralised.md) | [Model B](11-model-b-hierarchical.md) | [Model C](12-model-c-federated.md) |

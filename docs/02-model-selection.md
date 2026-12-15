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
| Size and structure (§3.1.1) | 100k+ users; 350k endpoints, 50k servers, 20k cloud accounts; four BUs on **shared IT** | Large centralised or hierarchical; against federated |
| Risk posture (§3.1.1) | IP, CUI, ITAR across BUs, classified in several BUs | Formal SOC; cleared, SCIF-based government unit; US-only staffing |
| Constituency closeness (§3.1.1) | Construction sites and labs are remote from IT HQ | Forward-deployed or subordinate SOCs |
| Accountability (§3.1.2) | Needs one authority in incidents | Centralised or hierarchical |
| Services (§3.1.3) | All in-house, including CTI, hunting, red team, VM | Large SOC with specialist sections |
| Efficiency (§3.1.4) | Skills market is tight | Consolidate scarce specialists centrally |
| Scope (§3.1.5) | IT, cloud, mobile and large OT estate (BMS, fuel) with unknown shadow IT/OT | Integrated IT/OT monitoring; OT specialist unit; discovery first |

## The three models

| | Model A | Model B | Model C |
|---|---|---|---|
| Name | Large centralised, US multi-site | Hierarchical hub and spoke | Coordinating SOC with federated BU SOCs |
| MITRE basis | §3.3.3, §3.6, §3.7 | §3.3.5, Table 3 | §3.3.6, §3.3.8 |
| One-line description | One SOC organisation; US ops floors in three time zones; cleared government cell and OT cell inside it | Global SOC runs enterprise IT and shared specialist services; subordinate SOCs run Government and OT/Construction | Each business line runs its own full SOC; a thin coordinating SOC sets standards and coordinates major incidents |
| Pages | [Model A](10-model-a-centralised.md) | [Model B](11-model-b-hierarchical.md) | [Model C](12-model-c-federated.md) |

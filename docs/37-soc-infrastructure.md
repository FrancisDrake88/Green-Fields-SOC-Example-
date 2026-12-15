---
title: SOC infrastructure (3 data centres)
nav_order: 37
---

# SOC infrastructure: on-prem, three data centres, shared virtualisation layer

**Direction (Andrew, 15 Dec 2026):** a VMware-like shared working layer for the SOC environment, at least three data centre sites for redundancy, on-prem for the cyber network.

**Design in one line:** three independent US data centres, each running the same software-defined stack (virtualisation, software-defined storage, networking), joined by a dedicated cyber WAN. Data is replicated across sites at the application layer, so losing any one site loses no data and no capability.

## Sites

| Site | Location (estimate) | Why | Role |
|---|---|---|---|
| DC-1 | Dallas–Fort Worth, TX | Next to the primary ops floor; central US; low hazard | Primary for enterprise workloads |
| DC-2 | Northern Virginia (Ashburn) | Next to the Government SOC and the DC SCIF cluster; carrier density | Primary for the CUI workload domain |
| DC-3 | Phoenix, AZ | Western coverage for the West Coast floor; outside West Coast seismic zones; different power grid | Third replica, quorum, DR |

All three are US-only colocation facilities with US-person-only access to the SOC cages. Inter-site latency is about 25–60 ms, so there are **no stretched clusters**. Each site is its own failure domain, and replication is asynchronous or application-aware.

## Architecture

```mermaid
flowchart TB
  subgraph WAN["Cyber WAN: dedicated, dual carrier, encrypted, separate from corporate"]
    direction LR
    DC1["DC-1 Texas"]
    DC2["DC-2 N. Virginia"]
    DC3["DC-3 Arizona"]
    DC1 <--> DC2
    DC2 <--> DC3
    DC3 <--> DC1
  end
  subgraph SITE["Each site: identical stack"]
    direction TB
    MGMT["Management domain: virtualisation manager, SDN controller, backup, monitoring"]
    WD1["Workload domain: SOC tools: SOAR, case, TIP, UEBA, GRC, BAS"]
    WD2["Workload domain: data platform: hot search nodes, stream pipeline"]
    WD3["Workload domain: analyst VDI"]
    WD4["Workload domain: CUI/ITAR, separate admins, US persons"]
    WD5["Workload domain: OT partition, one-way ingress"]
    OBJ["Object storage: warm and cold tiers, erasure coded across 3 sites"]
    IMM["Immutable backup vault + offline copy"]
  end
  FLOORS["Ops floors: Texas, West Coast, NoVA"] --> WAN
  CORP["Corporate network and cloud: telemetry in"] -- "one-way collectors" --> WAN
  OTG["OT one-way gateways"] --> WAN
  WAN --> SITE
  SCIF["Classified systems in 50 SCIFs"] -. "no connection" .- WAN
```

## Shared virtualisation layer

| Element | Design | Notes |
|---|---|---|
| Hypervisor and management | VMware Cloud Foundation **or equivalent** (Nutanix AHV, Red Hat OpenShift Virtualization). One manager per site, federated view across sites | Broadcom VCF is about $350–400 per core per year at list, with a 16-core-per-CPU minimum (Redress Compliance, 2026). Keep a second platform qualified to limit lock-in |
| Workload domains | Management, SOC tools, data platform, VDI, CUI/ITAR, OT: separate clusters per site | The CUI domain has its own admin realm and US-person administrators |
| Storage | Hyperconverged NVMe for VMs and hot data; S3-compatible object storage for warm and cold | Object erasure-coded across 3 sites |
| Networking | Spine-leaf per site; micro-segmentation; dedicated DCI | No route to corporate AD; corporate traffic only through collectors and approved SOAR API paths |
| Identity | SOC identity realm (MITRE §8.6) with replicas at all 3 sites; phishing-resistant MFA; PAM | Break-glass accounts and offline runbooks at every site |
| Containers | Kubernetes on the virtualisation layer for pipeline and detection services | GitOps, from the same repo as detection-as-code |

## Data resilience

| Data | Placement | Site-loss behaviour |
|---|---|---|
| Ingest buffer | Replicated message queue across 3 sites | No loss; collectors fail over to surviving sites |
| Hot search (90 days) | 2 searchable copies, never both in the same site | Search continues from the surviving copy; re-replicates |
| Warm (12 months) and cold (3+ years) | Object storage erasure-coded across 3 sites | Readable with one site down |
| SOAR, case, TIP, GRC databases | Primary at one site, asynchronous replicas at the other two | Failover ≤ 1 h; RPO ≤ 5 min |
| Backups | Immutable vault at each site plus a monthly offline copy (3-2-1-1-0) | Recovery from ransomware of the SOC itself |

## Resilience targets by tier

| | Poor | Sufficient | Platinum |
|---|---|---|---|
| Sites | 3, minimal headroom | 3; each sized to carry 50% of peak, so any two carry 100% | 3 sized to survive two-site loss at 50% capacity, plus a 4th standby site |
| Hot copies | 1 searchable + object | 2 searchable | 3 searchable (one per site) |
| Watch RTO after site loss | 4 h, degraded search | ≤ 1 h, full capability | ≤ 15 min, automatic |
| RPO | 1 h | ≤ 5 min | ~0 for ingest; ≤ 1 min for tools |
| DR test | Annual tabletop | Annual live site failover | Quarterly live failover |

## Sizing (sufficient tier, estimates)

| Item | Basis | Estimate |
|---|---|---|
| Ingest | [Technology](05-technology.md) | 40 TB/day |
| Hot data (90 days) | 40 TB/day × 90 × 0.5 compression/index × 2 copies | ~3.6 PB NVMe |
| Warm and cold object | 12 months warm + 3 years cold at ~0.15 compression, ×1.5 erasure overhead | ~10 PB usable, ~15 PB raw |
| Data platform nodes | ~1 TB/day per node per copy | ~90 |
| Pipeline nodes | Stream processing and queue | ~30 |
| Tool and management hosts | SOAR, case, TIP, UEBA, GRC, BAS, management, identity | ~45 |
| VDI hosts | ~650 users, ~50 per host, N+1 per site | ~27 |
| Object storage nodes | ~0.5 PB raw each | ~30 |
| **Total servers** | | **~220 (~75 per site)** |
| Licensed cores | ~190 virtualised hosts × 64 cores | ~12,000 |
| Racks and power | ~10 racks per site at ~15 kW | ~150 kW per site |

## Cost (included in the cost model)

| Item | $M/yr (sufficient) | Basis |
|---|---|---|
| Hardware (~$14M capex over 5 years) | 2.8 | Servers ~$7.7M, object storage ~$2.3M, network and security ~$4M |
| Virtualisation licences | 3.0 | ~12,000 cores at ~$250 per core net of enterprise discount (list $350–400) |
| Hardware support | 2.0 | ~15% of capex |
| Colocation (3 sites × ~10 racks) | 1.1 | ~$3k per rack per month |
| Cyber WAN | 1.5 | Dual-carrier DCI between DCs plus links to ops floors and the SCIF cluster |
| Backup vault and offline copies | 0.5 | — |
| **Total** | **~11** | Poor ~7, platinum ~16 |

**People:** a new **SOC infrastructure** team (virtualisation, storage, network, DC operations) of ~22 FTE at the sufficient tier: 18 enterprise and 4 US-person CUI-domain administrators. Remote hands come from the colocation provider.

**Effect on other components:** SIEM/data-lake software is now licensed for on-prem use, and its line in the cost model drops to $2.5M / $4M / $6M by tier. SaaS-only tools (EDR consoles, email security) stay SaaS; where they hold CUI they must be FedRAMP Moderate or equivalent (DFARS 7012).

## Model differences

| | Model A | Model B |
|---|---|---|
| Ownership | One infrastructure team runs all 3 sites | The Global SOC runs the 3 sites; the Government SOC administers the CUI workload domain; the OT SOC administers the OT domain |
| Ops floors | Texas, West Coast, NoVA all on the cyber WAN | Same |

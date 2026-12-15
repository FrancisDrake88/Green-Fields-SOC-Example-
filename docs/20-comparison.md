---
title: Comparison
nav_order: 20
---

# Comparison and recommendation

## Scorecard

Scores run 1 (weak) to 5 (strong). The weights are a first guess; [open questions](08-open-questions.md) item D1 asks you to confirm them.

| Criterion | Weight | A Centralised | B Hierarchical | C Federated | Source |
|---|---|---|---|---|---|
| Incident authority and unity of command | 20% | 5 | 4 | 2 | MITRE §3.3, §3.3.8 |
| Government compliance fit (CMMC, ITAR, DFARS) | 20% | 3 | 5 | 5 | 32 CFR 170; 22 CFR 120 |
| BU and OT context | 15% | 2 | 4 | 5 | MITRE §3.1.1, §3.1.5 |
| Cost and headcount efficiency | 15% | 5 | 4 | 2 | MITRE §3.1.4 |
| Talent depth and retention | 10% | 5 | 4 | 2 | MITRE §4.3 |
| Resilience and continuity | 10% | 3 | 4 | 4 | MITRE §3.7 |
| Speed to stand up | 10% | 5 | 4 | 2 | — |
| **Weighted score** | | **3.95** | **4.20** | **3.25** | |

## Key figures

| | A | B | C |
|---|---|---|---|
| Indicative FTE | 200 | 215 | 230 |
| 24x7 seat pools | 1 follow-the-sun + 1 Gov | 1 follow-the-sun + 1 Gov + OT 12x7 | 3 × 24x7 + 1 × 12x5 |
| SIEM instances | 1 (2 tenants) | 1 (3 tenants) | 4 + coordinating |
| Leaders (L5) | 9 | 11 | ~17 |

## Recommendation

Adopt **Model B**. Build it in phases:

1. **0–12 months:** Global SOC core (triage, IR, platform, CTI) and the Government SOC, because CMMC Phase 2 (10 Nov 2026) is already in force for new DoD contracts. OT monitoring starts at the 5 to 10 highest-risk sites, with an OT lead in post.
2. **12–24 months:** hunting, detection engineering at scale, red and purple teams, EMEA and APAC hubs live, OT SOC stood up.
3. **24–36 months:** deception, data science, advanced maturity across Table 1. Independent maturity assessment (MITRE §10.2).

The same phasing also works for Model A if you pick it. Model A becomes B later by promoting the Government Cell and OT Cell to subordinate SOCs.

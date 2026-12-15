---
title: Overview
nav_order: 1
---

# Greenfield SOC operating model

Draft v0.5, 15 December 2026. Assumes 50 existing SCIFs across the full classification profile, clustered around DC. **Models A and B are both developed in full at three cost tiers; C is rejected.** Adds the accreditation (ATO/ATC) function. Updated with Andrew's answers on scale, IT estate, government work up to TS/SCI, OT and utility sites, US locations, full cyber scope, and budget tiers. Remaining guesses are in [open questions](08-open-questions.md).

## Bottom line

- **Vital OT can be cut off and rebuilt.** Following ASD's [CI Fortify](41-ot-continuity-ci-fortify.md), about 25 vital sites can be isolated for 3 months and rebuilt from offline backups; +6 OT resilience FTE and ~$1.4M a year.
- **Attack surface reduction is built in.** A standing [LASR programme](40-attack-surface-reduction.md) removes attack paths before agentic attackers find them; the exposure function grows by about 10 FTE.
- **Two models, each developed in full at three cost tiers** (poor, sufficient, platinum):
  - **[Model A, centralised](10-model-a-centralised.md):** one SOC organisation with cleared Government and OT cells. 465 / 672 / 901 FTE.
  - **[Model B, hierarchical](11-model-b-hierarchical.md):** a Global SOC with a cleared Government SOC (across 50 existing SCIFs) and an OT/Construction SOC under it. 472 / 683 / 919 FTE.
- **Tier drives cost far more than model.** Within a tier, A and B differ by about 3%. See the table below and [how they differ](20-comparison.md).
- **Model C, federated, is rejected.** IT is shared, it costs the most, and it has the weakest authority.
- **US-only SOC** because of ITAR across the BUs. 24x7 from Texas, NoVA and the West Coast.
- **First workstream: discovery** of shadow IT and OT.
- **Scope is full cyber.** SOC, GRC, IAM ops, network security ops, security engineering, BU security partners, and [accreditation](13-accreditation.md) (internal ATO/ATC sign-off; support for government AOs).

<!-- BEGIN:summary -->
| Model | Poor FTE | Poor $M/yr | Sufficient FTE | Sufficient $M/yr | Platinum FTE | Platinum $M/yr |
|---|---|---|---|---|---|---|
| A: Centralised, US multi-site | 465 | 145 | 672 | 240 | 901 | 362 |
| B: Hierarchical hub and spoke | 472 | 150 | 683 | 248 | 919 | 375 |
| C: Coordinating + federated BU SOCs | 507 | 167 | 728 | 275 | 978 | 415 |
<!-- END:summary -->

All figures are estimates from the parametric model in `model/soc_model.py`. See [budget tiers](06-budget-tiers.md) for what each tier buys.

## Pages

1. [A3 Operating Model Canvas](canvas/): print landscape on A3.
2. Building blocks: [assumptions](01-assumptions.md), [model selection](02-model-selection.md), [capabilities](03-capabilities.md), [roles and levels](04-roles-and-levels.md), [technology](05-technology.md), [budget tiers](06-budget-tiers.md), [classified and OT design](09-government-and-ot.md), [accreditation](13-accreditation.md).
3. Designs: [Model A](10-model-a-centralised.md), [Model B](11-model-b-hierarchical.md), [Model C](12-model-c-federated.md).
4. Operating model detail: [functional view](30-functional-view.md); workflows for [ingestion](31-workflow-ingestion.md), [24x7 monitoring](32-workflow-monitoring.md), [incident response](33-workflow-incident-response.md) and [new BU projects](34-workflow-bu-project.md); [tech map](35-tech-map.md); [SOC infrastructure: 3 data centres](37-soc-infrastructure.md); [value stream maps](36-value-stream-maps.md); executive explainer: [incident response as risk reduction](explainers/ir-risk/); [chargeback option paper](38-chargeback.md).
5. [Comparison](20-comparison.md), [open questions](08-open-questions.md), [references](references.md).

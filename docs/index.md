---
title: Overview
nav_order: 1
---

# Greenfield SOC operating model

Draft v0.2, 15 December 2026. Updated with Andrew's answers on scale, IT estate, government work, OT, locations, scope and budget tiers. Remaining guesses are in [open questions](08-open-questions.md).

## Bottom line

- **Recommended: Model B, hierarchical, at the sufficient tier.** That is about 405 FTE and about $150M/yr run cost. It has a Global SOC over the shared enterprise estate and two subordinate SOCs. The **Government SOC** is cleared and SCIF-based, with separate CUI and classified watch pools. The **OT/Construction SOC** covers BMS, fuel and site systems.
- **Fallback at a poor budget: Model A, centralised.** Highest coverage per dollar; it can grow into B later.
- **Model C, federated, is not recommended.** All IT is shared, so federating SOCs over it splits ownership of one estate (MITRE §3.3.8). It is also the most expensive.
- **The SOC is US-only.** ITAR data across the BUs rules out offshore follow-the-sun. 24x7 runs from Texas, NoVA and the West Coast.
- **First workstream: discovery.** Shadow IT and OT are unknown. You cannot monitor what you have not found (MITRE Strategy 1).

<!-- BEGIN:summary -->
| Model | Poor FTE | Poor $M/yr | Sufficient FTE | Sufficient $M/yr | Platinum FTE | Platinum $M/yr |
|---|---|---|---|---|---|---|
| A: Centralised, US multi-site | 271 | 89 | 392 | 145 | 536 | 220 |
| B: Hierarchical hub and spoke | 276 | 93 | 405 | 152 | 557 | 231 |
| C: Coordinating + federated BU SOCs | 312 | 107 | 450 | 174 | 616 | 263 |
<!-- END:summary -->

All figures are estimates from the parametric model in `model/soc_model.py`. See [budget tiers](06-budget-tiers.md) for what each tier buys.

## Pages

1. [A3 Operating Model Canvas](canvas/): print landscape on A3.
2. Building blocks: [assumptions](01-assumptions.md), [model selection](02-model-selection.md), [capabilities](03-capabilities.md), [roles and levels](04-roles-and-levels.md), [technology](05-technology.md), [budget tiers](06-budget-tiers.md).
3. Designs: [Model A](10-model-a-centralised.md), [Model B](11-model-b-hierarchical.md), [Model C](12-model-c-federated.md).
4. [Comparison](20-comparison.md), [open questions](08-open-questions.md), [references](references.md).

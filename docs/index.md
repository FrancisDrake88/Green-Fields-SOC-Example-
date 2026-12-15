---
title: Overview
nav_order: 1
---

# Greenfield SOC operating model

Draft v0.1, 15 December 2026. This is a skeleton built on informed guesses. [Open questions](08-open-questions.md) lists what needs to be confirmed.

## Bottom line

- **Recommended: Model B, hierarchical hub and spoke.** It has one Global SOC and two subordinate SOCs: Government (US persons only) and OT/Construction. ITAR and CUI rules force a separate US-persons government cell in every model. Model B makes that cell explicit and gives it proper governance, without paying for four complete SOCs.
- **Fallback: Model A, centralised follow-the-sun.** It is cheapest and simplest. It fits if the business units run on shared IT and the government footprint is small.
- **Not recommended unless business units are legally or operationally separate: Model C, federated.** It has the highest headcount, duplicated tooling, and authority conflicts during incidents (MITRE §3.3.8).

| | A: Centralised | B: Hierarchical | C: Federated |
|---|---|---|---|
| Indicative FTE | ~200 | ~215 | ~230 |
| SOCs / ops floors | 1 SOC, 3 hubs + gov cell | 1 Global + 2 subordinate | 4 BU SOCs + coordinating |
| Fit to government obligations | Adequate (cell) | Strong | Strong |
| Unity of command in incidents | Strongest | Strong | Weakest |
| Closeness to BU context | Weakest | Good | Strongest |

FTE figures are indicative, using MITRE's sizing factors (§4.5) and ~4.8 FTE per 24x7 seat (§3.6). See [comparison](20-comparison.md).

## Deliverables

1. [A3 Operating Model Canvas](canvas/), print landscape on A3.
2. Shared building blocks: [assumptions](01-assumptions.md), [model selection](02-model-selection.md), [capabilities](03-capabilities.md), [roles and levels](04-roles-and-levels.md), [technology](05-technology.md).
3. Top-level designs: [Model A](10-model-a-centralised.md), [Model B](11-model-b-hierarchical.md), [Model C](12-model-c-federated.md).
4. [Comparison](20-comparison.md) and [open questions](08-open-questions.md).

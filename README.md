# Greenfield SOC operating model

Design work for a fully in-house Security Operations Centre (SOC) at a US multinational with 100k+ employees, spanning R&D, construction, training and government programmes.

Status: **draft v0.5**. Models A and B both developed in full at poor / sufficient / platinum; C rejected. Numbers are informed estimates pending the open questions in [`docs/08-open-questions.md`](docs/08-open-questions.md).

## Contents

| Path | What |
|---|---|
| [`docs/canvas/`](docs/canvas/index.html) | One-page Operating Model Canvas, A3 landscape; print-ready [PDF](docs/canvas/soc-operating-model-canvas-A3.pdf) |
| [`docs/01-assumptions.md`](docs/01-assumptions.md) | Working assumptions and regulatory drivers |
| [`docs/02-model-selection.md`](docs/02-model-selection.md) | Why these three SOC models |
| [`docs/03-capabilities.md`](docs/03-capabilities.md) | Capability requirements (MITRE Table 1, NIST CSF 2.0) |
| [`docs/04-roles-and-levels.md`](docs/04-roles-and-levels.md) | Role catalogue, NICE mapping, seniority bands |
| [`docs/05-technology.md`](docs/05-technology.md) | Reference technology stack |
| [`docs/06-budget-tiers.md`](docs/06-budget-tiers.md) | Poor / sufficient / platinum headcount and run cost |
| [`docs/09-government-and-ot.md`](docs/09-government-and-ot.md) | Classified estate (50 existing SCIFs); OT and isolated utility sites |
| [`docs/10-model-a-centralised.md`](docs/10-model-a-centralised.md) | Model A: large centralised, US multi-site |
| [`docs/11-model-b-hierarchical.md`](docs/11-model-b-hierarchical.md) | Model B: hierarchical hub and spoke |
| [`docs/12-model-c-federated.md`](docs/12-model-c-federated.md) | Model C: coordinating SOC with federated BU SOCs (rejected) |
| [`docs/13-accreditation.md`](docs/13-accreditation.md) | ATO/ATC accreditation function |
| [`docs/20-comparison.md`](docs/20-comparison.md) | How A and B differ; characteristics profile |
| [`docs/30-functional-view.md`](docs/30-functional-view.md) | Functions, interaction map, handoff matrix |
| [`docs/31-workflow-ingestion.md`](docs/31-workflow-ingestion.md) … [`34`](docs/34-workflow-bu-project.md) | Workflows: ingestion, 24x7 monitoring, incident response, new BU project (swimlanes, queues, SLAs) |
| [`docs/35-tech-map.md`](docs/35-tech-map.md) | Tech map: architecture, data flows, tool-to-function map |
| [`docs/37-soc-infrastructure.md`](docs/37-soc-infrastructure.md) | On-prem SOC infrastructure: 3 data centres, virtualisation layer, cyber WAN |
| [`docs/36-value-stream-maps.md`](docs/36-value-stream-maps.md) | Lean value stream maps for the four workflows ([A3 PDF](docs/vsm/soc-value-stream-maps-A3.pdf)) |
| [`docs/explainers/ir-risk/`](docs/explainers/ir-risk/index.html) | C-suite explainer: incident response as risk reduction over time |
| [`docs/38-chargeback.md`](docs/38-chargeback.md) | Chargeback option paper for BU projects; rate card from [`model/chargeback.py`](model/chargeback.py) |
| [`docs/08-open-questions.md`](docs/08-open-questions.md) | Questions to close |
| [`docs/references.md`](docs/references.md) | Sources |
| [`model/vsm.py`](model/vsm.py) | Value stream map generator (SVG + A3 print page) |
| [`model/soc_model.py`](model/soc_model.py) | Parametric headcount and cost model; run `python3 model/soc_model.py` to regenerate the tables |

## Website

`docs/` is a Jekyll site ([Just the Docs](https://just-the-docs.com/) theme). To publish: repo Settings → Pages → Deploy from branch → `main` / `/docs`. GitHub Pages on a private repo needs a paid GitHub plan; on a free plan make the repo public first.

Local preview:

```sh
cd docs
gem install bundler jekyll jekyll-remote-theme
jekyll serve
```

## Method

Unknown quantities are estimated from the enterprise's size and logged in [`docs/08-open-questions.md`](docs/08-open-questions.md). Only direction-setting decisions go back to the owner.

1. Operating Model Canvas (Campbell, Gutierrez, Lancelott 2017): value proposition plus POLISM (Processes, Organisation, Locations, Information, Suppliers, Management system).
2. MITRE *11 Strategies of a World-Class Cybersecurity Operations Center* (2022) for SOC models, functions, staffing and tooling.
3. NIST CSF 2.0, NIST SP 800-61r3, NICE Framework, MITRE ATT&CK for capability, process and workforce mapping.

## Website and pitch

- `site/`: full phone-friendly website built from `docs/` (`python3 model/build_site.py --mmdc <path to mmdc>`). Open `site/index.html`. `site-single/index.html` is the same site as one file with `#section` navigation, for hosts that serve a single page.
- `docs/pitch/index.html`: five Cs executive pitch (Context, Challenge, Choices, Cost, Commitment).
- `docs/39-headcount-by-level.md`: headcount for every function at every level, associate to CISO, with one-line role descriptions (`model/levels.py`).
- `docs/40-attack-surface-reduction.md`: LASR attack surface reduction programme (layers to owners, starting points, cadence, people, metrics).
- `docs/41-ot-continuity-ci-fortify.md`: ASD CI Fortify applied to vital OT sites: 3-month isolation, rebuild, US and Australian cross-references.
- `docs/42-attack-map.md` + `docs/attack-map/`: interactive technology block map against MITRE ATT&CK tactics and six attack paths (prevent / detect / respond, gaps).
- `model/project_demand.py`: FTE needed for new BU projects by volume, tier and complexity; writes into the chargeback page.

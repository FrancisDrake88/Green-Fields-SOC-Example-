"""Parametric headcount and cost model for the three SOC options.

Edit the parameters below, then run:  python3 model/soc_model.py
The script rewrites the marked blocks
(<!-- BEGIN:x --> ... <!-- END:x -->) in the model, comparison and index pages.
All figures are planning estimates, not quotes.
"""
import pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"

FUNCS = [  # key, label, poor multiplier, platinum multiplier
    ("lead", "Leadership", 0.8, 1.2),
    ("govn", "Governance, metrics, training, comms, liaison", 0.6, 1.4),
    ("tri", "Triage (24x7 watch)", 0.85, 1.3),
    ("ir", "Incident response (T2-T3)", 0.7, 1.3),
    ("mim", "Major incident management", 0.7, 1.3),
    ("fm", "Forensics and malware", 0.5, 1.4),
    ("cti", "Threat intelligence contextualisation (collection outsourced)", 0.5, 1.5),
    ("hunt", "Threat hunting", 0.33, 1.6),
    ("det", "Detection engineering and data science", 0.7, 1.4),
    ("off", "Offensive and assurance (red, purple, BAS)", 0.4, 1.6),
    ("ins", "Insider threat", 0.7, 1.3),
    ("dec", "Deception", 0.0, 2.0),
    ("vm", "Vulnerability, exposure and attack surface reduction (LASR)", 0.7, 1.3),
    ("plat", "Platform engineering (SOC environment and tooling)", 0.8, 1.25),
    ("sens", "Sensor and EDR deployment engineering", 0.7, 1.3),
    ("pipe", "Data ingestion and pipeline engineering", 0.8, 1.3),
    ("ot", "OT engineering, site support and resilience (CI Fortify)", 0.6, 1.6),
    ("grc", "GRC, compliance and ISSM/ISSO", 0.7, 1.3),
    ("iam", "IAM operations (IGA, PAM, access reviews)", 0.8, 1.2),
    ("net", "Network security operations (firewall, proxy, WAF)", 0.8, 1.2),
    ("bisp", "BU security partners and project security engineers", 0.5, 1.5),
    ("acc", "Security accreditation (ATO/ATC assessment and sign-off)", 0.7, 1.3),
    ("infra", "SOC infrastructure (virtualisation, storage, network, 3 data centres)", 0.8, 1.2),
]

# Sufficient-tier FTE by unit, in FUNCS order.
MODELS = {
    "A": {
        "name": "Centralised, US multi-site",
        "units": {
            "Core": [13, 11, 40, 30, 6, 11, 8, 15, 24, 19, 8, 3, 39, 24, 18, 14, 0, 30, 35, 25, 20, 12, 18],
            "Government cell": [2, 2, 25, 16, 2, 3, 3, 3, 3, 3, 5, 1, 5, 4, 3, 3, 0, 25, 4, 3, 4, 20, 4],
            "OT cell": [1, 1, 15, 12, 1, 0, 1, 1, 2, 2, 0, 0, 6, 3, 6, 2, 34, 3, 2, 6, 6, 2, 0],
        },
        "cleared": ["Government cell"],
        "tech_factor": 1.00, "floors_sites": 3,
    },
    "B": {
        "name": "Hierarchical hub and spoke",
        "units": {
            "Global SOC": [12, 10, 40, 30, 6, 10, 7, 14, 22, 18, 8, 3, 38, 22, 18, 14, 0, 30, 35, 25, 20, 12, 18],
            "Government SOC": [4, 4, 25, 16, 2, 4, 4, 4, 4, 4, 5, 1, 6, 5, 3, 3, 0, 25, 4, 3, 4, 20, 4],
            "OT/Construction SOC": [3, 2, 15, 12, 1, 0, 2, 2, 4, 3, 0, 0, 7, 3, 6, 2, 36, 3, 2, 6, 6, 2, 0],
        },
        "cleared": ["Government SOC"],
        "tech_factor": 1.05, "floors_sites": 4,
    },
    "C": {
        "name": "Coordinating + federated BU SOCs",
        "units": {
            "Coordinating SOC": [10, 8, 6, 8, 4, 6, 4, 6, 4, 10, 3, 2, 8, 6, 2, 4, 0, 14, 20, 10, 4, 6, 6],
            "Corporate & R&D SOC": [5, 4, 30, 20, 2, 3, 4, 8, 14, 3, 5, 1, 21, 12, 12, 8, 0, 8, 15, 10, 10, 6, 8],
            "Government SOC": [4, 4, 25, 16, 2, 4, 4, 4, 4, 4, 5, 1, 6, 5, 3, 3, 0, 25, 4, 3, 4, 20, 4],
            "Construction SOC": [4, 3, 20, 14, 1, 0, 3, 3, 6, 3, 1, 0, 14, 6, 8, 3, 38, 4, 3, 8, 8, 3, 3],
            "Training SOC": [3, 2, 10, 6, 1, 0, 2, 2, 3, 1, 1, 0, 5, 3, 3, 2, 0, 3, 3, 3, 4, 1, 0],
        },
        "cleared": ["Government SOC"],
        "tech_factor": 1.25, "floors_sites": 6,
    },
}

# Minimum triage FTE per unit at any tier: 2 analysts per 24x7 seat pool, ~4.8-5 FTE per seat (MITRE 3.6).
# Government units run two pools (unclassified/CUI and classified), so 20.
TRIAGE_FLOOR = {"Government": 20, "OT": 10, "Construction": 10, "Training": 10, "Coordinating": 5}
DEFAULT_TRIAGE_FLOOR = 10

TIERS = ["Poor", "Sufficient", "Platinum"]

# Fully loaded cost per FTE, USD. Basis: BLS median for information security analysts $129,180 (May 2025),
# uplifted for seniority mix and metro location, then x1.35 for benefits and overhead.
LOADED_FTE = {"Poor": 185_000, "Sufficient": 210_000, "Platinum": 235_000}
CLEARED_PREMIUM = {"Poor": 0.25, "Sufficient": 0.30, "Platinum": 0.35}  # TS/SCI-heavy workforce (50 existing SCIFs, full profile)
TRAINING_PER_FTE = {"Poor": 6_000, "Sufficient": 12_000, "Platinum": 18_000}

# Technology run cost, USD millions per year, before the model's tech_factor.
TECH = {
    #                        Poor  Suff  Plat
    "Data platform software (SIEM/lake, on-prem licence)": (2.5, 4.0, 6.0),  # 25 / 40 / 60 TB/day; infrastructure costed separately
    "On-prem SOC infrastructure: 3 DCs, virtualisation layer, storage, cyber WAN, colo": (7.0, 11.0, 16.0),  # see docs/37
    "EDR/XDR (400k endpoints+servers)": (18.0, 22.0, 28.0),  # $45 / $55 / $70 per asset
    "NDR + OT monitoring": (4.0, 10.0, 16.0),          # enterprise NDR ~$3M + OT: poor 50 major; suff 75 major @~$60k + 100 BMS @~$15k + ~$0.5M backhaul for 15 isolated sites; plat higher spec
    "IAM, GRC and network security management tooling": (5.0, 8.0, 12.0),
    "Outsourced CTI: Mandiant intelligence subscription + analyst services (estimate, not a quote)": (2.0, 3.5, 5.0),
    "Classified enclave monitoring tooling (~150 systems in 50 SCIFs)": (2.0, 4.0, 6.0),  # IGA, PAM, GRC platform, firewall policy mgmt; excludes firewall hardware
    "OT resilience (CI Fortify): offline gold backups, pre-positioned spares, site-local monitoring kits": (0.6, 1.4, 2.5),  # 10 / 25 / 75 vital sites; ~$250k kit per site amortised 5 yrs + upkeep
    "Other tooling (SOAR, TIP, CNAPP, ITDR, VM, EASM, BAS, UEBA, deception)": (8.0, 14.0, 22.0),
}
SCIFS = {"Poor": 1, "Sufficient": 2, "Platinum": 3}
SCIF_COST_M = 0.6              # per SOC-occupied SCIF per year: allocation of existing SCIF space, upkeep and accreditation (no new builds)
FLOOR_COST_M = {"Poor": 0.6, "Sufficient": 0.8, "Platinum": 1.1}  # per ops site per year


def fte(model, tier):
    out = {}
    for unit, row in MODELS[model]["units"].items():
        vals = []
        for (key, _, pm, xm), base in zip(FUNCS, row):
            m = {"Poor": pm, "Sufficient": 1.0, "Platinum": xm}[tier]
            v = round(base * m)
            if key == "tri" and base:
                floor = next((f for k, f in TRIAGE_FLOOR.items() if k in unit), DEFAULT_TRIAGE_FLOOR)
                v = max(v, floor)
            vals.append(v)
        out[unit] = vals
    return out


def cost(model, tier):
    m = MODELS[model]
    units = fte(model, tier)
    total = sum(sum(v) for v in units.values())
    cleared = sum(sum(units[u]) for u in m["cleared"])
    people = (total * LOADED_FTE[tier] + cleared * LOADED_FTE[tier] * CLEARED_PREMIUM[tier]) / 1e6
    training = total * TRAINING_PER_FTE[tier] / 1e6
    ti = TIERS.index(tier)
    tech = sum(v[ti] for v in TECH.values()) * m["tech_factor"]
    fac = SCIFS[tier] * SCIF_COST_M + m["floors_sites"] * FLOOR_COST_M[tier]
    return dict(fte=total, cleared=cleared, people=people, training=training, tech=tech,
                fac=fac, total=people + training + tech + fac)


def unit_table(model):
    out = []
    for tier in TIERS:
        units = fte(model, tier)
        names = list(units)
        c = cost(model, tier)
        out += [f"### {tier} tier: {c['fte']} FTE, about ${c['total']:.0f}M/yr", "",
                "| Function | " + " | ".join(names) + " | Total |",
                "|---|" + "---|" * (len(names) + 1)]
        for i, (_, label, _, _) in enumerate(FUNCS):
            row = [units[n][i] for n in names]
            if sum(row) == 0:
                continue
            out.append(f"| {label} | " + " | ".join(str(x) if x else "-" for x in row) + f" | {sum(row)} |")
        tot = [sum(units[n]) for n in names]
        out.append("| **Total** | " + " | ".join(f"**{x}**" for x in tot) + f" | **{sum(tot)}** |")
        out += ["", f"Cleared staff: {c['cleared']}. Run cost ($M/yr): people {c['people']:.0f}, training {c['training']:.1f}, "
                f"technology {c['tech']:.0f}, facilities and SCIFs {c['fac']:.1f}. **Total {c['total']:.0f}.**", ""]
    return "\n".join(out).rstrip()


def summary_table():
    l = ["| Model | " + " | ".join(f"{t} FTE | {t} $M/yr" for t in TIERS) + " |",
         "|---|" + "---|" * (2 * len(TIERS))]
    for k, m in MODELS.items():
        cells = []
        for t in TIERS:
            c = cost(k, t)
            cells += [str(c["fte"]), f"{c['total']:.0f}"]
        l.append(f"| {k}: {m['name']} | " + " | ".join(cells) + " |")
    return "\n".join(l)


def tier_page():
    s = ["## Summary (run cost, USD millions per year, steady state)", "", summary_table(), "",
         "## Breakdown by model and tier", "","| Model | Tier | FTE | Cleared | People | Training | Technology | Facilities and SCIF | Total |",
          "|---|---|---|---|---|---|---|---|---|"]
    for k in MODELS:
        for t in TIERS:
            c = cost(k, t)
            s.append(f"| {k} | {t} | {c['fte']} | {c['cleared']} | {c['people']:.0f} | {c['training']:.1f} | "
                     f"{c['tech']:.0f} | {c['fac']:.1f} | **{c['total']:.0f}** |")
    s += ["", "## Key parameters", "",
          "| Parameter | Poor | Sufficient | Platinum | Basis |", "|---|---|---|---|---|",
          f"| Loaded cost per FTE | ${LOADED_FTE['Poor']:,} | ${LOADED_FTE['Sufficient']:,} | ${LOADED_FTE['Platinum']:,} | BLS median $129,180 (May 2025), seniority and metro uplift, x1.35 overhead |",
          f"| Cleared-staff premium | {CLEARED_PREMIUM['Poor']:.0%} | {CLEARED_PREMIUM['Sufficient']:.0%} | {CLEARED_PREMIUM['Platinum']:.0%} | Estimate; rises with TS/SCI share |",
          f"| SCIFs | {SCIFS['Poor']} | {SCIFS['Sufficient']} | {SCIFS['Platinum']} | ${SCIF_COST_M}M/yr each, amortised |"]
    for name, v in TECH.items():
        s.append(f"| {name} ($M/yr) | {v[0]} | {v[1]} | {v[2]} | See comment in script |")
    s.append("| Tech multiplier by model | A 1.00 | B 1.05 | C 1.25 | Extra instances and tenants |")
    return "\n".join(s)


def replace_block(path, tag, body):
    txt = path.read_text()
    pat = re.compile(rf"(<!-- BEGIN:{tag} -->\n).*?(<!-- END:{tag} -->)", re.S)
    if not pat.search(txt):
        raise SystemExit(f"marker {tag} missing in {path}")
    path.write_text(pat.sub(lambda m: m.group(1) + body + "\n" + m.group(2), txt))


if __name__ == "__main__":
    replace_block(DOCS / "06-budget-tiers.md", "tiers", tier_page())
    for k, f in {"A": "10-model-a-centralised.md", "B": "11-model-b-hierarchical.md", "C": "12-model-c-federated.md"}.items():
        replace_block(DOCS / f, "hc", unit_table(k))
    for f in ["index.md", "20-comparison.md"]:
        replace_block(DOCS / f, "summary", summary_table())
    print(summary_table())

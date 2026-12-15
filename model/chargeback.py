"""Chargeback rate card for BU project services, derived from the cost model.

Run: python3 model/chargeback.py  (rewrites the <!-- BEGIN:cb --> block in docs/38-chargeback.md)
All figures are planning estimates.
"""
import pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import soc_model as m

ROOT = pathlib.Path(__file__).resolve().parent.parent
PRODUCTIVE_HOURS = 1600          # billable hours per FTE per year
OVERHEAD = 0.20                  # tooling, management, facilities share on top of loaded cost

# Effort per service (hours), by role type: (standard hours, cleared hours, external pass-through $)
SERVICES = [
    ("Light-tier project (self-assessment + ATC)", 24, 0, 0, "Funded centrally (charged at $0) so BUs never skip registration"),
    ("Standard-tier project (design review, build support, test, ATC)", 200, 0, 0, "Fixed price per project"),
    ("Full-tier project, commercial (RMF, independent assessment, internal ATO)", 900, 0, 0, "Fixed price per project"),
    ("Full-tier project, government CUI (agency or DoD ATO support)", 400, 600, 0, "Fixed price; see CAS note"),
    ("Full-tier project, classified system (DCSA / IC / SAP ATO support)", 100, 1000, 0, "Fixed price; cleared staff; see CAS note"),
    ("Penetration test, application or cloud (per test)", 120, 0, 0, "Per test"),
    ("Penetration test, OT / site (per test)", 160, 0, 0, "Per test; includes safety review"),
    ("Monitoring onboarding, known source type (per system)", 16, 0, 0, "One-off"),
    ("Monitoring onboarding, new source type", 200, 0, 0, "One-off"),
    ("New construction or OT site kit (sensors, install, ATC)", 160, 0, 45000, "One-off; hardware passed through at cost"),
    ("New BMS-only site kit", 40, 0, 9000, "One-off; hardware passed through at cost"),
    ("Additional security engineer embedded in a programme (per month)", 133, 0, 0, "Time and materials"),
]
# Recurring run charges for project-added scope (per year)
RECURRING = [
    ("Monitoring of project-added log volume, per GB/day", "ingest"),
    ("OT site monitoring, major site", 25000),
    ("OT site monitoring, BMS-only site", 6000),
]
# Annual volumes (estimates) for the revenue estimate
VOLUMES = {0: 360, 1: 180, 2: 36, 3: 16, 4: 8, 5: 60, 6: 15, 7: 900, 8: 15, 9: 20, 10: 25, 11: 24}


def rates(tier):
    base = m.LOADED_FTE[tier] * (1 + OVERHEAD) / PRODUCTIVE_HOURS
    cleared = base * (1 + m.CLEARED_PREMIUM[tier])
    return base, cleared


def ingest_rate(tier):
    """Marginal $ per GB/day per year: data platform software + infrastructure + pipeline/platform staff, divided by ingest."""
    ti = m.TIERS.index(tier)
    tb = {"Poor": 25, "Sufficient": 40, "Platinum": 60}[tier]
    tech = [v[ti] for k, v in m.TECH.items() if k.startswith(("Data platform", "On-prem SOC infrastructure"))]
    staff = 0
    for k in ("plat", "pipe", "infra"):
        i = [f[0] for f in m.FUNCS].index(k)
        staff += sum(sum(u[i] for u in m.fte("B", tier).values()) for _ in [0])
    cost = sum(tech) * 1e6 + staff * m.LOADED_FTE[tier]
    return cost / (tb * 1000)


def block():
    out = ["### Labour rates", "", "| Tier | Standard rate ($/h) | Cleared rate ($/h) | Basis |", "|---|---|---|---|"]
    for t in m.TIERS:
        b, c = rates(t)
        out.append(f"| {t} | {b:,.0f} | {c:,.0f} | Loaded ${m.LOADED_FTE[t]:,} × (1 + {OVERHEAD:.0%} overhead) ÷ {PRODUCTIVE_HOURS} h; cleared +{m.CLEARED_PREMIUM[t]:.0%} |")
    out += ["", "### Service catalogue (one-off prices)", "", "| Service | Hours (std / cleared) | Poor | Sufficient | Platinum | Charging rule |", "|---|---|---|---|---|---|"]
    rev = {t: 0 for t in m.TIERS}
    for i, (name, h, hc, ext, rule) in enumerate(SERVICES):
        cells = []
        for t in m.TIERS:
            b, c = rates(t)
            price = 0 if i == 0 else h * b + hc * c + ext
            rev[t] += price * VOLUMES.get(i, 0)
            cells.append(f"${price:,.0f}" if price else "$0")
        out.append(f"| {name} | {h} / {hc} | " + " | ".join(cells) + f" | {rule} |")
    out += ["", "### Recurring charges (per year, for scope a project adds)", "", "| Charge | Poor | Sufficient | Platinum |", "|---|---|---|---|"]
    for name, v in RECURRING:
        if v == "ingest":
            out.append(f"| {name} | " + " | ".join(f"${ingest_rate(t):,.0f}" for t in m.TIERS) + " |")
        else:
            out.append(f"| {name} | " + " | ".join(f"${v:,.0f}" for _ in m.TIERS) + " |")
    out += ["", "### Estimated annual recovery (one-off services, at the volumes below)", "",
            "| Tier | Recovered $M/yr | Share of Model B run cost |", "|---|---|---|"]
    for t in m.TIERS:
        tot = m.cost("B", t)["total"]
        out.append(f"| {t} | {rev[t]/1e6:.1f} | {rev[t]/1e6/tot:.0%} |")
    out += ["", "Volumes assumed per year: " + "; ".join(f"{SERVICES[i][0].split(' (')[0]}: {v}" for i, v in VOLUMES.items()) + "."]
    return "\n".join(out)


if __name__ == "__main__":
    p = ROOT / "docs" / "38-chargeback.md"
    t = p.read_text()
    t = re.sub(r"(<!-- BEGIN:cb -->\n).*?(<!-- END:cb -->)", lambda mm: mm.group(1) + block() + "\n" + mm.group(2), t, flags=re.S)
    p.write_text(t)
    print(block())

"""Project demand model: FTE needed to absorb new BU projects, by volume, assurance tier and complexity.

Run: python3 model/project_demand.py  (rewrites the <!-- BEGIN:pd --> block in docs/38-chargeback.md)
All figures are planning estimates. Hours are delivery hours at the Medium complexity band.
"""
import pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import soc_model as m
import chargeback as cb

ROOT = pathlib.Path(__file__).resolve().parent.parent
DELIVERY_HOURS = 1600   # per FTE per year, same basis as the rate card
SURGE = 0.15            # buffer for peaks (contract awards, fiscal year-end, M&A)

ROLES = {  # role -> (cost-model function, cleared?)
    "BU security partner / architect": ("bisp", False),
    "Accreditation assessor": ("acc", False),
    "Pen tester": ("off", False),
    "Sensor / OT engineer": ("sens", False),
    "Pipeline engineer": ("pipe", False),
    "Detection engineer": ("det", False),
    "ISSO / GRC analyst": ("grc", False),
}
R = list(ROLES)

# Hours per project at Medium complexity, by role (order of R)
ARCH = {
    "Light":                 [16,   8,   0,   0,  0,  0,   0],
    "Standard":              [110,  40,  20,  0, 20, 10,   0],
    "Full: commercial":      [400, 250, 120,  0, 60, 40,  30],
    "Full: government CUI":  [350, 300, 120,  0, 60, 40, 130],
    "Full: classified":      [300, 450, 100,  0, 60, 40, 150],
    "OT / construction site":[ 40,  24,  40, 160, 16, 16,   0],
}
# Base annual intake (estimates; ties to chargeback.VOLUMES)
BASE_VOL = {"Light": 360, "Standard": 180, "Full: commercial": 36, "Full: government CUI": 16,
            "Full: classified": 8, "OT / construction site": 45}

# Complexity bands: multiplier on hours and price, and assumed share of intake
BANDS = [("Low", 0.8, 0.30), ("Medium", 1.0, 0.45), ("High", 1.4, 0.20), ("Very high", 1.9, 0.05)]
DRIVERS = [
    ("Safety-critical OT or utilities (power, water, fuel)", "+0.30"),
    ("New technology or new log source type", "+0.20"),
    ("Multi-site or international (non-US data, export control)", "+0.15"),
    ("Third-party, JV or customer network connection", "+0.15"),
    ("ITAR or CUI data with foreign-person access questions", "+0.10"),
    ("M&A integration of an acquired estate", "+0.40"),
    ("Reuse of an approved reference architecture", "−0.20"),
]
MIX = sum(mult * share for _, mult, share in BANDS)   # weighted complexity factor

# Run load each project leaves behind (hours per system per year, recurring)
RUN = {  # ISSO continuous monitoring, annual control review, reassessment every 3 years (1/3 of acc hours)
    "Full: commercial":     [20,  250/3, 40, 0, 10, 10,  60],
    "Full: government CUI": [20,  300/3, 40, 0, 10, 10, 160],
    "Full: classified":     [20,  450/3, 30, 0, 10, 10, 200],
    "OT / construction site":[8,   8,     0, 24, 4,  4,   0],
}
SCEN = {"Low (0.7×)": 0.7, "Base": 1.0, "High (1.5×, major contract wins)": 1.5, "Surge (2×, M&A year)": 2.0}


def fte_by_role(vol_mult=1.0, cx=MIX):
    out = [0.0] * len(R)
    for a, hrs in ARCH.items():
        n = BASE_VOL[a] * vol_mult
        for i, h in enumerate(hrs):
            out[i] += n * h * cx / DELIVERY_HOURS
    return out


def run_fte(years, vol_mult=1.0):
    """Recurring FTE from the portfolio of systems onboarded over `years` years (no retirements)."""
    out = [0.0] * len(R)
    for a, hrs in RUN.items():
        n = BASE_VOL[a] * vol_mult * years
        for i, h in enumerate(hrs):
            out[i] += n * h / DELIVERY_HOURS
    return out


def capacity(model="B", tier="Sufficient", share=None):
    keys = [f[0] for f in m.FUNCS]
    u = m.fte(model, tier)
    tot = {k: sum(v[i] for v in u.values()) for i, k in enumerate(keys)}
    return [tot[ROLES[r][0]] * share[r] for r in R]

# Share of each function's baseline FTE available for project work (rest is BAU / existing estate)
PROJECT_SHARE = {"BU security partner / architect": 0.70, "Accreditation assessor": 0.60, "Pen tester": 0.35,
                 "Sensor / OT engineer": 0.25, "Pipeline engineer": 0.25, "Detection engineer": 0.10,
                 "ISSO / GRC analyst": 0.20}


def f1(x): return f"{x:,.1f}"


def block():
    o = ["### A. Effort per project archetype (hours at Medium complexity)", "",
         "| Archetype | " + " | ".join(R) + " | Total | Base intake / yr |", "|---" * (len(R) + 3) + "|"]
    for a, hrs in ARCH.items():
        o.append(f"| {a} | " + " | ".join(str(h) for h in hrs) + f" | {sum(hrs):,} | {BASE_VOL[a]} |")
    o += ["", "### B. Complexity", "",
          "Each project is scored at gate 0 (BU-INT). The score sets both the hours planned and the price charged (price = archetype price × multiplier).", "",
          "| Band | Multiplier | Assumed share of intake |", "|---|---|---|"]
    for b, mult, s in BANDS:
        o.append(f"| {b} | {mult}× | {s:.0%} |")
    o += ["", f"Weighted mix factor: **{MIX:.2f}×**. Score = 1.0 + sum of the drivers below; band = Low < 0.9, Medium 0.9–1.2, High 1.2–1.6, Very high > 1.6.", "",
          "| Complexity driver | Adds |", "|---|---|"] + [f"| {d} | {v} |" for d, v in DRIVERS]

    base = fte_by_role()
    cap = capacity(share=PROJECT_SHARE)
    o += ["", "### C. FTE needed for base intake vs Model B (sufficient) capacity", "",
          f"Delivery FTE = intake × hours × {MIX:.2f} ÷ {DELIVERY_HOURS} h. Capacity = the cost model's FTE for that function × the share available for project work. Plus {SURGE:.0%} surge buffer.", "",
          "| Role | Project demand FTE | + surge | Baseline capacity FTE | Gap (flex pool) |", "|---|---|---|---|---|"]
    tg = 0
    for r, d, c in zip(R, base, cap):
        ds = d * (1 + SURGE); g = max(0, ds - c); tg += g
        o.append(f"| {r} | {f1(d)} | {f1(ds)} | {f1(c)} ({PROJECT_SHARE[r]:.0%} of {ROLES[r][0]}) | {f1(g) if g else '—'} |")
    o.append(f"| **Total** | **{f1(sum(base))}** | **{f1(sum(base)*(1+SURGE))}** | **{f1(sum(cap))}** | **{f1(tg)}** |")

    o += ["", "### D. Scaling with intake volume (year 1 delivery FTE, incl. surge)", "",
          "| Scenario | Projects / yr | Delivery FTE | Above baseline capacity | Chargeback revenue $M | Flex pool cost $M |", "|---|---|---|---|---|---|"]
    b_rate, c_rate = cb.rates("Sufficient")
    loaded = m.LOADED_FTE["Sufficient"] * (1 + cb.OVERHEAD)
    for s, vm in SCEN.items():
        d = [x * (1 + SURGE) for x in fte_by_role(vm)]
        gap = sum(max(0, x - c) for x, c in zip(d, cap))
        rev = cb_revenue(vm)
        o.append(f"| {s} | {round(sum(BASE_VOL.values())*vm):,} | {f1(sum(d))} | {f1(gap)} | {rev/1e6:.1f} | {gap*loaded/1e6:.1f} |")

    o += ["", "### E. The run load projects leave behind", "",
          "Every Full-tier system needs an ISSO, annual control reviews and reassessment every three years; every new OT site needs sensor care. This load accumulates. It is funded centrally once the system is live, so it must be added to the baseline each year.", "",
          "| Years of base intake | Recurring FTE added | Of which ISSO / GRC | Of which accreditation |", "|---|---|---|---|"]
    gi, ai = R.index("ISSO / GRC analyst"), R.index("Accreditation assessor")
    for y in (1, 2, 3, 5):
        rr = run_fte(y)
        o.append(f"| {y} | {f1(sum(rr))} | {f1(rr[gi])} | {f1(rr[ai])} |")
    o += ["", "Rule of thumb: **each Full-tier system adds about 0.1–0.25 FTE of permanent run load; each new OT site about 0.03 FTE.** Retiring systems offsets this only if decommissioning is enforced."]

    o += ["", "### F. FTE per 10 extra projects (for business cases)", "",
          "| Archetype | Delivery FTE per 10 projects (Medium) | Recurring FTE per 10 (after go-live) | Price per project (Medium, sufficient tier) |", "|---|---|---|---|"]
    prices = {"Light": 0, "Standard": cb_price(1), "Full: commercial": cb_price(2), "Full: government CUI": cb_price(3),
              "Full: classified": cb_price(4), "OT / construction site": cb_price(9)}
    for a, hrs in ARCH.items():
        o.append(f"| {a} | {10*sum(hrs)/DELIVERY_HOURS:.2f} | {10*sum(RUN.get(a,[0]))/DELIVERY_HOURS:.2f} | ${prices[a]:,.0f} |")
    return "\n".join(o)


def cb_price(i, tier="Sufficient"):
    b, c = cb.rates(tier); _, h, hc, ext, _ = cb.SERVICES[i]
    return h * b + hc * c + ext


def cb_revenue(vm, tier="Sufficient"):
    """Project fees only, complexity-adjusted, plus other catalogue items scaled by volume."""
    idx = {"Standard": 1, "Full: commercial": 2, "Full: government CUI": 3, "Full: classified": 4}
    rev = sum(BASE_VOL[a] * vm * cb_price(i, tier) * MIX for a, i in idx.items())
    rev += sum(cb_price(i, tier) * cb.VOLUMES[i] * vm for i in (5, 6, 7, 8, 9, 10, 11))
    return rev


if __name__ == "__main__":
    p = ROOT / "docs" / "38-chargeback.md"
    t = p.read_text()
    t = re.sub(r"(<!-- BEGIN:pd -->\n).*?(<!-- END:pd -->)", lambda mm: mm.group(1) + block() + "\n" + mm.group(2), t, flags=re.S)
    p.write_text(t)
    print(block())

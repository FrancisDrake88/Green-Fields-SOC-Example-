"""Value stream maps (Lean Six Sigma style) for the four core SOC workflows.

Run: python3 model/vsm.py
Writes docs/vsm/<stream>.svg, docs/vsm/index.html (all maps, prints on A3), and
the data tables inside docs/36-value-stream-maps.md (<!-- BEGIN:vsm --> block).
Times are designed future-state estimates at the sufficient tier.
P/T = process (touch) time, Wait = queue time before the step, %C&A = percent complete and accurate.
"""
import pathlib, re
from html import escape

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "docs" / "vsm"

STREAMS = [
    {
        "key": "ingestion", "title": "Telemetry ingestion: new source type onboarded",
        "unit": "working days", "fmt": "d",
        "supplier": "Requesters (BU partner, IR, CTI, discovery)", "customer": "Watch and detection (source in service)",
        "control": "F11 pipeline lead: ING-REQ board",
        "info": [("Request form (electronic)", "s"), ("Weekly intake + monthly capacity plan", "c"), ("Source-live notice (electronic)", "k")],
        "demand": "15-25 new source types/yr; 10-30 instance onboardings/week",
        "steps": [
            # name, owner, P/T, wait before, queue name, queue depth, %C&A, staff
            ("Triage", "F11", 0.25, 2, "ING-REQ", 12, 85, "1 L3"),
            ("Build pipeline", "F11", 3, 5, "ING-BUILD", 8, 80, "2 eng"),
            ("Deploy collection", "F10", 1, 3, "ENG-SENS", 15, 90, "1 eng"),
            ("Validate", "F11", 0.5, 1, "validation", 5, 90, "1 eng"),
            ("Detection coverage", "F05", 2, 5, "DET-BKLG", 20, 85, "1 eng"),
            ("Watch readiness", "F01", 0.25, 1, "runbooks", 6, 95, "1 L3"),
        ],
        "kaizen": [(0, "Templates for known types skip build"), (4, "Detections ship with parser (same PR)")],
    },
    {
        "key": "monitoring", "title": "24x7 monitoring: one P2 alert to decision",
        "unit": "minutes", "fmt": "m",
        "supplier": "Detections, EDR, email, user reports", "customer": "IR (IR-CASE) or closure",
        "control": "SOAR routing + shift lead",
        "info": [("Alerts (electronic)", "s"), ("Shift plan, watch list, handover", "c"), ("Escalation or closure code (electronic)", "k")],
        "demand": "~150-250k raw alerts/day; ~1,000 human-reviewed/day. Takt ~11 min per on-shift analyst",
        "steps": [
            ("Ingest and detect", "Platform", 1, 2, "pipeline", 0, 98, "auto"),
            ("SOAR enrich and route", "SOAR", 1, 0, "SOAR", 0, 97, "auto"),
            ("L1 triage", "F01", 12, 10, "MON-P2", 25, 85, "8 seats"),
            ("Shift lead review", "F01", 5, 10, "review", 5, 95, "2 leads"),
            ("Escalate / close", "F01", 3, 5, "IR-CASE", 6, 95, "L2"),
        ],
        "kaizen": [(2, "Auto-enrichment cuts triage P/T"), (3, "Pair review at 2 a.m. low-load window")],
    },
    {
        "key": "incident-response", "title": "Incident response: one Sev2 incident, acceptance to PIR",
        "unit": "hours (elapsed)", "fmt": "h",
        "supplier": "Watch, hunts, reports, government notices", "customer": "BU, Legal, executives (recovered and reported)",
        "control": "Incident commander: battle rhythm",
        "info": [("IR-CASE escalation (electronic)", "s"), ("Sit-reps every 4 h; Legal clocks", "c"), ("Fact pack, PIR report", "k")],
        "demand": "~2,500 cases/yr; ~25 Sev2; 2-4 Sev1",
        "steps": [
            ("Accept and assign", "F02", 0.25, 0.75, "IR-CASE", 6, 95, "duty lead"),
            ("Scope", "F02", 4, 1, "IR-FOR", 4, 80, "2 IR"),
            ("Contain", "F02+F15/F16", 2, 1, "IAM/NET-URG", 3, 90, "on-call"),
            ("Investigate", "F02 forensics", 12, 4, "IR-FOR/MAL", 4, 85, "2 IR + 1 DF"),
            ("Eradicate", "IT ops + F02", 8, 24, "change window", 10, 85, "IT ops"),
            ("Recover", "BU + IT ops", 8, 24, "restore", 6, 90, "BU"),
            ("PIR and actions", "F19 + F02", 4, 240, "IR-PIR", 8, 90, "facilitator"),
        ],
        "kaizen": [(4, "Pre-approved emergency change windows"), (6, "PIR within 5 days, not 10")],
    },
    {
        "key": "bu-project", "title": "New BU project (Standard tier): intake to in-service",
        "unit": "business days", "fmt": "d",
        "supplier": "BU project team (gate 0)", "customer": "BU go-live with ATC; watch and IT ops",
        "control": "BISO per BU: BU-INT board; AO",
        "info": [("Gate 0 registration (electronic)", "s"), ("Weekly BU portfolio review", "c"), ("ATC decision + conditions", "k")],
        "demand": "~600 projects/yr; 30% Standard, 10% Full",
        "steps": [
            ("Intake and tier", "F17", 0.5, 3, "BU-INT", 40, 85, "BISO"),
            ("Design review", "F17", 3, 7, "BU-SDR", 30, 75, "1 eng"),
            ("Build integration", "F15/F16/F11", 4, 6, "IAM/NET/ING", 25, 85, "3 teams"),
            ("Test", "F08/F06", 3, 5, "VM / pen test", 12, 85, "2 testers"),
            ("Assess and package", "F18", 3, 5, "ACC-ATC", 20, 80, "1 assessor"),
            ("AO decision", "AO", 0.5, 3, "AO agenda", 8, 95, "AO"),
            ("Transition", "F17 + F01", 1, 2, "handover", 5, 95, "BISO"),
        ],
        "kaizen": [(1, "Reference architectures halve design wait"), (4, "Assess in parallel with test; automated evidence")],
    },
]

TIER_WAIT = {"Poor": 1.8, "Sufficient": 1.0, "Platinum": 0.6}  # wait-time multipliers by tier


def fmt(v, f):
    if f == "m":
        return f"{v:g} min"
    if f == "h":
        return f"{v:g} h"
    return f"{v:g} d"


def totals(s, mult=1.0):
    pt = sum(x[2] for x in s["steps"])
    wt = sum(x[3] for x in s["steps"]) * mult
    ca = 1.0
    for x in s["steps"]:
        ca *= x[6] / 100
    return pt, wt, pt + wt, pt / (pt + wt), ca


def svg(s):
    n = len(s["steps"]); W = 1700; H = 690; mx = 40
    col = (W - 2 * mx - 250) / n; bw = min(170, col - 70); gap = col - bw
    teal, ink, tint, amb, red, mute = "#0b5d63", "#14161a", "#eef5f5", "#f2c14e", "#c2410c", "#555b63"
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" font-family="Inter, Arial, sans-serif" font-size="12">',
         f'<rect width="{W}" height="{H}" fill="#fff"/>',
         f'<defs><marker id="ar" markerWidth="10" markerHeight="8" refX="9" refY="4" orient="auto"><path d="M0,0 L10,4 L0,8 z" fill="{ink}"/></marker>'
         f'<pattern id="push" width="16" height="10" patternUnits="userSpaceOnUse"><rect width="8" height="10" fill="{ink}"/><rect x="8" width="8" height="10" fill="#fff"/></pattern></defs>',
         f'<text x="{mx}" y="30" font-size="20" font-weight="700" fill="{ink}">{escape(s["title"])}</text>',
         f'<text x="{mx}" y="50" fill="{mute}">Future state, sufficient tier. Unit: {escape(s["unit"])}. Demand: {escape(s["demand"])}</text>']
    # info flow band
    o.append(f'<rect x="{mx-10}" y="62" width="{W-2*mx+20}" height="120" rx="14" fill="none" stroke="#7a9a3a" stroke-dasharray="10 6"/>')
    o.append(f'<text x="{W/2}" y="176" text-anchor="middle" fill="#7a9a3a" font-size="14">Information flow</text>')
    def box(x, y, w, h, t, fill="#fff", bold=False):
        lines = wrap(t, int(w / 7))
        r = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="{ink}"/>']
        for i, l in enumerate(lines):
            r.append(f'<text x="{x+w/2}" y="{y+18+i*15}" text-anchor="middle" {"font-weight=\"700\"" if bold else ""}>{escape(l)}</text>')
        return "".join(r)
    sx, cx, kx = mx + 10, W / 2 - 120, W - mx - 230
    o.append(box(sx, 80, 220, 55, "Supplier: " + s["supplier"], tint))
    o.append(box(cx, 80, 240, 45, "Control: " + s["control"], "#fff", True))
    o.append(box(kx, 80, 220, 55, "Customer: " + s["customer"], tint))
    (i1, _), (i2, _), (i3, _) = s["info"]
    o.append(f'<line x1="{sx+220}" y1="100" x2="{cx}" y2="100" stroke="{ink}" stroke-dasharray="6 4" marker-end="url(#ar)"/>')
    o.append(f'<text x="{(sx+220+cx)/2}" y="94" text-anchor="middle" fill="{mute}">{escape(i1)}</text>')
    o.append(f'<line x1="{cx+240}" y1="100" x2="{kx}" y2="100" stroke="{ink}" stroke-dasharray="6 4" marker-end="url(#ar)"/>')
    o.append(f'<text x="{(cx+240+kx)/2}" y="94" text-anchor="middle" fill="{mute}">{escape(i3)}</text>')
    o.append(f'<line x1="{cx+120}" y1="125" x2="{cx+120}" y2="205" stroke="{ink}" marker-end="url(#ar)"/>')
    o.append(f'<text x="{cx+128}" y="150" fill="{mute}">{escape(i2)}</text>')
    # work flow band
    o.append(f'<rect x="{mx-10}" y="195" width="{W-2*mx+20}" height="300" rx="14" fill="none" stroke="#7d6aa6" stroke-dasharray="10 6"/>')
    o.append(f'<text x="{W/2}" y="489" text-anchor="middle" fill="#7d6aa6" font-size="14">Work flow (push between queues)</text>')
    py = 245; ph = 48
    xs = [mx + 20 + i * col + gap for i in range(n)]
    pt, wt, lt, pce, ca = totals(s)
    for i, (name, owner, p, w, q, qd, c, staff) in enumerate(s["steps"]):
        x = xs[i]
        # queue triangle before step
        tx = x - gap / 2; ty = py - 8
        o.append(f'<polygon points="{tx},{ty-14} {tx-16},{ty+14} {tx+16},{ty+14}" fill="{amb}" stroke="{ink}"/>')
        o.append(f'<text x="{tx}" y="{ty+10}" text-anchor="middle" font-size="11" font-weight="700">I</text>')
        o.append(f'<text x="{tx}" y="{ty-18}" text-anchor="middle" font-size="11" font-weight="700">{qd}</text>')
        for j, l in enumerate(wrap(q.replace("/", "/ "), 11)[:2]):
            o.append(f'<text x="{tx}" y="{py+ph/2+22+j*12}" text-anchor="middle" font-size="10" fill="{mute}">{escape(l.replace("/ ", "/"))}</text>')
        # process box
        o.append(f'<rect x="{x}" y="{py}" width="{bw}" height="{ph}" fill="{teal}" stroke="{ink}"/>')
        for j, l in enumerate(wrap(name, int(bw / 7))[:2]):
            o.append(f'<text x="{x+bw/2}" y="{py+19+j*15}" text-anchor="middle" fill="#fff" font-weight="700">{escape(l)}</text>')
        # data box
        rows = [f"Owner: {owner}", f"P/T = {fmt(p, s['fmt'])}", f"Wait = {fmt(w, s['fmt'])}", f"%C&A = {c}%", f"Staff: {staff}"]
        for j, r in enumerate(rows):
            o.append(f'<rect x="{x}" y="{py+ph+6+j*20}" width="{bw}" height="20" fill="#fff" stroke="{ink}"/>')
            o.append(f'<text x="{x+6}" y="{py+ph+20+j*20}" font-size="11">{escape(r)}</text>')
        # push arrow to next
        if i < n - 1:
            ax = x + bw; bx = xs[i + 1] - 4
            if bx - ax > 12:
                o.append(f'<rect x="{ax+2}" y="{py+ph/2-5}" width="{bx-ax-12}" height="10" fill="url(#push)" stroke="{ink}"/>')
                o.append(f'<polygon points="{bx-10},{py+ph/2-10} {bx+2},{py+ph/2} {bx-10},{py+ph/2+10}" fill="{ink}"/>')
    # supplier and customer arrows
    o.append(f'<line x1="{sx+110}" y1="135" x2="{xs[0]-gap/2-22}" y2="{py-20}" stroke="{ink}" stroke-width="2" marker-end="url(#ar)"/>')
    o.append(f'<line x1="{xs[-1]+bw}" y1="{py+ph/2}" x2="{kx+110}" y2="135" stroke="{ink}" stroke-width="2" marker-end="url(#ar)"/>')
    # kaizen bursts
    for idx, text in s.get("kaizen", []):
        x = xs[idx] + bw - 8; y = py + 2
        pts = []
        import math
        for k in range(16):
            r = 14 if k % 2 == 0 else 7
            a = math.pi * 2 * k / 16
            pts.append(f"{x + r*math.cos(a):.1f},{y + r*math.sin(a):.1f}")
        o.append(f'<polygon points="{" ".join(pts)}" fill="{red}"/>')
        for j, l in enumerate(wrap(text, int(bw / 6))[:3]):
            o.append(f'<text x="{xs[idx]}" y="{py+ph+122+j*12}" font-size="10" fill="{red}">{escape(l)}</text>')
    # lead time ladder
    ly = 530; hi, lo = ly, ly + 45
    o.append(f'<rect x="{mx-10}" y="{ly-20}" width="{W-2*mx+20}" height="125" rx="14" fill="none" stroke="#d97706" stroke-dasharray="10 6"/>')
    o.append(f'<text x="{mx}" y="{ly+90}" fill="#d97706" font-size="14">Lead time ladder: waits (top), process time (bottom)</text>')
    path = [f"M{mx},{hi}"]
    for i, st in enumerate(s["steps"]):
        x = xs[i]
        path.append(f"L{x},{hi} L{x},{lo} L{x+bw},{lo} L{x+bw},{hi}")
        o.append(f'<text x="{x-gap/2}" y="{hi-6}" text-anchor="middle" font-size="11">{escape(fmt(st[3], s["fmt"]))}</text>')
        o.append(f'<text x="{x+bw/2}" y="{lo+16}" text-anchor="middle" font-size="11">{escape(fmt(st[2], s["fmt"]))}</text>')
    path.append(f"L{xs[-1]+bw+20},{hi}")
    o.append(f'<path d="{" ".join(path)}" fill="none" stroke="{ink}" stroke-width="2"/>')
    bx = W - mx - 215
    summ = [f"Lead time = {fmt(round(lt, 2), s['fmt'])}", f"Process time = {fmt(round(pt, 2), s['fmt'])}",
            f"PCE = {pce:.0%}", f"Rolled %C&A = {ca:.0%}"]
    for j, r in enumerate(summ):
        o.append(f'<rect x="{bx}" y="{ly-5+j*22}" width="205" height="22" fill="{tint if j < 2 else "#fff"}" stroke="{ink}"/>')
        o.append(f'<text x="{bx+8}" y="{ly+10+j*22}" font-weight="{700 if j < 3 else 400}">{escape(r)}</text>')
    o.append(f'<text x="{mx}" y="{H-14}" font-size="11" fill="{mute}">Legend: teal box = process; yellow triangle = queue (inventory, count of items waiting); striped arrow = push; red burst = kaizen (improvement) opportunity; dashed line = electronic information. PCE = process time / lead time.</text>')
    o.append("</svg>")
    return "".join(o)


def wrap(t, n):
    words, lines, cur = t.split(), [], ""
    for w in words:
        if len(cur) + len(w) + 1 > n and cur:
            lines.append(cur); cur = w
        else:
            cur = (cur + " " + w).strip()
    lines.append(cur)
    return lines


def tables():
    out = ["## Summary", "", "| Value stream | Unit | Lead time | Process time | PCE | Rolled %C&A | Poor-tier lead time | Platinum-tier lead time |",
           "|---|---|---|---|---|---|---|---|"]
    for s in STREAMS:
        pt, wt, lt, pce, ca = totals(s)
        lp = totals(s, TIER_WAIT["Poor"])[2]; lpl = totals(s, TIER_WAIT["Platinum"])[2]
        out.append(f"| {s['title']} | {s['unit']} | {lt:g} | {pt:g} | {pce:.0%} | {ca:.0%} | {lp:.0f} | {lpl:.0f} |")
    out += ["", "Poor and platinum lead times scale queue waits by x1.8 and x0.6 (fewer or more staff per queue); process times held constant.", ""]
    for s in STREAMS:
        out += [f"## {s['title']}", "", f"![{s['title']}](vsm/{s['key']}.svg)", "",
                "| Step | Owner | Queue before (depth) | Wait | P/T | %C&A | Staff |", "|---|---|---|---|---|---|---|"]
        for name, owner, p, w, q, qd, c, staff in s["steps"]:
            out.append(f"| {name} | {owner} | {q} ({qd}) | {fmt(w, s['fmt'])} | {fmt(p, s['fmt'])} | {c}% | {staff} |")
        out += ["", "Kaizen opportunities: " + "; ".join(t for _, t in s["kaizen"]) + ".", ""]
    return "\n".join(out).rstrip()


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    pages = []
    for s in STREAMS:
        x = svg(s)
        (OUT / f"{s['key']}.svg").write_text(x)
        pages.append(f'<section>{x}</section>')
    (OUT / "index.html").write_text('<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>SOC value stream maps</title>'
        '<style>@page{size:A3 landscape;margin:8mm}body{margin:0;font-family:Inter,Arial,sans-serif}section{page-break-after:always;padding:8px}svg{width:100%;height:auto}</style></head><body>'
        + "".join(pages) + "</body></html>")
    md = ROOT / "docs" / "36-value-stream-maps.md"
    t = md.read_text()
    t = re.sub(r"(<!-- BEGIN:vsm -->\n).*?(<!-- END:vsm -->)", lambda m: m.group(1) + tables() + "\n" + m.group(2), t, flags=re.S)
    md.write_text(t)
    print(tables().split("\n\n")[1])

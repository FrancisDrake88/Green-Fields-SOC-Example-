"""Headcount by level, from associate analyst to CISO, for every function.

Run: python3 model/levels.py  (rewrites docs/39-headcount-by-level.md blocks)
Totals tie exactly to soc_model.fte(). The 'lead' function becomes the executive layer
(CISO, Executive Directors, Directors); managers come out of each function's own FTE.
All splits are planning estimates.
"""
import math, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import soc_model as m

ROOT = pathlib.Path(__file__).resolve().parent.parent
LV = ["L1", "L2", "L3", "L4", "M1", "M2"]
LV_NAME = {"L1": "Associate", "L2": "Analyst / engineer", "L3": "Senior", "L4": "Lead / principal",
           "M1": "Manager", "M2": "Senior manager"}
SPAN = 9          # ICs per manager
M2_AT = 30        # function size that gets a senior manager; two at 70+

# function -> (role noun, IC mix L1..L4, one-liners L1..L4, executive owner)
F = {
 "tri": ("Triage analyst", (.45, .35, .15, .05), (
   "Works the alert queue on shift from runbooks: enrich, close false positives, escalate the rest.",
   "Investigates escalated alerts end to end and opens incidents; trains associates.",
   "Shift lead: runs the floor, sets priorities, makes the escalation call, owns handover.",
   "Watch officer: owns triage quality and the runbook library across all shifts."), "Cyber Defence"),
 "ir": ("Incident responder", (0, .35, .40, .25), (
   "", "Contains and scopes T2 incidents: host isolation, account resets, evidence capture.",
   "Leads Sev2 investigations across endpoint, cloud and identity; writes the technical report.",
   "Principal responder: leads Sev1 technical response and designs IR playbooks."), "Cyber Defence"),
 "mim": ("Major incident manager", (0, 0, .30, .70), (
   "", "", "Runs the bridge for Sev2 incidents: actions, comms, regulatory clocks.",
   "Commands Sev1 incidents: exec briefings, legal and regulator interface, decision log."), "Cyber Defence"),
 "fm": ("Forensic / malware analyst", (0, .30, .45, .25), (
   "", "Acquires and processes disk, memory and cloud evidence with chain of custody.",
   "Runs deep forensics and malware triage; produces IOCs for detection.",
   "Reverse engineer and expert witness; sets forensic standards."), "Cyber Defence"),
 "cti": ("Threat intelligence analyst", (0, .30, .45, .25), (
   "", "Turns Mandiant and community feeds into enterprise-relevant indicators and alerts.",
   "Tracks the actors that target our sectors; writes intel for hunts, detections and executives.",
   "Sets intelligence requirements, manages the Mandiant contract output, briefs the CISO."), "Cyber Defence"),
 "hunt": ("Threat hunter", (0, .25, .50, .25), (
   "", "Runs hypothesis-led hunts from the hunt backlog; documents findings.",
   "Designs hunts from CTI and ATT&CK gaps; converts finds into detections.",
   "Leads campaign-level hunts and the hunt programme roadmap."), "Cyber Defence"),
 "det": ("Detection engineer", (.10, .35, .35, .20), (
   "Tests and tunes existing rules; maintains the detection test harness.",
   "Writes and ships detections as code from CTI, hunts and incidents.",
   "Owns detection coverage for a domain (endpoint, identity, cloud, OT) against ATT&CK.",
   "Detection architect or data scientist: analytics strategy, ML models, coverage metrics."), "Cyber Defence"),
 "off": ("Offensive security engineer", (0, .25, .45, .30), (
   "", "Runs pen tests and breach-and-attack simulation against defined scopes.",
   "Red team operator: runs adversary emulation and purple-team exercises.",
   "Red team lead: designs campaigns, rules of engagement and safety for OT tests."), "Cyber Defence"),
 "ins": ("Insider threat analyst", (0, .35, .45, .20), (
   "", "Reviews UEBA and DLP alerts within privacy rules and escalates cases.",
   "Investigates insider cases with HR, Legal and Security; prepares NISPOM reports.",
   "Insider threat programme lead: policy, cleared-workforce reporting, case governance."), "Cyber Defence"),
 "dec": ("Deception engineer", (0, 0, .75, .25), (
   "", "", "Builds and maintains decoys, honeytokens and canary accounts.",
   "Designs the deception strategy and links alerts to the watch."), "Cyber Defence"),
 "vm": ("Exposure and ASR analyst", (.25, .40, .25, .10), (
   "Runs scans and asset discovery; raises tickets to owners.",
   "Prioritises findings (CVSS, EPSS, KEV); tracks LASR shortlist items to closure with owners.",
   "Facilitates LASR workshops from attacker starting points; owns exposure for a domain (external, cloud, OT, shadow IT).",
   "ASR programme lead: LASR starting-point library, high-leverage picks, exception governance."), "Cyber Defence"),
 "plat": ("Platform engineer", (.10, .40, .30, .20), (
   "Operates SIEM/SOAR health checks, upgrades and access requests.",
   "Builds and runs SOC tooling, integrations and SOAR playbooks.",
   "Owns a platform component (data platform, SOAR, case management) end to end.",
   "SOC architect: platform design, enclave security, capacity and roadmap."), "Security Engineering"),
 "sens": ("Sensor / EDR engineer", (.30, .40, .20, .10), (
   "Deploys and fixes EDR agents and sensors; works the coverage-gap queue.",
   "Rolls out sensors at sites and in cloud; tunes agent policy and health.",
   "Owns coverage for an estate segment, including OT passive sensors.",
   "Sensor architecture lead: coverage strategy and vendor management."), "Security Engineering"),
 "pipe": ("Data pipeline engineer", (.10, .40, .30, .20), (
   "Monitors pipeline health and fixes parsing failures.",
   "Onboards log sources: collection, parsing, normalisation to OCSF.",
   "Owns pipeline routing, cost control and data quality for a domain.",
   "Data architect: schema, retention tiers and the ingestion roadmap."), "Security Engineering"),
 "infra": ("Infrastructure engineer", (.10, .45, .30, .15), (
   "Racks, patches and monitors SOC hardware across the three data centres.",
   "Runs the virtualisation, storage and network layers for the SOC environment.",
   "Owns a layer (compute, storage, WAN) including DR tests between sites.",
   "Infrastructure architect for the 3-site SOC estate."), "Security Engineering"),
 "ot": ("OT security engineer", (.10, .35, .35, .20), (
   "Maintains OT sensors, asset inventory and offline gold backups at sites; site-safety inducted.",
   "Investigates OT alerts with site operators; runs isolation and rebuild drills; supports isolated-site visits.",
   "Owns OT security and the CI Fortify isolation and rebuild plan for a site class (utilities, BMS, fuel, construction).",
   "OT security architect: ISA/IEC 62443 zones, isolation points, safety interface, OT IR playbooks."), "Cyber Defence"),
 "grc": ("GRC analyst / ISSO", (.10, .35, .35, .20), (
   "Collects control evidence and maintains the control library.",
   "Runs control testing and compliance reporting (800-171, CMMC, SOX ITGC).",
   "ISSO/ISSM for a portfolio of systems; owns POA&Ms and continuous monitoring.",
   "Compliance lead for a regime (CMMC, NISPOM, SEC, ITAR) and audit interface."), "Governance, Risk and Accreditation"),
 "acc": ("Security control assessor", (.05, .35, .40, .20), (
   "Prepares assessment packages and evidence requests.",
   "Tests controls per SP 800-53A, independent of the system's designers.",
   "Leads assessments for Full-tier and government systems; writes the risk recommendation.",
   "Accreditation lead / AO adviser: recommends ATO/ATC decisions and owns the RMF process."), "Governance, Risk and Accreditation"),
 "govn": ("Governance analyst", (0, .40, .40, .20), (
   "", "Produces SOC metrics, board packs and audit evidence.",
   "Runs training, exercises and stakeholder liaison programmes.",
   "Head of SOC governance: strategy, operating model, maturity assessments."), "Governance, Risk and Accreditation"),
 "iam": ("IAM engineer", (.25, .40, .25, .10), (
   "Processes access requests, joiner/mover/leaver and access reviews.",
   "Administers IGA, PAM and directory; builds role models.",
   "Owns an identity service (PAM, federation, privileged access) end to end.",
   "Identity architect: zero-trust identity roadmap."), "Security Services"),
 "net": ("Network security engineer", (.15, .40, .30, .15), (
   "Implements firewall rule changes and proxy policy from approved tickets.",
   "Runs firewalls, proxies, WAF and segmentation; reviews rule hygiene.",
   "Owns a network security domain (data centre, cloud, OT boundary).",
   "Network security architect: segmentation strategy and OT conduits."), "Security Services"),
 "bisp": ("BU security partner", (0, .10, .40, .50), (
   "", "Project security engineer: puts security requirements into project gates.",
   "Senior project security architect for Standard and Full-tier projects.",
   "BISO: senior partner to a BU executive; owns the BU's security risk and roadmap."), "Security Services"),
}

EXEC = {  # executive layer from the 'lead' function, sufficient tier
 "A": [("CISO", 1, "Accountable to the CEO and board for cyber risk; owns strategy, budget and appetite."),
       ("Executive Director, Cyber Defence (SOC Director)", 1, "Runs the SOC: watch, IR, intelligence, hunting, offensive and exposure, OT and Government cells."),
       ("Executive Director, Security Engineering", 1, "Builds and runs the SOC platform, sensors, pipelines and 3-site infrastructure."),
       ("Executive Director, Governance, Risk and Accreditation", 1, "Owns GRC, compliance and the independent ATO/ATC function."),
       ("Executive Director, Security Services", 1, "Runs IAM, network security operations and the BU partner network."),
       ("Director, SOC Operations", 1, "24x7 watch, IR, major incidents and forensics across all three cells."),
       ("Director, Threat and Detection", 1, "CTI, hunting, detection engineering, insider threat and deception."),
       ("Director, Offensive and Exposure", 1, "Red team, pen testing, exposure management and the LASR attack surface reduction programme."),
       ("Director, Platform and Data", 1, "SOC tooling, SOAR and data pipelines."),
       ("Director, Sensors and Infrastructure", 1, "EDR/sensor coverage and the 3-DC SOC estate."),
       ("Director, GRC and Compliance", 1, "Controls, ISSOs, CMMC/NISPOM/SEC compliance."),
       ("Director, Accreditation", 1, "Independent assessment and ATO/ATC recommendations; reports outside the engineering line."),
       ("Director, Identity", 1, "IGA, PAM and directory operations."),
       ("Director, Network Security", 1, "Firewall, proxy, WAF and segmentation operations."),
       ("Director, BU Partnering", 1, "BISOs and project security engineers across the BUs."),
       ("Chief of Staff to the CISO", 1, "Runs the CISO office: planning, budget cycle, board papers.")],
 "B": None,
}
EXEC["B"] = EXEC["A"][:5] + [
       ("Director, Global SOC Operations", 1, "Enterprise 24x7 watch, IR, major incidents and forensics."),
       ("Director, Government SOC (cleared)", 1, "Subordinate SOC for DoD and civilian programmes: CUI and classified watch, IR, ISSM line."),
       ("Deputy Director, Government Security Services (cleared)", 1, "Cleared GRC, accreditation and enclave engineering inside the Government SOC."),
       ("Director, OT/Construction SOC", 1, "Subordinate SOC for BMS, fuel, utilities and job sites; OT IR fly-away teams."),
       ] + EXEC["A"][6:]
assert sum(n for _, n, _ in EXEC["A"]) == 16 and sum(n for _, n, _ in EXEC["B"]) == 19

KEYS = [f[0] for f in m.FUNCS]


def lc(s):
    """Lower-case a function name but keep acronyms (OT, LASR, IAM, CI) intact."""
    s = s.split(' (')[0]
    return " ".join(w if w.isupper() and len(w) > 1 else w.lower() for w in s.split())
NAMES = {f[0]: f[1] for f in m.FUNCS}


def split(n, mix):
    """Largest remainder split of n into len(mix) parts."""
    raw = [n * x for x in mix]; base = [math.floor(r) for r in raw]
    for i in sorted(range(len(mix)), key=lambda i: raw[i] - base[i], reverse=True)[: n - sum(base)]:
        base[i] += 1
    return base


def levels(n, mix):
    m2 = 0 if n < M2_AT else (1 if n < 70 else 2)
    m1 = 0 if n < 6 else max(1, round((n - m2) / (SPAN + 1)))
    ic = split(n - m1 - m2, mix)
    return dict(zip(LV, ic + [m1, m2]))


def totals(model, tier):
    u = m.fte(model, tier)
    return {k: sum(v[i] for v in u.values()) for i, k in enumerate(KEYS)}


def exec_layer(model, tier):
    lead = totals(model, tier)["lead"]
    e = EXEC[model]
    dirs = lead - 5
    return {"CISO": 1, "ED": 4, "D": dirs}


def pyramid(model, tier):
    t = totals(model, tier); acc = dict.fromkeys(LV, 0)
    for k, (_, mix, _, _) in F.items():
        for l, v in levels(t[k], mix).items(): acc[l] += v
    ex = exec_layer(model, tier)
    return acc, ex


def block_summary():
    o = ["| Level | " + " | ".join(f"{md} {t}" for md in "AB" for t in m.TIERS) + " |", "|---" * 7 + "|"]
    rows = {l: [] for l in LV + ["D", "ED", "CISO", "Total"]}
    for md in "AB":
        for t in m.TIERS:
            p, ex = pyramid(md, t)
            for l in LV: rows[l].append(p[l])
            rows["D"].append(ex["D"]); rows["ED"].append(ex["ED"]); rows["CISO"].append(1)
            rows["Total"].append(sum(p.values()) + sum(ex.values()))
    label = {**{l: f"{l} {LV_NAME[l]}" for l in LV}, "D": "Director (incl. deputy, chief of staff)", "ED": "Executive Director", "CISO": "CISO", "Total": "**Total**"}
    for l in ["CISO", "ED", "D", "M2", "M1", "L4", "L3", "L2", "L1", "Total"]:
        o.append(f"| {label[l]} | " + " | ".join(str(x) for x in rows[l]) + " |")
    for md in "AB":
        for t in m.TIERS:
            assert sum(pyramid(md, t)[0].values()) + sum(exec_layer(md, t).values()) == m.cost(md, t)["fte"], (md, t)
    return "\n".join(o)


def block_exec():
    o = ["| Role | Model A | Model B | One-liner |", "|---|---|---|---|"]
    names = []
    for r, _, d in EXEC["A"] + EXEC["B"]:
        if r not in [x[0] for x in names]: names.append((r, d))
    for r, d in names:
        a = sum(n for x, n, _ in EXEC["A"] if x == r); b = sum(n for x, n, _ in EXEC["B"] if x == r)
        o.append(f"| {r} | {a or '—'} | {b or '—'} | {d} |")
    o.append(f"| **Total (sufficient tier)** | **16** | **19** | |")
    return "\n".join(o)


def block_detail():
    ta, tb = totals("A", "Sufficient"), totals("B", "Sufficient")
    order = {}
    for k, v in F.items(): order.setdefault(v[3], []).append(k)
    o = []
    for owner, ks in order.items():
        o += [f"### {owner}", "", "| Function | Level | Title | A | B | One-liner |", "|---|---|---|---|---|---|"]
        for k in ks:
            noun, mix, lines, _ = F[k]
            la, lb = levels(ta[k], mix), levels(tb[k], mix)
            first = True
            for l in ["M2", "M1", "L4", "L3", "L2", "L1"]:
                if not (la[l] or lb[l]): continue
                if l == "M2": title, line = f"Senior manager, {lc(NAMES[k])}", f"Owns {lc(NAMES[k])} end to end: budget, hiring, metrics, escalations."
                elif l == "M1": title, line = f"Manager, {noun.lower()}s", f"Leads a team of about {SPAN} {noun.lower()}s: rota, quality, coaching, SLAs."
                else:
                    i = int(l[1]) - 1
                    title = {"L1": f"Associate {noun.lower()}", "L2": noun, "L3": f"Senior {noun.lower()}", "L4": f"Lead {noun.lower()}"}[l]
                    line = lines[i]
                fn = f"**{NAMES[k]}** ({ta[k]} / {tb[k]})" if first else ""
                o.append(f"| {fn} | {l} | {title} | {la[l]} | {lb[l]} | {line} |"); first = False
        o.append("")
    return "\n".join(o)


def block_tiers():
    o = []
    for md in "AB":
        o += [f"#### Model {md}", "", "| Function | " + " | ".join(f"{t}: L1/L2/L3/L4/M1/M2" for t in m.TIERS) + " |", "|---|---|---|---|"]
        tt = {t: totals(md, t) for t in m.TIERS}
        for k, (_, mix, _, _) in F.items():
            cells = ["/".join(str(levels(tt[t][k], mix)[l]) for l in LV) + f" (= {tt[t][k]})" for t in m.TIERS]
            o.append(f"| {NAMES[k]} | " + " | ".join(cells) + " |")
        o.append(f"| Executive layer (CISO / ED / Director) | " + " | ".join(f"1/4/{exec_layer(md,t)['D']}" for t in m.TIERS) + " |")
        o.append("")
    return "\n".join(o)


def write():
    p = ROOT / "docs" / "39-headcount-by-level.md"; t = p.read_text()
    for name, fn in (("lvsum", block_summary), ("lvexec", block_exec), ("lvdet", block_detail), ("lvtier", block_tiers)):
        t = re.sub(rf"(<!-- BEGIN:{name} -->\n).*?(<!-- END:{name} -->)", lambda mm: mm.group(1) + fn() + "\n" + mm.group(2), t, flags=re.S)
    p.write_text(t)


if __name__ == "__main__":
    write(); print(block_summary())

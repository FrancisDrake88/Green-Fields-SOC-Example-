"""Build a phone-friendly static website of the whole design from docs/*.md.

Run: python3 model/build_site.py [--mmdc /path/to/mmdc --pp puppeteer.json]
Output: site/  (self-contained; mermaid diagrams pre-rendered to SVG)
Needs: pip install markdown; mermaid-cli (mmdc) for diagrams.
"""
import argparse, hashlib, html, pathlib, re, shutil, subprocess, tempfile
import markdown

ROOT = pathlib.Path(__file__).resolve().parent.parent
DOCS, OUT = ROOT / "docs", ROOT / "site"

GROUPS = [
    ("Start", ["index.md", "01-assumptions.md", "02-model-selection.md", "08-open-questions.md"]),
    ("Design", ["03-capabilities.md", "04-roles-and-levels.md", "39-headcount-by-level.md", "05-technology.md", "42-attack-map.md", "06-budget-tiers.md",
                "09-government-and-ot.md", "13-accreditation.md", "40-attack-surface-reduction.md", "41-ot-continuity-ci-fortify.md"]),
    ("Models", ["10-model-a-centralised.md", "11-model-b-hierarchical.md", "12-model-c-federated.md", "20-comparison.md"]),
    ("Operating detail", ["30-functional-view.md", "31-workflow-ingestion.md", "32-workflow-monitoring.md",
                          "33-workflow-incident-response.md", "34-workflow-bu-project.md", "35-tech-map.md",
                          "36-value-stream-maps.md", "37-soc-infrastructure.md"]),
    ("Funding", ["38-chargeback.md"]),
    ("Reference", ["references.md"]),
]
EXTRAS = [("Five Cs pitch", "pitch/index.html"), ("Operating model canvas (A3)", "canvas/index.html"),
          ("IR risk explainer", "explainers/ir-risk/index.html"), ("Value stream maps (A3)", "vsm/index.html")]

CSS = """
:root{color-scheme:light dark;--bg:light-dark(#fbfaf7,#111416);--fg:light-dark(#1b1f22,#e8eaeb);--mute:light-dark(#5d666c,#9aa3a8);
--line:light-dark(#e3e0d8,#2a3034);--card:light-dark(#fff,#181c1f);--acc:light-dark(#0b5d63,#5fc4c9);--acc2:light-dark(#e6f1f1,#14292b)}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--fg);font:16px/1.6 Inter,system-ui,-apple-system,sans-serif}
a{color:var(--acc)}
.bar{position:sticky;top:0;z-index:5;background:color-mix(in srgb,var(--bg) 92%,transparent);backdrop-filter:blur(8px);border-bottom:1px solid var(--line)}
.bar .in{max-width:1100px;margin:0 auto;display:flex;align-items:center;gap:12px;padding:0 16px;min-height:56px}
.brand{font:700 18px "Libre Caslon Text",Georgia,serif;color:var(--fg);text-decoration:none;flex:1;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.pitch{min-height:40px;display:inline-flex;align-items:center;padding:0 14px;border-radius:999px;background:var(--acc);color:var(--bg);text-decoration:none;font-weight:600;font-size:14px}
details.menu>summary{list-style:none;min-height:44px;min-width:44px;display:grid;place-items:center;cursor:pointer;border:1px solid var(--line);border-radius:10px;font-weight:600;font-size:14px;padding:0 12px}
details.menu>summary::-webkit-details-marker{display:none}
details.menu[open]>summary{background:var(--acc2)}
.drawer{position:fixed;left:0;right:0;top:56px;bottom:0;overflow:auto;background:var(--bg);padding:8px 16px 40px;border-top:1px solid var(--line)}
.layout{max-width:1100px;margin:0 auto;display:block;padding:0 16px}
.side{display:none}
nav h4{margin:18px 0 6px;font-size:12px;letter-spacing:.1em;text-transform:uppercase;color:var(--mute)}
nav a{display:flex;align-items:center;min-height:42px;padding:0 10px;border-radius:8px;text-decoration:none;color:var(--fg);font-size:15px}
nav a.on{background:var(--acc2);color:var(--acc);font-weight:600}
main{min-width:0;padding:24px 0 64px}
main h1{font:700 clamp(28px,7vw,40px)/1.15 "Libre Caslon Text",Georgia,serif;margin:8px 0 16px;text-wrap:balance}
main h2{font:700 clamp(21px,5vw,26px)/1.25 "Libre Caslon Text",Georgia,serif;margin:36px 0 10px;padding-top:12px;border-top:1px solid var(--line)}
main h3{font-size:18px;margin:26px 0 8px}
.tw{overflow-x:auto;-webkit-overflow-scrolling:touch;margin:12px 0 18px;border:1px solid var(--line);border-radius:12px;background:var(--card)}
table{border-collapse:collapse;font-size:14px;line-height:1.45;min-width:100%}
th,td{text-align:left;vertical-align:top;padding:9px 10px;border-bottom:1px solid var(--line)}
th{background:var(--acc2);font-weight:600;position:sticky;top:0}
tr:last-child td{border-bottom:0}
th,td{min-width:8.5em}
code{font-size:.9em;background:var(--acc2);padding:1px 5px;border-radius:5px}
pre{overflow-x:auto;background:var(--card);border:1px solid var(--line);padding:12px;border-radius:10px}
pre code{background:none;padding:0}
img,svg{max-width:100%;height:auto}
.dg{overflow-x:auto;border:1px solid var(--line);border-radius:12px;background:#fff;padding:12px;margin:12px 0 18px}
.dg svg{min-width:640px}
.dg-hint{font-size:12px;color:var(--mute);margin:-12px 0 16px}
blockquote{margin:14px 0;padding:4px 0 4px 14px;border-left:3px solid var(--acc);color:var(--mute)}
.pager{display:flex;gap:10px;margin-top:40px;flex-wrap:wrap}
.pager a{flex:1 1 200px;border:1px solid var(--line);border-radius:12px;padding:12px 14px;text-decoration:none;color:var(--fg);background:var(--card)}
.pager small{display:block;color:var(--mute)}
.cards{display:grid;grid-template-columns:1fr;gap:10px;margin:16px 0}
.cards a{display:block;border:1px solid var(--line);border-radius:14px;padding:14px 16px;background:var(--card);text-decoration:none;color:var(--fg)}
.cards a b{color:var(--acc)}
footer{font-size:13px;color:var(--mute);border-top:1px solid var(--line);padding:18px 0 40px;margin-top:32px}
@media(min-width:960px){.layout{display:grid;grid-template-columns:250px 1fr;gap:40px}
 .side{display:block;position:sticky;top:56px;align-self:start;max-height:calc(100vh - 56px);overflow:auto;padding:10px 0 40px}
 details.menu{display:none}.cards{grid-template-columns:repeat(2,1fr)}}
@media print{.bar,.side,.pager{display:none}.layout{display:block}}
"""
FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Libre+Caslon+Text:wght@400;700&display=swap" rel="stylesheet">'


def front(text):
    meta = {}
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if m:
        for line in m.group(1).splitlines():
            if ":" in line:
                k, v = line.split(":", 1); meta[k.strip()] = v.strip().strip('"')
        text = text[m.end():]
    return meta, text


LIST = re.compile(r"^\s*([-*+]|\d+\.)\s")


def fix_lists(text):
    """GitHub/kramdown allow a list straight after a paragraph line; python-markdown needs a blank line."""
    out, prev, fence = [], "", False
    for line in text.splitlines():
        if line.startswith("```"): fence = not fence
        if not fence and LIST.match(line) and prev.strip() and not LIST.match(prev) and not prev.lstrip().startswith("|") \
                and not prev.startswith(" "):
            out.append("")
        out.append(line); prev = line
    return "\n".join(out) + "\n"


def out_name(md): return "index.html" if md == "index.md" else md[:-3] + ".html"


def render_mermaid(src, mmdc, pp, cache):
    key = hashlib.sha1(src.encode()).hexdigest()[:12]
    svg = cache / f"{key}.svg"
    if not svg.exists():
        with tempfile.TemporaryDirectory() as d:
            i = pathlib.Path(d) / "d.mmd"; i.write_text(src)
            cmd = [mmdc, "-i", str(i), "-o", str(svg), "-b", "white"] + (["-p", pp] if pp else [])
            subprocess.run(cmd, check=True, capture_output=True, timeout=180)
    s = svg.read_text()
    s = re.sub(r'id="my-svg"', f'id="d{key}"', s).replace("#my-svg", f"#d{key}")
    return f'<div class="dg">{s}</div><p class="dg-hint">Wide diagram: scroll sideways on a phone.</p>'


def nav_html(cur, titles):
    o = []
    for g, pages in GROUPS:
        o.append(f"<h4>{g}</h4>")
        for p in pages:
            cls = ' class="on"' if p == cur else ""
            o.append(f'<a href="{out_name(p)}"{cls}>{html.escape(titles[p])}</a>')
    o.append("<h4>Briefing pages</h4>")
    for t, href in EXTRAS:
        o.append(f'<a href="{href}">{t}</a>')
    return "\n".join(o)


def build(mmdc, pp):
    if OUT.exists(): shutil.rmtree(OUT)
    OUT.mkdir()
    cache = ROOT / "model" / ".mermaid-cache"; cache.mkdir(exist_ok=True)
    order = [p for _, ps in GROUPS for p in ps]
    titles, bodies = {}, {}
    for p in order:
        meta, text = front((DOCS / p).read_text())
        titles[p] = meta.get("title", p)
        bodies[p] = text
    rendered = []
    for n, p in enumerate(order):
        text = bodies[p]
        blocks = []
        def keep(mm):
            blocks.append(render_mermaid(mm.group(1), mmdc, pp, cache) if mmdc else f"<pre>{html.escape(mm.group(1))}</pre>")
            return f"\n\nMERMAIDBLOCK{len(blocks)-1}\n\n"
        text = re.sub(r"```mermaid\n(.*?)```", keep, text, flags=re.S)
        text = re.sub(r"<!-- (BEGIN|END):\w+ -->", "", text)
        text = fix_lists(text)
        h = markdown.markdown(text, extensions=["tables", "fenced_code", "toc", "attr_list", "sane_lists"], tab_length=2)
        for i, b in enumerate(blocks):
            h = h.replace(f"<p>MERMAIDBLOCK{i}</p>", b)
        if "<p>ATTACKMAP</p>" in h:
            h = h.replace("<p>ATTACKMAP</p>", (DOCS / "attack-map" / "fragment.html").read_text())
        h = re.sub(r'href="([^":#]+)\.md(#[^"]*)?"', lambda m: f'href="{out_name(m.group(1)+".md")}{m.group(2) or ""}"', h)
        h = h.replace('href="canvas/"', 'href="canvas/index.html"').replace('href="explainers/ir-risk/"', 'href="explainers/ir-risk/index.html"')
        h = re.sub(r"<table>", '<div class="tw"><table>', h).replace("</table>", "</table></div>")
        if p == "index.md":
            h = h.replace("<h2", '<div class="cards">' + "".join(
                f'<a href="{href}"><b>{t}</b></a>' for t, href in EXTRAS) + "</div><h2", 1)
        prev = order[n-1] if n else None
        nxt = order[n+1] if n + 1 < len(order) else None
        pager = '<div class="pager">' + (f'<a href="{out_name(prev)}"><small>Previous</small>{html.escape(titles[prev])}</a>' if prev else "") + \
                (f'<a href="{out_name(nxt)}" style="text-align:right"><small>Next</small>{html.escape(titles[nxt])}</a>' if nxt else "") + "</div>"
        rendered.append((p, h))
        nav = nav_html(p, titles)
        page = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{html.escape(titles[p])} · Greenfield SOC</title>{FONTS}<style>{CSS}</style></head><body>
<div class="bar"><div class="in"><a class="brand" href="index.html">Greenfield SOC</a><a class="pitch" href="pitch/index.html">Pitch</a>
<details class="menu"><summary>Menu</summary><div class="drawer"><nav>{nav}</nav></div></details></div></div>
<div class="layout"><aside class="side"><nav>{nav}</nav></aside><main>{h}{pager}
<footer>Draft for discussion. All figures are estimates unless sourced. Built from the project repository.</footer></main></div></body></html>"""
        (OUT / out_name(p)).write_text(page)
    for d in ("pitch", "canvas", "explainers", "vsm"):
        shutil.copytree(DOCS / d, OUT / d)
    # back link from briefing pages to the site
    for f in OUT.glob("*/**/index.html"):
        depth = len(f.relative_to(OUT).parts) - 1
        link = ('<a href="' + "../" * depth + 'index.html" style="position:fixed;right:12px;bottom:12px;z-index:99;'
                'padding:10px 14px;border-radius:999px;background:#0b5d63;color:#fff;font:600 14px Inter,system-ui,sans-serif;'
                'text-decoration:none;box-shadow:0 2px 8px #0003" class="noprint">Full site</a>'
                '<style>@media print{.noprint{display:none}}</style>')
        s = f.read_text()
        f.write_text(s.replace("<body>", "<body>" + link, 1) if "<body>" in s else s)
    frag = (DOCS / "attack-map" / "fragment.html").read_text()
    (DOCS / "attack-map" / "index.html").write_text(f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Technology map (ATT&CK) · Greenfield SOC</title>{FONTS}<style>{CSS}</style></head><body><div class="layout" style="display:block;max-width:1100px"><main><h1>Technology map against MITRE ATT&amp;CK</h1>{frag}</main></div></body></html>""")
    shutil.copytree(DOCS / "attack-map", OUT / "attack-map")
    build_single(order, titles, rendered)
    return order


ARTIFACT_LINKS = [("Five Cs pitch", "https://claude.ai/artifact/42emfVBg5bXupybkM7CLyk"),
                  ("Operating model canvas (A3)", "https://claude.ai/artifact/MhcAbgz1PAPXHPeD6vvnEw"),
                  ("IR risk explainer", "https://claude.ai/artifact/YYfXfs3YxMdGdJMaMuWbwj")]


def hid(p): return "home" if p == "index.md" else re.sub(r"^\d+-", "", p[:-3])


def build_single(order, titles, rendered):
    """One-file version with #hash routing, for hosts that serve a single page (claude.ai artifacts)."""
    out = ROOT / "site-single"; out.mkdir(exist_ok=True)
    def fix(h):
        h = re.sub(r'href="([\w-]+)\.html(#[^"]*)?"', lambda m: f'href="#{hid(m.group(1) + ".md")}"' if (DOCS / (m.group(1) + ".md")).exists() else m.group(0), h)
        h = h.replace('href="index.html"', 'href="#home"')
        def img(m):
            f = DOCS / m.group(1)
            return f'<div class="dg">{f.read_text()}</div>' if f.exists() and f.suffix == ".svg" else m.group(0)
        h = re.sub(r'<img alt="[^"]*" src="([^"]+\.svg)"\s*/?>', img, h)
        for t_, href in EXTRAS:
            url = dict(ARTIFACT_LINKS).get(t_)
            h = h.replace(f'href="{href}"', f'href="{url}" target="_blank" rel="noopener"' if url else 'href="#value-stream-maps"')
        h = re.sub(r'href="(canvas|explainers|vsm|pitch)/[^"]*"', lambda m: 'href="%s"' % {"canvas": ARTIFACT_LINKS[1][1], "explainers": ARTIFACT_LINKS[2][1], "pitch": ARTIFACT_LINKS[0][1]}.get(m.group(1), "#value-stream-maps"), h)
        return h
    navs = []
    for g, pages in GROUPS:
        navs.append(f"<h4>{g}</h4>" + "".join(f'<a href="#{hid(p)}" data-p="{hid(p)}">{html.escape(titles[p])}</a>' for p in pages))
    navs.append("<h4>Briefing pages</h4>" + "".join(f'<a href="{u}" target="_blank" rel="noopener">{t_}</a>' for t_, u in ARTIFACT_LINKS))
    nav = "".join(navs)
    secs = []
    for n, (p, h) in enumerate(rendered):
        h = re.sub(r'<div class="pager">.*?</div>', "", h, flags=re.S)
        prev = order[n-1] if n else None; nxt = order[n+1] if n + 1 < len(order) else None
        pager = '<div class="pager">' + (f'<a href="#{hid(prev)}"><small>Previous</small>{html.escape(titles[prev])}</a>' if prev else "") + \
                (f'<a href="#{hid(nxt)}" style="text-align:right"><small>Next</small>{html.escape(titles[nxt])}</a>' if nxt else "") + "</div>"
        secs.append(f'<section id="{hid(p)}" data-t="{html.escape(titles[p])}" hidden>{fix(h)}{pager}</section>')
    js = """<script>{const S=[...document.querySelectorAll('main>section')],A=[...document.querySelectorAll('nav a[data-p]')],M=document.querySelector('details.menu');
function show(){let id=location.hash.slice(1);let s=S.find(x=>x.id===id);if(!s){const el=id&&document.getElementById(id);s=el?el.closest('main>section'):null}s=s||S[0];
S.forEach(x=>x.hidden=x!==s);A.forEach(a=>a.classList.toggle('on',a.dataset.p===s.id));document.title=s.dataset.t+' · Greenfield SOC';if(M)M.open=false;
const el=id&&id!==s.id?document.getElementById(id):null;if(el)el.scrollIntoView();else window.scrollTo(0,0)}
addEventListener('hashchange',show);show()}</script>"""
    page = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Greenfield SOC operating model</title>
<meta name="claude:search" content="A multi-section reference website for a greenfield in-house security operations centre design: operating models, headcount by level, costs, workflows, value stream maps, infrastructure and chargeback. Readers move between sections from a side menu or phone menu. Clean white pages with teal accents, serif headings and scrollable tables.">
{FONTS}<style>{CSS}</style></head><body>
<div class="bar"><div class="in"><a class="brand" href="#home">Greenfield SOC</a><a class="pitch" href="{ARTIFACT_LINKS[0][1]}" target="_blank" rel="noopener">Pitch</a>
<details class="menu"><summary>Menu</summary><div class="drawer"><nav>{nav}</nav></div></details></div></div>
<div class="layout"><aside class="side"><nav>{nav}</nav></aside><main>{''.join(secs)}
<footer>Draft for discussion. All figures are estimates unless sourced. Built from the project repository.</footer></main></div>{js}</body></html>"""
    (out / "index.html").write_text(page)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--mmdc"); ap.add_argument("--pp")
    a = ap.parse_args()
    pages = build(a.mmdc, a.pp)
    print(f"Built {len(pages)} pages into {OUT}")

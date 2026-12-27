# -*- coding: utf-8 -*-
"""Builds the MANSAK requirements pack (PDFs, backlog, README) from content.py.
Needs: python3, playwright (chromium), pypdf, reportlab, LibreOffice (only to convert the feasibility .docx)."""
import os, sys, io, html, re, shutil, subprocess
from pathlib import Path
from collections import defaultdict
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import content as C
from playwright.sync_api import sync_playwright
from pypdf import PdfReader, PdfWriter
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "out"
ASSETS = HERE / "assets"
TMP = HERE / "tmp"
TMP.mkdir(exist_ok=True)
M = C.META
INK, GOLD, GOLD_D, PAPER = "#0c0f0e", "#c3a471", "#8a6d3b", "#f4f1ea"

def e(s): return html.escape(str(s), quote=False)
def md(s): return re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", e(s))
def uri(name): return (ASSETS / name).as_uri()

# ------------------------------------------------------------------ fonts for stamps
def find_font(name_part):
    out = subprocess.run(["fc-list", ":", "file", "family", "style"], capture_output=True, text=True).stdout
    for line in out.splitlines():
        if name_part in line and line.split(":")[0].endswith(".ttf"):
            return line.split(":")[0]
FONT_REG = find_font("Inter:style=Regular") or find_font("DejaVu Sans:style=Book")
pdfmetrics.registerFont(TTFont("StampFont", FONT_REG))

# ------------------------------------------------------------------------- CSS
CSS = f"""
@page {{ size: A4; margin: 14mm 0 20mm 0 }} @page :first {{ margin-top: 0 }}
* {{ box-sizing: border-box }}
html {{ -webkit-print-color-adjust: exact; print-color-adjust: exact }}
body {{ font-family: 'Inter', 'DejaVu Sans', sans-serif; color: {INK}; font-size: 9.6pt; line-height: 1.5; margin: 0; padding: 0 16mm }}
.page {{ padding: 0 }}
.band {{ background: {INK}; color: #f2efe9; padding: 9mm 16mm 8mm; margin: 0 -16mm 7mm; display: flex; align-items: center; gap: 8mm; border-bottom: 2.4mm solid {GOLD}; }}
.band img.m {{ height: 24mm; }}
.band .t {{ flex: 1 }}
.band .k {{ font-size: 8pt; letter-spacing: 2.2px; text-transform: uppercase; color: {GOLD}; font-weight: 600 }}
.band h1 {{ font-family: 'Inter Display','Inter',sans-serif; font-size: 22pt; line-height: 1.12; margin: 1.5mm 0 1.5mm; font-weight: 700; color: #fff }}
.band .s {{ font-size: 9pt; color: #cfc9bd }}
.band .badge {{ background: #fff; border-radius: 3mm; padding: 2mm 3mm; }}
.band .badge img {{ height: 19mm; display: block }}
.meta {{ display: flex; gap: 10mm; font-size: 8.2pt; color: #55595a; border-bottom: 0.25mm solid #ddd6c8; padding-bottom: 3.5mm; margin-bottom: 4mm }}
.meta b {{ color: {INK} }}
h2 {{ font-family: 'Inter Display','Inter',sans-serif; font-size: 14pt; margin: 7mm 0 2.5mm; color: {INK}; padding-bottom: 1.4mm; border-bottom: 0.5mm solid {GOLD}; page-break-after: avoid; break-after: avoid }}
h3 {{ font-size: 10.6pt; margin: 4.5mm 0 1.5mm; color: {GOLD_D}; page-break-after: avoid; break-after: avoid }}
p {{ margin: 0 0 2.4mm }}
ul, ol {{ margin: 0 0 2.6mm 5mm; padding: 0 }} li {{ margin-bottom: 0.9mm }}
table {{ width: 100%; border-collapse: collapse; margin: 2mm 0 4mm; font-size: 8.3pt; line-height: 1.38 }}
th {{ background: {INK}; color: #f2efe9; text-align: left; padding: 1.8mm 2.2mm; font-weight: 600; font-size: 7.9pt; letter-spacing: .2px }}
td {{ padding: 1.7mm 2.2mm; border-bottom: 0.2mm solid #e1dacb; vertical-align: top }}
tbody tr:nth-child(even) td {{ background: #f7f4ed }}
tr {{ page-break-inside: avoid; break-inside: avoid }}
thead {{ display: table-header-group }}
td.id, th.id {{ white-space: nowrap; font-weight: 600 }}
.chip {{ display: inline-block; font-size: 7pt; font-weight: 600; padding: 0.4mm 1.8mm; border-radius: 4mm; white-space: nowrap; letter-spacing: .2px }}
.c-M {{ background: {INK}; color: #f2efe9 }} .c-S {{ background: {GOLD}; color: {INK} }} .c-C {{ background: #fff; color: #55595a; border: 0.25mm solid #aaa }}
.p-S1 {{ background: #e5efe8; color: #1f5a37 }} .p-S2 {{ background: #e6edf6; color: #234a7a }} .p-F {{ background: #eee9f3; color: #55397a }}
.callout {{ background: #f7f1e4; border-left: 1.4mm solid {GOLD}; padding: 3mm 4mm; margin: 2mm 0 4mm; font-size: 9pt; border-radius: 0 1.5mm 1.5mm 0; page-break-inside: avoid; break-inside: avoid }}
.callout.n {{ background: #eef1f1; border-left-color: #5b6a6a }}
.card {{ border: 0.3mm solid #ddd6c8; border-radius: 2.2mm; margin: 0 0 5mm; overflow: hidden; page-break-inside: avoid; break-inside: avoid; background: #fff }}
.card .h {{ background: {PAPER}; padding: 2.8mm 4mm; border-bottom: 0.3mm solid #ddd6c8; display: flex; justify-content: space-between; align-items: center; gap: 4mm }}
.card .h .n {{ font-family: 'Inter Display','Inter',sans-serif; font-weight: 700; font-size: 10.5pt }}
.card .h .r {{ font-size: 8pt; color: #55595a }}
.card .b {{ padding: 3mm 4mm 2mm }}
.grid2 {{ display: grid; grid-template-columns: 1fr 1fr; gap: 0 6mm }}
.grid3 {{ font-size: 0 }} .grid3 > div {{ display: inline-block; vertical-align: top; width: 32.3%; margin: 0 1.4% 3mm 0; font-size: 8.3pt; height: auto }} .grid3 > div:nth-child(3n) {{ margin-right: 0 }}
.lab {{ font-size: 7.4pt; letter-spacing: 1.2px; text-transform: uppercase; color: {GOLD_D}; font-weight: 700; margin: 0 0 0.8mm }}
.cbox {{ border: 0.3mm solid #ddd6c8; border-radius: 2mm; padding: 2.6mm 3mm; background: #fff; font-size: 8.2pt; line-height: 1.35 }}
.cbox b {{ display: block; font-size: 9pt }} .cbox .cid {{ color: {GOLD_D}; font-weight: 700; font-size: 8pt }}
.dot {{ display: inline-block; width: 2.4mm; height: 2.4mm; border-radius: 50%; background: {INK} }}
.dot.s {{ background: #fff; border: 0.3mm solid {INK} }}
.matrix td, .matrix th {{ text-align: center; padding: 1.2mm 0.8mm; font-size: 7.2pt }} .matrix td:first-child, .matrix th:first-child {{ text-align: left }}
.small {{ font-size: 8pt; color: #55595a }}
.pb {{ page-break-before: always; break-before: page }}
.fig {{ margin: 2mm 0 4mm; page-break-inside: avoid; break-inside: avoid }} .fig svg {{ width: 100%; height: auto }}
.cap {{ font-size: 7.8pt; color: #55595a; text-align: center; margin-top: 1mm }}
.step {{ counter-increment: s }}
"""

def page(body, title_for_html="MANSAK"):
    return f"<!doctype html><html><head><meta charset='utf-8'><title>{e(title_for_html)}</title><style>{CSS}</style></head><body><div class='page'>{body}</div></body></html>"

def band(title, sub, kicker):
    return f"""<div class='band'><img class='m' src='{uri("mansak_mark.png")}'><div class='t'><div class='k'>{e(kicker)}</div><h1>{e(title)}</h1><div class='s'>{e(sub)}</div></div><div class='badge'><img src='{uri("effat.png")}'></div></div>
<div class='meta'><div><b>Project</b> MANSAK, Senior Project 1, {M['term']}</div><div><b>Team</b> {' · '.join(f"{n} ({i})" for n, i in M['students'])}</div></div>
<div class='meta' style='margin-top:-2mm'><div><b>Supervisor</b> {M['supervisor']}</div><div><b>Co-supervisor</b> {M['cosupervisor']}</div><div><b>Version</b> {M['version']} · {M['date']}</div></div>"""

def chip_pri(p): return f"<span class='chip c-{p}'>{C.PRI[p]}</span>"
def chip_ph(p): return f"<span class='chip p-{p}'>{C.PHASE[p]}</span>"

# ------------------------------------------------------------------ derived maps
FR2UC = defaultdict(list)
for u in C.UC:
    for f in u["frs"]: FR2UC[f].append(u["id"])
ACT = {a[0]: a for a in C.ACTORS}
PER = {p["id"]: p for p in C.PERSONAS}
COMP = {c[0]: c for c in C.COMPONENTS}

# ------------------------------------------------------------------- SVG pieces
def svg_wrap(w, h, inner, label):
    return f"<svg viewBox='0 0 {w} {h}' role='img' aria-label='{e(label)}' font-family=\"Inter, DejaVu Sans, sans-serif\">{inner}</svg>"

def stick(x, y, label, sub="", dashed=False):
    st = f"stroke='{INK}' stroke-width='1.4' fill='none'" + (" stroke-dasharray='3 3'" if dashed else "")
    return (f"<g><circle cx='{x}' cy='{y}' r='7' {st}/><line x1='{x}' y1='{y+7}' x2='{x}' y2='{y+26}' {st}/>"
            f"<line x1='{x-11}' y1='{y+14}' x2='{x+11}' y2='{y+14}' {st}/><line x1='{x}' y1='{y+26}' x2='{x-9}' y2='{y+40}' {st}/>"
            f"<line x1='{x}' y1='{y+26}' x2='{x+9}' y2='{y+40}' {st}/>"
            f"<text x='{x}' y='{y+53}' text-anchor='middle' font-size='9.2' font-weight='600' fill='{INK}'>{e(label)}</text>"
            + (f"<text x='{x}' y='{y+64}' text-anchor='middle' font-size='8' fill='#55595a'>{e(sub)}</text>" if sub else "") + "</g>")

def usecase_svg():
    W, H = 760, 640
    out = [f"<rect x='170' y='14' width='420' height='610' rx='10' fill='#fbfaf6' stroke='{INK}' stroke-width='1.4'/>",
           f"<text x='380' y='36' text-anchor='middle' font-size='11' font-weight='700' fill='{INK}'>MANSAK system</text>"]
    pk = {
        "A": ("Prepare", 48, ["UC-01", "UC-02", "UC-03", "UC-14", "UC-15"]),
        "B": ("Run and monitor", 192, ["UC-04", "UC-05", "UC-06", "UC-07", "UC-13"]),
        "C": ("Analyse and improve", 336, ["UC-08", "UC-09", "UC-10", "UC-11", "UC-12"]),
        "D": ("Future", 480, ["UC-16"]),
    }
    short = {"UC-01": "Define plan", "UC-02": "Configure world", "UC-03": "Generate pilgrims", "UC-04": "Configure and run", "UC-05": "Monitor live",
             "UC-06": "Inject hazard", "UC-07": "Review alerts", "UC-08": "Six-part report", "UC-09": "Revise plan", "UC-10": "Compare versions",
             "UC-11": "Auto-optimise plan", "UC-12": "Export", "UC-13": "Explain decision", "UC-14": "Manage parameters", "UC-15": "Scenario sets", "UC-16": "RAFEEQ windows"}
    pb = {}
    for k, (name, y, ids) in pk.items():
        h = 128 if k != "D" else 70
        pb[k] = (186, y, 388, h)
        dashed = " stroke-dasharray='5 4'" if k == "D" else ""
        out.append(f"<rect x='186' y='{y}' width='388' height='{h}' rx='6' fill='#fff' stroke='#b9b2a2' stroke-width='1'{dashed}/>")
        out.append(f"<text x='196' y='{y+15}' font-size='9.2' font-weight='700' fill='{GOLD_D}' letter-spacing='.6'>{e(name.upper())}</text>")
        for i, uid in enumerate(ids):
            row, col = divmod(i, 3)
            n = 3 if len(ids) > 3 and row == 0 else (len(ids) - 3 if row == 1 else len(ids))
            cw = 120
            x0 = 186 + 194 - (n * cw + (n - 1) * 8) / 2
            cx = x0 + col * (cw + 8) + cw / 2
            cy = y + 52 + row * 46
            u = C.UCD[uid]
            fill = "#e5efe8" if u["phase"] == "S1" else ("#e6edf6" if u["phase"] == "S2" else "#eee9f3")
            out.append(f"<ellipse cx='{cx}' cy='{cy}' rx='{cw/2}' ry='19' fill='{fill}' stroke='{INK}' stroke-width='.9'/>")
            out.append(f"<text x='{cx}' y='{cy-2}' text-anchor='middle' font-size='8.4' font-weight='700' fill='{INK}'>{uid}</text>")
            out.append(f"<text x='{cx}' y='{cy+9}' text-anchor='middle' font-size='7.9' fill='{INK}'>{e(short[uid])}</text>")
    # actors
    def link(ax, ay, pkey, side):
        x, y, w, h = pb[pkey]
        tx = x if side == "L" else x + w
        ty = min(max(ay, y + 20), y + h - 20)
        return f"<line x1='{ax}' y1='{ay}' x2='{tx}' y2='{ty}' stroke='#6b6f70' stroke-width='.9'/>"
    left = [("A-06", 92, 110, ["A"]), ("A-01", 92, 300, ["A", "B", "C"]), ("A-07", 92, 505, ["D"])]
    right = [("A-04", 668, 185, ["B"]), ("A-05", 668, 255, ["B"]), ("A-03", 668, 325, ["B", "C"]), ("A-02", 668, 395, ["C", "B"])]
    lines, icons = [], []
    for aid, x, y, ks in left:
        for k in ks: lines.append(link(x + 10, y + 18, k, "L"))
        icons.append(stick(x, y, ACT[aid][1].replace(" / Modeller", ""), "", dashed=(aid == "A-07")))
    for aid, x, y, ks in right:
        for k in ks: lines.append(link(x - 10, y + 18, k, "R"))
        icons.append(stick(x, y, ACT[aid][1].replace("Security Commander", "Security Cmdr.").replace("Medical Coordinator", "Medical Coord.").replace("Transport Coordinator", "Transport Coord."), ""))
    # external systems as boxes
    def ext(x, y, label, keys, dashed=False, side="L"):
        d = " stroke-dasharray='4 3'" if dashed else ""
        for k in keys: lines.append(link(x + (64 if side == "L" else 0), y + 15, k, side))
        return f"<rect x='{x}' y='{y}' width='64' height='30' rx='4' fill='#fff' stroke='{INK}' stroke-width='1'{d}/><text x='{x+32}' y='{y+13}' text-anchor='middle' font-size='7.8' font-weight='600' fill='{INK}'>«system»</text><text x='{x+32}' y='{y+23}' text-anchor='middle' font-size='7.8' fill='{INK}'>{e(label)}</text>"
    icons.append(ext(8, 40, "Map data", ["A"], side="L"))
    icons.append(ext(688, 60, "Official data", ["A"], dashed=True, side="R"))
    icons.append(ext(688, 470, "AI service", ["B", "C"], side="R"))
    return svg_wrap(W, H, "".join(lines) + "".join(out) + "".join(icons), "Use case diagram of MANSAK grouped in packages")

def context_svg():
    W, H = 760, 330
    o = [f"<rect x='280' y='110' width='200' height='110' rx='10' fill='{INK}'/>",
         f"<text x='380' y='150' text-anchor='middle' font-size='15' font-weight='700' fill='#fff'>MANSAK</text>",
         f"<text x='380' y='170' text-anchor='middle' font-size='9' fill='{GOLD}'>cognitive digital twin</text>",
         f"<text x='380' y='186' text-anchor='middle' font-size='9' fill='#cfc9bd'>plan in, tested plan out</text>"]
    users = [("Operations Planner", 20), ("Decision-maker", 80), ("Transport Coordinator", 140), ("Security Commander", 200), ("Medical Coordinator", 260)]
    for name, y in users:
        o.append(f"<rect x='14' y='{y}' width='160' height='34' rx='6' fill='#fff' stroke='{INK}' stroke-width='1'/><text x='94' y='{y+21}' text-anchor='middle' font-size='9.4' font-weight='600'>{name}</text>")
        o.append(f"<line x1='174' y1='{y+17}' x2='280' y2='165' stroke='#6b6f70' stroke-width='.9'/>")
    o.append(f"<text x='94' y='14' text-anchor='middle' font-size='8.4' font-weight='700' fill='{GOLD_D}' letter-spacing='.8'>USERS</text>")
    ex = [("AI language-model service", 40, "decisions, analysis", False), ("Map and reference data", 130, "OpenStreetMap, statistics", False), ("Official platforms and data", 220, "future, with approval", True)]
    for name, y, sub, d in ex:
        dash = " stroke-dasharray='4 3'" if d else ""
        o.append(f"<rect x='566' y='{y}' width='180' height='46' rx='6' fill='#fff' stroke='{INK}' stroke-width='1'{dash}/><text x='656' y='{y+19}' text-anchor='middle' font-size='9.4' font-weight='600'>{name}</text><text x='656' y='{y+33}' text-anchor='middle' font-size='8.2' fill='#55595a'>{sub}</text>")
        o.append(f"<line x1='480' y1='165' x2='566' y2='{y+23}' stroke='#6b6f70' stroke-width='.9'{dash}/>")
    o.append(f"<text x='656' y='24' text-anchor='middle' font-size='8.4' font-weight='700' fill='{GOLD_D}' letter-spacing='.8'>EXTERNAL SYSTEMS</text>")
    o.append(f"<text x='230' y='312' text-anchor='middle' font-size='8.4' fill='#55595a'>plans in, reports and comparisons out</text>")
    o.append(f"<text x='520' y='312' text-anchor='middle' font-size='8.4' fill='#55595a'>dashed = future</text>")
    return svg_wrap(W, H, "".join(o), "System context of MANSAK")

def grid_svg():
    W, H = 760, 420
    lv = {"High": 0.82, "Medium": 0.5, "Low": 0.17}
    o = [f"<rect x='60' y='14' width='680' height='360' fill='#fbfaf6' stroke='#b9b2a2'/>",
         f"<line x1='400' y1='14' x2='400' y2='374' stroke='#d6cfbf' stroke-dasharray='4 4'/><line x1='60' y1='194' x2='740' y2='194' stroke='#d6cfbf' stroke-dasharray='4 4'/>"]
    q = [("Keep satisfied", 70, 30, "start"), ("Manage closely", 730, 30, "end"), ("Monitor", 70, 366, "start"), ("Keep informed", 730, 366, "end")]
    for t, x, y, a in q: o.append(f"<text x='{x}' y='{y}' text-anchor='{a}' font-size='9.2' font-weight='700' fill='{GOLD_D}' letter-spacing='.6'>{t.upper()}</text>")
    o.append(f"<text x='400' y='402' text-anchor='middle' font-size='9.4' fill='#55595a'>Interest in the project (low to high)</text>")
    o.append(f"<text transform='translate(22 194) rotate(-90)' text-anchor='middle' font-size='9.4' fill='#55595a'>Influence on the project (low to high)</text>")
    cells = defaultdict(int)
    for i, s in enumerate(C.STAKEHOLDERS, 1):
        inf, intr = s[4], s[5]
        k = (inf, intr); n = cells[k]; cells[k] += 1
        cx = 60 + 680 * (lv[intr]) * 0.92 + 20 + [-52, 0, 52, -26, 26, 0][n % 6] + (0 if n < 3 else 0)
        cy = 374 - 360 * (lv[inf]) + [-24, 8, -24, 34, 34, 60][n % 6] + 2
        fill = INK if i in (1,) else (GOLD if i in (2, 3, 4, 5) else "#fff")
        tc = "#fff" if fill == INK else INK
        o.append(f"<circle cx='{cx:.0f}' cy='{cy:.0f}' r='13' fill='{fill}' stroke='{INK}' stroke-width='1'/><text x='{cx:.0f}' y='{cy+4:.0f}' text-anchor='middle' font-size='10' font-weight='700' fill='{tc}'>{i}</text>")
    return svg_wrap(W, H, "".join(o), "Stakeholder influence and interest grid")

def loop_svg():
    W, H = 760, 330
    def box(x, y, w, t1, t2="", fill="#fff", stroke=INK, tc=INK, dash=False):
        d = " stroke-dasharray='4 3'" if dash else ""
        s = f"<rect x='{x}' y='{y}' width='{w}' height='44' rx='6' fill='{fill}' stroke='{stroke}' stroke-width='1'{d}/><text x='{x+w/2}' y='{y+19}' text-anchor='middle' font-size='9.2' font-weight='700' fill='{tc}'>{e(t1)}</text>"
        if t2: s += f"<text x='{x+w/2}' y='{y+33}' text-anchor='middle' font-size='8' fill='{tc}'>{e(t2)}</text>"
        return s
    def arrow(x1, y1, x2, y2, d=False):
        return f"<line x1='{x1}' y1='{y1}' x2='{x2}' y2='{y2}' stroke='#44484a' stroke-width='1.2' marker-end='url(#ah)'" + (" stroke-dasharray='4 3'" if d else "") + "/>"
    o = [f"<defs><marker id='ah' viewBox='0 0 10 10' refX='9' refY='5' markerWidth='6' markerHeight='6' orient='auto-start-reverse'><path d='M0 0L10 5L0 10z' fill='#44484a'/></marker></defs>",
         f"<text x='14' y='20' font-size='9.2' font-weight='700' fill='{GOLD_D}' letter-spacing='.8'>SENIOR 1: HUMAN-SUPERVISED LOOP</text>"]
    xs = [14, 164, 314, 464, 614]
    labs = [("Operational plan", "vN"), ("Simulate", "same pilgrims"), ("Analyse", "six-part report"), ("Planner revises", "human decision"), ("Compare", "versions")]
    for i, (x, (a, b)) in enumerate(zip(xs, labs)):
        f = "#e5efe8"
        o.append(box(x, 34, 132, a, b, fill=f))
        if i < 4: o.append(arrow(x + 132, 56, xs[i + 1], 56))
    o.append(f"<path d='M680 78 V100 H80 V78' fill='none' stroke='#44484a' stroke-width='1.2' marker-end='url(#ah)'/><text x='380' y='94' text-anchor='middle' font-size='8' fill='#55595a'>repeat until a new round brings no further improvement</text>")
    o.append(f"<text x='14' y='142' font-size='9.2' font-weight='700' fill='{GOLD_D}' letter-spacing='.8'>SENIOR 2 TARGET: AUTOMATIC PLAN SEARCH</text>")
    xs2 = [14, 164, 314, 464, 614]
    labs2 = [("Plan vN", "starting plan"), ("Simulate", "several seeds"), ("Score", "safety, speed, cost"), ("Detect bottlenecks", "candidate fixes"), ("Plan vN+1", "enhanced plan")]
    for i, (x, (a, b)) in enumerate(zip(xs2, labs2)):
        o.append(box(x, 156, 132, a, b, fill="#e6edf6"))
        if i < 4: o.append(arrow(x + 132, 178, xs2[i + 1], 178))
    o.append(f"<path d='M680 200 V224 H80 V200' fill='none' stroke='#44484a' stroke-width='1.2' marker-end='url(#ah)'/>")
    o.append(f"<text x='380' y='218' text-anchor='middle' font-size='8' fill='#55595a'>not converged: feed the new plan back in</text>")
    o.append(box(250, 250, 260, "Converged: best plan + report", "stop: <1% gain 3 times, all places safe, or budget used", fill=INK, stroke=INK, tc="#fff"))
    o.append(arrow(380, 224, 380, 250))
    return svg_wrap(W, H, "".join(o), "Plan improvement loop, Senior 1 and Senior 2")

# --------------------------------------------------------------------- sections
def sec_personas():
    b = band("Personas", "Who uses MANSAK and what they need", "Section 2")
    b += """<div class='callout n'><b>How to read this section.</b> Personas are fictional composites of the roles named in the customer research and the interview guide. Names, ages and scenarios are illustrative; they will be checked against the stakeholder interviews (open question OQ-05). Roles and needs come from the project documents.</div>"""
    b += "<h2>Persona overview</h2><table><thead><tr><th class='id'>ID</th><th>Persona</th><th>Role and organisation</th><th>Type</th><th>Main use cases</th></tr></thead><tbody>"
    for p in C.PERSONAS:
        b += f"<tr><td class='id'>{p['id']}</td><td><b>{e(p['name'])}</b></td><td>{e(p['role'])}<br><span class='small'>{e(p['org'])}</span></td><td>{p['kind']}</td><td>{e(', '.join(p['uses']))}</td></tr>"
    b += "</tbody></table>"
    for p in C.PERSONAS:
        li = lambda xs: "<ul>" + "".join(f"<li>{e(x)}</li>" for x in xs) + "</ul>"
        b += f"""<div class='card'><div class='h'><div class='n'>{p['id']} · {e(p['name'])}, {p['age']}</div><div class='r'>{p['kind']} persona · actor {p['actor']}</div></div>
<div class='b'><p><b>{e(p['role'])}</b>, {e(p['org'])}.<br><span class='small'>Technology comfort: {e(p['tech'])}</span></p>
<p><i>{e(p['line'])}</i></p>
<div class='grid3'><div><div class='lab'>Goals</div>{li(p['goals'])}</div><div><div class='lab'>Frustrations</div>{li(p['pains'])}</div><div><div class='lab'>What MANSAK must give</div>{li(p['needs'])}</div></div>
<div class='lab' style='margin-top:1mm'>A day with MANSAK</div><p>{e(p['scenario'])}</p>
<p class='small'>Use cases: {e(', '.join(p['uses']))}</p></div></div>"""
    b += "<h2 class='pb'>Simulated pilgrim profiles</h2><p>MANSAK also contains <b>virtual pilgrims</b>. They are not users, but they are modelled as individuals with a profile, feelings, memory and a group. Three archetypes show the range the population must cover. Profiles use physical and situational factors only, not cultural stereotypes (Feasibility Study §8); nationality is used for group and language.</p>"
    b += "<table><thead><tr><th>Archetype</th><th>Profile</th><th>Main risks</th><th>What MANSAK measures</th></tr></thead><tbody>"
    for a in C.AGENT_ARCHETYPES:
        b += f"<tr><td><b>{e(a['name'])}</b></td><td>{e(a['profile'])}</td><td>{e(a['risks'])}</td><td>{e(a['measure'])}</td></tr>"
    b += "</tbody></table>"
    b += "<h2>Persona and use case map</h2>" + persona_matrix()
    return b

def persona_matrix():
    h = "<table class='matrix'><thead><tr><th>Use case</th>" + "".join(f"<th>{p['id']}</th>" for p in C.PERSONAS) + "</tr></thead><tbody>"
    for u in C.UC:
        h += f"<tr><td>{u['id']} {e(u['name'])}</td>" + "".join(f"<td>{'<span class=dot></span>' if u['id'] in p['uses'] else ''}</td>" for p in C.PERSONAS) + "</tr>"
    return h + "</tbody></table>"

def sec_usecases():
    b = band("Use Cases", "What users do with MANSAK", "Section 3")
    b += f"""<div class='callout n'>Phases: {chip_ph('S1')} the Senior 1 prototype scope, {chip_ph('S2')} the Senior 2 target, {chip_ph('F')} future work. Actors and requirement IDs are defined in the other sections of this pack.</div>"""
    b += "<h2>Actors</h2><table><thead><tr><th class='id'>ID</th><th>Actor</th><th>Description</th></tr></thead><tbody>"
    for a in C.ACTORS: b += f"<tr><td class='id'>{a[0]}</td><td><b>{e(a[1])}</b></td><td>{e(a[2])}</td></tr>"
    b += "</tbody></table>"
    b += "<h2>Use case diagram</h2><div class='fig'>" + usecase_svg() + "<div class='cap'>Use cases are grouped in packages; an actor line to a package means the actor takes part in use cases of that package (details in the matrix below). Colours: green = Senior 1, blue = Senior 2, purple = future.</div></div>"
    b += "<h2 class='pb'>Use case summary</h2><table><thead><tr><th class='id'>ID</th><th>Use case</th><th>Primary actor</th><th>Phase</th><th>Priority</th></tr></thead><tbody>"
    for u in C.UC:
        b += f"<tr><td class='id'>{u['id']}</td><td>{e(u['name'])}</td><td>{e(ACT[u['pri']][1])}</td><td>{chip_ph(u['phase'])}</td><td>{chip_pri(u['prio'])}</td></tr>"
    b += "</tbody></table>"
    b += "<h2>Actor and use case matrix</h2>"
    actors = [a for a in C.ACTORS]
    b += "<table class='matrix'><thead><tr><th>Use case</th>" + "".join(f"<th>{a[0]}</th>" for a in actors) + "</tr></thead><tbody>"
    for u in C.UC:
        b += f"<tr><td>{u['id']} {e(u['name'])}</td>"
        for a in actors:
            if u["pri"] == a[0]: b += "<td><span class='dot'></span></td>"
            elif a[0] in u["sec"]: b += "<td><span class='dot s'></span></td>"
            else: b += "<td></td>"
        b += "</tr>"
    b += "</tbody></table><p class='small'>Filled dot = primary actor, open dot = secondary actor.</p>"
    b += "<h2 class='pb'>Plan improvement flow</h2><div class='fig'>" + loop_svg() + "<div class='cap'>The same loop runs in two modes: the planner closes it in Senior 1 (UC-09, UC-10); MANSAK closes it by itself in the Senior 2 target (UC-11).</div></div>"
    b += "<h2>Use case descriptions</h2>"
    for u in C.UC:
        sec = ", ".join(f"{s} {ACT[s][1]}" for s in u["sec"]) or "none"
        main = "<ol>" + "".join(f"<li>{e(x)}</li>" for x in u["main"]) + "</ol>"
        alt = ("<ul>" + "".join(f"<li>{e(x)}</li>" for x in u["alt"]) + "</ul>") if u["alt"] else "<p class='small'>None.</p>"
        b += f"""<div class='card'><div class='h'><div class='n'>{u['id']} · {e(u['name'])}</div><div class='r'>{chip_ph(u['phase'])} {chip_pri(u['prio'])}</div></div>
<div class='b'><table style='margin:0 0 2mm;font-size:8.2pt'><tbody>
<tr><td class='id' style='width:23%'>Primary actor</td><td>{u['pri']} {e(ACT[u['pri']][1])}</td></tr>
<tr><td class='id'>Secondary actors</td><td>{e(sec)}</td></tr>
<tr><td class='id'>Goal</td><td>{e(u['goal'])}</td></tr>
<tr><td class='id'>Precondition</td><td>{e(u['pre'])}</td></tr>
<tr><td class='id'>Trigger</td><td>{e(u['trig'])}</td></tr>
<tr><td class='id'>Postcondition</td><td>{e(u['post'])}</td></tr>
<tr><td class='id'>Requirements</td><td>{e(', '.join(f for f in u['frs'] if len(u['frs'])<=12) if len(u['frs'])<=12 else 'FR-07 to FR-35 (agents, models, simulation and risk detection) and ' + ', '.join(f for f in u['frs'] if f in ('FR-25','FR-26','FR-28','FR-30')))}</td></tr>
</tbody></table>
<div class='lab'>Main flow</div>{main}<div class='lab'>Alternative and exception flows</div>{alt}</div></div>"""
    return b

def fr_table(rows):
    h = "<table><thead><tr><th class='id' style='width:11%'>ID</th><th>Requirement</th><th style='width:8%'>Priority</th><th style='width:9%'>Phase</th><th style='width:9%'>Verify</th><th style='width:13%'>Source</th></tr></thead><tbody>"
    for f in rows:
        h += f"<tr><td class='id'>{f[0]}</td><td>{e(f[2])}</td><td>{chip_pri(f[3])}</td><td>{chip_ph(f[4])}</td><td>{C.VER[f[5]]}</td><td class='small'>{e(f[7])}</td></tr>"
    return h + "</tbody></table>"

def sec_fr():
    b = band("Functional Requirements", "What MANSAK shall do", "Section 4")
    n = len(C.FR)
    cnt = lambda ph: sum(1 for f in C.FR if f[4] == ph)
    must = sum(1 for f in C.FR if f[3] == "M")
    b += f"""<div class='callout'><b>{n} functional requirements</b> in {len(C.FR_GROUPS)} groups: {cnt('S1')} for the Senior 1 prototype, {cnt('S2')} for Senior 2 and {cnt('F')} for the future; {must} are Must. Each requirement is testable ("The system shall..."), traced to a use case, a component and a source (see Section 9).</div>"""
    b += """<h2>How to read the tables</h2><table><tbody>
<tr><td class='id' style='width:20%'>Priority</td><td><span class='chip c-M'>Must</span> needed for the project to work &nbsp; <span class='chip c-S'>Should</span> important, not vital &nbsp; <span class='chip c-C'>Could</span> if time allows</td></tr>
<tr><td class='id'>Phase</td><td><span class='chip p-S1'>Senior 1</span> prototype scope &nbsp; <span class='chip p-S2'>Senior 2</span> target for the second semester &nbsp; <span class='chip p-F'>Future</span> after the capstone</td></tr>
<tr><td class='id'>Verify</td><td>Test (automated or scripted), Demonstration (shown running), Inspection (checked in the product or document), Analysis (checked by calculation or measurement)</td></tr>
<tr><td class='id'>Source</td><td>FS = Feasibility Study, MD = MANSAK Description (Sep 2026), BP = Big Picture, RP = research proposal chapter 3, with section numbers</td></tr></tbody></table>"""
    b += "<h2>Requirements by component</h2><div class='grid3'>"
    for c in C.COMPONENTS:
        k = sum(1 for f in C.FR if c[0] in f[6].replace("C1-C9", "").split() or f[6] == c[0])
        b += f"<div class='cbox'><span class='cid'>{c[0]}</span><b>{e(c[1])}</b>{e(c[2])}</div>"
    b += "</div>"
    for gid, gname, comp in C.FR_GROUPS:
        rows = [f for f in C.FR if f[1] == gid]
        b += f"<h2>{gid[1:]}. {e(gname)} <span class='small' style='font-weight:400'>· component {comp}</span></h2>" + fr_table(rows)
    return b

def sec_nfr():
    b = band("Non-Functional Requirements", "How well MANSAK shall work", "Section 5")
    b += f"""<div class='callout'><b>{len(C.NFR)} non-functional requirements.</b> Where the project already has a measured value it is stated as the baseline. Numeric targets marked <i>proposed</i> are suggestions that the team and supervisors should confirm (open question OQ-04).</div>"""
    b += "<h2>Summary by category</h2><table><thead><tr><th class='id'>ID</th><th>Category</th><th>Priority</th><th>Verify</th><th>Components</th></tr></thead><tbody>"
    for n in C.NFR: b += f"<tr><td class='id'>{n[0]}</td><td>{e(n[1])}</td><td>{chip_pri(n[4])}</td><td>{C.VER[n[5]]}</td><td>{e(n[6])}</td></tr>"
    b += "</tbody></table><h2 class='pb'>Requirements and measures</h2>"
    b += "<table><thead><tr><th class='id' style='width:10%'>ID</th><th style='width:12%'>Category</th><th style='width:31%'>Requirement</th><th style='width:33%'>Measure or target</th><th style='width:8%'>Priority</th><th style='width:10%'>Source</th></tr></thead><tbody>"
    for n in C.NFR:
        b += f"<tr><td class='id'>{n[0]}</td><td><b>{e(n[1])}</b></td><td>{e(n[2])}</td><td>{e(n[3])}</td><td>{chip_pri(n[4])}</td><td class='small'>{e(n[7])}</td></tr>"
    b += "</tbody></table>"
    return b

def sec_stake():
    b = band("Stakeholders and System Context", "Who is involved and where MANSAK sits", "Section 6")
    b += """<div class='callout'><b>Customer.</b> The main customer is the <b>Ministry of Hajj and Umrah</b>, whose crowd-scheduling team (the Tafweej Unit) designs the schedules and decides on plans (customer research, 29 Oct 2026). The Ministries of Interior (management, monitoring, security), Transport (buses) and Health (ambulances, medical teams) each act on a part of the same plan, so they are users and later buyers until the Ministry confirms who signs.</div>"""
    b += "<h2>Stakeholder register</h2><table><thead><tr><th class='id'>#</th><th>Stakeholder</th><th>Role</th><th>What they do</th><th>What they need from MANSAK</th></tr></thead><tbody>"
    for i, s in enumerate(C.STAKEHOLDERS, 1):
        b += f"<tr><td class='id'>{i}</td><td><b>{e(s[0])}</b></td><td>{e(s[1])}</td><td>{e(s[2])}</td><td>{e(s[3])}</td></tr>"
    b += "</tbody></table>"
    b += "<h2>Influence and interest</h2><div class='fig'>" + grid_svg() + "<div class='cap'>Numbers refer to the stakeholder register. Black = main customer, gold = users and operators.</div></div>"
    b += "<h2 class='pb'>System context</h2><div class='fig'>" + context_svg() + "<div class='cap'>MANSAK takes an operational plan from its users and returns tested plans, reports and comparisons. It uses an AI service and map data; official data is a future link.</div></div>"
    b += "<h2>Positioning against the Tafweej application</h2><table><thead><tr><th></th><th>Tafweej application (FirstCity)</th><th>MANSAK</th></tr></thead><tbody><tr><td><b>What it does</b></td><td>Web portal and mobile app that monitors pilgrim grouping for the Ministry of Hajj and Umrah.</td><td>Rehearses the whole operational plan with virtual pilgrims, finds problems before the season and improves the plan.</td></tr><tr><td><b>When it is used</b></td><td>Scheduling and monitoring.</td><td>Before the season, as a test-improve-retest loop.</td></tr><tr><td><b>Relationship</b></td><td colspan='2'>Complementary: MANSAK tests a schedule before the season; Tafweej schedules and monitors. Partnership is possible.</td></tr></tbody></table><p class='small'>Source: customer research report (29 Oct 2026) and FirstCity's public website.</p>"
    return b

def sec_stories():
    b = band("User Stories", "Requirements from the user's point of view", "Section 7")
    b += f"<div class='callout n'><b>{len(C.STORIES)} user stories</b> with acceptance criteria in Given/When/Then form. Each story links to the functional requirements it covers.</div>"
    b += "<table><thead><tr><th class='id' style='width:8%'>ID</th><th style='width:40%'>Story</th><th style='width:32%'>Acceptance criteria</th><th style='width:11%'>FR</th><th style='width:9%'>Priority</th></tr></thead><tbody>"
    for s in C.STORIES:
        p = PER[s[1]]
        b += f"<tr><td class='id'>{s[0]}</td><td>As <b>{e(p['name'].split()[0])}</b>, a {e(p['role'].lower().split(' (')[0])}, I want to {e(s[2])} so that {e(s[3])}.</td><td>{e(s[4])}</td><td class='small'>{e(', '.join(s[5]))}</td><td>{chip_pri(s[6])}</td></tr>"
    b += "</tbody></table>"
    return b

def sec_constraints():
    b = band("Constraints, Assumptions and Scope", "What limits the project and what it relies on", "Section 8")
    b += "<h2>Constraints</h2><table><thead><tr><th class='id'>ID</th><th>Type</th><th>Constraint</th><th>Source</th></tr></thead><tbody>"
    for c in C.CONSTRAINTS: b += f"<tr><td class='id'>{c[0]}</td><td><b>{e(c[1])}</b></td><td>{e(c[2])}</td><td class='small'>{e(c[3])}</td></tr>"
    b += "</tbody></table><h2>Assumptions</h2><table><thead><tr><th class='id'>ID</th><th>Assumption</th></tr></thead><tbody>"
    for a in C.ASSUMPTIONS: b += f"<tr><td class='id'>{a[0]}</td><td>{e(a[1])}</td></tr>"
    b += "</tbody></table><h2>Dependencies</h2><table><thead><tr><th class='id'>ID</th><th>Dependency</th><th>Needed for</th></tr></thead><tbody>"
    for d in C.DEPENDENCIES: b += f"<tr><td class='id'>{d[0]}</td><td>{e(d[1])}</td><td>{e(d[2])}</td></tr>"
    b += "</tbody></table><h2>Out of scope</h2><ul>" + "".join(f"<li>{e(x)}</li>" for x in C.OUT_OF_SCOPE) + "</ul>"
    b += "<h2>Project risks</h2><p>The risk register (likelihood, impact and mitigation for twelve risks) is Section 9 of the Feasibility Study and is not repeated here.</p>"
    b += "<h2>Open questions</h2><table><thead><tr><th class='id'>ID</th><th>Question</th><th>Who</th><th>Priority</th></tr></thead><tbody>"
    for q in C.OPEN_QUESTIONS: b += f"<tr><td class='id'>{q[0]}</td><td>{e(q[1])}</td><td>{e(q[2])}</td><td>{e(q[3])}</td></tr>"
    b += "</tbody></table>"
    return b

def sec_trace():
    b = band("Traceability Matrix", "How requirements, use cases and components connect", "Section 9")
    b += "<div class='callout n'>Every functional requirement is linked to at least one use case, one component and one verification method. The links are generated from the same data as the other sections, so they stay consistent.</div>"
    b += "<h2>Components</h2><table><thead><tr><th class='id'>ID</th><th>Component</th><th>Responsibility</th><th>FR</th></tr></thead><tbody>"
    for c in C.COMPONENTS:
        k = sum(1 for f in C.FR if f[6] == c[0])
        b += f"<tr><td class='id'>{c[0]}</td><td><b>{e(c[1])}</b></td><td>{e(c[2])}</td><td>{k}</td></tr>"
    b += "</tbody></table><h2>Functional requirement traceability</h2>"
    b += "<table><thead><tr><th class='id' style='width:9%'>FR</th><th style='width:34%'>Requirement (short)</th><th style='width:12%'>Use cases</th><th style='width:9%'>Comp.</th><th style='width:11%'>Verify</th><th style='width:9%'>Phase</th><th>Stories</th></tr></thead><tbody>"
    story = defaultdict(list)
    for s in C.STORIES:
        for f in s[5]: story[f].append(s[0])
    for f in C.FR:
        ucs = FR2UC[f[0]]
        uctxt = ", ".join(u.replace("UC-", "") for u in ucs) if len(ucs) <= 4 else "04 and others"
        b += f"<tr><td class='id'>{f[0]}</td><td>{e(SHORT[f[0]])}</td><td>UC {e(uctxt)}</td><td>{f[6]}</td><td>{C.VER[f[5]]}</td><td>{chip_ph(f[4])}</td><td class='small'>{e(', '.join(x.replace('US-','') for x in story[f[0]])) or '-'}</td></tr>"
    b += "</tbody></table><p class='small'>Use cases are shown by number (UC 04 = UC-04). Stories are shown by number (US-05 = 05). A dash means no user story yet; the requirement is still covered by a use case.</p>"
    b += "<h2>Non-functional requirements by component</h2><table><thead><tr><th class='id'>NFR</th><th>Category</th><th>Components</th><th>Verify</th><th>Priority</th></tr></thead><tbody>"
    for n in C.NFR: b += f"<tr><td class='id'>{n[0]}</td><td>{e(n[1])}</td><td>{e(n[6])}</td><td>{C.VER[n[5]]}</td><td>{chip_pri(n[4])}</td></tr>"
    b += "</tbody></table>"
    # coverage
    b += "<h2>Coverage check</h2><table><tbody>"
    b += f"<tr><td>Functional requirements</td><td>{len(C.FR)}</td></tr><tr><td>Covered by a use case</td><td>{sum(1 for f in C.FR if FR2UC[f[0]])} of {len(C.FR)}</td></tr><tr><td>Covered by a user story</td><td>{sum(1 for f in C.FR if story[f[0]])} of {len(C.FR)}</td></tr><tr><td>Use cases used by at least one persona</td><td>{len(C.UC)} of {len(C.UC)}</td></tr><tr><td>Non-functional requirements</td><td>{len(C.NFR)}</td></tr></tbody></table>"
    b += "<p class='small'>Note: Chapter 3 of the report template still lists the earlier FR1 to FR11 and NFR1 to NFR8. Replace them with the IDs of this pack when the report is updated (backlog item DOC-07).</p>"
    return b

SHORT = {
"FR-01": "Accept an operational plan", "FR-02": "Validate the plan on load", "FR-03": "Map of the holy sites with capacities", "FR-04": "Complete Hajj ritual timetable", "FR-05": "Synthetic pilgrim population", "FR-06": "Groups (Hamlah) and hotels",
"FR-07": "Five operational agent types", "FR-08": "Pilgrim profile, feelings, memory, decisions", "FR-09": "Per-step observe, danger score, decide, move, record", "FR-10": "AI-assisted decisions from feasible actions", "FR-11": "Rule-based fallback", "FR-12": "Ask the AI only when something changes",
"FR-13": "Bus rules", "FR-14": "Police behaviour", "FR-15": "Marshal behaviour", "FR-16": "Ambulance behaviour", "FR-17": "Group cohesion and rejoining", "FR-18": "Group communication and leaders",
"FR-19": "Movement calculations", "FR-20": "Density versus capacity", "FR-21": "Heat exposure model", "FR-22": "Fatigue and hydration model", "FR-23": "Bus movement model", "FR-24": "Force-based model in dense areas",
"FR-25": "Configurable time step", "FR-26": "Repeatable runs (seed)", "FR-27": "Hazard injection", "FR-28": "Pause, resume, stop", "FR-29": "Event log", "FR-30": "Multi-seed averaging", "FR-31": "Reusable hazard scenario sets",
"FR-32": "Five risk categories", "FR-33": "Severity index 0 to 100", "FR-34": "Danger alert lifecycle and verdict", "FR-35": "Bottleneck flag (load/capacity)", "FR-36": "Planning and analysis agent", "FR-37": "Six-part report", "FR-38": "Assumptions, limits and evidence", "FR-39": "Arabic and English reports",
"FR-40": "Human-supervised improvement loop", "FR-41": "Side-by-side plan comparison", "FR-42": "Plan version history", "FR-43": "Automatic plan search", "FR-44": "Optimised plan output", "FR-45": "Stop criteria", "FR-46": "Score weights and constraints", "FR-47": "Tested fixes with before and after",
"FR-48": "Live map by status", "FR-49": "Pressure heatmap", "FR-50": "Crowd summary", "FR-51": "Alert list and filters", "FR-52": "Replay with time slider", "FR-53": "Show the reason for a decision", "FR-54": "3D view of the sites",
"FR-55": "Edit places, capacities, parameters", "FR-56": "Export plans, results, reports", "FR-57": "Arabic and English interface (RTL)", "FR-58": "Role-based access", "FR-59": "Import official data", "FR-60": "RAFEEQ pilgrim layer",
}

SECTIONS = [
    ("personas", "02 Personas", "Personas", sec_personas),
    ("usecases", "03 Use Cases", "Use Cases", sec_usecases),
    ("fr", "04 Functional Requirements", "Functional Requirements", sec_fr),
    ("nfr", "05 Non-Functional Requirements", "Non-Functional Requirements", sec_nfr),
    ("stake", "06 Stakeholders and Context", "Stakeholders and System Context", sec_stake),
    ("stories", "07 User Stories", "User Stories", sec_stories),
    ("constraints", "08 Constraints and Assumptions", "Constraints, Assumptions and Scope", sec_constraints),
    ("trace", "09 Traceability Matrix", "Traceability Matrix", sec_trace),
]
FILENAME = {"personas": "MANSAK_Personas.pdf", "usecases": "MANSAK_Use_Cases.pdf", "fr": "MANSAK_Functional_Requirements.pdf", "nfr": "MANSAK_Non_Functional_Requirements.pdf",
            "stake": "MANSAK_Stakeholders_and_Context.pdf", "stories": "MANSAK_User_Stories.pdf", "constraints": "MANSAK_Constraints_and_Assumptions.pdf", "trace": "MANSAK_Traceability_Matrix.pdf"}

# ------------------------------------------------------------- cover + front
def cover_html():
    names = "".join(f"<div class='nm'>{e(n)} <span>{e(i)}</span></div>" for n, i in M["students"])
    return f"""<!doctype html><html><head><meta charset='utf-8'><style>
@page {{ size: A4; margin: 0 }} * {{ box-sizing: border-box }} html {{ -webkit-print-color-adjust: exact; print-color-adjust: exact }}
body {{ margin: 0; width: 210mm; height: 297mm; background: {INK}; color: #f2efe9; font-family: 'Inter','DejaVu Sans',sans-serif; position: relative; overflow: hidden }}
.top {{ position: absolute; left: 0; right: 0; top: 0; height: 3mm; background: {GOLD} }}
.logo {{ position: absolute; left: 50%; top: 22mm; transform: translateX(-50%); height: 108mm }}
.k {{ position: absolute; top: 140mm; left: 20mm; right: 20mm; text-align: center; font-size: 9pt; letter-spacing: 3px; color: {GOLD}; font-weight: 600; text-transform: uppercase }}
h1 {{ position: absolute; top: 149mm; left: 20mm; right: 20mm; text-align: center; font-family: 'Inter Display','Inter',sans-serif; font-size: 25pt; line-height: 1.2; margin: 0; font-weight: 700 }}
.sub {{ position: absolute; top: 183mm; left: 20mm; right: 20mm; text-align: center; font-size: 12pt; color: #d9d3c6 }}
.rule {{ position: absolute; top: 195mm; left: 92mm; width: 26mm; height: 0.7mm; background: {GOLD} }}
.team {{ position: absolute; top: 203mm; left: 20mm; right: 20mm; text-align: center; font-size: 10.5pt; line-height: 1.6 }}
.team .nm {{ font-weight: 600 }} .team .nm span {{ color: {GOLD}; font-weight: 500; margin-left: 3mm }}
.sup {{ margin-top: 3mm; color: #cfc9bd; font-size: 9.2pt }}
.foot {{ position: absolute; left: 20mm; right: 20mm; bottom: 14mm; display: flex; align-items: center; justify-content: space-between }}
.badge {{ background: #fff; border-radius: 3mm; padding: 2.4mm 3.5mm }} .badge img {{ height: 20mm; display: block }}
.meta {{ text-align: right; font-size: 8.8pt; line-height: 1.6; color: #cfc9bd }} .meta b {{ color: #fff }}
</style></head><body><div class='top'></div><img class='logo' src='{uri("mansak_full.png")}'>
<div class='k'>Senior Project 1 · {M['term']}</div><h1>{e(M['title'])}</h1><div class='sub'>{e(M['subtitle'])}</div><div class='rule'></div>
<div class='team'>{names}<div class='sup'>Supervisor: {M['supervisor']} &nbsp;·&nbsp; Co-supervisor: {M['cosupervisor']}</div></div>
<div class='foot'><div class='badge'><img src='{uri("effat.png")}'></div><div class='meta'>{M['college']}<br>{M['dept']}<br>{M['univ']}, Jeddah<br><b>Version {M['version']}</b> · {M['date']}</div></div></body></html>"""

def front_html(toc):
    b = band("Requirements and Feasibility Pack", "Master document: all project requirement documents in one place", "Contents")
    b += "<h2>About this pack</h2><p>MANSAK is a cognitive digital twin for rehearsing and improving Hajj operational plans: you give it a plan, it tests the plan with AI-assisted virtual pilgrims, buses, police, marshals and ambulances, reports where and why problems appear, and helps improve the plan. This pack collects the feasibility study and the requirement documents that define what MANSAK must do.</p>"
    b += "<h2>Contents</h2><table><thead><tr><th class='id' style='width:8%'>Part</th><th>Document</th><th style='width:14%'>Page</th></tr></thead><tbody>" + toc + "</tbody></table>"
    b += "<h2>Project at a glance</h2><div class='grid3'>" + "".join(f"<div class='cbox'><span class='cid'>{c[0]}</span><b>{e(c[1])}</b>{e(c[2])}</div>" for c in C.COMPONENTS) + "</div>"
    nm = sum(1 for f in C.FR if f[3] == "M")
    b += f"<h2>Pack in numbers</h2><table><tbody><tr><td>Personas</td><td>{len(C.PERSONAS)} user personas and {len(C.AGENT_ARCHETYPES)} simulated pilgrim profiles</td></tr><tr><td>Use cases</td><td>{len(C.UC)}</td></tr><tr><td>Functional requirements</td><td>{len(C.FR)} ({nm} Must)</td></tr><tr><td>Non-functional requirements</td><td>{len(C.NFR)}</td></tr><tr><td>User stories</td><td>{len(C.STORIES)}</td></tr><tr><td>Constraints / assumptions / open questions</td><td>{len(C.CONSTRAINTS)} / {len(C.ASSUMPTIONS)} / {len(C.OPEN_QUESTIONS)}</td></tr></tbody></table>"
    b += "<h2 class='pb'>Document control</h2><table><tbody>"
    rows = [("Title", M["title"]), ("Document", M["subtitle"]), ("Version", f"{M['version']} ({M['date']})"), ("Course", f"{M['course']}, {M['term']}"),
            ("Institution", f"{M['univ']}, {M['college']}, {M['dept']}")] + [(f"Student {i+1}", f"{n} ({sid})") for i, (n, sid) in enumerate(M["students"])] + [("Supervisor", M["supervisor"]), ("Co-supervisor", M["cosupervisor"])]
    for k, v in rows: b += f"<tr><td class='id' style='width:22%'>{k}</td><td>{e(v)}</td></tr>"
    b += "</tbody></table>"
    b += "<h2>Document sources</h2><ul><li><b>Feasibility Study</b>: prepared by Ahmad Baabod and Osama Abutaha (included as Part 1, unchanged).</li><li><b>MANSAK Description</b> (September 2026): objectives, method, prototype results.</li><li><b>The Big Picture</b>: the full target product, layers and algorithms.</li><li><b>Research proposal, chapter 3</b>: earlier requirement list and use cases, now replaced by this pack.</li><li><b>Customer research report</b> (29 October 2026): customers, stakeholders, competitor.</li></ul>"
    b += "<h2>Where to find things</h2><table><thead><tr><th>Folder</th><th>What is inside</th></tr></thead><tbody>" + "".join(f"<tr><td class='id'>{f}</td><td>{e(d)}</td></tr>" for f, d in FOLDER_DESC) + "</tbody></table>"
    b += "<h2>Change log</h2><table><thead><tr><th>Version</th><th>Date</th><th>Change</th></tr></thead><tbody><tr><td>1.0</td><td>7 November 2026</td><td>First issue: personas, use cases, functional and non-functional requirements, stakeholders, user stories, constraints and assumptions, traceability, backlog.</td></tr></tbody></table>"
    return page(b, "MANSAK pack")

FOLDER_DESC = [
    ("00 Master Document", "This combined pack as one PDF."),
    ("01 Feasibility Study", "Ahmad's feasibility study (Word and PDF)."),
    ("02 Personas", "User personas and simulated pilgrim profiles."),
    ("03 Use Cases", "Actors, use case diagram and use case descriptions."),
    ("04 Functional Requirements", "60 functional requirements by component."),
    ("05 Non-Functional Requirements", "20 quality requirements with measures."),
    ("06 Stakeholders and Context", "Stakeholder register, customer, competitor, system context."),
    ("07 User Stories", "Stories with acceptance criteria."),
    ("08 Constraints and Assumptions", "Constraints, assumptions, dependencies, scope, open questions."),
    ("09 Traceability Matrix", "Links between requirements, use cases, components, tests."),
    ("10 Backlog", "MANSAK_Backlog.md: the living list to keep everything updated."),
    ("11 Reports", "Domain reports, e.g. the Hajj operational plan elements and owners."),
    ("99 Source", "Editable data and script that regenerate every PDF."),
]

# ---------------------------------------------------------------- rendering
def render_pdf(browser, html_str, out_pdf, margins=("16mm", "20mm", "16mm", "16mm"), zero=False):
    f = TMP / (Path(out_pdf).stem + ".html")
    f.write_text(html_str, encoding="utf-8")
    pg = browser.new_page()
    pg.goto(f.as_uri())
    pg.wait_for_timeout(300)
    if zero:
        pg.pdf(path=str(out_pdf), format="A4", print_background=True, margin=dict(top="0", bottom="0", left="0", right="0"))
    else:
        pg.pdf(path=str(out_pdf), format="A4", print_background=True, prefer_css_page_size=True)
    pg.close()

def stamp(src, dst, left_text, start=2, offset=0, total=None, outline=None):
    r = PdfReader(str(src)); w = PdfWriter()
    n = len(r.pages); total = total or n
    for i, p in enumerate(r.pages):
        pn = i + 1
        if pn >= start:
            buf = io.BytesIO(); c = canvas.Canvas(buf, pagesize=A4)
            c.setStrokeColorRGB(0.765, 0.643, 0.443); c.setLineWidth(0.7); c.line(16 * 2.835, 13.5 * 2.835, 194 * 2.835, 13.5 * 2.835)
            c.setFont("StampFont", 7.4); c.setFillColorRGB(0.33, 0.35, 0.35)
            c.drawString(16 * 2.835, 9 * 2.835, left_text)
            c.drawRightString(194 * 2.835, 9 * 2.835, f"Page {pn + offset} of {total}")
            c.save(); buf.seek(0)
            ov = PdfReader(buf).pages[0]
            p.merge_page(ov)
        w.add_page(p)
    if outline:
        for title, pg in outline: w.add_outline_item(title, pg - 1)
    w.add_metadata({"/Title": left_text, "/Author": "Osama Abutaha, Ahmad Baabod"})
    with open(dst, "wb") as fh: w.write(fh)

def main():
    if OUT.exists(): shutil.rmtree(OUT)
    OUT.mkdir(parents=True)
    # feasibility pdf
    feas_docx = Path(sys.argv[2]) if len(sys.argv) > 2 else None
    feas_pdf = TMP / "feas.pdf"
    if feas_docx and feas_docx.exists():
        d = TMP / "feasconv"; d.mkdir(exist_ok=True)
        shutil.copy(feas_docx, d / "feas.docx")
        subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", str(d), str(d / "feas.docx")], capture_output=True)
        shutil.copy(d / "feas.pdf", feas_pdf)
    sec_pdfs = {}
    with sync_playwright() as pw:
        br = pw.chromium.launch()
        render_pdf(br, cover_html(), TMP / "cover.pdf", zero=True)
        for key, folder, title, fn in SECTIONS:
            render_pdf(br, page(fn(), title), TMP / f"{key}.pdf")
            sec_pdfs[key] = TMP / f"{key}.pdf"
        # front, two passes
        render_pdf(br, front_html("".join("<tr><td class='id'>0</td><td>x</td><td>000</td></tr>" for _ in range(9))), TMP / "front.pdf")
        nfront = len(PdfReader(str(TMP / "front.pdf")).pages)
        def toc_rows(nfront):
            pg = 2 + nfront  # first page after cover + front
            rows = []; outline = []
            fp = len(PdfReader(str(feas_pdf)).pages) if feas_pdf.exists() else 0
            if fp:
                rows.append(("1", "Feasibility Study (Ahmad Baabod and Osama Abutaha)", pg)); outline.append(("1 Feasibility Study", pg)); pg += fp
            for i, (key, folder, title, fn) in enumerate(SECTIONS, 2):
                rows.append((str(i), title, pg)); outline.append((f"{i} {title}", pg)); pg += len(PdfReader(str(sec_pdfs[key])).pages)
            return rows, outline, pg - 1
        rows, outline, total = toc_rows(nfront)
        toc = "".join(f"<tr><td class='id'>{a}</td><td>{e(b)}</td><td>{c}</td></tr>" for a, b, c in rows)
        render_pdf(br, front_html(toc), TMP / "front.pdf")
        assert len(PdfReader(str(TMP / "front.pdf")).pages) == nfront, "front page count changed"
        br.close()
    # merge master
    wr = PdfWriter()
    parts = [TMP / "cover.pdf", TMP / "front.pdf"] + ([feas_pdf] if feas_pdf.exists() else []) + [sec_pdfs[k] for k, *_ in SECTIONS]
    for p in parts:
        for pg in PdfReader(str(p)).pages: wr.add_page(pg)
    merged = TMP / "master_raw.pdf"
    with open(merged, "wb") as fh: wr.write(fh)
    (OUT / "00 Master Document").mkdir()
    outline = [("Cover", 1), ("Contents and document control", 2)] + outline
    stamp(merged, OUT / "00 Master Document" / "MANSAK_Requirements_and_Feasibility_Pack_v1.0.pdf", "MANSAK · Requirements and Feasibility Pack · v1.0", start=2, total=total, outline=outline)
    # individual PDFs
    for key, folder, title, fn in SECTIONS:
        (OUT / folder).mkdir()
        n = len(PdfReader(str(sec_pdfs[key])).pages)
        stamp(sec_pdfs[key], OUT / folder / FILENAME[key], f"MANSAK · {title} · v1.0", start=1, total=n)
    if feas_pdf.exists():
        (OUT / "01 Feasibility Study").mkdir()
        n = len(PdfReader(str(feas_pdf)).pages)
        shutil.copy(feas_pdf, OUT / "01 Feasibility Study" / "MANSAK_Feasibility_Study.pdf")
    # backlog, readme
    (OUT / "10 Backlog").mkdir()
    (OUT / "10 Backlog" / "MANSAK_Backlog.md").write_text(backlog_md(), encoding="utf-8")
    (OUT / "README.md").write_text(readme_md(), encoding="utf-8")
    print("total pages", total, "front pages", nfront)

# ------------------------------------------------------------------ backlog
REPORTED = {"FR-03","FR-04","FR-05","FR-06","FR-07","FR-08","FR-09","FR-10","FR-11","FR-12","FR-13","FR-14","FR-15","FR-16","FR-17","FR-19","FR-20","FR-21","FR-22","FR-23","FR-25","FR-26","FR-27","FR-29","FR-32","FR-33","FR-34","FR-36","FR-37","FR-40","FR-41","FR-48","FR-49","FR-50","FR-51"}

def status_of(f):
    if f[0] in REPORTED: return "Reported in prototype"
    return {"S1": "Planned (Senior 1)", "S2": "Planned (Senior 2)", "F": "Future"}[f[4]]

def backlog_md():
    L = []
    L += ["# MANSAK Backlog", "", f"_Living document. Version {M['version']}, {M['date']}. Team: Osama Abutaha, Ahmad Baabod. Supervisors: {M['supervisor']}, {M['cosupervisor']}._", "",
          "This file is the single list of what MANSAK must do, what is done and what is open. Update it whenever a requirement changes, a task is finished or a question is answered. The PDFs in the other folders are the formal documents; this file is the working list.", "",
          "## How to update", "",
          "1. Change the **Status** (and **Owner**) in the tables below when work moves.",
          "2. Tick `[x]` on a finished task, and add a line to the **Change log** at the bottom.",
          "3. If a requirement itself changes, edit `99 Source/content.py` and rebuild the PDFs (see `99 Source/README.md`), then record the change here.",
          "4. Keep IDs stable: never reuse an ID; mark an old one as `Dropped` instead of deleting it.", "",
          "**Status values:** Reported in prototype · In progress · Planned (Senior 1) · Planned (Senior 2) · Future · Done · Dropped", "",
          "> Statuses marked *Reported in prototype* come from the Feasibility Study and the MANSAK Description (September 2026), not from a check of the code. Verify them (OQ-06) and change to **Done** when confirmed.", ""]
    cnt = defaultdict(int)
    for f in C.FR: cnt[status_of(f)] += 1
    L += ["## Summary", "", "| Status | Functional requirements |", "|---|---|"] + [f"| {k} | {v} |" for k, v in sorted(cnt.items(), key=lambda x: -x[1])] + [f"| **Total** | **{len(C.FR)}** |", ""]
    L += ["## Epics and requirements", "", "Each epic is a component of the system (C1 to C9).", ""]
    for c in C.COMPONENTS:
        rows = [f for f in C.FR if f[6] == c[0]]
        if not rows: continue
        L += [f"### {c[0]} · {c[1]}", "", f"_{c[2]}_", "", "| ID | Requirement | Priority | Phase | Status | Owner | Use cases |", "|---|---|---|---|---|---|---|"]
        for f in rows:
            L.append(f"| {f[0]} | {SHORT[f[0]]} | {C.PRI[f[3]]} | {C.PHASE[f[4]]} | {status_of(f)} | TBD | {', '.join(FR2UC[f[0]][:4]) + (' +' if len(FR2UC[f[0]])>4 else '')} |")
        L.append("")
    L += ["## Non-functional requirements", "", "| ID | Category | Priority | Verify | Status | Owner |", "|---|---|---|---|---|---|"]
    for n in C.NFR:
        st = "Reported in prototype" if n[0] in ("NFR-01", "NFR-03", "NFR-13") else "Planned"
        L.append(f"| {n[0]} | {n[1]} | {C.PRI[n[4]]} | {C.VER[n[5]]} | {st} | TBD |")
    L += ["", "## Use cases", "", "| ID | Use case | Phase | Primary actor | Status |", "|---|---|---|---|---|"]
    for u in C.UC:
        L.append(f"| {u['id']} | {u['name']} | {C.PHASE[u['phase']]} | {ACT[u['pri']][1]} | {'Reported in prototype' if u['id'] in ('UC-04','UC-05','UC-06','UC-07','UC-08','UC-09','UC-10') else ('Future' if u['phase']=='F' else 'Planned')} |")
    L += ["", "## Documentation and project tasks", "",
          "- [x] DOC-01 Personas v1.0 (7 users, 3 simulated pilgrim profiles)",
          "- [x] DOC-02 Use cases v1.0 (16 use cases, diagram, matrix)",
          "- [x] DOC-03 Functional requirements v1.0 (60)",
          "- [x] DOC-04 Non-functional requirements v1.0 (20)",
          "- [x] DOC-05 Stakeholders, user stories, constraints and traceability v1.0",
          "- [x] DOC-06 Master pack combining all documents and the feasibility study",
          "- [ ] DOC-07 Update chapter 3 of the report (`mansak-senior1-report`) to the IDs in this pack; it still lists FR1 to FR11 and NFR1 to NFR8",
          "- [ ] DOC-08 Draw the UML diagrams for the report (use case, activity, sequence) from Section 3",
          "- [ ] DOC-09 Write acceptance test scenarios for every Must requirement",
          "- [ ] DOC-10 Validate the personas with the stakeholder interviews and update them",
          "- [ ] DOC-11 Review this pack with the supervisors and record their decisions (OQ-01 first)",
          "- [ ] DOC-12 Verify the prototype statuses against the code (OQ-06)", ""]
    L += ["## Open questions", "", "| ID | Question | Who | Priority | Answer |", "|---|---|---|---|---|"]
    for q in C.OPEN_QUESTIONS: L.append(f"| {q[0]} | {q[1]} | {q[2]} | {q[3]} | |")
    L += ["", "## Decisions", "", "| ID | Date | Decision | Source |", "|---|---|---|---|"]
    for d in C.DECISIONS: L.append(f"| {d[0]} | {d[1]} | {d[2]} | {d[3]} |")
    L += ["", "## Change log", "", "| Date | Change | By |", "|---|---|---|", f"| 2026-11-07 | Version 1.0 created: requirements pack and backlog | Osama Abutaha |", ""]
    return "\n".join(L)

def readme_md():
    rows = "\n".join(f"| `{f}` | {d} |" for f, d in FOLDER_DESC)
    return f"""# MANSAK documents (DOCS)

Requirements and feasibility documents for **{M['title']}**.

Team: {', '.join(f'{n} ({i})' for n, i in M['students'])}
Supervisor: {M['supervisor']} · Co-supervisor: {M['cosupervisor']}
{M['univ']}, {M['college']}, {M['dept']} · Version {M['version']} · {M['date']}

## Start here

Open `00 Master Document/MANSAK_Requirements_and_Feasibility_Pack_v1.0.pdf`. It contains everything, with a table of contents and PDF bookmarks.

## Folder map

| Folder | What is inside |
|---|---|
{rows}

## Keeping it up to date

Work from `10 Backlog/MANSAK_Backlog.md`. For changes to requirement text, edit `99 Source/content.py`, run `build.py` (instructions in `99 Source/README.md`) and replace the PDFs.
"""

if __name__ == "__main__":
    main()

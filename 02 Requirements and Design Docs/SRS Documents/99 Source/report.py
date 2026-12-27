# -*- coding: utf-8 -*-
import sys, html
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import build as B
from pypdf import PdfReader
from playwright.sync_api import sync_playwright

OUT = Path(sys.argv[1])
INK, GOLD, GOLD_D = B.INK, B.GOLD, B.GOLD_D
CSS = f"""
@page {{ size: A4; margin: 10mm 0 16mm 0 }} @page :first {{ margin-top: 0 }} * {{ box-sizing: border-box }} html {{ -webkit-print-color-adjust: exact; print-color-adjust: exact }}
body {{ font-family: 'Inter','DejaVu Sans',sans-serif; color: {INK}; font-size: 7.9pt; line-height: 1.33; margin: 0; padding: 0 11mm }}
.band {{ background: {INK}; color: #f2efe9; padding: 4.5mm 0 4mm; display: flex; align-items: center; gap: 6mm; border-bottom: 1.8mm solid {GOLD}; margin: 0 -11mm 3.5mm; padding-left: 11mm; padding-right: 11mm }}
.band img.m {{ height: 15mm }} .band .t {{ flex: 1 }}
.band .k {{ font-size: 6.8pt; letter-spacing: 2px; text-transform: uppercase; color: {GOLD}; font-weight: 600 }}
.band h1 {{ font-size: 15pt; line-height: 1.12; margin: .8mm 0 .8mm; font-weight: 700; color: #fff }}
.band .s {{ font-size: 7.6pt; color: #cfc9bd }}
.badge {{ background: #fff; border-radius: 2mm; padding: 1.4mm 2.2mm }} .badge img {{ height: 12mm; display: block }}
h2 {{ font-size: 9.6pt; margin: 2.4mm 0 1.1mm; padding-bottom: 0.9mm; border-bottom: 0.4mm solid {GOLD} }}
p {{ margin: 0 0 1.6mm }} ul {{ margin: 0 0 1.4mm 4mm; padding: 0 }} li {{ margin-bottom: .5mm }}
table {{ width: 100%; border-collapse: collapse; margin: 1mm 0 2mm; font-size: 7.1pt; line-height: 1.25 }}
th {{ background: {INK}; color: #f2efe9; text-align: left; padding: 1.2mm 1.6mm; font-size: 7pt; font-weight: 600 }}
td {{ padding: 0.8mm 1.5mm; border-bottom: 0.2mm solid #e1dacb; vertical-align: top }}
tbody tr:nth-child(even) td {{ background: #f7f4ed }} tr {{ break-inside: avoid }}
td.n {{ font-weight: 700; color: {GOLD_D}; width: 4mm }} td.l {{ font-weight: 700 }}
.sum {{ background: #f7f1e4; border-left: 1.2mm solid {GOLD}; padding: 2mm 3mm; margin: 0 0 1.5mm; font-size: 7.8pt }}
.chain {{ display: flex; gap: 0; margin: 1.5mm 0 2mm }}
.chain div {{ flex: 1; background: {INK}; color: #fff; font-size: 6.9pt; padding: 1.4mm 1.6mm; text-align: center; clip-path: polygon(0 0, 92% 0, 100% 50%, 92% 100%, 0 100%, 8% 50%); line-height: 1.2; margin-right: -1mm }}
.chain div:nth-child(even) {{ background: #3a3d3b }} .chain div b {{ color: {GOLD}; display: block; font-size: 6.6pt }}
.two {{ display: flex; gap: 4mm }} .two > div {{ flex: 1 }}
.box {{ border: 0.3mm solid #ddd6c8; border-radius: 1.6mm; padding: 1.8mm 2.4mm }} .box b {{ color: {GOLD_D} }}
.src {{ font-size: 6.2pt; color: #55595a; line-height: 1.3 }}
.pb {{ break-before: page }}
"""

def row(n, el, lead, sup, ev, var):
    return f"<tr><td class='n'>{n}</td><td><b>{el}</b><br>{var}</td><td class='l'>{lead}</td><td>{sup}</td><td>{ev}</td></tr>"

rows = [
 row(1, "Governance and approval", "Central Hajj Committee (chair: Emir of Makkah)", "Permanent Hajj and Umrah Committee; Ministry of Hajj and Umrah as secretariat and coordinator; all agencies",
     "Committees review operational plans, entry-point security and project progress before each season.",
     "Approves the single plan; sets agency mandates and the readiness gates."),
 row(2, "Pilgrim numbers, permits and access control", "Ministry of Hajj and Umrah (registration, Nusuk, licensing)", "Ministry of Interior (checkpoints, enforcement)",
     "Permit-only entry to Makkah from 13 Apr 2026; 3.4 M+ Nusuk card scans at checkpoints.",
     "Fixes how many pilgrims arrive, from where, and when; this is the demand every other element must carry."),
 row(3, "Accommodation and service packages", "Ministry of Hajj and Umrah (licenses and audits providers)", "Licensed Hajj companies and service providers; Hajj affairs offices of the sending countries",
     "24 companies approved for foreign pilgrims and 189 hospitality centres (2026); 80,000+ inspection tours.",
     "Defines camp placement, group composition and each group's programme, the input to the schedule."),
 row(4, "Crowd management and movement schedule (Tafweej)", "Ministry of Hajj and Umrah (Tafweej plans)", "Hajj companies (programmes); group leaders (field execution); Ministry of Interior and relevant authorities",
     "30,000+ personnel trained; 600+ crowd-management officers and 5,000 group leaders; joint drills.",
     "Time slots per group for each ritual move, routes and Jamarat access; keeps density within site capacity."),
 row(5, "Transport and holy-sites mobility", "Transport General Authority (road fleet)", "Ministry of Hajj and Umrah (movement timing); holy-sites metro operator; Ministry of Interior (traffic control)",
     "33,000+ buses and 5,000 taxis; metro access to Jamarat in the plan.",
     "Fleet size per corridor, dispatch times, loading points, metro versus bus split."),
 row(6, "Security and public order", "Ministry of Interior", "Ministry of Defence: land forces (crowd management, hazard detection), air force (airspace), navy (seaports)",
     "Entry-point checks and penalties up to SR 100,000; military, civilian, medical and technical staff deployed.",
     "Gate control, police and marshal posts, incident handling; sets when a flow is stopped or diverted."),
 row(7, "Health and emergency medical care", "Ministry of Health", "Ministry of Defence medical services; Saudi Red Crescent (ambulance, first response); Saudi Food and Drug Authority (food, drugs, devices)",
     "121,626+ health services; 41 military medical sites, 1,100+ beds, 2,160+ staff, 4 air ambulances; 187 t of medical supplies cleared.",
     "Hospital and ambulance placement, response times, vaccination, heat and dehydration care."),
 row(8, "Holy-sites infrastructure", "Royal Commission for Makkah City and Holy Sites (Kidana as executive arm)", "Ministry of Municipal and Rural Affairs; Civil Defense (fire safety)",
     "Mina upgrade: 188 residential zones, 565 tents, 339,000 m of networks; old fire and cooling networks replaced.",
     "Camp capacity, walkways, water, cooling and fire systems: the physical limits the plan must respect."),
 row(9, "Workforce, welfare and inclusion", "Ministry of Human Resources and Social Development", "Hajj companies; volunteers and charities",
     "Seasonal workers hired via Ajeer; Anwart support for elderly and people with disabilities; childcare centres.",
     "Staff supply, labour inspection and special-needs support that keep the services running."),
 row(10, "Command, monitoring and drills", "Ministry of Hajj and Umrah (digital readiness dashboard, operations centre)", "All agencies in the joint operations room; Hajj Media Operations Center",
     "Daily readiness updates; joint drills before the season; live feeds from field inspectors.",
     "One shared picture, escalation rules and after-action review that feeds the next year's plan."),
]

page1 = f"""
<div class='band'><img class='m' src='{B.uri("mansak_mark.png")}'><div class='t'><div class='k'>MANSAK · Domain report · 10 November 2026</div>
<h1>Hajj Operational Plan: Core Elements and Owners</h1><div class='s'>Prepared for the MANSAK team, Effat University · Supervisor: Dr. Naila Marir · Co-supervisor: Dr. Narjisse Kabbaj</div></div>
<div class='badge'><img src='{B.uri("effat.png")}'></div></div>

<div class='sum'><b>Summary.</b> The Hajj operational plan is not one document. It is a set of ten linked plans, each owned by a different authority, that must agree on one number of pilgrims, one schedule and one set of site capacities. Governance sits with the Central Hajj Committee; the <b>Ministry of Hajj and Umrah</b> coordinates pilgrim services and owns the crowd schedule (Tafweej); the <b>Ministry of Interior</b> owns security and access; the <b>Transport General Authority</b> and the <b>Ministry of Health</b> own fleet and care. Failures tend to occur at the hand-offs between owners, the part hardest to test before the season.</div>

<h2>1. How the plan flows: from demand to response</h2>
<div class='chain'><div><b>1</b>Permits and numbers</div><div><b>2</b>Accommodation and groups</div><div><b>3</b>Tafweej time slots</div><div><b>4</b>Buses and metro</div><div><b>5</b>Site and Jamarat capacity</div><div><b>6</b>Security and gates</div><div><b>7</b>Medical response</div></div>
<p class='src' style='margin-bottom:0'>Each stage consumes the output of the one before: a change in permits or a group's time slot changes bus demand, site density and medical load.</p>

<h2>2. The ten elements and their owners</h2>
<table><thead><tr><th>#</th><th style='width:31%'>Element and what it decides</th><th style='width:17%'>Lead owner</th><th style='width:21%'>Supporting bodies</th><th>Public evidence (2026 season)</th></tr></thead><tbody>
{''.join(rows)}
</tbody></table>
<p class='src'>Ownership shown is taken from official statements and press reporting. The internal responsibility matrix (who signs what) is not published; confirm it with the Ministry during customer interviews.</p>
"""

page2 = f"""
<h2 style='margin-top:0'>3. Where the plan is decided: five decision variables</h2>
<table><thead><tr><th style='width:18%'>Variable</th><th style='width:30%'>What is chosen</th><th style='width:22%'>Decided by</th><th>Why it matters for risk</th></tr></thead><tbody>
<tr><td class='l'>Arrivals and numbers</td><td>Quota per country, permit rules, arrival waves</td><td>Ministry of Hajj and Umrah; Ministry of Interior enforces</td><td>Sets the peak load; extra unpermitted pilgrims break every downstream capacity.</td></tr>
<tr><td class='l'>Time windows</td><td>Departure slot per group for each ritual move; Jamarat times</td><td>Ministry of Hajj and Umrah (Tafweej), executed by companies and group leaders</td><td>Spreads demand across the day; slot clustering and late departures create the density peaks.</td></tr>
<tr><td class='l'>Routes and modes</td><td>Walking routes, bus corridors, metro versus road, loading points</td><td>Transport General Authority with Interior and the Ministry</td><td>Mode capacity and queue length decide waiting time in the heat.</td></tr>
<tr><td class='l'>Site capacity</td><td>Camp areas, walkways, Jamarat flow, water and cooling</td><td>Royal Commission for Makkah City and Holy Sites</td><td>Fixed physical limit; density above it is the main crush hazard.</td></tr>
<tr><td class='l'>Resource placement</td><td>Police, marshals, ambulances, hospitals, field teams, with contingency triggers</td><td>Interior, Health, Defence medical, Red Crescent</td><td>Determines response time when an incident, heat event or group separation occurs.</td></tr>
</tbody></table>

<h2>4. Critical interfaces between owners</h2>
<div class='two'>
<div class='box'><b>Hand-offs that fail most easily</b>
<ul><li><b>Schedule to transport:</b> a Tafweej slot is useless if the bus fleet cannot reach the loading point in time.</li>
<li><b>Transport to Jamarat capacity:</b> arrivals bunch when buses and metro release pilgrims together.</li>
<li><b>Security to schedule:</b> a gate closure or diversion changes every group's timing downstream.</li>
<li><b>Field to command:</b> group leaders and officers see problems first; the operations room needs the same picture within minutes.</li>
<li><b>Heat to health:</b> exposure builds during waiting; care must be placed where queues form, not where they are planned.</li></ul></div>
<div class='box'><b>Planning cycle (as reported)</b>
<ul><li><b>After the season:</b> review of incidents and results; preparations for the next season start immediately.</li>
<li><b>Months before:</b> committees review plans; companies are licensed and contracts signed; infrastructure is upgraded.</li>
<li><b>Weeks before:</b> Tafweej schedules finalised; staff trained; joint drills held; supply and food inspections.</li>
<li><b>During:</b> operations room, live monitoring, field inspections, escalation.</li>
<li><b>Limit today:</b> drills test procedures on a small scale; the whole plan under crowd, heat and failure conditions is not rehearsed end to end.</li></ul></div>
</div>

<h2>5. Where MANSAK fits</h2>
<table><thead><tr><th style='width:26%'>Plan element (from section 2)</th><th style='width:30%'>What MANSAK tests</th><th>Owner who would use the result</th></tr></thead><tbody>
<tr><td class='l'>3 Accommodation and groups</td><td>Group and pilgrim populations built from these inputs</td><td>Ministry of Hajj and Umrah</td></tr>
<tr><td class='l'>4 Tafweej schedule</td><td>Density, waiting and rejoining behaviour for a given schedule; side-by-side plan versions</td><td>Ministry of Hajj and Umrah (Tafweej Unit): main customer</td></tr>
<tr><td class='l'>5 Transport</td><td>Bus queues, fleet per corridor, bunching at transfers</td><td>Transport General Authority</td></tr>
<tr><td class='l'>6 Security</td><td>Effect of gate closures and police and marshal placement</td><td>Ministry of Interior</td></tr>
<tr><td class='l'>7 Health</td><td>Heat, dehydration and exhaustion hot spots; ambulance reach</td><td>Ministry of Health and Red Crescent</td></tr>
<tr><td class='l'>10 Command</td><td>Six-part report and comparison table that all owners read from the same run</td><td>Joint operations room</td></tr>
</tbody></table>
<p>MANSAK does not replace any owner. It gives them one shared rehearsal of the interfaces in section 4, so the plan is tested as a whole before the season rather than part by part.</p>

<h2>6. Recommended next steps for the project</h2>
<ul><li>Validate the ownership map in section 2 in the stakeholder interviews and record who signs each element (open question OQ-05 and the requirements pack).</li>
<li>Use the five decision variables in section 3 as the editable plan inputs in the prototype (requirements FR-01, FR-55).</li>
<li>Ask the Ministry which interface in section 4 caused most problems in past seasons, and build the first demo scenario around it.</li></ul>

<h2>Sources</h2>
<p class='src'>Arab News: <i>Saudi Arabia steps up with operational plan to enhance pilgrims' services during Hajj</i> (arabnews.com/node/2644294); <i>Saudi authorities finalize Hajj logistics, safety, transport plans</i> (arabnews.com/node/2643031); Gulf News: <i>Saudi Arabia rolls out operational plan to support pilgrim safety during 2026 Hajj season</i>; Ministry of Hajj and Umrah (haj.gov.sa): <i>Completes Preparations for Crowd Management Plans in the Holy Sites</i> (22 May 2026), <i>Emphasizes Importance of Adhering to Tafweej Plans</i>, <i>Over 3.4 Million Nusuk Card Scans and 80,000 Inspection Tours</i>; Hajj Reporters: <i>Saudi Permanent Hajj and Umrah Committee reviews Hajj operational plans</i>; <i>Hajj 2026: Saudi Hajj Ministry approves 24 companies, activates 189 hospitality centers</i>; Asharq Al-Awsat: <i>Saudi Arabia: High-Level Readiness for Hajj Season</i>. The roles of Civil Defense, Saudi Red Crescent, the municipal authority and the holy-sites metro operator follow their public mandates and are not tied to a figure above. Figures are as reported by these sources and were not independently verified.</p>
"""

doc = f"<!doctype html><html><head><meta charset='utf-8'><title>Hajj Operational Plan</title><style>{CSS}</style></head><body>{page1}<div class='pb'></div>{page2}</body></html>"
f = B.TMP / "hajj_report.html"; f.write_text(doc, encoding="utf-8")
raw = B.TMP / "hajj_report_raw.pdf"
with sync_playwright() as pw:
    br = pw.chromium.launch(); pg = br.new_page(); pg.goto(f.as_uri()); pg.wait_for_timeout(300)
    pg.pdf(path=str(raw), format="A4", print_background=True, prefer_css_page_size=True)
    br.close()
n = len(PdfReader(str(raw)).pages); print("pages", n)
B.stamp(raw, OUT, "MANSAK · Hajj Operational Plan: Core Elements and Owners", start=1, total=n)

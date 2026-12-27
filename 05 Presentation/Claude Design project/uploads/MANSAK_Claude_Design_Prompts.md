# Prompt 1 · Design the MANSAK presentation in Claude Design

```
Design a 16:9 presentation for our Senior Project 1 proposal defence at Effat College of Engineering.

PROJECT
MANSAK (منسك). A cognitive digital twin for rehearsing and improving Hajj operational plans.
Course CS 4176 Senior Project 1, Fall 2026, Effat College of Engineering.
Team. Osama Raed Abutaha and Ahmad Baabod. Supervisors. Dr. Naila Marir and Dr. Narjisse Kabbaj.

STYLE. EXPLAIN IT LIKE THE BEST DEEP LEARNING EXPLAINERS
Explain the system the way great deep learning explainers explain a neural network.
- Show the idea as a picture first. Text only labels the picture.
- Show data flowing through the system step by step, left to right or bottom to top, with arrows and numbered steps.
- Each slide builds one idea on top of the previous slide, so a non-expert can follow the whole pipeline.
- Use one recurring visual language. Same icons, same colours and same shapes for the same things on every slide.
  Pilgrims = cyan dots. Buses = blue. Staff = violet. Risk = red to amber. Planner and decisions = gold.
- Show the inside of the AI decision as a small, readable diagram. Inputs → danger score → trigger → AI or rules → action and reason.
- Prefer diagrams, icons, charts, timelines and big numbers over bullet points.
- Dark navy background, gold and cyan accents, clean sans-serif font, Arabic name in a matching Arabic font.

HARD RULES FROM OUR SUPERVISOR (do not break any)
- 10 to 12 main slides for a 10-minute talk, then backup slides after the conclusion.
- One message per slide. The title is a full sentence that states the idea, not a topic word.
- At most about 6 short lines of text per slide. No paragraphs.
- Body text at least 20 pt. Titles at least 28 pt. Every figure readable from the back of the room.
- No agenda slide. Do not end with "Thank you" only.
- No dashes and no colons inside running sentences on the slides.
- Cite every statistic on the slide where it appears, with a short reference line at the bottom.
- Clearly label anything simulated or planned. Separate done, prototype and planned work.
- Show the Gantt chart in simple form. Put the full Gantt in a backup slide.
- Formal language. No words like amazing, perfect or best.
- Add a slide number on every slide (for example 3 / 12, and B1, B2 for backups).
- Use exactly the names and numbers below. Do not invent any number, result or reference.

SLIDES (time budget in brackets)

1. Title and team (0.5 min)
   Title, Arabic name, one-line description, team, supervisors, course, semester, Effat College of Engineering. Our logo as the hero visual.

2. Problem and motivation (1 min)
   Title idea. Hajj plans meet reality on the day, when one delay can already cascade.
   Big number. 1,707,301 pilgrims in 1447H (2026) [GASTAT Hajj report 1447H].
   Visual. A simple map of Makkah, Mina camps, Mina bus stop, Jamarat gates, Arafat and Muzdalifah. One late bus turns the routes from cyan to red, one site after another. Label it "Illustration, not measured data".
   Short evidence. Mina crush in 2015 [Memish et al., The Lancet, 2019] and extreme heat in 2024 [Zittis et al., npj Natural Hazards, 2025].

3. Existing solutions and the gap (1 min)
   Title idea. Each part exists, but no reviewed work joins them for the whole Hajj plan.
   Visual comparison table with coloured dots (full, half, empty).
   Columns. Whole Hajj timetable · Buses and field staff · Pilgrim health state · Language-model decisions · Plan improvement.
   Rows.
   Owaidah et al. 2023 · half, half, empty, empty, half
   Yaagoubi et al. 2023 · half, empty, empty, empty, half
   PTV Viswalk · empty, half, empty, empty, half
   VitalTwin 2026 · empty, empty, full, empty, empty
   GATSim 2026 · empty, half, empty, full, empty
   MANSAK (planned) · full in all five, highlighted in gold
   Small note. The full gap table in the report covers 23 works from 1995 to 2026.

4. Proposed solution and objectives (1 min)
   Title idea. MANSAK rehearses the whole plan and retests every revision on the same pilgrims.
   Hero visual. A closed loop of 7 numbered steps, drawn like a training loop.
   1 Plan in (plan, scenario, seed) → 2 Simulate (pilgrims, buses, staff live the full timetable) → 3 Detect risks and issues → 4 Explain (report with causes) → 5 Improve (planner or automatic search) → 6 Retest on the same pilgrims and seed → 7 What-if hazards → back to 1.
   Side. Nine objectives as four icon chips. O1 to O2 requirements and architecture (done). O3 to O5 agents, hybrid AI, full timetable. O6 to O8 explained risks, better plans, what-if tests. O9 agreement with published Hajj data.

5. Market, business model and SDGs (1 min)
   Title idea. A planning tool for the government teams that schedule Hajj movement.
   Value proposition in large text. Rehearse the whole plan before the season, with evidence.
   Three icon tiles. Users (assumed) Tafweej planners and coordinators · Alternatives Nusuk Masar and PTV Viswalk · Revenue none now, a pilot or licence only after validation.
   Two SDG tiles in official colours. SDG 3 target 3.d early warning of health risks. SDG 11 target 11.5 fewer deaths from disasters.
   Full Business Model Canvas goes to backup.

6. Methodology and evaluation plan (1 min)
   Title idea. We build in increments and accept a plan only when every check passes.
   Visual. Three-phase arrow timeline. Research and design Nov to Dec 2026 (done) → Eight build increments Jan to May 2027 → Experiments and report May to Jun 2027.
   Data status chips. GASTAT 1447H statistics (have) · OpenStreetMap holy sites (have) · Published heat and transport data (stage 3) · Ministry schedules and counts (to request, not required).
   Acceptance gate as four check boxes. Bus waiting lower than baseline · Peak severity not higher · Ritual completion at least 90% · Over 10 or more seeds with 95% CI.
   Small note. Synthetic pilgrims only, no personal data. Agreement with Hajj data measured by MAPE.

7. Users and key requirements (1 min)
   Title idea. Seven actors share one plan, and each requirement has a test.
   Visual. Seven person icons in a row with a role word under each. Operations Planner (primary) · Decision-maker · Transport Coordinator · Security Commander · Medical Coordinator · Administrator · Pilgrim (future).
   Three big numbers. 62 functional requirements · 20 non-functional requirements · 16 use cases.
   Two measurable NFR examples. SUS score at least 68 · runs reproducible with the same seed.

8. System design and architecture (1.5 min, may be 2 slides)
   Title idea. Nine components in four layers, with equations for every number.
   Visual. Four stacked layers with data flowing upward.
   Data and platform. C1 World and plan · C9 Platform and graph adapter.
   Simulation. C5 Engine and hazards · C2 Agents · C3 Pilgrim cognition · C4 Physics models.
   Application. C6 Risk detection and analysis · C8 Plan improvement.
   Presentation. C7 Dashboard.
   External services on the right, dashed. S-01 AI language model · S-02 Map and statistics · S-03 Official data (future) · S-04 Knowledge graph (Zep).
   Key decision callout. Equations compute every number, the AI only chooses among feasible actions, rules take over if it fails.
   Optional second design slide. The pilgrim decision explained like a network diagram. Inputs (heat, water, crowd, fatigue, group distance) → danger score 0 to 100 with named risks → trigger check (ritual window, hazard, band change, lost group) → AI with feasible actions, guarded, or rule fallback → action and reason → memory. Label weights as illustrative.
   Optional third design slide. A small knowledge graph answering "Why was Gate 2 overcrowded?" with the path Issue CAUSED_BY Gate 2 and Heat, and Groups G-04 and G-05 SCHEDULED_AT Gate 2 at 06:30.

9. Prototype walk-through (1 min)
   Title idea. The prototype runs one scenario from start to end.
   Leave a large 16:9 video placeholder for our demo video. Under it five small numbered steps. Create pilgrim agents → Set heat and a hazard → Watch the live map → See each risk and its cause → Read suggested improvements.
   Tags. Prototype · Synthetic pilgrims · Not calibrated.

10. Risks, Senior Project 2 plan and conclusion (1 min)
   Title idea. The main risks have fallbacks, and five milestones lead to June 2027.
   Three risk icons. Scale to 1,000,000 pilgrims (profile every step) · Invalid AI output (feasible-action guard and rule fallback) · Scarce validation data (combine published sources, request official data).
   Simple milestone line. MS1 Simulation core Feb 2027 (Osama) · MS2 Agents and AI Mar (Osama) · MS3 Risks and report Apr (Ahmad) · MS4 Search and validation May (Ahmad, both) · MS5 Evaluation and final report Jun (both).
   Closing sentence in large text. MANSAK will let planners rehearse and improve a Hajj plan before the season begins.

BACKUP SLIDES
B1 Four research questions. B2 Full Gantt chart. B3 Full Business Model Canvas with assumptions marked. B4 Seven models M1 to M7 (LLM decision policy, rule fallback, physical-state equations, danger score, analysis agent, surrogate model, NSGA-II plan search). B5 Requirement groups and traceability. B6 Twelve planned experiments P1 to P12. B7 References.

SPEAKER NOTES
Add short speaker notes to each main slide with the presenter name and the time budget.
```

# Prompt 2 · Review each slide

```
You are an academic examiner reviewing the Senior Project 1 proposal presentation of an undergraduate computer science capstone at Effat College of Engineering. The team presents for 10 minutes and answers questions for 5 minutes. This is a proposal stage, so do not expect implementation results, but flag any planned or simulated work shown as completed.

The team also asked for a visual, low-text deck that explains the system step by step, the way good deep learning explainers do. Judge that too.

Base every judgment on the slides and notes only. Give slide numbers. Do not redesign or rewrite the slides.

PART 1. CONTENT (rate Met, Partly met or Not met, with slide number and a short comment)
P1 Problem and motivation. Specific problem, who is affected, cited local evidence.
P2 Existing solutions and gap. Fair comparison table and a clear gap.
P3 Solution and objectives. What will be built, what is distinctive, verifiable objectives.
P4 Market and business value. Users and customers, competitors, value proposition, summarized canvas.
P5 Methodology and evaluation. Approach, data source and status, how each objective is measured.
P6 Users and requirements. Every user, key functional requirements, measurable non-functional requirements.
P7 System design. Readable architecture, explained components, at least one justified decision.
P8 Prototype evidence. One scenario from start to end, simulated parts labelled.
P9 SDG contribution. One or two SDG targets with a concrete link.
P10 Feasibility and plan. Main risks with mitigations and SP2 milestones.
P11 Honesty and consistency. Done, prototype and planned work separated. Names and numbers consistent with the report.
P12 Time feasibility. Fits in 10 minutes. Flag more than about 14 main slides or overloaded slides.

PART 2. SLIDE-BY-SLIDE VISUAL CHECK
Make one row per slide with these columns.
Slide · Message of the title in a few words · Main visual (diagram, chart, icon set, big number, none) · Lines of text · Body font at least 20 pt (Yes or No) · Explains a step or flow visually (Yes or No) · Problem found.
Flag every slide that has no visual, more than about 6 lines, a paragraph, a title that is only a topic word, or a diagram too small to read from the back of the room.

PART 3. DESIGN AND LANGUAGE (Yes or No, up to three examples each)
D1 Text density. D2 One message per slide. D3 Figures readable, labelled and relevant. D4 Formal tone, grammar and spelling (quote errors exactly). D5 Dashes or colons inside running sentences (list each). D6 Statistics and external figures cited on the slide. D7 Same colours and icons mean the same thing on every slide. D8 Slide numbers on every slide. D9 No agenda slide and the deck does not end with "Thank you" only.

PART 4. OVERALL
Choose one. Ready · Needs targeted revision · Needs major revision.
Then give exactly three ranked priority improvements, each with what is weak, why it matters, and what to add, cut or clarify.

PART 5. LIKELY EXAMINER QUESTIONS
List five likely questions on weak points, data access, feasibility, design decisions, the evaluation plan and the SDG link. Do not answer them.

PART 6. FEEDBACK PARAGRAPH
One paragraph of 80 to 120 words. Short sentences. No dashes or colons. Acknowledge what works, name the most important weakness, and state what to focus on before the presentation day.

Presentation to review
[ATTACH THE PDF OF THE SLIDES OR PASTE THE SLIDE TEXT HERE]
[OPTIONAL. PASTE THE SPEAKER NOTES HERE]
```

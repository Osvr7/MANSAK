# Prompt 1 · Design the MANSAK presentation in Claude Design (v2, restructured)

```
Design a 16:9 presentation for our Senior Project 1 defence at Effat College of Engineering.
The audience is computer science faculty. We are CS students specialising in AI, so the deck must be technical. Show models, equations, agent loops, data flow and software diagrams, not business talk.

PROJECT
Title on slide 1. MANSAK (منسك). A Multi-Agent Cognitive Digital Twin for Rehearsing Hajj Operational Plans.
Course CS 4176 Senior Project 1, Fall 2026, Effat College of Engineering.
Team. Osama Raed Abutaha and Ahmad Baabod. Supervisors. Dr. Naila Marir and Dr. Narjisse Kabbaj.

STYLE. EXPLAIN IT LIKE THE BEST DEEP LEARNING EXPLAINERS
- Picture first. Text only labels the picture.
- Data flows through the system step by step with arrows and numbered steps, like a forward pass through a network.
- Each slide builds on the previous one, so the audience can follow the whole pipeline.
- One visual language on every slide. Pilgrims = cyan dots. Buses = blue. Staff = violet. Risk = red to amber. Planner, AI decisions and MANSAK = gold.
- Diagrams, charts, timelines, tables with coloured dots and big numbers instead of bullet points.
- Dark navy background, gold and cyan accents, clean sans-serif font, Arabic name in a matching Arabic font.

NOTHING IS CLICKABLE
We cannot click during the talk. No buttons, links, tabs, hover states or menus.
All animation plays by itself when a slide appears (builds, fades, flowing dots, arrows that draw themselves). The presenter only advances to the next slide.

RULES FROM OUR SUPERVISOR
- One message per slide. Every content title is a full sentence that states the idea.
- At most about 6 short lines of text per slide. No paragraphs.
- Body text at least 20 pt. Titles at least 28 pt. Every figure readable from the back of the room.
- Do not end with "Thank you" only.
- No dashes and no colons inside running sentences on the slides.
- Cite every statistic on the slide where it appears, with a short source line at the bottom.
- Label anything simulated, illustrative or planned. Separate done, prototype and planned work.
- Formal language. No words like amazing, perfect or best.
- A slide number on every slide (for example 7 / 30, and B1, B2 for backups).
- Use exactly the names and numbers below. Do not invent any number, result, model or reference.

DECK STRUCTURE
The talk is about 10 minutes. Section dividers and the table of contents take only a few seconds each. The four layer slides are quick builds of about 20 seconds each.

SECTION DIVIDERS
Before each section, add a full-bleed divider slide with a large section number and name, for example "01 Introduction". Keep a small progress bar of the five sections on every content slide with the current section in gold.

--------------------------------------------------
1. TITLE (20 s)
   MANSAK · منسك
   A Multi-Agent Cognitive Digital Twin for Rehearsing Hajj Operational Plans
   Team, supervisors, course, semester, Effat College of Engineering. Our logo as the hero visual, surrounded by a faint swarm of cyan agent dots moving toward Arafat.

2. TABLE OF CONTENTS (10 s)
   Draw it as a route on the Hajj map with five numbered stops, not a bullet list.
   01 Introduction · 02 Market Study and Literature Review · 03 Proposed Solution and Architecture · 04 Software Design · 05 Prototype, Evaluation and Plan.

3. DIVIDER · 01 Introduction

4. Hajj is the largest annual gathering on Earth, held over a few days at the same few sites (45 s)
   Big numbers. 1,707,301 pilgrims in 1447H (2026) [GASTAT Hajj Statistics 1447H] · about 5 days · 5 sites.
   Visual. Map with Makkah, Mina, Arafat, Muzdalifah and the Jamarat, with arrows showing the whole crowd moving between them on fixed ritual days.
   One line. Hajj is the fifth pillar of Islam and a once-in-a-lifetime duty for every Muslim who is able to perform it.
   One line. Every pilgrim must be at the same place within the same time window, so the plan cannot simply spread people out.

5. Recent seasons show that heat and crowding turn small plan failures into risks to life (45 s)
   Timeline with three markers, each with an icon and one number.
   2015 · Mina crowd crush · 769 deaths [Memish et al., The Lancet, 2019].
   2024 · Extreme heat up to 51.8 °C · 1,301 deaths, 83% without permits [Saudi Ministry of Health via SPA, June 2024; Zittis et al., 2025].
   1447H (2026), last season · Temperatures forecast near 47 °C · 466 heat exhaustion cases treated by the Day of Arafat [Arab News, 27 May 2026] · Pilgrims told to stay in their Arafat camps from 10 AM to 4 PM [Ministry of Hajj and Umrah, 2026].
   Animated cascade under the timeline. One bus is late, a queue grows at the stop, density rises at a gate, waiting pilgrims heat up. Label "Illustration, not measured data".
   Problem statement in gold. Planners cannot rehearse a full Hajj plan, with real pilgrim behaviour and health, before the season.

6. The Ministry already manages movement with Tafweej plans, but a plan is only tested on the day itself (45 s)
   Left side. What exists today, as four icon tiles with numbers and sources.
   Tafweej crowd management plans for 1447H with more than 600 crowd management officers and 5,000 trained group leaders [Ministry of Hajj and Umrah, 2026].
   Nusuk card and digital systems, over 3.4 million card scans by 6 Dhu al-Hijjah [Ministry of Hajj and Umrah, 2026].
   Scheduled movement after Arafat, 60% of pilgrims spent the night in Muzdalifah and 40% moved in regulated groups [Arab News, 2026].
   Heat measures with more shade and water points [Saudi Ministry of Health, 2026].
   Right side. What is still missing, three short lines with red markers.
   No rehearsal of the whole multi-day plan before the season.
   No model of how each pilgrim's heat, fatigue and decisions react to the plan.
   No automatic search for a better plan with the same pilgrims.

7. Our goal is to let planners see the whole problem and fix it before the pilgrims arrive (30 s)
   Visual. Three gold circles that overlap. Safety · Sustainability · Impact on people's lives.
   Safety. Find heat and crowding risks in the plan, not on the day.
   Sustainability. A tool that can be reused every season as the climate gets hotter.
   Impact. Fewer pilgrims exposed to dangerous waiting, heat and density.
   Two SDG tiles in official colours. SDG 3 target 3.d early warning of health risks. SDG 11 target 11.5 fewer people affected by disasters.
   Small label. Intended outcomes, to be validated in Senior Project 2.

8. DIVIDER · 02 Market Study and Literature Review

9. Market study. Planning authorities have operational tools but no cognitive rehearsal tool (45 s)
   Visual comparison table with coloured dots (full, half, empty).
   Rows. Tafweej plans and Nusuk Masar (Ministry operations) · PTV Viswalk (commercial pedestrian simulation) · AnyLogic (general agent-based simulation) · ExtendSim (discrete event simulation) · MANSAK (planned, in gold).
   Columns. Whole Hajj timetable · Buses and staff · Pilgrim heat and fatigue · AI decisions · Automatic plan improvement.
   Three icon tiles under it. Customers. Ministry of Hajj and Umrah, with Interior, Transport and Health as partners (assumed) · Value. Rehearse and compare plans before the season · Revenue. None now, a pilot or licence only after validation.

10. Crowd models moved from physics to cognition, and LLM agents are the newest step (60 s)
   Visual. A horizontal timeline of model families. Each stop shows a tiny diagram of how the model works and its core idea.
   1995 Helbing and Molnár · Social force model. Draw the equation. m dv/dt = driving force + repulsion from people + repulsion from walls.
   2001 Burstedde et al. · Cellular automaton with floor fields. Draw a grid with arrows.
   2002 Hughes · Continuum model, the crowd as a thinking fluid. Draw a density field.
   2011 Moussaïd et al. · Cognitive heuristics. Draw a walker with a vision cone.
   2023 Park et al. · LLM generative agents with memory, reflection and planning, 25 agents. Draw a perceive, remember, plan loop.
   2025 Hwang and Kim · Hybrid kinodynamic model with 22 degrees of freedom per agent, applied to the Itaewon crush.
   Bottom arrow labelled "from forces to perception to language model reasoning".

11. Studies inside and outside Hajj use different models, and none combines all five parts (60 s)
   A technical comparison table, clean and readable, max 9 rows.
   Columns. Study · Domain · Model or AI technique · Agent type · Optimisation · Limitation.
   Owaidah et al. 2021 · Hajj, Tawaf and Sa'i · Discrete event simulation in ExtendSim · Passive entities · None · Single site.
   Owaidah et al. 2023 · Hajj transport · Discrete event simulation · Pilgrims as passive entities · Scenario comparison · No pilgrim state.
   Yaagoubi et al. 2023 · Hajj sites · GIS with agent-based model, 5 plans · Rule-based agents · Scenario comparison · No health or AI decisions.
   Trivedi et al. 2024 · Kumbh Mela, India · Agent-based model in AnyLogic · Rule-based agents · None · Not Hajj, no heat.
   Abdelghany et al. 2014 · Crowd evacuation · Genetic algorithm with microscopic simulation · Force-based · Genetic algorithm · One objective at a time.
   López-Carmona et al. 2024 · Events · Social force simulation optimisation · Force-based · Simulation optimisation · No cognition.
   Liu et al. 2026 GATSim · Urban transport · LLM agents · Generative agents · None · No crowd physics or health.
   Shaikh et al. 2026 VitalTwin · Health · Health digital twin · Individual physiology · None · No crowd or transport.
   Melnikov et al. 2018 · Physiology · Two-node thermoregulation model · Individual body · None · Not a crowd model.
   Highlight the MANSAK row at the bottom in gold. Hajj, whole timetable · Hybrid agent-based model with event-triggered LLM decisions · Cognitive agents with memory · NSGA-II multi-objective search · To be validated.
   Small note. Full table of 23 works from 1995 to 2026 is in the report.

12. The gap. No reviewed work joins pilgrim cognition, physiology, transport and plan search for the whole Hajj (45 s)
   Place directly after the literature review.
   Visual. Five puzzle pieces. Each piece is coloured by the studies that cover it. Whole Hajj timetable (Owaidah 2023, Yaagoubi 2023) · Buses and staff (Owaidah 2023, GATSim) · Pilgrim heat and fatigue (VitalTwin, Melnikov) · Language model decisions (Park 2023, GATSim) · Plan improvement (Abdelghany 2014, López-Carmona 2024).
   Animation. The pieces start apart, then MANSAK in gold appears in the centre and the pieces lock together.
   Three gap lines. G1 Pilgrims are passive entities in Hajj simulations. G2 LLM agents have not been placed inside a Hajj crowd and transport twin. G3 No closed loop that tests, explains and improves the same plan.

13. DIVIDER · 03 Proposed Solution and Architecture

14. MANSAK rehearses the whole plan and retests every revision on the same pilgrims (45 s)
   Hero visual. A closed loop of 7 numbered steps drawn like a training loop, with a cyan dot travelling around it.
   1 Plan in (plan, scenario, seed) → 2 Simulate (pilgrims, buses and staff live the full timetable) → 3 Detect risks → 4 Explain causes → 5 Improve (planner or NSGA-II search) → 6 Retest on the same pilgrims and seed → 7 What-if hazards → back to 1.
   Side chips for the nine objectives. O1 to O2 requirements and architecture (done) · O3 to O5 agents, hybrid AI, full timetable · O6 to O8 explained risks, better plans, what-if tests · O9 agreement with published Hajj data.

15. Framework. Equations compute every number and the language model only chooses between feasible actions (60 s)
   Draw the hybrid multi-agent framework as a neural-network style diagram, left to right.
   Inputs per pilgrim agent. Heat, water, crowd density, fatigue, group distance.
   Layer A. Physical state equations, including the two-node heat model (M3).
   Layer B. Danger score 0 to 100 with named risks (M4).
   Layer C. Event trigger. Ritual window, hazard, band change or lost group.
   Layer D. LLM decision policy with only feasible actions (M1), guarded, with rule fallback (M2).
   Output. Action and reason, written to the agent's memory.
   Above it, the plan level. Analysis agent (M5), surrogate model (M6) and NSGA-II plan search (M7).
   Label "weights and thresholds are illustrative".

16. System architecture. Nine components in four layers (60 s)
   The most attractive slide of the deck. A 3D-looking stack of four glass layers with data particles flowing upward and components glowing in turn.
   Layer 1 Data and platform. C1 World and plan · C9 Platform and graph adapter.
   Layer 2 Simulation. C5 Engine and hazards · C2 Agents · C3 Pilgrim cognition · C4 Physics models.
   Layer 3 Application. C6 Risk detection and analysis · C8 Plan improvement.
   Layer 4 Presentation. C7 Dashboard.
   External services on the right, dashed. S-01 AI language model · S-02 Map and statistics · S-03 Official data (future) · S-04 Knowledge graph (Zep).
   One callout. Rules take over if the language model fails, so every run completes.

17 to 20. ONE SLIDE PER LAYER (about 20 s each)
   Each slide reuses the architecture stack from slide 16. When the slide appears, the stack slides to the left, the current layer lifts out and enlarges on the right, and its components build in one after the other with arrows showing data in and out. No clicks.

   17. Layer 1 Data and platform turns maps, statistics and the plan into one world model.
       C1 World and plan. OpenStreetMap holy sites, GASTAT statistics, plan, scenario and seed.
       C9 Platform and graph adapter. Storage, run records and the link to the knowledge graph S-04.

   18. Layer 2 Simulation lets every pilgrim perceive, decide and act at each time step.
       C5 Engine steps time and injects hazards. C2 Agents are pilgrims, buses and staff. C3 Cognition runs the decision loop. C4 Physics computes heat, fatigue, density and movement.
       Animate one step. Perceive → update state → check trigger → decide → act.

   19. Layer 3 Application finds risks, explains their causes and searches for a better plan.
       C6 Risk detection and analysis builds the risk report with causes from the knowledge graph.
       C8 Plan improvement runs NSGA-II on bus waiting, peak severity and ritual completion.
       Small knowledge graph. "Why was Gate 2 overcrowded?" Issue CAUSED_BY Gate 2 and Heat. Groups G-04 and G-05 SCHEDULED_AT Gate 2 at 06:30.

   20. Layer 4 Presentation shows the run live and compares the plans side by side.
       C7 Dashboard. Live map, risk timeline, report, plan comparison. Arabic and English.

21. DIVIDER · 04 Software Design

22. Seven actors share one plan, and every requirement has a test (40 s)
   Seven person icons. Operations Planner (primary) · Decision-maker · Transport Coordinator · Security Commander · Medical Coordinator · Administrator · Pilgrim (future).
   Big numbers. 62 functional requirements · 20 non-functional requirements · 16 use cases.
   Two measurable NFR examples. SUS score at least 68 · runs reproducible with the same seed.

23. Use case and class diagrams show who uses the system and how the core objects relate (40 s)
   Two diagrams side by side, redrawn cleanly from our report figures. Use case diagram for the planner. Simplified class diagram with Plan, Scenario, Run, PilgrimAgent, BusAgent, StaffAgent, Hazard, RiskIssue and Report.
   [INSERT OUR REPORT FIGURES HERE]

24. The sequence diagram shows one pilgrim decision from trigger to logged reason (40 s)
   Lifelines. Engine · PilgrimAgent · Cognition · LLM service · Rule fallback · Memory.
   Highlight the alt block. LLM answer valid → use it. Invalid or timeout → rule fallback.
   Optional small DFD level 1 beside it.

25. DIVIDER · 05 Prototype, Evaluation and Plan

26. We accept a plan only when every check passes over many seeds (40 s)
   Three-phase arrow. Research and design Nov to Dec 2026 (done) → Eight build increments Jan to May 2027 → Experiments and report May to Jun 2027.
   Acceptance gate as four check boxes. Bus waiting lower than baseline · Peak severity not higher · Ritual completion at least 90% · 10 or more seeds with 95% confidence intervals.
   Data chips. GASTAT 1447H (have) · OpenStreetMap (have) · Published heat and transport data (stage 3) · Ministry schedules (to request, not required).
   Small note. Synthetic pilgrims only. Agreement with Hajj data measured by MAPE.

27. The prototype runs one scenario from start to end (60 s)
   A large 16:9 video frame for our demo video that starts by itself. Under it five numbered steps. Create pilgrim agents → Set heat and a hazard → Watch the live map → See each risk and its cause → Read suggested improvements.
   A large QR code in the corner that opens the prototype, with the caption "Scan to try the prototype". [INSERT PROTOTYPE URL FOR THE QR CODE]
   Tags. Prototype · Synthetic pilgrims · Not calibrated.

28. MANSAK in 30 seconds (30 s)
   Full-screen frame for our marketing video that starts by itself. [INSERT MARKETING VIDEO]
   Small caption only.

29. The main risks have fallbacks, and five milestones lead to June 2027 (45 s)
   Three risk icons. Scale to large crowds (profile every step) · Invalid AI output (feasible-action guard and rule fallback) · Scarce validation data (combine published sources, request official data).
   Simple milestone line. MS1 Simulation core Feb 2027 (Osama) · MS2 Agents and AI Mar (Osama) · MS3 Risks and report Apr (Ahmad) · MS4 Search and validation May (Ahmad, both) · MS5 Evaluation and final report Jun (both).

30. Conclusion (20 s)
   Closing sentence in large text. MANSAK will let planners rehearse and improve a Hajj plan before the pilgrims arrive.
   Three contribution chips. Cognitive pilgrim agents · Hybrid equations and LLM · Closed improvement loop.
   QR code again and "Questions are welcome".

BACKUP SLIDES
B1 Four research questions. B2 Full Gantt chart. B3 Full Business Model Canvas with assumptions marked. B4 Seven models M1 to M7 with their inputs and outputs. B5 Requirement groups and traceability. B6 Twelve planned experiments P1 to P12. B7 Full gap table of 23 works. B8 References.

SPEAKER NOTES
Short speaker notes on each content slide with the presenter name and the time budget.
```

# Prompt 2 · Review each slide

```
You are an academic examiner reviewing the Senior Project 1 defence presentation of an undergraduate computer science capstone (AI track) at Effat College of Engineering. The team presents for about 10 minutes and answers questions for 5 minutes. This is a proposal stage, so do not expect implementation results, but flag any planned or simulated work shown as completed.

The team asked for a technical, visual, low-text deck that explains the system step by step, the way good deep learning explainers do, with no clickable elements. Judge that too.

Base every judgment on the slides and notes only. Give slide numbers. Do not redesign or rewrite the slides.

PART 1. STRUCTURE (Yes or No, with slide numbers)
S1 The title names MANSAK as a multi-agent system.
S2 A table of contents follows the title, and a divider slide appears before the Introduction and before every long section.
S3 Order is Introduction → Market study → Literature review → Gap → Solution → Framework → Architecture → one slide per layer → Software design → Evaluation → Prototype with QR code → Marketing video → Risks and plan → Conclusion.
S4 The gap slide comes directly after the literature review.
S5 The sections are balanced. No section is much longer than its importance. Give the time per section.

PART 2. CONTENT (Met, Partly met or Not met, with slide number and a short comment)
P1 Motivation. Hajj presented as the largest event held in a few days at the same sites, its importance for Muslims, safety, sustainability and impact on lives.
P2 Problem evidence. Last season and earlier seasons cited with sources on the slide.
P3 Existing solution. What the Ministry of Hajj and Umrah does today and what is still missing.
P4 Market study. Customers, alternatives and value proposition.
P5 Literature review is technical. It compares the models and AI techniques used by different studies, including studies outside Hajj.
P6 Gap. Clear, specific and supported by the comparison.
P7 Solution and objectives. What will be built, what is distinctive, verifiable objectives.
P8 Framework and architecture. Layers and components readable, one decision justified, each layer explained on its own slide.
P9 Software design. Actors, requirement counts and at least two UML diagrams that are readable.
P10 Evaluation and plan. Acceptance criteria, data status, risks with mitigations and SP2 milestones.
P11 Prototype. Demo video, QR code to the prototype and simulated parts labelled. Marketing video present.
P12 Honesty and consistency. Done, prototype and planned work separated. Names and numbers consistent with the report.
P13 Technical depth. Suitable for a CS major in AI. Models, equations and agent loops shown, not only business points.

PART 3. SLIDE-BY-SLIDE VISUAL CHECK
One row per slide with these columns.
Slide · Message of the title in a few words · Main visual (diagram, chart, table, icon set, big number, video, none) · Lines of text · Body font at least 20 pt (Yes or No) · Animates by itself without clicks (Yes, No or Not needed) · Problem found.
Flag every slide that has no visual, more than about 6 lines, a paragraph, a title that is only a topic word on a content slide, a diagram too small to read from the back of the room, or anything that looks clickable.

PART 4. DESIGN AND LANGUAGE (Yes or No, up to three examples each)
D1 Text density. D2 One message per slide. D3 Figures readable, labelled and relevant. D4 Formal tone, grammar and spelling (quote errors exactly). D5 Dashes or colons inside running sentences (list each). D6 Statistics cited on the slide. D7 Same colours and icons mean the same thing on every slide. D8 Slide numbers on every slide. D9 Deck does not end with "Thank you" only. D10 Nothing is clickable.

PART 5. OVERALL
Choose one. Ready · Needs targeted revision · Needs major revision.
Then give exactly three ranked priority improvements, each with what is weak, why it matters, and what to add, cut or clarify.

PART 6. LIKELY EXAMINER QUESTIONS
List five likely technical questions on the models, the LLM decision guard, scalability, validation data and the evaluation plan. Do not answer them.

PART 7. FEEDBACK PARAGRAPH
One paragraph of 80 to 120 words. Short sentences. No dashes or colons. Acknowledge what works, name the most important weakness, and state what to focus on before the presentation day.

Presentation to review
[ATTACH THE PDF OF THE SLIDES OR PASTE THE SLIDE TEXT HERE]
[OPTIONAL. PASTE THE SPEAKER NOTES HERE]
```

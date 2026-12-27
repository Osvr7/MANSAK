# MANSAK Explainer Videos — Production Notes

Both English videos are fully rendered (1920×1080, 30 fps, H.264 MP4, AAC audio) with English voice-over, large burnt-in English captions and on-screen English labels, so they can be followed with the sound off. A separate .srt file is included.

**Accuracy notes.** All scenario visuals and comparison bars come from an illustrative simulation and are labelled “محاكاة افتراضية توضيحية / Simulated what-if” — they are not measured results. The only real-world figure shown is the 1,707,301 pilgrims of Hajj 1447H (GASTAT). The “Knowledge Graph” is MANSAK’s world model (pilgrims, groups, camps, routes, gates, schedules, capacities, buses, environment) shown as typed entities and relations; the “AI Planning Orchestrator” is MANSAK’s planning and analysis agent. MANSAK is presented as decision support only.

## Video 1 — Overview (1:02.4)

### 0:00.0–0:16.4 · التحدي · The challenge

**Visuals:** Aerial 3D view of the virtual Mina valley at night: tent field, three walkways to the Jamarat facility, buses on the Arafat corridor, thousands of glowing agents. Overlays appear in turn: capacity gauges on the routes, overlapping-schedule clocks, then a red pulse at a gate (one disruption).

**Narration / captions:**

- `0:02.0` In just a few days,
- `0:03.4` more than 1.7 million pilgrims move between the holy sites.
- `0:08.9` Limited route capacity,
- `0:10.4` overlapping schedules —
- `0:11.9` and a single disruption can change everything.
- `0:16.4` MANSAK is a cognitive digital twin.

### 0:16.4–0:25.8 · تقديم منسك · Introducing MANSAK

**Visuals:** The operational plan table (groups, departure times, routes, gates) dissolves row by row into data streams that build a wireframe digital twin of the valley with a scan line; title "منسك — توأم رقمي معرفي".

**Narration / captions:**

- `0:18.8` It turns the Hajj operational plan into a living virtual world,
- `0:23.1` tested before the season.

### 0:25.8–0:45.0 · كيف يعمل · How it works

**Visuals:** Close-up of three different cognitive agents (tired elderly pilgrim who decides to rest, a pilgrim losing hydration who heads to water, a group moving together) with live state cards; the Knowledge Graph rises with typed nodes and labelled relations; then the triad Agents → Knowledge Graph → AI Planning Orchestrator with flowing data.

**Narration / captions:**

- `0:25.8` Every pilgrim is an intelligent agent:
- `0:28.4` it gets tired, gets thirsty, remembers,
- `0:31.0` and decides for itself.
- `0:33.3` A knowledge graph links each pilgrim to its group,
- `0:36.4` camp, route and schedule.
- `0:38.7` And the AI Planning Orchestrator watches it all,
- `0:41.6` to catch problems before they happen.

### 0:45.0–0:54.8 · الأثر · Impact

**Visuals:** Jamarat approach: overlapping time windows build queues and red density heat; a bottleneck alert names its cause; split screen original vs improved plan on the same pilgrims; comparison bars. Badge: simulated, illustrative.

**Narration / captions:**

- `0:45.0` It tests an alternative plan on the same pilgrims,
- `0:48.3` compares the results,
- `0:49.6` and helps decision-makers reach a safer plan.

### 0:54.8–1:02.4 · الختام · Closing

**Visuals:** MANSAK emblem and wordmark, tagline in Arabic and English, team credit.

**Narration / captions:**

- `0:54.8` MANSAK. Simulating today,
- `0:56.8` for a safer Hajj tomorrow.

## Video 2 — Technical explainer (3:06.8)

### 0:00.0–0:30.5 · فهم المشكلة · The problem

**Visuals:** Aerial of the virtual valley; counter to 1,707,301 pilgrims (GASTAT, Hajj 1447H); plan elements appear (scheduling, bus fleets, field teams with police/marshal/ambulance icons); a small delay propagates as a red cascade along routes to the Jamarat.

**Narration / captions:**

- `0:02.2` In the 2026 Hajj season,
- `0:04.1` more than 1.7 million pilgrims performed their
- `0:07.8` rituals at fixed places and fixed times.
- `0:13.0` Their movement follows an operational plan:
- `0:15.8` departure schedules,
- `0:17.1` bus fleets and field teams.
- `0:20.9` But the plan is usually tested on the day itself —
- `0:24.1` and a small delay at one site can become congestion at others.

### 0:30.5–0:48.5 · التوأم الرقمي · The digital twin

**Visuals:** Plan table streams into a wireframe twin; component list builds in order: map, capacities, ritual timetable (8–13 Dhul-Hijjah strip), pilgrim agents, buses, field teams.

**Narration / captions:**

- `0:30.6` MANSAK is a cognitive digital twin,
- `0:32.9` where planners can test and improve the plan before the season.
- `0:38.1` The virtual world is built from the map,
- `0:40.8` site capacities and the ritual timetable,
- `0:43.5` then filled with pilgrims,
- `0:45.3` buses and field teams.

### 0:48.5–1:26.0 · الوكلاء المعرفيون · Cognitive agents

**Visuals:** A dot becomes an agent with four layers (profile, physical state, memory, group); the five-step cycle (observe → danger score → decide → act → remember) with a 0–100 danger gauge and named reasons; three agents reacting differently to the same heat; equations panel (density, hydration, fatigue, travel time) beside the LLM choosing only among feasible actions with a reason, and the rule fallback.

**Narration / captions:**

- `0:48.5` MANSAK does not treat a pilgrim as a dot,
- `0:51.0` but as a cognitive agent with a profile,
- `0:53.4` a physical state, a memory and a group.
- `0:57.6` At every step it observes,
- `0:59.3` computes a danger score with its reasons,
- `1:02.0` then decides, moves, and remembers why.
- `1:06.3` A tired pilgrim slows down or rests,
- `1:08.7` a group stays together,
- `1:10.2` and the heat quietly drains their water.
- `1:14.6` Density,
- `1:15.1` heat and fatigue are computed with equations.
- `1:18.3` The AI only chooses among feasible actions —
- `1:21.4` and if it fails, rules take over.

### 1:26.0–1:50.5 · الشبكة المعرفية · Knowledge Graph

**Visuals:** 3D rotating knowledge graph of 12 entity types with a legend; relations light up in sync with narration (pilgrim–group, group–camp/schedule, location–route–gate–capacity, bus–route, environment–locations) with labelled edges and travelling data pulses; then the triad: graph gives context, agents simulate behaviour, orchestrator evaluates the plan.

**Narration / captions:**

- `1:26.0` At the heart of MANSAK is a knowledge
- `1:28.2` graph that connects the elements of Hajj:
- `1:32.0` pilgrims to groups,
- `1:33.2` groups to camps and departure times,
- `1:35.4` sites to routes, gates and capacities,
- `1:37.8` buses to routes,
- `1:38.8` and the weather to all of them.
- `1:42.0` The graph provides context,
- `1:43.8` the agents simulate behaviour,
- `1:45.7` and the orchestrator evaluates the plan.

### 1:50.5–2:06.5 · منسق التخطيط · AI Planning Orchestrator

**Visuals:** Orchestrator core monitors density vs capacity per gate, bus queues and risk alerts with reasons; six-part evidence report; improvement loop (test → analyse → improve → re-test) on the same pilgrims with a risk curve that flattens.

**Narration / captions:**

- `1:50.5` The orchestrator monitors every run:
- `1:52.9` density against capacity, bus queues,
- `1:55.3` and risk alerts with their causes.
- `1:58.9` It writes an evidence-based report,
- `2:01.1` and the test is repeated until the plan stops improving.
- `2:06.5` Let's test three what-if scenarios.

### 2:06.5–2:10.2 · السيناريوهات · Scenarios

**Visuals:** Title card for three simulated what-if scenarios.

**Narration / captions:**


### 2:10.2–2:22.1 · أ · إغلاق طريق

**Visuals:** 7-step sequence: original plan → Route 1 blocked → agents pile up at the closure → knowledge-graph excerpt (group uses route leads to gate) → orchestrator alert with cause → alternative route lights green and agents flow → comparison bars.

**Narration / captions:**

- `2:10.2` First, a route blockage.
- `2:11.8` Pilgrims pile up at the closure;
- `2:13.8` the orchestrator detects the pressure
- `2:16.1` and evaluates an alternative route.

### 2:22.1–2:34.1 · ب · تأخر مجموعات

**Visuals:** Gantt of group departure windows beside a bus-stop queue: buses late → window shifts and overlaps (red) → queue grows → graph excerpt (bus serves group scheduled at window) → alert → rescheduled windows (green) → comparison.

**Narration / captions:**

- `2:22.1` Second, delayed groups.
- `2:23.6` Buses arrive late,
- `2:24.8` the next groups' schedules overlap,
- `2:27.0` and the orchestrator tests a new schedule.

### 2:34.1–2:49.2 · ج · ازدحام قرب الجمرات

**Visuals:** Three groups in one window converge on the Jamarat gates → density heat and queues → graph excerpt (schedule–group–gate–capacity) → alert → staggered windows across routes → comparison.

**Narration / captions:**

- `2:34.1` Third, congestion near the Jamarat.
- `2:36.4` Departure windows overlap and density rises,
- `2:39.3` so the orchestrator compares a plan that
- `2:41.9` spreads groups across other times and routes.
- `2:49.2` MANSAK does not manage pilgrims or replace the authorities.

### 2:49.2–3:06.8 · الأثر النهائي · Final impact

**Visuals:** Calm green flows; "from reactive to proactive"; five benefits; decision-support disclaimer; logo, tagline, credits.

**Narration / captions:**

- `2:52.9` It gives them foresight — from reacting,
- `2:55.3` to planning ahead.
- `2:58.0` MANSAK. Simulating today,
- `2:60.0` for a safer Hajj tomorrow.

## Sound

Original procedural score (ambient pads in D minor, soft pulse and plucked arpeggio during the technical sections, whooshes on scene changes, soft alert tones on detected risks, low impact on the logo). Music is ducked automatically under the narration; final loudness about −14 LUFS.

## Voice

English narration synthesised with an offline neural voice (Kokoro, “Michael”), then EQ, compression and loudness-normalised. For a final competition version, the same script and timings can be re-recorded by a human narrator and dropped onto the video without re-rendering the visuals.

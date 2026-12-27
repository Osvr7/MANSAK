# MANSAK: Project Backlog & Data Repository

This document serves as a centralized backlog and reference guide, consolidating all extracted requirements, architectural designs, algorithms, research methodologies, and presentation plans from the MANSAK project documents.

## 1. Core System Architecture & Features (The Big Picture)
MANSAK operates as a closed optimization loop that takes an operational plan, simulates it in 3D, and outputs an improved plan.

### System Optimization Loop
*   **Input:** Hamlah schedules, bus fleet allocation, route assignments, camp/gate capacities, responder deployments.
*   **Process:** NSGA-II (Multi-objective genetic algorithm) scores plans based on safety, speed, and resource costs. Uses LLM-proposed fixes (OPRO-style) and surrogate models (Gaussian process/gradient-boosted trees) to screen candidates.
*   **Output:** Optimized pilgrim numbers per zone/time, optimal bus fleets, marshal placements, 3D heatmap replays, ranked fix suggestions, and a change log.

### The 6 Layers of MANSAK
*   **Layer 1: Cognitive Agents (Pilgrims):** 
    *   "Brain and Legs" design: LLM makes high-level decisions (rest, follow, route); physics engine handles low-level movement.
    *   *Algorithms:* Collision-Free Speed Model (via JuPedSim) for normal flow; Social Force Model for dense pushing (e.g., Jamarat).
*   **Layer 2: Reactive Agents (Organizers):** 
    *   Marshals, police, and ambulances that respond dynamically to hazards.
    *   *Algorithms:* A* on corridor graphs for dispatch; Maximal Covering Location Problem (MCLP) for stationary placements.
*   **Layer 3: Transport & Route Network:** 
    *   Multi-modal network (walk, bus, train) with capacity constraints and Hamlah-based convoy movement.
    *   *Algorithms:* Dynamic traffic assignment (BPR link-cost), Edmonds-Karp (max-flow/min-cut), Google OR-Tools for capacitated vehicle routing.
*   **Layer 4: Environment & Hazards:** 
    *   Operator-injected and scheduled hazards (heat stress, bottlenecks, closures).
    *   *Algorithms:* Latin hypercube sampling for scenario sets; WBGT index for heat stress.
*   **Layer 5: 3D Digital Twin:** 
    *   Full 3D modeling of holy sites (Airport, Haram, Mina, Arafat, Muzdalifah) using OpenStreetMap/CityGML.
    *   *Algorithms:* Navigation mesh (Recast) + A* for 3D movement; GPU instancing for rendering.
*   **Layer 6: Bottlenecks & Heatmaps:** 
    *   Live 3D heatmaps and suggestion engine for fixes.
    *   *Algorithms:* Grid-based Kernel Density Estimation (KDE); DBSCAN clustering for bottleneck event grouping.

---

## 2. Research & Literature Review (Senior 1 Protocol)
Methodology for the systematic survey paper following PRISMA 2020 guidelines.

### Scope & Taxonomy
*   **P1-P10 Taxonomy:** Pedestrian dynamics (P1), Goal-driven agents (P2), LLM agents (P3), Hajj events (P4), Sensing (P5), Prediction (P6), Transport (P7), Digital twins (P8), Plan optimization (P9), Decision support (P10).
*   **Target Gap:** Identifying what existing surveys miss (e.g., plan generation vs. evaluation, cognitive + physical coupling).

### PRISMA Methodology (10 Steps)
1.  **Define RQs:** Focus on parts of crowd sim, existing survey gaps, methods/evaluations for the gap, and future Hajj directions.
2.  **Criteria:** English, 2010-present, includes LLM agent behaviors, excludes vehicle-only/animal swarms.
3.  **Query 1:** Find existing surveys.
4.  **Export/Screen:** Deduplicate and filter surveys.
5.  **Innovation Matrix:** Map survey coverage against the P1-P10 taxonomy to isolate the gap.
6.  **Query 2:** Search primary studies focused *only* on the identified gap.
7.  **PRISMA Review:** Identification, Screening (Title/Abstract pilot with Cohen's kappa), Eligibility (Full text), Snowballing, Data Extraction, Quality Check.
8.  **Structure Paper:** General to specific funnel approach.
9.  **Discussion/Future:** Translate gaps into concrete future research directions.
10. **Journal Formatting:** Target IEEE Access, Safety Science, Simulation Modelling Practice and Theory, etc.

---

## 3. Presentation Plan (Proposal Defense)
Structure for the 15-minute Proposal Defense (12:40 talk + 2:20 buffer).

### Slide Allocation
*   **Oussama (6:20):** 
    *   Slide 1: Title
    *   Slide 2: Intro & Problem Stats
    *   Slide 4: Market Study (TAM/SAM/SOM, positioning)
    *   Slide 7: Objectives (O1-O4) & RQs
    *   Slides 9-11: Methodology (Arch, Agents, Plan Gen)
    *   Slide 15: Business Model Canvas
    *   Slide 17: Timeline (Gantt)
*   **Ahmed (6:20):**
    *   Slide 3: Motivation & Vision 2030
    *   Slide 5: Literature Review
    *   Slide 6: Research Gap (G1-G3)
    *   Slide 8: Requirements Analysis (FR/NFR, Use Cases)
    *   Slide 12: Expected Outcomes
    *   Slides 13-14: UX Design (Dashboard, RAFEEQ layer)
    *   Slide 16: Challenges & Limitations
    *   Slide 18: Conclusion & Future Work

---

## 4. Competitive Analysis & Benchmarks
Reference platforms to compare against or borrow concepts from:
*   **MiroFish:** LLM swarm intelligence, GraphRAG, ReportAgent.
*   **Agentopia:** Plan -> Act -> Review cycle, LLM environment model.
*   **AgentSociety:** Large-scale social sim (10k+ agents) using real road networks.
*   **Generative Agents (Stanford):** Memory stream, reflection, and planning.
*   **JuPedSim:** Open-source pedestrian dynamics (physical layer).
*   **MATSim:** Baseline for large-scale agent-based transport assignment.
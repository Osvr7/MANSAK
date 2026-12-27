# MANSAK Backlog

_Living document. Version 1.0, 7 November 2026. Team: Osama Abutaha, Ahmad Baabod. Supervisors: Dr. Naila Marir, Dr. Narjisse Kabbaj._

This file is the single list of what MANSAK must do, what is done and what is open. Update it whenever a requirement changes, a task is finished or a question is answered. The PDFs in the other folders are the formal documents; this file is the working list.

## How to update

1. Change the **Status** (and **Owner**) in the tables below when work moves.
2. Tick `[x]` on a finished task, and add a line to the **Change log** at the bottom.
3. If a requirement itself changes, edit `99 Source/content.py` and rebuild the PDFs (see `99 Source/README.md`), then record the change here.
4. Keep IDs stable: never reuse an ID; mark an old one as `Dropped` instead of deleting it.

**Status values:** Reported in prototype · In progress · Planned (Senior 1) · Planned (Senior 2) · Future · Done · Dropped

> Statuses marked *Reported in prototype* come from the Feasibility Study and the MANSAK Description (September 2026), not from a check of the code. Verify them (OQ-06) and change to **Done** when confirmed.

## Summary

| Status | Functional requirements |
|---|---|
| Reported in prototype | 35 |
| Planned (Senior 2) | 13 |
| Planned (Senior 1) | 8 |
| Future | 4 |
| **Total** | **60** |

## Epics and requirements

Each epic is a component of the system (C1 to C9).

### C1 · Environment and operational plan

_Map of the holy sites with capacities, ritual timetable, groups and the operational plan that is tested._

| ID | Requirement | Priority | Phase | Status | Owner | Use cases |
|---|---|---|---|---|---|---|
| FR-01 | Accept an operational plan | Must | Senior 1 | Planned (Senior 1) | TBD | UC-01 |
| FR-02 | Validate the plan on load | Should | Senior 1 | Planned (Senior 1) | TBD | UC-01 |
| FR-03 | Map of the holy sites with capacities | Must | Senior 1 | Reported in prototype | TBD | UC-02 |
| FR-04 | Complete Hajj ritual timetable | Must | Senior 1 | Reported in prototype | TBD | UC-02 |
| FR-05 | Synthetic pilgrim population | Must | Senior 1 | Reported in prototype | TBD | UC-03 |
| FR-06 | Groups (Hamlah) and hotels | Must | Senior 1 | Reported in prototype | TBD | UC-02, UC-03 |

### C2 · Operational agents

_Five agent types: pilgrim, bus, police, marshal and ambulance._

| ID | Requirement | Priority | Phase | Status | Owner | Use cases |
|---|---|---|---|---|---|---|
| FR-07 | Five operational agent types | Must | Senior 1 | Reported in prototype | TBD | UC-04 |
| FR-13 | Bus rules | Must | Senior 1 | Reported in prototype | TBD | UC-04 |
| FR-14 | Police behaviour | Must | Senior 1 | Reported in prototype | TBD | UC-04 |
| FR-15 | Marshal behaviour | Must | Senior 1 | Reported in prototype | TBD | UC-04 |
| FR-16 | Ambulance behaviour | Must | Senior 1 | Reported in prototype | TBD | UC-04 |

### C3 · Pilgrim cognition

_Profile, feelings, memory and decision-making; AI-assisted choices with rule-based safety fallback._

| ID | Requirement | Priority | Phase | Status | Owner | Use cases |
|---|---|---|---|---|---|---|
| FR-08 | Pilgrim profile, feelings, memory, decisions | Must | Senior 1 | Reported in prototype | TBD | UC-04 |
| FR-09 | Per-step observe, danger score, decide, move, record | Must | Senior 1 | Reported in prototype | TBD | UC-04 |
| FR-10 | AI-assisted decisions from feasible actions | Must | Senior 1 | Reported in prototype | TBD | UC-04 |
| FR-11 | Rule-based fallback | Must | Senior 1 | Reported in prototype | TBD | UC-04 |
| FR-12 | Ask the AI only when something changes | Should | Senior 1 | Reported in prototype | TBD | UC-04 |
| FR-17 | Group cohesion and rejoining | Should | Senior 1 | Reported in prototype | TBD | UC-04 |
| FR-18 | Group communication and leaders | Could | Future | Future | TBD | UC-04 |

### C4 · Mathematical and physics models

_Movement, crowd density, heat, fatigue, dehydration and transport calculations._

| ID | Requirement | Priority | Phase | Status | Owner | Use cases |
|---|---|---|---|---|---|---|
| FR-19 | Movement calculations | Must | Senior 1 | Reported in prototype | TBD | UC-04 |
| FR-20 | Density versus capacity | Must | Senior 1 | Reported in prototype | TBD | UC-04 |
| FR-21 | Heat exposure model | Must | Senior 1 | Reported in prototype | TBD | UC-04 |
| FR-22 | Fatigue and hydration model | Must | Senior 1 | Reported in prototype | TBD | UC-04 |
| FR-23 | Bus movement model | Must | Senior 1 | Reported in prototype | TBD | UC-04 |
| FR-24 | Force-based model in dense areas | Could | Senior 2 | Planned (Senior 2) | TBD | UC-04 |

### C5 · Simulation engine and hazards

_Configurable time steps, repeatable runs, hazard injection and the event log._

| ID | Requirement | Priority | Phase | Status | Owner | Use cases |
|---|---|---|---|---|---|---|
| FR-25 | Configurable time step | Must | Senior 1 | Reported in prototype | TBD | UC-04 |
| FR-26 | Repeatable runs (seed) | Must | Senior 1 | Reported in prototype | TBD | UC-03, UC-04, UC-10 |
| FR-27 | Hazard injection | Must | Senior 1 | Reported in prototype | TBD | UC-06, UC-15 |
| FR-28 | Pause, resume, stop | Should | Senior 1 | Planned (Senior 1) | TBD | UC-04 |
| FR-29 | Event log | Must | Senior 1 | Reported in prototype | TBD | UC-04, UC-13 |
| FR-30 | Multi-seed averaging | Should | Senior 2 | Planned (Senior 2) | TBD | UC-04, UC-11 |
| FR-31 | Reusable hazard scenario sets | Should | Senior 2 | Planned (Senior 2) | TBD | UC-11, UC-15 |

### C6 · Risk detection and analysis

_Five risk categories, severity index, danger alerts, planning and analysis agent, six-part report._

| ID | Requirement | Priority | Phase | Status | Owner | Use cases |
|---|---|---|---|---|---|---|
| FR-32 | Five risk categories | Must | Senior 1 | Reported in prototype | TBD | UC-04, UC-07 |
| FR-33 | Severity index 0 to 100 | Must | Senior 1 | Reported in prototype | TBD | UC-04, UC-07 |
| FR-34 | Danger alert lifecycle and verdict | Must | Senior 1 | Reported in prototype | TBD | UC-04, UC-07 |
| FR-35 | Bottleneck flag (load/capacity) | Should | Senior 2 | Planned (Senior 2) | TBD | UC-04, UC-11 |
| FR-36 | Planning and analysis agent | Must | Senior 1 | Reported in prototype | TBD | UC-08 |
| FR-37 | Six-part report | Must | Senior 1 | Reported in prototype | TBD | UC-08 |
| FR-38 | Assumptions, limits and evidence | Must | Senior 1 | Planned (Senior 1) | TBD | UC-08 |
| FR-39 | Arabic and English reports | Should | Senior 2 | Planned (Senior 2) | TBD | UC-08 |

### C7 · Dashboard and visualisation

_Live map, heatmap, crowd summary, alerts, replay and later the 3D twin._

| ID | Requirement | Priority | Phase | Status | Owner | Use cases |
|---|---|---|---|---|---|---|
| FR-48 | Live map by status | Must | Senior 1 | Reported in prototype | TBD | UC-05 |
| FR-49 | Pressure heatmap | Must | Senior 1 | Reported in prototype | TBD | UC-05 |
| FR-50 | Crowd summary | Must | Senior 1 | Reported in prototype | TBD | UC-05 |
| FR-51 | Alert list and filters | Must | Senior 1 | Reported in prototype | TBD | UC-07 |
| FR-52 | Replay with time slider | Should | Senior 2 | Planned (Senior 2) | TBD | UC-05 |
| FR-53 | Show the reason for a decision | Should | Senior 1 | Planned (Senior 1) | TBD | UC-13 |
| FR-54 | 3D view of the sites | Could | Future | Future | TBD | UC-05 |

### C8 · Plan improvement and optimisation

_Human-supervised test-improve-retest loop now; automatic plan search as the Senior 2 target._

| ID | Requirement | Priority | Phase | Status | Owner | Use cases |
|---|---|---|---|---|---|---|
| FR-40 | Human-supervised improvement loop | Must | Senior 1 | Reported in prototype | TBD | UC-09 |
| FR-41 | Side-by-side plan comparison | Must | Senior 1 | Reported in prototype | TBD | UC-10 |
| FR-42 | Plan version history | Should | Senior 1 | Planned (Senior 1) | TBD | UC-01, UC-09 |
| FR-43 | Automatic plan search | Must | Senior 2 | Planned (Senior 2) | TBD | UC-11 |
| FR-44 | Optimised plan output | Should | Senior 2 | Planned (Senior 2) | TBD | UC-11, UC-12 |
| FR-45 | Stop criteria | Should | Senior 2 | Planned (Senior 2) | TBD | UC-11 |
| FR-46 | Score weights and constraints | Should | Senior 2 | Planned (Senior 2) | TBD | UC-11 |
| FR-47 | Tested fixes with before and after | Should | Senior 2 | Planned (Senior 2) | TBD | UC-09, UC-11 |

### C9 · Platform, data and administration

_Configuration, export, languages, access control and data import._

| ID | Requirement | Priority | Phase | Status | Owner | Use cases |
|---|---|---|---|---|---|---|
| FR-55 | Edit places, capacities, parameters | Should | Senior 1 | Planned (Senior 1) | TBD | UC-02, UC-14 |
| FR-56 | Export plans, results, reports | Should | Senior 1 | Planned (Senior 1) | TBD | UC-12 |
| FR-57 | Arabic and English interface (RTL) | Should | Senior 2 | Planned (Senior 2) | TBD | UC-16 |
| FR-58 | Role-based access | Could | Senior 2 | Planned (Senior 2) | TBD | UC-05, UC-14 |
| FR-59 | Import official data | Could | Future | Future | TBD | UC-02 |
| FR-60 | RAFEEQ pilgrim layer | Could | Future | Future | TBD | UC-16 |

## Non-functional requirements

| ID | Category | Priority | Verify | Status | Owner |
|---|---|---|---|---|---|
| NFR-01 | Performance | Must | Test | Reported in prototype | TBD |
| NFR-02 | Scalability | Must | Test | Planned | TBD |
| NFR-03 | Reliability | Must | Test | Reported in prototype | TBD |
| NFR-04 | Validity | Must | Analysis | Planned | TBD |
| NFR-05 | Reproducibility | Must | Test | Planned | TBD |
| NFR-06 | Explainability | Must | Inspection | Planned | TBD |
| NFR-07 | Safety and responsible use | Must | Inspection | Planned | TBD |
| NFR-08 | Privacy and data protection | Must | Inspection | Planned | TBD |
| NFR-09 | Security | Should | Inspection | Planned | TBD |
| NFR-10 | Usability | Must | Demonstration | Planned | TBD |
| NFR-11 | Localisation | Should | Inspection | Planned | TBD |
| NFR-12 | Maintainability | Should | Inspection | Planned | TBD |
| NFR-13 | Cost efficiency | Should | Analysis | Reported in prototype | TBD |
| NFR-14 | Portability | Should | Demonstration | Planned | TBD |
| NFR-15 | Interoperability | Should | Test | Planned | TBD |
| NFR-16 | Auditability | Should | Inspection | Planned | TBD |
| NFR-17 | Extensibility | Could | Inspection | Planned | TBD |
| NFR-18 | Testability | Should | Test | Planned | TBD |
| NFR-19 | Accessibility | Could | Inspection | Planned | TBD |
| NFR-20 | Documentation | Must | Inspection | Planned | TBD |

## Use cases

| ID | Use case | Phase | Primary actor | Status |
|---|---|---|---|---|
| UC-01 | Define or import the operational plan | Senior 1 | Operations Planner | Planned |
| UC-02 | Configure the virtual world | Senior 1 | Administrator / Modeller | Planned |
| UC-03 | Generate a synthetic pilgrim population | Senior 1 | Operations Planner | Planned |
| UC-04 | Configure and run a simulation | Senior 1 | Operations Planner | Reported in prototype |
| UC-05 | Monitor the simulation live | Senior 1 | Operations Planner | Reported in prototype |
| UC-06 | Inject a hazard | Senior 1 | Operations Planner | Reported in prototype |
| UC-07 | Review danger alerts and risks | Senior 1 | Operations Planner | Reported in prototype |
| UC-08 | Generate and read the six-part report | Senior 1 | Operations Planner | Reported in prototype |
| UC-09 | Revise the plan from the recommendations | Senior 1 | Operations Planner | Reported in prototype |
| UC-10 | Re-run and compare plan versions | Senior 1 | Operations Planner | Reported in prototype |
| UC-11 | Generate an optimised plan automatically | Senior 2 | Operations Planner | Planned |
| UC-12 | Export the plan and the results | Senior 1 | Operations Planner | Planned |
| UC-13 | Explain an agent's decision | Senior 1 | Operations Planner | Planned |
| UC-14 | Manage map data, capacities and parameters | Senior 1 | Administrator / Modeller | Planned |
| UC-15 | Manage hazard scenario sets | Senior 2 | Operations Planner | Planned |
| UC-16 | View personal ritual windows (RAFEEQ) | Future | Pilgrim | Future |

## Documentation and project tasks

- [x] DOC-01 Personas v1.0 (7 users, 3 simulated pilgrim profiles)
- [x] DOC-02 Use cases v1.0 (16 use cases, diagram, matrix)
- [x] DOC-03 Functional requirements v1.0 (60)
- [x] DOC-04 Non-functional requirements v1.0 (20)
- [x] DOC-05 Stakeholders, user stories, constraints and traceability v1.0
- [x] DOC-06 Master pack combining all documents and the feasibility study
- [ ] DOC-07 Update chapter 3 of the report (`mansak-senior1-report`) to the IDs in this pack; it still lists FR1 to FR11 and NFR1 to NFR8
- [ ] DOC-08 Draw the UML diagrams for the report (use case, activity, sequence) from Section 3
- [ ] DOC-09 Write acceptance test scenarios for every Must requirement
- [ ] DOC-10 Validate the personas with the stakeholder interviews and update them
- [ ] DOC-11 Review this pack with the supervisors and record their decisions (OQ-01 first)
- [ ] DOC-12 Verify the prototype statuses against the code (OQ-06)

## Open questions

| ID | Question | Who | Priority | Answer |
|---|---|---|---|---|
| OQ-01 | Scope: the supervisor agreement title says 'Autonomous Generation of Hajj Operational Plans', while the feasibility study keeps plan changes human-supervised and treats automatic search as future work. Confirm with the supervisors what is delivered in Senior 1 and in Senior 2. | Osama, Ahmad, supervisors | High | |
| OQ-02 | Confirm Ahmad Baabod's student ID (read from the handwritten agreement as S22202053) and add the course code. | Ahmad | High | |
| OQ-03 | Confirm whether RAFEEQ (pilgrim layer) and the 3D twin stay in the roadmap or are dropped. | Team, supervisors | Medium | |
| OQ-04 | Agree the numeric targets for scalability (NFR-02) and usability (NFR-10). | Team, supervisors | Medium | |
| OQ-05 | Validate the personas through the interviews in the interview guide; replace illustrative details with findings. | Team | Medium | |
| OQ-06 | Verify the status of each requirement against the actual prototype (statuses in the backlog come from the project documents, not from the code). | Team | High | |
| OQ-07 | Decide the final names of the Ministry roles (Tafweej Unit, operators) after the customer meetings. | Team | Low | |

## Decisions

| ID | Date | Decision | Source |
|---|---|---|---|
| D-01 | 2026-11 | Hybrid decision architecture: AI for selected decisions, rules for constraints and fallback, mathematical and physics models for measurable values. | Feasibility Study §3, §10 |
| D-02 | 2026-11 | Senior 1 keeps plan changes human-supervised; automatic plan search is the Senior 2 target. | Feasibility Study §2.7 (to confirm: OQ-01) |
| D-03 | 2026-11 | Synthetic population and published data first; official data later. | Feasibility Study §4 |
| D-04 | 2026-11 | Ministry of Hajj and Umrah (Tafweej Unit) is the main customer; the Ministries of Interior, Transport and Health are users. | Customer research, 29 Oct 2026 |

## Change log

| Date | Change | By |
|---|---|---|
| 2026-11-07 | Version 1.0 created: requirements pack and backlog | Osama Abutaha |

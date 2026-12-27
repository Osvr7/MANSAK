# MANSAK · منسك

**A Multi-Agent Network for Simulation, Analysis and Knowledge-Driven Planning of the Hajj**

Senior Project (CS 4176 Senior Project 1, Fall 2026) · Department of Computer Science, Effat College of Engineering, Effat University, Jeddah

MANSAK lets Hajj planners rehearse a complete operational plan before the season. Virtual pilgrims, buses, police, marshals and ambulances live through the ritual timetable under a given plan. Published equations compute walking, density, bus queues and physical-state proxies, and a language model may choose a pilgrim's action at defined events, only from feasible actions and with a rule-based fallback. Planners compare plan versions on the same pilgrims and seeds and keep the safest plan.

**Team:** Osama Raed Abutaha · Ahmad Baabod
**Supervisors:** Dr. Naila Marir · Dr. Narjisse Kabbaj

## Quick links

| What | Where |
|---|---|
| Final report (PDF) | `04 Final Report/MANSAK_Senior1_Deliverables.pdf` |
| Report LaTeX source | `04 Final Report/LaTeX source (Overleaf)/` |
| Term paper (IEEE) | `11 Term Paper (IEEE)/MANSAK_03_Term_Paper_IEEE.pdf` |
| Final presentation | `05 Presentation/Final/MANSAK_Last V2.html` (open in a browser) |
| Marketing video | `05 Presentation/Final/marketing.mp4` |
| A0 poster | `06 Poster/MANSAK_A0_Poster.pdf` |
| Supervisor corrections (Dec 2026) | `04 Final Report/MANSAK_Report_Corrections_Supervisor_Comments.md` |

## Repository structure

| Folder | Contents |
|---|---|
| `00 Course Guides and Agreements` | Supervisor agreements, Senior 1 report and presentation guides, literature review guide, examples |
| `01 Idea and Research` | Big Picture, description, research questions, literature review, papers, interviews, MiroFish study, architecture, Phase 1 BMC and Gantt |
| `02 Requirements and Design Docs` | SRS documents (feasibility, personas, use cases, functional and non-functional requirements, traceability), backlog |
| `03 Data (Layer 1)` | Layer 1 data report and tables (GASTAT, GIS, pilgrims, speed benchmarks) |
| `04 Final Report` | Final report PDFs and full LaTeX source |
| `05 Presentation` | Final defence deck and marketing video, Claude Design project, assets (diagrams, QR code), prompts and notes |
| `06 Poster` | A0 poster (PDF, PPTX) |
| `07 Explainer Videos` | Overview and technical videos in Arabic and English, with subtitles |
| `08 Midterm` | Midterm presentation and script |
| `09 Pitch and Hackathon` | Pitch decks and videos, Future Invention (Hajj innovation camp) material |
| `10 Logo and Branding` | MANSAK and Effat logos |
| `11 Term Paper (IEEE)` | Term paper PDF |
| `prototype` | The MANSAK prototype: Python engine and server, browser dashboard, data and documents (copied from Osvr7/HajjSim with its full commit history) |

## Prototype

The `prototype` folder holds the MANSAK prototype. It was copied from https://github.com/Osvr7/HajjSim with `git subtree`, so all 43 original commits are kept with their original dates and authors (`git log 634b3da^2`).

- **Authors:** all code was written by Osama Abutaha and Ahmad Baabod.
- **First version (21–30 April 2026):** written for the CS3081 Artificial Intelligence course, taught by Dr. Naila Marir, under the name HajjSim. Joman Alsharbini and Sara Bin Shayhun were members of that course team and co-authored its research paper.
- **Extended in Senior Project 1 (15–29 September 2026):** LLM decision layer for pilgrim agents with rule-based fallback, event-triggered decisions, demand-driven route-bound buses, handling of a failing LLM provider, automatic `.env` loading, code documentation and a feature backlog. The commit of 24 October 2026 changed only the README.
- **Demonstration run:** 12 December 2026 (final report, Section 5.5).
- **Run it:** `cd prototype && python app.py`, then open the address it prints.

## Not included

Old drafts, backups and temporary files, prize and bank documents, and the uncompressed duplicate of the pitch video are kept on the team's local drive only.

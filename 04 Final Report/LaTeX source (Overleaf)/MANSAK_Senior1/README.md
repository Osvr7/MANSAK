# MANSAK — Senior Project 1 Deliverables (Overleaf)

Effat University · College of Engineering · Department of Computer Science
CS4176 Senior Project 1 · Fall 2026
Students: Osama Raed Abutaha (S23108673), Ahmad Baabod (S22202053)
Supervisor: Dr. Naila Marir · Co-supervisor: Dr. Narjisse Kabbaj

| Folder | Deliverable | Format | Pages |
|---|---|---|---|
| 01_Feasibility_Study | Feasibility study (project-proposal elements + TELOS, market and data feasibility) | Report | 28 |
| 02_Software_Requirements_Specification | Phase 2 SRS (IEEE 830 layout and contents): 60 FR, 20 NFR, 16 use cases | Report | 46 |
| 03_Term_Paper_IEEE | Term paper: project proposal + system analysis + literature review | IEEE conference (IEEEtran) | 7 |
| 04_Phase3_System_Design | Phase 3: context, use cases, scenario (sequence), DFD, class, ER, UI/UX mock-ups | Report | 46 |
| 05_Phase4_ML_Models_and_Experiments | Phase 4: AI/ML models, Senior 1 experiments, error analysis, planned experiments, cyber-security techniques | Report | 25 |

Each folder holds the LaTeX source of one deliverable.

## Using this Overleaf project
All five deliverables live in this one project, one folder each. Overleaf compiles one document at a time:
1. Open **Menu → Main document** and pick the `main.tex` of the folder you want (for example `02_Software_Requirements_Specification/main.tex`).
2. Compiler: **pdfLaTeX**. Click **Recompile** and download the PDF.
3. Repeat for the other folders.

The term paper (`03_Term_Paper_IEEE`) uses the IEEEtran class, which Overleaf provides.
Phase 3 System Design uses pre-rendered diagrams from `diagrams/rendered/` so it compiles within the free-plan time limit; the TikZ sources are still in `diagrams/`. After editing `diagrams/X.tex`, delete `diagrams/rendered/X.pdf` and the TikZ source is used instead.

The shared style `mansak.sty` (one copy per folder) holds names, IDs, supervisors, course code and the logos.

## Before submission
- Every document needs supervisor review and approval (approval tables included).
- Confirm course code (CS4176) and student IDs on the title pages.
- UI mock-up values in Phase 3 are partly illustrative.
- Automatic plan generation is placed in Senior 2 scope (see SRS Appendix TBD-1) — confirm with the supervisors.

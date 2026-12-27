# MANSAK — Backlog

Senior Project 1 (CS4176), Effat University · Osama Raed Abutaha & Ahmad Baabod
Supervisors: Dr. Naila Marir, Dr. Narjisse Kabbaj
Last updated: 8 December 2026

This is the list of open work. Each item says what to do, where it lives and how to know it is done.
Priority: **P1** = needed before submission, **P2** = prototype improvement for Senior 2, **P3** = nice to have.

---

## Where everything is

| What | Location (in `Senior 1/MANSAK/`) |
|---|---|
| Five Senior 1 documents (LaTeX, PDF, Word) | `MANSAK_Senior1_Overleaf/MANSAK_Senior1/` (01–05 folders) and `ALL FILES/` |
| What changed after the academic review | `MANSAK_Senior1_Overleaf/MANSAK_Senior1/CHANGES.md` |
| Explainer videos (Arabic + English, with `.srt`) | `Videos/` |
| A0 poster (PowerPoint + PDF) | `Poster/` |
| Layer 1 data report, checklist and CSVs | `Layer 1 Data/` |
| Old deliverables (do not edit) | `Senior 1 Deliverables (Overleaf) OLD/` |

Overleaf: one project holds all five documents. Pick the `main.tex` of a folder under **Menu → Main document**, compile with pdfLaTeX.

---

## P1 — Before submission

| ID | Task | Where | Done when |
|---|---|---|---|
| P1-01 | Get supervisor review and sign-off on all five documents | Approval table at the end of each document | Both supervisors have signed or approved by email |
| P1-02 | Get instructor approval for the term paper before submitting it to the L&T conference | `03_Term_Paper_IEEE` | Written approval received |
| P1-03 | Confirm the course code (CS4176) and both student IDs on every title page | `mansak.sty` in each folder (one place per document) | Checked against the official course record |
| P1-04 | Confirm with the supervisors that automatic plan generation is Senior 2 scope (the agreement title says "autonomous generation") | SRS Appendix, TBD-1 | Decision recorded; TBD-1 closed or kept with the answer |
| P1-05 | Update the README page count of the feasibility study (28 → 29) | `MANSAK_Senior1/README.md` | Table shows 29 |
| P1-06 | Fix the item order in `CHANGES.md` (16 appears before 15) | `MANSAK_Senior1/CHANGES.md` | Items read 1–16 in order |
| P1-07 | Add a team contact email to the poster | `Poster/MANSAK_A0_Poster.pptx`, Contact line | Email shown in the footer |
| P1-08 | Check the poster QR code: it links to `github.com/Osvr7/Senior-1`. If the repo is private, make it public or replace the link (demo video, project page) | Poster, Project Demo box | QR opens a page anyone can view |
| P1-09 | Print-check the poster at A0 (or a scaled A3 proof) for readability of figure labels and references | Poster | Proof reviewed, small text enlarged if needed |
| P1-10 | Mark the Phase 3 UI mock-up values as illustrative in the captions where they are not already | `04_Phase3_System_Design`, UI chapter | Every mock-up caption says "illustrative values" |

---

## P2 — Prototype improvements (deliberately left for later)

These were kept out of the Senior 1 documents on purpose. Once fixed in the prototype, update the documents that mention them.

### Experiments and validity

| ID | Task | Notes | Done when |
|---|---|---|---|
| P2-01 | Run every plan version over **10 or more seeds** and report mean and 95% interval | Today each plan has one seed; plan B misses a limit by 0.1, inside noise | Phase 4 tables show mean ± interval; ranking checked for stability |
| P2-02 | Use a **realistic temperature profile** (42–47 °C forecast for Hajj 2026, day/night cycle) instead of a constant 37 °C | Limitation in Phase 4 §9.2 | Heat input varies by hour; results re-run |
| P2-03 | Validate the "reduced" alert verdict independently of the model's own equations | Limitation in Phase 4 §9.2 | Verdict checked against a separate rule or expert review |
| P2-04 | Report how many pilgrims are **AI-driven** in each experiment | Missing from the experiment log | Column added to the Phase 4 experiment log |
| P2-05 | Revisit the plan A group spacing (90 minutes) and document why it was chosen | Plan baseline | Spacing justified or changed, with a source |
| P2-06 | Ablation: LLM + rules vs rules only on the same scenarios | Phase 4 planned experiment P1 | Plausibility and metrics compared |
| P2-07 | Sensitivity analysis: vary hydration/fatigue rates and danger weights by ±20% | Phase 4 planned experiment P4 | Plan ranking shown to be stable or not |

### Model and world

| ID | Task | Notes | Done when |
|---|---|---|---|
| P2-08 | Model the **Mashaer metro** alongside buses and walking | Not modelled today | Metro routes, capacity and schedule in the world model |
| P2-09 | Scale toward the **full crowd (> 2 million pilgrims)** step by step (1k → 5k → 10k+) | NFR-02 | Run time and AI cost grow at most linearly |
| P2-10 | Calibrate rates and capacities against published Hajj data (transport timetables, crowd counts) | RQ4; Phase 4 planned experiment P6 | Error vs observations reported and agreed with the supervisor |

### Design documents

| ID | Task | Where | Done when |
|---|---|---|---|
| P2-11 | ER model: link PILGRIM to a simulation run | Phase 3, ER diagram and data dictionary | Relationship added and described |
| P2-12 | ER model: let EVENT_LOG hold events of all agent types, not pilgrims only | Phase 3, ER diagram | Generic agent reference added |
| P2-13 | Balance the DFD levels (level 1 flows match level 0) | Phase 3, DFD chapter | Every external flow appears at both levels |
| P2-14 | Add functional requirements for architecture components that have none | SRS FR tables; Phase 3 architecture | Every component traces to at least one FR |
| P2-15 | If the `generated/` tables are ever rebuilt from the script, copy the post-review fixes into the script first | `_shared/gen.py`, `content.py` | Regenerated tables match the current PDFs |

---

## P2 — Senior 2 features

| ID | Task | Notes |
|---|---|---|
| P2-16 | Surrogate model that predicts waiting, severity and completion from plan parameters | Gradient-boosted trees or Gaussian process; trained on MANSAK runs |
| P2-17 | Automatic plan search with NSGA-II, every candidate confirmed by full simulation | All suggested plans stay under human approval |
| P2-18 | Robustness tests on held-out stress scenarios: hotter day, bus delay, blocked gate | RQ3 |
| P2-19 | Prompt-injection tests on scenario text and memories | Phase 4 planned experiment P10 |
| P2-20 | Compare LLM providers on validity, latency and cost per decision | Phase 4 planned experiment P9 |
| P2-21 | Role-based sign-in (planner, decision-maker, administrator) | FR-58, Senior 2 |

---

## P3 — Data and media

| ID | Task | Where | Done when |
|---|---|---|---|
| P3-01 | Download the age-group and gender files from the Hajj open-data portal by hand (automatic download was blocked) | `haj.gov.sa` Open Data; save into `Layer 1 Data/` | Files saved and added to the data checklist |
| P3-02 | Send formal data requests for Tafweej time windows, camp allocation and crowd counts | Ministry of Hajj and Umrah; Royal Commission | Requests sent; replies tracked in the checklist |
| P3-03 | Re-record the video narration with a human voice (Arabic and English) using the existing scripts and timings | `Videos/` production notes | New audio laid over the existing videos |
| P3-04 | Add persona cards (7 personas already written) to the Phase 3 UI/UX chapter and as an SRS appendix | `_shared/content.py` holds the persona data | Persona pages in both documents, marked as illustrative |

---

## Done (for reference)

- Feasibility study, SRS, term paper, Phase 3 design, Phase 4 AI models report; post-review fixes applied (see `CHANGES.md`).
- Arabic and English explainer videos (overview and technical), with subtitles.
- A0 poster on the Effat AI Center template, with Key Findings and Expected Results written independently of prototype numbers.
- Layer 1 data report, data-needs table and pilgrim/GIS tables.

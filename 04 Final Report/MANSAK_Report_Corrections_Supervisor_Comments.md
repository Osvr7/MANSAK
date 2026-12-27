# MANSAK final report · corrections for the supervisor's four comments

Page numbers below are the printed page numbers of `MANSAK_Senior1_Deliverables.pdf`. Each entry gives the current text and the replacement.

The facts were checked against the public repository (github.com/Osvr7/HajjSim):

- **Code commits:** 21 April 2026 to 29 September 2026.
- **Last commit:** 24 October 2026. It changed `README.md` only (team and documents sections).
- **README course line:** "Artificial Intelligence (CS3081), Effat University, Spring 2026 · Instructor: Dr. Naila Marir".
- **README team:** Osama Abutaha, Ahmad Baabod, Joman Alsharbini, Sara Bin Shayhun.

---

## Comments 1 to 3 · Prototype origin, credit, and what was built in Senior 1

### A. Section 5.5 Prototype, first paragraph (p. 76)

Current:
> The team built a proof-of-concept prototype called HajjSim Agent Studio. Its source code is public at https://github.com/Osvr7/HajjSim. The public repository holds prototype code dated October 2026, before the research and design of Senior Project 1 began in November. The prototype was therefore an early exploration of the idea. …

Replace the whole first paragraph with:
> **Origin.** The prototype, called HajjSim Agent Studio, was not built in Senior Project 1. It is the course project of CS3081 Artificial Intelligence in Spring 2026, taught by Dr. Naila Marir, by Osama Abutaha, Ahmad Baabod, Joman Alsharbini and Sara Bin Shayhun [NEW REF]. Its source code is public at https://github.com/Osvr7/HajjSim. The code commits in the repository run from 21 April to 29 September 2026. A later commit of 24 October 2026 changed only the README. The prototype is therefore prior work. It was an early exploration of the idea, and MANSAK reuses it only as a demonstration.
>
> **What Senior Project 1 added.** No code was added to the prototype in Senior Project 1. The work of Senior Project 1 is the literature review, the feasibility study, the requirements specification, the system design, the evaluation design and this report. For this report, the team ran the existing prototype once, on 12 December 2026, and corrected the numbers that its report had misread. The requirements and the design in this report were developed from the literature. They depart from the prototype wherever the limits below show a difference. The prototype is partly implemented in the sense of Section 1.2. It was not tested against the requirements, and none of its outputs is a result of this project.

### B. New reference (add to the bibliography)
> O. Abutaha, A. Baabod, J. Alsharbini and S. Bin Shayhun, "HajjSim Agent Studio," course project of CS3081 Artificial Intelligence, Effat University, Spring 2026. [Online]. Available: https://github.com/Osvr7/HajjSim

LaTeX (`references.bib`):
```bibtex
@misc{HajjSimCS3081,
  author       = {Abutaha, Osama and Baabod, Ahmad and Alsharbini, Joman and Bin Shayhun, Sara},
  title        = {{HajjSim Agent Studio}},
  howpublished = {Course project of CS3081 Artificial Intelligence, Effat University, Spring 2026. \url{https://github.com/Osvr7/HajjSim}},
  year         = {2026}
}
```
Cite it as `\cite{HajjSimCS3081}` where the text says [NEW REF].

### C. Abstract (p. 2)
Current:
> It also built a partial proof-of-concept prototype, which ran one preliminary and uncalibrated demonstration with 203 synthetic pilgrims.

New:
> It also ran an earlier prototype, built in a Spring 2026 Artificial Intelligence course project, in one preliminary and uncalibrated demonstration with 203 synthetic pilgrims.

### D. Section 1.2, status labels (p. 14)
Current:
> Partly implemented means present in the prototype but not tested against the requirements.

New:
> Partly implemented means present in the earlier CS3081 prototype (Section 5.5) but not tested against the requirements.

### E. Table 1.x comparison, MANSAK column, row "Status" (p. 17)
Current: `Design and partial prototype`
New: `Design; earlier prototype reused`

### F. Work Organization (p. 28)
Current:
> In Senior Project 1, Osama Raed Abutaha led the route graph, the engine and dashboard design and the prototype.

New:
> In Senior Project 1, Osama Raed Abutaha led the route graph, the engine and dashboard design and the demonstration run of the earlier prototype.

Add after "…each reviewed the other's work.":
> The prototype itself predates Senior Project 1. It was built in the CS3081 course project of Spring 2026 with Joman Alsharbini and Sara Bin Shayhun (Section 5.5).

### G. Table 3.1, phase row (p. 29)
| | Phase | Period | Main deliverable | Status |
|---|---|---|---|---|
| Current | Exploratory prototype | Oct to Dec 2026 | Partial prototype; one demonstration run | Partly implemented |
| New | Prior prototype (CS3081) | Apr to Sep 2026; run Dec 2026 | Earlier course prototype; one demonstration run in Senior Project 1 | Prior work, partly implemented |

### H. Chapter 4, release paragraph (p. 48)
Current:
> A proof-of-concept prototype was built in Senior Project 1. It was not tested against the requirements, so no requirement is reported as delivered.

New:
> A proof-of-concept prototype from an earlier course project was run once in Senior Project 1. It was not tested against the requirements, so no requirement is reported as delivered.

### I. Gantt chart, Senior Project 1 row (p. 80)
Current: `Proof-of-concept prototype (partial)`
New: `Demonstration run of the earlier prototype`
Also set the bar to 12 December 2026 only, not a period of work.

### J. Section 5.6 Feasibility (p. 78)
Current:
> …because the engine, the route graph and the agent loop already ran in the prototype.

New:
> …because the engine, the route graph and the agent loop already ran in the earlier CS3081 prototype.

### K. Chapter 5 Summary (p. 82)
Current:
> The prototype demonstrated the agent loop but was not calibrated…

New:
> The earlier CS3081 prototype demonstrated the agent loop but was not calibrated…

### L. Section 6.1 Achievements (p. 83)
Current:
> The proof-of-concept prototype is partly implemented, and its single run was a preliminary, uncalibrated demonstration.

New:
> The proof-of-concept prototype comes from an earlier course project and is partly implemented. Its single run in Senior Project 1 was a preliminary, uncalibrated demonstration.

---

## Comment 4 · Run budget

**The problem:** Table 5.6 says "about 400 runs of all experiments". But E5 alone is 8 plans × 2 modes (SC, RD) × 4 development conditions × 10 seeds = **640 runs**. E6 also says "development scenarios" (four) in Table 3.7 but "2 to 3 scenarios" in Table 5.6.

**The fix:** count the runs of every experiment, keep full logs only where they are needed, and make E6 state its two scenarios.

### M. New table after Table 5.6: "Table 5.x · Planned runs per experiment"

| Experiment | Runs | Basis | LLM runs |
|---|---|---|---|
| E1 Calibration | ≤ 100 | ≤ 10 parameter sets × 10 seeds (cap) | 0 |
| E2 Validation | 10 | calibrated model × 10 seeds | 0 |
| E3 Verification | ≈ 10 | repeatability and guard tests | 0 |
| E4 Time step and cohorts | 60 | 3 ticks × 2 representations × 10 seeds | 0 |
| E5 Adaptive vs compliant | 640 | 8 plans × 2 modes × 4 development conditions × 10 seeds | 0 |
| E6 Decision policies | 240 | 4 policies × 2 development conditions × 30 seeds | 120 (H and H without memory) |
| E7 Human evaluation | 0 | uses the traces of E6 | 0 |
| E8 Plan revision | ≤ 400 | stops when this budget is spent (Algorithm 2, line 21) | 0 |
| E9 Robustness | 8 | 2 plans × 4 held-out scenarios, once | 0 |
| E10 Sensitivity | 320 | 8 factors × 2 directions × 2 plans × 10 seeds | 0 |
| E11 Efficiency | ≈ 20 | scale steps from 1,000 to 100,000 pilgrims | 0 |
| **Total** | **≈ 1,800** | | **≈ 120** |

### N. Changes to Table 5.6
- **"LLM runs in E6":** change the basis to "2 LLM policies × 2 development conditions (42 °C day and one bus delay) × 30 seeds = 120".
- **"Storage per run":** About 50 MB for a full log (LLM runs and one rule-only run in ten). About 2 MB for the summary record of the other rule-only runs.
- **"Storage in total":** About 20 GB, which is about 300 full logs × 50 MB plus about 1,500 summary records × 2 MB. Basis: Table 5.x, about 1,800 runs.
- **New row, "Rule-only runs":** About 1,680, cheap because they make no LLM requests. The run time per run will be measured in E11. If a run takes longer than 2 minutes, E5 is reduced to two development conditions (320 runs) and E10 to five seeds.

### O. Table 3.7, row E6 (p. 44)
Change "development scenarios" to "two development conditions (42 °C day and one bus delay)", so that Tables 3.7 and 5.6 agree.

---

The **E1, E8 and E10 caps** (100, 400 and 320 runs) are our proposal, because the report does not fix them yet. Confirm them with the supervisor, or change them. The other counts follow directly from the report's own design.

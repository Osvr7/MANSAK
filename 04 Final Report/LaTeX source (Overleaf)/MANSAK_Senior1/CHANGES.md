# MANSAK Senior 1: changes after academic review (23 Nov 2026)

These changes fix the documentation only. The prototype and its results are unchanged.

## Applied in every document where the item appears

| # | Fix | Where |
|---|-----|-------|
| 1 | **Plan C has 17 buses, which is not an exact doubling of 9.** It is now called "Almost double the fleet (9 → 17 buses)", with matching text in each findings paragraph. The paper's table lists it as "C. 17 buses (≈2×)". | Feasibility Table 5.3 and summary; Paper Table III and text; Phase 3 Fig. 8.8 and Fig. 8.9 and §8.4.7; Phase 4 Tables 5.2 and 5.3 and findings |
| 2 | **E2 used 1-hour steps.** This is now stated, and total waiting is given in pilgrim-hours. | Phase 4 Table 5.1, §5.3, §4.3 and Table 5.2 header; Paper §V and Table III caption; Feasibility Table 5.3 caption; comparison mock-up |
| 3 | **"AI requests" is renamed "AI decisions" (pilgrim queries).** 900 ≈ 43 pilgrims × 21 steps, so the count is per pilgrim. Because batching sends at most one API call per step, the cost formula now uses the token cost per decision (c_dec). | Phase 4 E5; Feasibility §5.3 and §8.3; Paper §V; SRS NFR-13 |
| 4 | **Tawaf al-Ifadah is added to the ritual sequence.** FR-04 now runs from the arrival tawaf (Qudum, or the Umrah tawaf for tamattu') through Ifadah to Wadaa. | Paper Introduction; Feasibility §2.1; SRS FR-04 and traceability |
| 5 | **The scale target is now the full Hajj crowd (more than 2 million pilgrims).** Decisions come from equations and rules, plus the LLM on triggers. The Senior 1 target of 1,000 pilgrims was never reached, so it is removed. | SRS NFR-02 and Out of scope; Feasibility Next Steps; Paper §VI |
| 6 | **RQ2 now reads "waiting time and peak crowd severity"** instead of "peak density", because density is not measured yet. | Paper |
| 7 | **Team roles are updated.** Ahmad is listed as AI architect: agent architecture and decision-making design, AI models, competitor comparison, plus his earlier items. Osama is listed as technical lead. | Feasibility Table 11.1; SRS/Design CN-05 |
| 8 | **Cross-references are fixed.** Human approval now cites NFR-07 and US-18 instead of FR-44. Sign-in roles are marked as Senior 2 (FR-58) and are never chosen at sign-in; the mock-up shows the role as read-only. The report mock-up button "Apply to new version" is now "Open draft v4", in line with US-18. | SRS §3.1 and §5.1; all UI mock-ups; Design §8.4.6 |
| 9 | **The UC-03 «include» UC-02 relationship is relabelled as a precondition.** | Use case diagram A; Design §3.2 |
| 10 | **Template leftovers are removed.** This covers the CSE327 references, TBD-4 (course code) and "OQ-01" (now TBD-1). | SRS; README |
| 11 | **Table numbers no longer skip.** Before, the lists ran 2.2, 2.4, 2.6 and so on, because longtable advanced the counter twice. | SRS; Phase 3 Design |
| 12 | **Grammar fixes.** "As a emergency" and "As a operations" now read "As an". Stray ".;" in the user-class table is removed. | SRS/Design user stories and user classes |
| 13 | **NFR-01 now says that large batches are split into chunks** that fit the model's token limits. | SRS |
| 14 | **GATSim is cited as its journal version** (Transportation Research Part C, 2026). | All bibliographies |
| 16 | **Paper Fig. 1 (context diagram) is now full-width** so it is readable; the paper stays at 7 pages. | Paper |
| 15 | **Two limitations are added:** the temperature was a constant 37 °C, against a 42–47 °C forecast for Hajj 2026; and a "reduced" alert verdict follows from the model's own equations. | Phase 4 §9.2 |

## Deliberately not changed (prototype will be enhanced later)

- Single-seed runs; how many pilgrims are AI-driven in each experiment; the plan A spacing of 90 minutes.
- The Mashaer metro is not modelled.
- ER and DFD design gaps: PILGRIM is not linked to a run; EVENT_LOG holds pilgrims only; DFD levels are not balanced.
- The 7-layer architecture has components without FRs.

## Build notes

- The SRS and Design `generated/` files were edited directly. If you regenerate them from a script, apply the same changes to that script, or the fixes will be lost.
- The term paper was compiled in Overleaf (7 pages).
- The feasibility study is now 29 pages; it was 28.

## Final check (23 Nov 2026, evening)

- All five documents compile with no errors, no undefined references and no text running into the margin.
- Fixed small overflows: Feasibility Table 5.3, SRS NFR and Stakeholder tables, Phase 3 data dictionary (Table 7.1).
- Term paper Fig. 1 redrawn for the two-column layout (`diagrams/context_paper.tex`), readable at print size; paper stays at 7 pages.

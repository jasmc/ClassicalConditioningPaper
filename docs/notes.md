# Writing notes

Use the [outline](outline.md) for reading order and [one record per subject](../../Analysis/docs/project-maintenance/analysis-and-paper.md#one-record-per-subject) for new material. These questions remain open. No proposal here authorizes changing a measure, cohort, figure or conclusion.

## Questions for the next revision

- **Introduction and protocols.** Check the primary sources for Delay conditioning and optovin against the [citation review](reviews/citations.md). Verify the timing of short pulses relative to the nearest conditioned stimulus. What evidence supports a statement about maintenance of baseline movement? Distinguish ongoing activity from a claim of stability or necessity.
- **Population Results.** Check the individual example, coverage, stimulus-aligned responses, post-stimulus immobility and reinforcement controls against the selected panels. For the [Figure 2 follow-up](../../Analysis/records/scientific-evidence/audits/2026-12-13-workflow.md#unscored-follow-up-for-r06), revisit the log difference versus ratio, aggregation order, extinction language and the exact contrast for 10 s Trace. Keep the 3 s supplement question open until the underlying evidence is selected.
- **Individual variation and timing.** Decide whether these questions belong in the main narrative. Check the classification criteria, validation, uncertainty, trial selection and availability of catch trials. Avoid using illustrative fish to establish a population effect.
- **Discussion and extensions.** Separate behavioral findings from proposed mechanisms. The older roadmap asks about MK-801, ca8/Purkinje-cell ablation, three-hour retention, puromycin, reacquisition and imaging. Establish the control comparisons and limits for each before expanding scope. Distinguish imaging compatibility from an imaging result.
- **Methods and terminology.** Check animals and husbandry, head fixation, stimuli, acquisition, exclusions, behavioral analysis, statistics and resource identifiers against [Methods](../../Analysis/docs/paper/methods/README.md). Reconcile names for phases, short and long stimuli, Delay and both Trace intervals across the draft and legends.

## Earlier material

The Manuscript Git checkpoint `8ceb4d2` retains the source material. For example, run `git show '8ceb4d2:Helpers/Paper.md'` in Manuscript to read a draft without restoring it to the working folder.

| Original path under `Helpers/` | Where to continue |
|---|---|
| `Paper_Scaffold.md`, `Paper.md` | [Outline](outline.md) and the questions above. The longer draft includes the earlier S1–S10 plan, Discussion outline and Methods checklist. |
| `List of Figures.md`, `List of Sup. Figures.md`, `Supplementary_Figure_Review_2026-09-24.md` | [Figure questions](outline.md#figure-questions) and the linked Analysis plans. Earlier numbers and panel assignments remain provisional. |
| `Milestones.md` | Discussion and extensions above. See the original for the proposed later figures and S11–S17. |
| `notes.tex` | [Original figure notes](#original-figure-notes) below. |
| `Citation-review.md` | [Citation review](reviews/citations.md) |
| `AI-workflow-review.md` | [Shared workflow audit](../../Analysis/records/scientific-evidence/audits/2026-12-13-workflow.md#manuscript-ai-review-checks) |
| `Agent_Prompts/` | Four retired prompts for claims, consistency, accuracy and language. Use the [shared procedure](../../Analysis/docs/project-maintenance/analysis-and-paper.md#carry-a-result-into-the-manuscript) for current reviews. |

Historical Analysis inventories and configuration files may cite these names or earlier section names. Use the cited revision for original line numbers. For example, the former `sections/Materialsandmethods.tex` is now [STAR Methods](../sections/09-star-methods.tex), with a changed preamble and numbering. The older exports `bibliography.bib` and `Bibliography/00_Paper.bib` survive at the same checkpoint. Use only [main.bib](../main.bib) for the draft.

## Original figure notes

These are historical suggestions copied from `notes.tex`. Treat imperative wording and figure numbers as part of the original notes. See the [alternative Figure 1 layout](../../Analysis/Plans/07_FIGURE_BUILD_TOOLS.md#alternative-figure-1-layout) for the related options and links to earlier sources.

```text
Remove from everywhere.

% Figure 1 Delay / Figure 2 Trace, pooled heatmaps, LTM and drug placement
% ../../Analysis/Plans/07_FIGURE_BUILD_TOOLS.md#alternative-figure-1-layout

% !!!! 3. Try Figure of CR dynamics with catch trials with only learners.
% !!!! Also, might consider just pooling all trials of Trace, cropping at US onset.



Remove SF about choice of conditions of the optovin stim.

Fig 1
B. CS-only is confusing.

Improve plot raw data. The CR is not obvious.
Show %change or z-score?

Improve labelling. Not Scaled Vigor. Colorbar with >= quantile, etc?

Mask bright after US in heatmaps (based on 5% fish…) if heatmaps persist.
Try log-scaling vigor values in the heatmaps and not truncate.
Invert color scheme.
Represent %reduction instead.

In plots with single fish lines, show always the mean or median.

Add more stats in Fig 3 with LME.

Fig 5 with raw data and vigor of learners and non-learners.

Fit exponential to learning trajectories… time constant, etc
Show non-learner examples with the model.

Try 10sTrace cr_window with 0—20 s!
```

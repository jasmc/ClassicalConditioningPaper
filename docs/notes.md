# Writing notes

Use the [outline](outline.md) for reading order and [one record per subject](../../Analysis/docs/project-maintenance/analysis-and-paper.md#one-record-per-subject) for new material. These questions remain open. No proposal here authorizes changing a measure, cohort, figure or conclusion.

## Discussion sources

For learning, vigor, the trace gap and timing, open the [thesis discussion points](<../../Paper Figures/Workspace/Shared Studies/studies/thesis-discussion/study.md>). Check each interpretation against the [current topic guide and evidence](../../Analysis/docs/paper/review.md) before drafting. Keep new scientific questions with their existing topic.

## Drafting pause

The author deferred the two full narratives until the figures are finished. Review the [primary figure pages](../sections/10-figure-legends.tex) and [exploratory v09 pages](../variants/delay-trace/sections/10-figure-legends.tex) with the same provisional prose. See the [evidence map](outline.md#figure-questions). The pre-draft text, manual notes and older methods remain available at Manuscript `c744621`.

- **Figures 1 and 2.** Confirm the final figures, panel order, clipping in the examples and placement of the 3 s supplement. The v09 study has blocks in G and profiles in H. [Exploratory v10](<../../Paper Figures/Workspace/Shared Studies/cross-figure-reviews/delay-trace-20261227-v10/legend.md>) reverses these and adds a drug panel. No change of selection was made.
- **Figures 3 and 4.** Individual classification, timing and catch analyses remain open. No active figure or conclusion for either. Decide whether the Delay profile already covers part of the timing question.
- **Cohort and coverage.** Final whole-fish exclusions and reporting of swimming time, quiet windows, incidental pulses and contributors are pending. The 10 s early-test difference alone cannot establish learning or a limit on the gap. A direct gap comparison would need to address shared controls, partial reinforcement and unequal windows.
- **Supporting evidence.** Baseline stability, the need for priming, the unconditioned response and violet-only specificity still need matched evidence. Leave mechanism, retention, reacquisition and imaging results out while their scope is unresolved. Retain the [earlier citation review](reviews/citations.md) for source limits.
- **Methods and declarations.** Confirm ages and genotypes by cohort, active versus wired LEDs, resource identifiers, lead contact, materials, data and code availability. Update captions, references, sample sizes and Table 1 together once the figures and cohort are settled.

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

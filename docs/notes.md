# Writing notes

Use the [outline](outline.md) for reading order and [one record per subject](../../Analysis/docs/project-maintenance/analysis-and-paper.md#one-record-per-subject) for new material. These questions remain open. No proposal here authorizes changing a measure, cohort, figure or conclusion.

## Discussion sources

These are writing prompts for [08 Discussion](../sections/08-discussion.tex), drawn from Chapter 3 and the General Discussion in the [June 2025 thesis notes](<../../Paper Figures/Workspace/Shared Studies/studies/thesis-discussion/study.md>). Pages refer to the thesis PDF. Check each idea against the [current evidence](../../Analysis/docs/paper/review.md) and the [drafting pause](#drafting-pause) before using it as a claim.

### Primary narrative

1. **Start with the preparation and examples.** Explain [what vigor captures](#what-vigor-captures) and what a quiet interval leaves unknown.
2. **Compare populations by measure.** For each readout, follow [Delay](#delay), [3 s Trace](#3-s-trace) and [10 s Trace](#10-s-trace) in order. Ask [what changed in each group](#what-changed-in-each-group) before comparing assays.
3. **Close with the limits of the comparison.** Address [training and individual variation](#training-and-individual-variation), then [what the gaps can tell us](#what-the-gaps-can-tell-us).

### Delay–Trace narrative

1. **Establish [Delay](#delay) first.** Move from the example to the paired and control populations. Explain [vigor](#what-vigor-captures) and [alternative explanations](#what-changed-in-each-group) here.
2. **Introduce the gap.** Ask what persists after cue offset in [3 s Trace](#3-s-trace). Then assess [10 s Trace](#10-s-trace) against its own controls.
3. **Close with [what the gaps can tell us](#what-the-gaps-can-tell-us).** Explain why the two comparisons cannot establish a learning threshold. Apply the same [limits on individual and training claims](#training-and-individual-variation).

### What vigor captures

- Could weaker movements coexist with more frequent bouts or more time swimming? Separate the three measures. (pp. 88, 115–116)
- A motionless interval has no within-bout vigor estimate. Could a vigor-only analysis miss the strongest suppression? (pp. 93–94, 130–131)
- Did priming make a change easier to detect, or could greater initial activity have affected learning? (pp. 118–119, 170–171)
- Could restraint limit escape and help explain why other preparations show increased movement or a slower heart rate? (pp. 122–123, 169–170)

### What changed in each group

- In Delay and 3 s Trace, did paired fish move less vigorously after training? Did controls move more vigorously during the cue? (pp. 103–105, 119)
- Compare each group’s change from before training to early test. How much does each contribute to the difference between groups? (pp. 94, 102–103)
- Could chance cue–pulse overlaps or the training context influence the unpaired response? (pp. 110, 129, 173)
- Could fish anticipate the still period that follows the evoked burst? Keep this explanation open. (pp. 93, 122–123)

### Delay

- A stationary cue removes the spatial information in a moving light. When cue offset and the expected pulse nearly coincide, which event could explain recovery? (pp. 81, 121)

### 3 s Trace

- Did suppression persist after the light went out, or did it deepen during the gap? Distinguish those explanations before discussing anticipation. (pp. 102, 112, 120)

### 10 s Trace

- Consider pre-training differences alongside early test. Weak group separation and selected examples leave the longest learnable interval unresolved. (pp. 105, 110, 120–121)

### Training and individual variation

- How do trial grouping and statistical sensitivity affect the first detectable difference? Avoid naming an exact acquisition trial. (pp. 107–109, 119–120)
- Could declining suppression during testing reflect a change in expression while the association persists? (pp. 79, 102–103, 119)
- Activity requirements can favor fish that continue swimming. Individual examples cannot estimate the fraction that learned. (pp. 110, 125, 130, 171)

### What the gaps can tell us

- Check the window definitions. The thesis compared cue plus gap at 3 s with gap alone at 10 s. Time to the next cue differed too. Use the current paper’s definitions and account for shared controls and partial reinforcement. (pp. 103, 172)
- What information about the cue could persist during the gap and guide movement? Leave this as a question until the timing evidence is settled. (pp. 174, 177)

### Questions to revisit after figure review

- **Timing.** Separate onset, strongest suppression and recovery. Did they shift together? (pp. 100–102, 120)
- **Individual timing.** Could a broad average reflect imprecise timing within fish or precise responses at different times across fish? (pp. 110, 124–125)
- **Catch trials.** Examine responses without the evoked burst. Could pooling catches conceal changes over training? (pp. 111–112, 131)
- **Cue extension.** Would extending the cue on catch trials separate recovery at light offset from recovery at the expected pulse? (pp. 171–172)
- **Training history.** Would gradually lengthening the gap change learning compared with starting at the full gap? (pp. 86, 120, 172)
- **Other readouts.** Could eye movements, heart rate or bout structure reveal changes that vigor misses? (pp. 173–174)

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

# Manuscript outline

Both planned manuscripts ask how pairing a visual cue with stimulation affects larval movement. The primary draft introduces the measurement first. The exploratory draft asks the question in Delay first, then asks what changes when a gap separates the stimuli.

| Draft | Figure 1 | Figure 2 | Supplement |
|---|---|---|---|
| **Primary** · [main.tex](../main.tex) · sole Overleaf draft | Protocols → individual examples | Delay → 3 s Trace → 10 s Trace, compared by measure | Supporting controls and checks by topic |
| **Delay–Trace** · [v09 proposal](../../Analysis/Plans/07_FIGURE_BUILD_TOOLS.md#L76) | Delay protocol → example → population | Trace timing → both gaps, each with controls | Individual 3 s Trace example |

This map starts from Manuscript `f91c370` and Analysis `afc3cc6`. The [figure records](../../Analysis/docs/paper/figures/README.md) and [scientific decisions](../../Analysis/docs/paper/decisions.md) govern selection. A frozen display fixes artwork and its legend within the recorded scope. Cohorts and interpretations can still be open. The [v09 study manifest](<../../Paper Figures/Workspace/Shared Studies/cross-figure-reviews/delay-trace-20261227-v09/manifest.json>) records an exploratory alternative only. No selections change here.

## Reading order planned after figure review

Share a passage only when the evidence, meaning and references agree. Give each draft its own transitions, panel calls and conclusions. Each should stand alone in the Current Biology layout.

| Passage | Primary | Delay–Trace |
|---|---|---|
| [Title and byline](../main.tex#L83) | Lead with the preparation and behavioral question. Reserve “predictive” for a supported timing claim. | Ask whether the association extends across a gap. Share author details. |
| [01 Summary and keywords](../sections/01-summary.tex) | Introduce the readout, then the three comparisons. | Start with Delay and report each Trace comparison separately. Check specificity, extinction and the 10 s conclusion in both. |
| [02 Introduction](../sections/02-introduction.tex) | Share the rationale for larval conditioning. [Close](../sections/02-introduction.tex#L15) with how the assay measures behavior. | Use the same background, then motivate the progression from overlap to a gap. |
| [03 Results · protocols](../sections/03-results-protocols.tex) | Explain setup, short pulses, unpaired controls and all schedules before the examples. | Share setup and control logic. Show only Delay here, followed by its population results from 04. Defer Trace timing. |
| [04 Results · population](../sections/04-results-population.tex) | Compare heatmaps, blocks and trial trajectories in turn across assays. Distinguish cue responses from reactions to stimulation. | Introduce both gaps, compare each with matched controls and point to the example in the supplement. Rework the heading and transitions. |
| [05 Individuals](../sections/05-results-learner-classification.tex) · [06 Dynamics](../sections/06-results-response-dynamics.tex) · [07 Mechanisms and memory](../sections/07-results-mechanisms-and-memory.tex) | [Commented out](../main.tex#L133). Keep all three on hold. | Same scope. A descriptive profile in Figure 1 does not activate 06. |
| [08 Discussion](../sections/08-discussion.tex) | Interpret the measurement and its limits across protocols. Avoid claims about rates or timing based on the trial bands. | Interpret Delay first, then the limits of each gap comparison. Share supported limitations. Hold [mechanisms and retention](../sections/07-results-mechanisms-and-memory.tex) while 07 is unresolved. |
| [Resource availability](../main.tex#L268) and [references](../main.bib) | Share confirmed declarations and bibliography. Lead contact, materials, data and code statements remain open. | Check that declarations cover v09 inputs. Check citations and first-use numbering independently in each draft. |
| [09 STAR Methods](../sections/09-star-methods.tex) | Share verified resources, preparation, schedules, tracking and common analyses. Match examples and population methods to the panels below. | Add the Delay profile method and supplement example provenance. Keep cohort and exclusion details specific to each analysis. |

## Figure questions

The [primary captions](../sections/10-figure-legends.tex) and [v09 captions](../variants/delay-trace/sections/10-figure-legends.tex) accompany the draft exports. Both proofs currently share the text and Table 1. See [the drafting pause](notes.md#drafting-pause) before developing separate narratives.

### Which observations belong together?

| Question | Primary display and legend | Exploratory v09 display and legend |
|---|---|---|
| How are stimuli scheduled? | [1A–C · 16 Dec v01](<../../Paper Figures/Workspace/Figures/figure-01/frozen/figure-01-robust-z-score-20261216-v01/figure-01-robust-z-score-20261216-v01-legend.md#L3>) covers preparation, all timings and phases. | [1A–C](<../../Paper Figures/Workspace/Shared Studies/cross-figure-reviews/delay-trace-20261227-v09/legend.md#L9>) introduces Delay. [2A](<../../Paper Figures/Workspace/Shared Studies/cross-figure-reviews/delay-trace-20261227-v09/legend.md#L34>) introduces the gaps. Match [protocols](../sections/09-star-methods.tex#L57) to nominal and logged times. |
| What does one fish show? | [1D–H · v01](<../../Paper Figures/Workspace/Figures/figure-01/frozen/figure-01-robust-z-score-20261216-v01/figure-01-robust-z-score-20261216-v01-legend.md#L5>) shows 3 s Trace angle and scaled vigor in D–E, then control, Delay and 3 s Trace heatmaps in F–H. | [1D–E](<../../Paper Figures/Workspace/Shared Studies/cross-figure-reviews/delay-trace-20261227-v09/legend.md#L11>) uses Delay fish `20221115_07`. [Figure 2 supplement A–B](<../../Paper Figures/Workspace/Shared Studies/cross-figure-reviews/delay-trace-20261227-v09/legend.md#L38>) shows traces from 3 s fish `20230419_10`. Examples illustrate the readout only. |
| How does the population vary? | [2A–I · 16 Dec v02](<../../Paper Figures/Workspace/Figures/figure-02/frozen/figure-02-event-windows-20261216-v02/figure-02-event-windows-20261216-v02-legend.md#L3>) uses Delay, 3 s and 10 s in that order. A–C show pooled heatmaps, D–F blocks and G–I trial trajectories. | [Delay 1F, G, I](<../../Paper Figures/Workspace/Shared Studies/cross-figure-reviews/delay-trace-20261227-v09/legend.md#L13>) and [Trace 2B–C, D–E, F–G](<../../Paper Figures/Workspace/Shared Studies/cross-figure-reviews/delay-trace-20261227-v09/legend.md#L34>) follow the same measure order. Retain the [6 Dec blocks and 7 Dec trajectories](<../../Paper Figures/Workspace/Shared Studies/cross-figure-reviews/delay-trace-20261227-v09/legend.md#L46>) as provisional evidence. |
| What happens within a cue? | No equivalent in the opening pair. Review overlap with 06 and Figure 4 before adding timing claims. | [Delay 1H](<../../Paper Figures/Workspace/Shared Studies/cross-figure-reviews/delay-trace-20261227-v09/legend.md#L15>) uses G’s eligible fish and trials. [v09 profiles](<../../Processed Data/paper-behavioral-reanalysis/delay-phase-profiles-20261227-v09/manifest.json>) describe intensity while moving. Quiet bins are undefined and contributors vary. Report bin eligibility, baseline centering, fish weighting and resampling separately. H cannot establish onset or replace G. |

### Evidence for the provisional text

- [Table 1](../main.tex#L100) uses the [7 December version lock](<../../Paper Figures/Workspace/Figures/figure-02/assembly/versions/figure-02-event-windows-20261207-v1/version-lock.json>). In each assay folder, use `fish-blocks.csv` for early-test medians, `paired-block-changes.csv` for within-fish changes and `block-Holm18.csv` for the two-sided group tests. See [Delay](<../../Paper Figures/Workspace/Figures/figure-02/assembly/versions/figure-02-event-windows-20261207-v1/delay/block-Holm18.csv>), [3 s Trace](<../../Paper Figures/Workspace/Figures/figure-02/assembly/versions/figure-02-event-windows-20261207-v1/trace3/block-Holm18.csv>) and [10 s Trace](<../../Paper Figures/Workspace/Figures/figure-02/assembly/versions/figure-02-event-windows-20261207-v1/trace10/block-Holm18.csv>).
- [Block methods](../sections/09-star-methods.tex#L81) use fixed windows from the [6 December parent](<../../Paper Figures/Workspace/Figures/figure-02/assembly/versions/figure-02-presentation-289-20261206-v2/fish-trials.parquet>). The [trial analysis](../../Analysis/docs/paper/figures/figure-02/current-methods.md#L8) applies 100 ms margins. Both describe log differences during movement. The [10 s review](../../Analysis/records/scientific-evidence/audits/2026-12-13-workflow.md#unscored-follow-up-for-r06) distinguishes the early-test contrast from change across blocks.
- The [v09 profile table](<../../Processed Data/paper-behavioral-reanalysis/delay-phase-profiles-20261227-v09/profiles.csv>) supplies 1H. Page 2 of the alternative Figure 2 file holds the individual Trace example. The two-file layout keeps the same Overleaf paths. The original SVGs, legends and scientific selections stay with their respective packages.

### Which later figures belong in both drafts?

- **[Figure 3](../main.tex#L161) · individual variation.** The [16 Dec v01 legend](<../../Paper Figures/Workspace/Figures/figure-03/frozen/figure-03-delay-expression-cs-us-20261216-v01/figure-03-delay-expression-cs-us-20261216-v01-legend.md>) describes Delay intensity, time moving and examples in A–E. The planned A–G classification needs [cohort and method decisions](../../Analysis/docs/paper/figures/figure-03/README.md), uncertainty and validation before it can enter Results or STAR Methods.
- **[Figure 4](../main.tex#L170) · timing.** Compare the [7 Dec ten-trial and catch drafts](../../Analysis/docs/paper/figures/figure-04/README.md#L7) using their [version legends](../../Analysis/docs/paper/figures/figure-04/version-legends.md). Resolve trial selection, expected stimulus alignment, scoring windows and overlap with v09 1H before choosing panels or describing a timing result.

Use the [main figure plan](../../Analysis/Plans/08_FIRST_RELEASE_FIGURES_1_TO_4.md) for selections and release checks. The [supplement plan](../../Analysis/Plans/09_SUPPLEMENTARY_FIGURES.md) owns scope by parent figure. The [September panel catalogue](../../Analysis/records/repository-history/2026-12-06-panel-catalog.md#L79) maps the former S1–S8 suggestions, including optovin, baseline activity, violet-only controls, stimulus alignment, coverage, individual variation, timing and visual stimulus robustness. Other drafts used different numbers. Refer to the subject until numbering is approved.

See [open writing questions](notes.md) and [editorial decisions](editorial-decisions.md).

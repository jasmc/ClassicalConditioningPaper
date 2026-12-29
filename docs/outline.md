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
| [05 Individuals](../sections/05-results-learner-classification.tex) · [06 Dynamics](../sections/06-results-response-dynamics.tex) · [07 Mechanisms and memory](../sections/07-results-mechanisms-and-memory.tex) | [Commented out](../main.tex#L115). Keep all three on hold. | Same scope. A descriptive profile in Figure 1 does not activate 06. |
| [08 Discussion](../sections/08-discussion.tex) | [Thesis prompts in measurement order](notes.md#primary-narrative). Interpret the measurement and its limits across protocols. Avoid claims about rates or timing based on the trial bands. | [Thesis prompts in assay order](notes.md#delaytrace-narrative). Interpret Delay first, then the limits of each gap comparison. Share supported limitations. Hold [mechanisms and retention](../sections/07-results-mechanisms-and-memory.tex) while 07 is unresolved. |
| [Resource availability](../main.tex#L250) and [references](../main.bib) | Share confirmed declarations and bibliography. Lead contact, materials, data and code statements remain open. | Check that declarations cover v09 inputs. Check citations and first-use numbering independently in each draft. |
| [09 STAR Methods](../sections/09-star-methods.tex) | Share verified resources, preparation, schedules, tracking and common analyses. Match examples and population methods to the panels below. | Add the Delay profile method and supplement example provenance. Keep cohort and exclusion details specific to each analysis. |

## Figure questions

The [primary captions](../sections/10-figure-legends.tex) accompany the [29 December working proof](<../../Paper Figures/Workspace/Shared Studies/cross-figure-reviews/main-proof-20261229-v01/manifest.json>). Read the [main figure review](<../../Paper Figures/Workspace/Shared Studies/cross-figure-reviews/main-proof-20261229-v01/main-figure-review.md>) before carrying any result across drafts. The [v09 captions](../variants/delay-trace/sections/10-figure-legends.tex), its population table, windows and S12 represent the older pooled analysis. Preserve that draft for historical comparison only. The [drafting pause](notes.md#drafting-pause) still applies.

### Which observations belong together?

| Question | Primary display and legend | Exploratory v09 display and legend |
|---|---|---|
| How are stimuli scheduled? | [1A–C · 16 Dec v01](<../../Paper Figures/Workspace/Figures/figure-01/frozen/figure-01-robust-z-score-20261216-v01/figure-01-robust-z-score-20261216-v01-legend.md#L3>) covers preparation, all timings and phases. | [1A–C](<../../Paper Figures/Workspace/Shared Studies/cross-figure-reviews/delay-trace-20261227-v09/legend.md#L9>) introduces Delay. [2A](<../../Paper Figures/Workspace/Shared Studies/cross-figure-reviews/delay-trace-20261227-v09/legend.md#L34>) introduces the gaps. Match [protocols](../sections/09-star-methods.tex#L57) to nominal and logged times. |
| What does one fish show? | [1D–H · signed E](<../../Paper Figures/Workspace/Shared Studies/cross-figure-reviews/main-proof-20261229-v01/figure-01-legend.md>) keeps the selected fish and shows all defined vigor deviations. S11 retains the earlier scale. | [1D–E](<../../Paper Figures/Workspace/Shared Studies/cross-figure-reviews/delay-trace-20261227-v09/legend.md#L11>) uses Delay fish `20221115_07`. [Figure 2 supplement A–B](<../../Paper Figures/Workspace/Shared Studies/cross-figure-reviews/delay-trace-20261227-v09/legend.md#L38>) shows traces from 3 s fish `20230419_10`. Examples illustrate the readout only. |
| How does the population vary? | [2A–I · main proof](<../../Paper Figures/Workspace/Shared Studies/cross-figure-reviews/main-proof-20261229-v01/figure-02-legend.md>) uses fully reinforced 3 s Trace and the v13 group comparisons. | [Delay 1F, G, I](<../../Paper Figures/Workspace/Shared Studies/cross-figure-reviews/delay-trace-20261227-v09/legend.md#L13>) and [Trace 2B–C, D–E, F–G](<../../Paper Figures/Workspace/Shared Studies/cross-figure-reviews/delay-trace-20261227-v09/legend.md#L34>) follow the same measure order. Retain the [6 Dec blocks and 7 Dec trajectories](<../../Paper Figures/Workspace/Shared Studies/cross-figure-reviews/delay-trace-20261227-v09/legend.md#L46>) as provisional evidence. |
| What happens within a cue? | No equivalent in the opening pair. Review overlap with 06 and Figure 4 before adding timing claims. | [Delay 1H](<../../Paper Figures/Workspace/Shared Studies/cross-figure-reviews/delay-trace-20261227-v09/legend.md#L15>) uses G’s eligible fish and trials. [v09 profiles](<../../Processed Data/paper-behavioral-reanalysis/delay-phase-profiles-20261227-v09/manifest.json>) describe intensity while moving. Quiet bins are undefined and contributors vary. Report bin eligibility, baseline centering, fish weighting and resampling separately. H cannot establish onset or replace G. |

### Evidence for the provisional text

- [Primary Table 1](../sections/04-results-population.tex) uses [block medians](<../../Processed Data/paper-behavioral-reanalysis/figure-02-full-reinforcement-20261228-v01/block-summaries.csv>), [paired changes and tests](<../../Processed Data/paper-behavioral-reanalysis/figure-02-full-reinforcement-20261228-v01/primary-tests.csv>) and [both margins](<../../Processed Data/paper-behavioral-reanalysis/figure-02-full-reinforcement-20261228-v01/holm18.csv>). The primary analysis uses a 100 ms margin. The [variant table](../variants/delay-trace/sections/04-results-population.tex) retains its historical roster and fixed windows.
- [Primary block and trial methods](../sections/09-star-methods.tex#L81) use the same event windows. For [trial gaps and changes](<../../Paper Figures/Workspace/Shared Studies/cross-figure-reviews/main-proof-20261229-v01/figure-02-legend.md>), distinguish separation at a cue from a change relative to Pre. The [review decision](../../Analysis/docs/paper/decisions.md#figure-2--fixed-3-s-trace-conditioning-28-december-2026) restricts the 3 s population. No freeze or whole-fish decision follows from a proof.
- The [v09 profile table](<../../Processed Data/paper-behavioral-reanalysis/delay-phase-profiles-20261227-v09/profiles.csv>) supplies 1H. The individual Trace example moved from the second page of the alternative Figure 2 export to S11 in both drafts. The original SVGs, legends and scientific selections stay with their respective packages.

### Supplementary figures in the shared proof

The [supplement and captions](../sections/11-supplementary-figures.tex) use provisional numbers for the [27 December working collection](<../../Paper Figures/Workspace/Figures/figure-01/assembly/studies/supplements/README.md>). The primary S12 uses the corrected roster. Its three rows pair the two axes for each assay from the unmodified contrast sheet, with the original scale and shared tick labels repeated at a larger size. The historical 3 s pulse-screen fit predates the schedule restriction. Use the linked manifests to recover the exact source files and numerical runs. The PDFs reproduce the source SVGs using Edge. The two trial volumes are unmodified.

| Draft numbers | Subject and source |
|---|---|
| S1, S2, S4 | [Recorded schedule, shared-time schematic and pulse-aligned heatmaps](<../../Paper Figures/Workspace/Figures/figure-01/assembly/studies/supplements/schedule-and-trials-20261227-v05/manifest.json>) |
| S3, S8 | [Individual bouts and one-second pause definition](<../../Paper Figures/Workspace/Figures/figure-01/assembly/studies/supplements/schedule-and-recovery-20261227-v02/manifest.json>) |
| S5 | [Pre-cue swimming and vigor](<../../Paper Figures/Workspace/Figures/figure-01/assembly/studies/supplements/schedule-and-swimming-20261227-v01/manifest.json>) |
| S6, S7 | [Recovery and individual pause thresholds](<../../Paper Figures/Workspace/Figures/figure-01/assembly/studies/supplements/schedule-and-recovery-20261227-v04/manifest.json>) |
| S9, S10 | [Interbout intervals and threshold sensitivity](<../../Paper Figures/Workspace/Figures/figure-01/assembly/studies/supplements/schedule-and-intervals-20261227-v03/manifest.json>) |
| S11 | [3 s Trace example and legend](<../../Paper Figures/Workspace/Figures/figure-02/assembly/studies/supplements/trace-example-20261227-v01/legend.md>) · [source](<../../Paper Figures/Workspace/Figures/figure-02/assembly/studies/supplements/trace-example-20261227-v01/manifest.json>) |
| S12 primary | [Trial gaps and changes from mean Pre](<../../Paper Figures/Workspace/Shared Studies/cross-figure-reviews/main-proof-20261229-v01/figure-s12.png>) · [definitions and data](<../../Paper Figures/Workspace/Shared Studies/cross-figure-reviews/main-proof-20261229-v01/figure-02-legend.md>) |
| S12 v09, S13 both | [Control timing checks and cohort differences](<../../Paper Figures/Workspace/Shared Studies/cross-figure-reviews/control-us-screen-20261227-v01/README.md>) · [source](<../../Paper Figures/Workspace/Shared Studies/cross-figure-reviews/control-us-screen-20261227-v01/manifest.json>) |
| S14, S15 | [Control and Delay records for all acquisition cues](<../../Paper Figures/Workspace/Figures/figure-01/assembly/studies/supplements/schedule-and-trials-20261227-v05/Trials.md>) |

Use the latest indexed schedule views. The earlier combined response sheet is represented by its separate bout and heatmap views. S13 is a sensitivity analysis with distinct rosters. It leaves the main Figure 3 decision open.

### Which later figures belong in both drafts?

- **[Figure 3](../main.tex#L143) · individual variation.** The [16 Dec v01 legend](<../../Paper Figures/Workspace/Figures/figure-03/frozen/figure-03-delay-expression-cs-us-20261216-v01/figure-03-delay-expression-cs-us-20261216-v01-legend.md>) describes Delay intensity, time moving and examples in A–E. The planned A–G classification needs [cohort and method decisions](../../Analysis/docs/paper/figures/figure-03/README.md), uncertainty and validation before it can enter Results or STAR Methods.
- **[Figure 4](../main.tex#L152) · timing.** Compare the [7 Dec ten-trial and catch drafts](../../Analysis/docs/paper/figures/figure-04/README.md#L7) using their [version legends](../../Analysis/docs/paper/figures/figure-04/version-legends.md). Resolve trial selection, expected stimulus alignment, scoring windows and overlap with v09 1H before choosing panels or describing a timing result.

Use the [main figure plan](../../Analysis/Plans/08_FIRST_RELEASE_FIGURES_1_TO_4.md) for selections and release checks. The [supplement plan](../../Analysis/Plans/09_SUPPLEMENTARY_FIGURES.md) owns scope by parent figure. The [September panel catalogue](../../Analysis/records/repository-history/2026-12-06-panel-catalog.md#L79) maps the former S1–S8 suggestions, including optovin, baseline activity, violet-only controls, stimulus alignment, coverage, individual variation, timing and visual stimulus robustness. Other drafts used different numbers. Refer to the subject until numbering is approved.

See [open writing questions](notes.md) and [editorial decisions](editorial-decisions.md).

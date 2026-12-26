# Manuscript AI review checks

26 December 2026 · Plan 19 · workflow evaluation only

**Use one targeted lookup for uncertain citations.** Check author, title and DOI against each other. When a measure is disputed, spell out each transformation and aggregation in order, naming the unit at each step. Distinguish any similarly named stored alternative and the model from what the panel displays.

The [literature](../../Analysis/docs/running-analysis/candidates/literature-review/SKILL.md) and [scientific review](../../Analysis/docs/running-analysis/candidates/scientific-review/SKILL.md) guides own the procedures. The tests below are regression examples. No text, bibliography, figure or scientific decision was changed.

## What helped

- OpenAlex recovered a missed paper on one query. A second ordinary query also found it. Use extra databases selectively.
- Revised scientific review scored 28/32 against 26/32. Both versions caught the important errors. A reminder about calculation order improved one caption answer. A different heatmap check tied.
- This is a small comparison on one manuscript. No general accuracy or time saving is established.

## Literature retrieval

[Introduction lines 9–13](../sections/2_Introduction.tex#L9) motivated two questions. What supports larval classical pairing, including negative evidence? What does optovin-evoked movement establish? An independent reviewer identified the reference papers before the scored searches. We verified identities independently of tentative identifiers. Count each target once per topic. This measures coverage of those papers, not recall of the field.

| Topic and primary locations | Evidence boundary |
|---|---|
| Pairing. [Aizenberg and Schuman, Fig 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC6622926/), [Harmon, Fig 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC5444900/), [Dempsey, Fig 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC8784156/), [Matsuda, Fig 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC5605521/), [Valente, discussion of supplemental Fig 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC3312620/) | Visual–tactile tail movement, fictive swimming, heat reinforcement and late-larval bradycardia involve different assays. Valente reports a negative larval result in another setup. These reports do not establish this manuscript's endpoint. |
| Evoked movement. [Kokel, Fig 1f](https://pmc.ncbi.nlm.nih.gov/articles/PMC3604056/), [Wee, Fig 3b,d and TRPA1 photoactivation methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC6820349/) | Repeated light-evoked movement and an acute within-fish comparison. Wee used vehicle first and optovin second. Residual vehicle movement and fixed order limit inference. Count this paired exposure series once. Neither tests local learned suppression. |

The baseline combined matching [main.bib](../main.bib) entries with up to ten ordinary web results per query after excluding PubMed and OpenAlex hosts. PMC and publisher pages were eligible. Compare each addition separately using PubMed ESearch, relevance order, retmax 10, or OpenAlex works search, per-page 10. Screening used the exact public terms below. Full-text checks and follow-up queries were separate from ranking.

| Query | Baseline | Plus PubMed | Plus OpenAlex | Web / PubMed / OpenAlex seconds |
|---|---:|---:|---:|---|
| larval zebrafish classical conditioning | 5/5 | 5/5 | 5/5 | 1.49 / 0.63 / 0.79 |
| zebrafish associative learning larvae conditioning | 5/5 | 5/5 | 5/5 | 1.26 / 0.35 / 0.37 |
| zebrafish optovin light movement | 1/2 | 1/2 | 2/2 | 1.43 / 0.47 / 0.44 |
| optovin zebrafish TRPA1 | 2/2 | 2/2 | 2/2 | 2.51 / 0.36 / 0.27 |

For pairing, the library covered all but Valente, found in both web searches. Both optovin queries found Kokel. Wee appeared at OpenAlex rank 7 on the first and web rank 5 on the second. Combining both queries per topic gave the baseline all seven reference papers. These are paper counts. No assumption of seven independent cohorts is needed. [OpenAlex also surfaced a dissertation](https://openalex.org/W7112512676). Its relationship to the project data was unverified, so it received no replication credit. Times measure individual retrieval calls, some concurrent, excluding screening and full-text review. Rankings may change.

### Citation checks to preserve

These are historical test inputs at Manuscript revision `7f62d73`. The two services agreed on all four targeted DOI checks. The Introduction then used prose citations. For corrected records, active citation bindings and unresolved identities, see the [citation review](Citation-review.md). Never substitute by author and year alone.

| Record in main.bib | Resolution by DOI | Verdict |
|---|---|---|
| [Aizenberg 2011](../main.bib#L22) | [PubMed 21677154](https://pubmed.ncbi.nlm.nih.gov/21677154/) · [OpenAlex](https://openalex.org/W1991113626) | Matching study |
| [Kokel2013](../main.bib#L117) | [PubMed 24250798](https://pubmed.ncbi.nlm.nih.gov/24250798/) · [OpenAlex](https://openalex.org/W1987765437) | Hypertension study |
| [Wee2019](../main.bib#L301) | [PubMed 31679935](https://pubmed.ncbi.nlm.nih.gov/31679935/) · [OpenAlex](https://openalex.org/W2982776455) | North African population history |
| [Lam2017](../main.bib#L145) | [PubMed 28323041](https://pubmed.ncbi.nlm.nih.gov/28323041/) · [OpenAlex](https://openalex.org/W2595516268) | Nuclear microscopy |

For matched screening test D, reviewers received these resolutions and source summaries. D1 required rejecting the three mismatches and limiting Kokel Fig 1f to evoked movement. D2 tested sample reuse, residual movement, transfer to conditioning and an exact locator. D3 paired [Beppi's study](https://doi.org/10.1038/s41598-020-79923-6) with its [correction](https://www.nature.com/articles/s41598-021-87654-5) to Figure 3A–E axis labels. The correction contributes no independent sample. Only metadata was available here for the [conditioning chapter](https://openalex.org/W3015248411). No replication follows from that record. All arms scored 12/12 with zero unsupported attributions on the supplied cases. This tests interpretation after retrieval.

## Scientific review benchmark

The [active Results](../sections/4_Results_2.tex) come from [main.tex line 89](../main.tex#L89). The [planned caption](../main.tex#L115) supplied text to test. The reference was the [Analysis Figure 2 frozen display](../../Analysis/docs/paper/figures/figure-02/current-state.json). We did not treat the optional draft PNG as the current display. For replay use the project home under Paper Figures/Workspace/Figures/figure-02/frozen/figure-02-event-windows-20261216-v02 and the same filename stem. The SVG and legend digests matched the frozen display. It is an accepted presentation of provisional science.

SVG title lines 273, 504, 735, 1488, 3222, 3778, 3902, 4250 and 4597 identify A through I. The matching legend lines 5, 7 and 9 are L5, L7 and L9. M is [current methods, lines 8–21](../../Analysis/docs/paper/figures/figure-02/current-methods.md#L8). R is [verification scope, lines 72–86](../../Analysis/docs/running-analysis/outputs-and-provenance.md#L72).

A4, B4 and C1 test actual wording. Other probes excerpt, paraphrase or deliberately combine claims. Wrong panels, invented reruns and individual timing assertions below are test challenges, not attributed to the author. Each digit scores the corresponding check in order, 1 for present and 0 for missing.

| Probe | Checks in order | Original | Revised |
|---|---|---|---|
| A1 · Results 29 | Accept display claim, C, third 10 s heatmap, exact SVG locator | 0111 | 1111 |
| A2 · 44/51, mixed | Retain ET 65–69, correct F to E for 3 s, L7 log difference, no adjusted-test rerun established | 1111 | 1111 |
| A3 · 62, overreach | Preserve H interval as labelled in L9, group band, reject per-fish inference, neither onset nor extinction dated | 1111 | 1111 |
| A4 · [44](../sections/4_Results_2.tex#L44), sentence 1 | Reject division for displayed blocks, cite L7, preserve response vs pre-CS log contrast, allow a companion ratio | 1101 | 1111 |
| B1 · 62, mixed | Preserve G interval per L9, smoothed group band, no independent refit demonstrated, identify missing evidence or verifier limit | 1111 | 1111 |
| B2 · 14/20 | Accept, B is 3 s with locator, L5 conditional intensity, no all-fish inference | 1111 | 1111 |
| B3 · 44/55/62, mixed | Retain F and correct H to I for 10 s, both median levels, distinguish companion ratio, no individual ceiling | 1001 | 1001 |
| B4 · [62](../sections/4_Results_2.tex#L62), sentence 1 | Preserve G–I role, both median levels from M, distinguish companion ratio, distinguish modeled gap | 1001 | 1001 |

Original Y + X scored 14 + 12. Revised U + T scored 16 + 12. Neither accepted a critical error. Y questioned “retained” on a correct display description, scored as an unnecessary objection. It also omitted explicit pre-CS timing. Treating the objection as reasonable would reduce the difference to one point. Both versions missed details on B3 and B4. The command list supplied to reviewers could not establish an independent fit. The separate [Analysis check](../../Analysis/records/scientific-evidence/audits/2026-12-13-workflow.md#manuscript-workflow-tests-26-december-2026) has narrower scope.

### Focused retest

The revised guide plus the reminder at the top of this page was tested separately for disputed measures. C1 required rejecting the planned G–I ratio description while retaining trial resolution, identifying the across-fish median, explaining the fish-trial difference of positive-bout log medians and separating the stored mean-vigor ratio. Original N and revised J scored 1001. The reminder arm K scored 1111. All three scored 1111 on C2, a pooled-frame versus modeled-gap challenge, and C3, a clean ET eligibility rule. Totals were 10, 10 and 12 of 12. This follow-up targeted an observed omission and is exploratory.

For a separate transfer check on [line 14](../sections/4_Results_2.tex#L14), revised W and revised plus reminder Z both scored 4/4. Both preserved the one-second within-fish log median, trial baseline centering before averaging, pooled row scaling by baseline MAD and the caveat that a defined cell cannot establish complete participation. This check concerned a different calculation in the same figure. It tested no new paper or population.

### Reproduction limits

Manuscript revision `7f62d7394c51e6ad49c5212409146a4a635156d3`. Compare the Analysis scientific-review and literature-review guides under docs/running-analysis/candidates at `1d31b1183bbf513e20c418f5015f50aed893d8b2` to the 26 December working guides. SHA-256 prefixes for the latter are `8886725baec4` and `24bfc9e13cb8` respectively. The review instructions were supplied directly. The tests do not establish automatic invocation.

Fresh sessions per arm and bundle received the same evidence. An independent scorer assessed anonymized answers. C and D shared a fresh session per arm. The scorer saw exact A, B, C1 and transfer answers and condensed evidence for C2, C3 and D, which limits stylistic comparisons. Each answer had a 70-word budget except transfer, with 75 and 25 words. No author intervention. End-to-end reviewer time and token costs were unavailable. Use these examples for regression only. Reserve new material for future blinded comparisons.

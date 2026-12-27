# Manuscript citation review

26 December 2026 · [main.tex](../../main.tex) · [main.bib](../../main.bib) · baseline `7f62d7394c51e6ad49c5212409146a4a635156d3`, original bibliography SHA-256 `ff89508513bf24414992170130d553178b46e5c21f98c490a6a1406df7790282`.

**Disposition.** Of 25 original records, 13 DOIs identified the named work, seven identified different works, four returned 404 from both Crossref and the DOI handle service, and one was a book. Eight replacements below support specific passages. Three uncited, unresolved records are preserved at the end. A failed identifier lookup alone does not establish that a publication never existed.

**Method.** Compared titles, authors, venues, publication dates and pagination using [Crossref](https://api.crossref.org/works/10.1038/nchembio.1183), [DOI handles](https://doi.org/api/handles/10.1038/nchembio.1183), PubMed and publisher records. Searched author, year, topic and distinctive title words, then checked stimulus, species, age, preparation, controls and endpoint against full text or indexed summaries. Independent readers checked the introduction, optovin and methods. Locators below distinguish figures and methods from abstract or review support. Coverage of corrections, supplements and paywalled text is incomplete. The local Zotero service did not respond. Candidate matches establish support for the revised sentence, not the author's original intent.

## Repaired identifiers

| Replacement under existing key | Old DOI | Old resolution |
|---|---|---|
| [Kokel2013](https://doi.org/10.1038/nchembio.1183) | `10.1371/journal.pone.0078567` | [Peer, hypertension](https://pubmed.ncbi.nlm.nih.gov/24250798/) |
| [Lam2017](https://doi.org/10.1038/s41598-017-11791-z) | `10.1016/j.ymeth.2017.03.013` | [Schmid, nuclear imaging](https://pubmed.ncbi.nlm.nih.gov/28323041/) |
| [Wee2019](https://doi.org/10.1038/s41593-019-0452-x) | `10.1016/j.cub.2019.09.050` | [Serra-Vidal, population history](https://pubmed.ncbi.nlm.nih.gov/31679935/) |
| [Martins2016](https://doi.org/10.1089/zeb.2015.1198) | `10.3791/54872` | [Griffin, human soft tissue](https://pubmed.ncbi.nlm.nih.gov/28060331/) |
| [Portugues2011](https://doi.org/10.3389/fnsys.2011.00072) | `10.1038/nmeth.2099` | [Yang, peptide identification](https://pubmed.ncbi.nlm.nih.gov/22772728/) |
| [Burgess2007](https://doi.org/10.1242/jeb.003939) | `10.1523/JNEUROSCI.1373-07.2007` | 404 at both services |
| [Hughes1998](https://doi.org/10.1017/s095252389815602x) | `10.1002/(SICI)1097-4695(19981105)37:2<275::AID-NEU8>3.0.CO;2-0` | 404 at both services |
| [Prober2006](https://doi.org/10.1523/jneurosci.4332-06.2006) | `10.1126/science.1122622` | 404 at both services |

All eight needed changes beyond the DOI. In particular, Lam was originally cited only in the commented screen at [main.tex L187](../../main.tex). Its pulse-duration experiment is the basis for using this paper. The 2011 embedding paper and 2014 imaging paper are distinct.

The other original keys with active citations are Aizenberg, Dempsey, Harmon, Hinz, Marques, Matsuda, Najac, Palumbo and Westerfield. Their evidence is below. [Marques](https://pubmed.ncbi.nlm.nih.gov/29307558/) required correction of author names and the electronic page range. [Westerfield](https://zfin.org/ZDB-PUB-101222-53) is the fifth edition. Filled missing BibTeX year and journal fields where metadata used other field names.

Five verified records have no active citation. [Ahmed](https://pubmed.ncbi.nlm.nih.gov/32392472/) concerns hippocampal temporal association, [Krakauer](https://pubmed.ncbi.nlm.nih.gov/28182904/) behavioral analysis (February issue), [Wee 2022](https://pubmed.ncbi.nlm.nih.gov/35545618/) isolation and appetite, and [Zocchi](https://pubmed.ncbi.nlm.nih.gov/39719697/) threat learning. Kept the [Paoli preprint](https://doi.org/10.1101/2025.02.13.638047) distinct from the [journal version](https://doi.org/10.1038/s41467-026-76267-z). No active claim was assigned to these works.

## What the sources support

This review predates the shared provisional draft. Manuscript line numbers here and below refer to the earlier text available at `c744621`. Links to the manuscript open the current files. The [updated detector description](../../sections/09-star-methods.tex) uses the December method. The provisional draft leaves unsupported extensions out.

The Introduction used plain author–year text. Fourteen previously absent works were matched by context. Rihel and Nelson supply more specific evidence. Each active citation now has a bibliography key. References attached to local protocols are limited to the relevant precedent.

| Passage | Evidence and scope |
|---|---|
| [Introduction 3](../../sections/02-introduction.tex) | [Pavlov, lectures II–III](https://psychclassics.yorku.ca/Pavlov/lecture2) for the conditioning procedure. [Rescorla, Figs. 1–2](https://doi.org/10.1037/0003-066X.43.3.151) for contingency, so pairing alone is insufficient. [Fanselow and Poulos](https://doi.org/10.1146/annurev.psych.56.091103.070213) review mammalian circuits. [Gershman et al.](https://doi.org/10.1037/a0017808) model contextual control of extinction. |
| [Introduction 5, 11](../../sections/02-introduction.tex) | [Thompson and Steinmetz](https://doi.org/10.1016/j.neuroscience.2009.01.041) and [Raybuck and Lattal](https://doi.org/10.1016/j.beproc.2013.08.016) review overlap and gap procedures. [Gilmartin and Helmstetter](https://pubmed.ncbi.nlm.nih.gov/20504949/) provide rat evidence. [Kryukov](https://doi.org/10.1007/s11571-012-9195-z) reviews models. None establishes a zebrafish trace effect or priority claim. |
| [Introduction 7](../../sections/02-introduction.tex) | [Ahrens, Fig. 2](https://doi.org/10.1038/nmeth.2434) and [Vanwalleghem](https://pubmed.ncbi.nlm.nih.gov/29486425/) support brain-wide imaging. [Orger](https://pubmed.ncbi.nlm.nih.gov/28375767/) reviews genetics and behavior. [Rihel](https://pubmed.ncbi.nlm.nih.gov/20075256/) supports drug screening, [Portugues 2014](https://pubmed.ncbi.nlm.nih.gov/24656252/) visuomotor maps and [Lovett-Barron](https://pubmed.ncbi.nlm.nih.gov/32861055/) learning-related activity. These are separate applications. |
| [Introduction 9–11](../../sections/02-introduction.tex), [Methods 204](../../sections/09-star-methods.tex) | [Valente, development experiments](https://pmc.ncbi.nlm.nih.gov/articles/PMC3312620/) and [Palumbo, Figs. 1–2](https://doi.org/10.1016/j.celrep.2020.108054) concern age and juvenile operant avoidance. [Matsuda, Figs. 1–2 and Discussion](https://doi.org/10.1038/s41598-017-10794-0) used bradycardia in older animals and reported no conditioned bradycardia among ten 5–9 dpf fish. [Aizenberg and Schuman, Fig. 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC6622926/) used light and touch at 6–8 dpf with unpaired and cue-only controls. |
| [Introduction 9–11](../../sections/02-introduction.tex), [Results 1, line 8](../../sections/03-results-protocols.tex) | [Harmon, Fig. 3 and Behavior](https://elifesciences.org/articles/22537) measured fictive swimming after minimizing initial light responses. A baseline floor matters specifically for suppression. [Dempsey, Fig. 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC8784156/) establishes overlapping light and heat in head-fixed 14–16 dpf larvae. It provides no positive trace interval. |
| [Introduction 13](../../sections/02-introduction.tex), [Results 1, line 4](../../sections/03-results-protocols.tex) | [Kokel, Figs. 1f and 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC3604056/) supports light-evoked movement and TRPA1. [Lam, Fig. 1](https://www.nature.com/articles/s41598-017-11791-z#Fig1) shows dependence on Trpa1b and pulse duration. [Wee, Fig. 3 and Methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC6820349/) reports nocifensive bends, with smaller responses in the prior vehicle condition in the same fish. This does not establish subjective aversion, reinforcement efficacy, the need for priming or learned suppression. |
| [Methods 78–81](../../sections/09-star-methods.tex) | [ZFIN breeding protocol](https://zfin.atlassian.net/wiki/spaces/prot/pages/352157827/Simple%2BMethod%2BFor%2BSteady%2BLow-Level%2BEmbryo%2BProduction) supports morning spawning and a 14/10 h cycle. [Martins, Rotifers](https://doi.org/10.1089/zeb.2015.1198) describes B. plicatilis culture. Dish density, E3 recipe, clock time, algal mixture and storage are local details. |
| [Methods 90](../../sections/09-star-methods.tex) and [326](../../sections/09-star-methods.tex) | [Hinz, Pharmacology and Fig. 4a](https://www.jneurosci.org/content/jneuro/33/39/15382.full.pdf#page=5) used 5 µg/mL (5 mg/L) during social preference training and washed out the drug. Extended retention exposure is local. Dempsey Fig. 1H used APV, so the puromycin attribution was removed. |
| [Methods 101](../../sections/09-star-methods.tex) | [Portugues and Engert, Methods and Fig. 1A](https://pmc.ncbi.nlm.nih.gov/articles/PMC3163830/) support low-melting agarose with the tail released. No inference about our buffer, pins or eye release. |
| [Methods 137–139](../../sections/09-star-methods.tex) | [Prober, Figs. 5–6](https://pmc.ncbi.nlm.nih.gov/articles/PMC6675014/) shows acute activation after darkness. [Burgess and Granato, abstract](https://pubmed.ncbi.nlm.nih.gov/17601957/) distinguish dimming turns from startle. [Hughes, abstract](https://pubmed.ncbi.nlm.nih.gov/9839967/) concerns retinal physiology. [Nelson, Fig. 5A](https://pmc.ncbi.nlm.nih.gov/articles/PMC6779175/) places larval red cone peaks below 660 nm. No demonstration of sleep prevention or behavioral ranking of the two LEDs. |
| [Methods 237](../../sections/09-star-methods.tex) | [Harmon, Fig. 8](https://elifesciences.org/articles/22537) and [Najac, Fig. 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC10527510/) support Purkinje and output neuron involvement during motor learning. Our ablation protocol needs separate evidence. |
| [Methods 243](../../sections/09-star-methods.tex) and [272](../../sections/09-star-methods.tex) | [Marques, Fig. 1 and STAR Methods](https://doi.org/10.1016/j.cub.2017.12.002) is precedent for tracking and bout segmentation. Direct code descent, the point count and our exact thresholds require project provenance. |

**Earlier methods hold.** The previous draft used the draft's 400-frame maximum minus 20-frame minimum, 4°/ms and gap under 10 frames. The [frozen routine-swim method](../../../Analysis/records/frozen-analyses/shared/bout-detector-20261204/manifest.json#L5) uses a 40 Hz filter, centered 20-node maximum without subtraction, 2°/ms and gap under 20. Check which version actually supplied each analysis before rewriting the protocol. No thresholds, cohorts or numerical results changed.

[Commented notes](../../main.tex) are outside the build. Do not revive the exact response fractions, optimization, pH or buffering claims on these citations alone. The older bibliographies and disabled Results inputs do not supply active references.

## Figure 2 read-only check

This 26 December check records what was verified at the time. For the later comparison of adjusted tests, see the [27 December follow-up](../../../Analysis/records/scientific-evidence/audits/2026-12-13-workflow.md#unscored-follow-up-for-r06). Recheck the selected version before drafting.

These checks use [Results 2](../../sections/04-results-population.tex) and the [draft caption](../../main.tex). The [frozen display](../../../Analysis/docs/paper/figures/figure-02/current-state.json#L28) is presentation v02, 16 December. Its SVG, [legend](../../../Paper%20Figures/Workspace/Figures/figure-02/frozen/figure-02-event-windows-20261216-v02/figure-02-event-windows-20261216-v02-legend.md) and freeze manifest matched all three recorded SHA-256 values. Interpret the legend as provisional. Control/conditioned roster counts in line 3 are 35/40, 76/116 and 25/22 for Delay, 3 s and 10 s. Subtracting 25 shared controls from 314 assignments gives 289 acquisitions. The 3 s group includes partially reinforced fish. Roster counts cannot replace the number of fish contributing to a comparison.

| ID and Results line | Display and comparison | Decision |
|---|---|---|
| F2-01 · [4–14](../../sections/04-results-population.tex), 20–29 | A–C, paired vs unpaired in each assay. Legend line 5 describes one-second within-fish log medians of positive bout samples, trial baseline centering, averaging across fish and row scaling in baseline MAD units. | Preserve panel order and 10 s C. A defined cell need not contain every fish. Scaling and visibility alone cannot establish associative change. |
| F2-02 · [36](../../sections/04-results-population.tex) | A–C aligned to CS. The US-aligned control cites an unresolved supplement. | Require the actual alignment, control estimate, uncertainty and panel. |
| F2-03 · [44–55](../../sections/04-results-population.tex) | D/E/F, PT 10–14, ET 65–69 and LT 90–94 in acquisition numbering. Within-fish response minus baseline log medians, at least three defined trials per block, then fish distributions. ET vs PT within group and conditioned vs control within ET are separate contrasts. | Reject ratio wording. Eligible fish-block counts in v1 were 171/225, 534/576 and 119/141 respectively. Do not reuse as test n or transfer p-values to v02. Lines 48 and 52 lack estimates. Check exact eligible sets and the per-panel Holm family before any significance, recovery or null claim. |
| F2-04 · [62–66](../../sections/04-results-population.tex) | G/H/I, [methods](../../../Analysis/docs/paper/figures/figure-02/current-methods.md#L8) and legend line 9. Each fish-trial contributes the difference of response and pre-CS medians of log positive within-bout vigor. Empty windows are undefined. Observed point is the across-fish median in log units. The lower model estimates control minus conditioned at common baseline. | Reject division and the stored arithmetic mean-vigor ratio as descriptions of the display. Group bands cannot date individual acquisition or extinction. Hold inference pending model and uncertainty checks. |
| F2-05 · [73](../../sections/04-results-population.tex) | Violet-only control cites Supplementary Figure 3. | No matched selection or contrast verified here. Wee's acute vehicle comparison cannot establish learning specificity. |

The Analysis verifier `-m scripts.reviews.evidence verify figure2 --measure log-difference` reproduced eligible D–F medians and observed G–I points for `figure-02-event-windows-20261207-v1`, producer `72856c967f028a32b9fd9028f3b5c48c5930e3d9`. Execution sources are the assays in verification.json and phase_model in trial-fit.json. All three recorded failed L-BFGS attempts followed by successful Powell fits. No independent raw processing, model refit, intervals or adjusted tests were established. [Plan 08 R06](../../../Analysis/Plans/08_FIRST_RELEASE_FIGURES_1_TO_4.md#deferred-manuscript-review-under-r06) owns final reconciliation after selection. No Figure 2 text or estimates were changed.

## Validation

- Compared normalized titles and ordered family names of all 36 unique article identifiers with Crossref. Both books have non-DOI links. BibTeX with `\citation{*}` and the local style emitted all 38 records without warnings.
- Built from the Manuscript root in a fresh output directory with pdfLaTeX (shell escape disabled, separate job name), BibTeX and three further passes. The 33 distinct auxiliary citation keys, bibliography items and resolved citation keys agreed. The generated bibliography at revision `7fde1b3` matched the fresh build and used absolute resolver URLs.
- Compared `pdfinfo -url` on the 22-page draft with the cited entries. All 31 distinct DOI targets and both book URLs were present. No undefined citations or references remained. Four optional figure PNGs were missing and one vertical box overflowed by 3.71 pt. This is a draft citation check only.

## Unresolved records

These unused original entries are kept here outside BibTeX. Miller's identifier led to [Hu and Dan](https://pubmed.ncbi.nlm.nih.gov/34699777/), Yuste's to [Grosenick et al.](https://pubmed.ncbi.nlm.nih.gov/25856490/), and Roberts' returned 404. [Yuste 2015](https://pubmed.ncbi.nlm.nih.gov/26152865/) and [Roberts 2016](https://pubmed.ncbi.nlm.nih.gov/27555232/) are related candidates with incompatible metadata. Confirm the intended works before restoring any key.

```bibtex
@article{millerEthologyRelationalNeuroscience2022,
  title   = {Ethology and the {{Relational Neuroscience}} of {{Affect}}: {{A Reconceptualization}} of {
             }{{Basic Emotions}}},
  author  = {Miller, Scott M. and Kastner, Sabine and Ungerleider, Leslie G.},
  date    = {2022},
  year    = {2022},
  journal = {Neuron},
  volume  = {110},
  number  = {1},
  pages   = {1--17},
  doi     = {10.1016/j.neuron.2021.10.004},
  langid  = {english}
}

@article{Roberts2013,
  title   = {Long-Term Habituation of the C-Start Escape Reflex in Larval Zebrafish},
  author  = {Roberts, Adam C. and Pearce, Kate C. and Choe, Chung-Chan and Alzagatiti, Jamila B. and Boniface, Catharine E. and Goodman, Lisa and Jorgensen, Ernst and Pantoja, Christian and Portfors, Carla and Reimer, Jason and Komiyama, Takaki and Schoppik, David},
  journal = {Journal of Neuroscience},
  year    = {2013},
  volume  = {33},
  number  = {12},
  pages   = {5362--5373},
  doi     = {10.1523/JNEUROSCI.1525-12.2013}
}

@article{yusteFromNeuronNeural2015,
  title        = {From the {{Neuron}} to {{Neural Circuits}}: {{New Theoretical and Technological Approaches}} to {{Brain Function}}},
  author       = {Yuste, Rafael},
  date         = {2015-09},
  year         = {2015},
  journal      = {Neuron},
  shortjournal = {Neuron},
  volume       = {86},
  number       = {1},
  pages        = {14--21},
  issn         = {0896-6273},
  doi          = {10.1016/j.neuron.2015.03.034},
  url          = {https://www.sciencedirect.com/science/article/pii/S0896627315002360},
  langid       = {english}
}
```

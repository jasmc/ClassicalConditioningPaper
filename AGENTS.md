# Manuscript instructions

For every new or resumed task, read the [shared startup procedure](../Analysis/docs/project-maintenance/analysis-and-paper.md#locate-the-workspace) and [Analysis instructions](../Analysis/AGENTS.md). Use this Manuscript Git root for writing and builds. Run code and numerical producers from Analysis, with computed data in Processed Data and figure packages in Paper Figures/Workspace. Pass the same verified paths to workers. On this PC use the sibling Analysis checkout’s `scripts/maintenance/check_work_locations.py` for planned destinations.

The Windows D:\ drive and the physical paper raw-data HDD are permanently read-only, including mount aliases. Read evidence there or copy it out. Keep every generated file, rename, move and deletion off that drive.

On the author's Windows PC, consume current figure packages through F:\Analysis + Paper and current processed data through F:\Analysis + Paper\Processed Data. The Analysis checkout owns the PC cutover manifest. JOAQUIM retains older material pending review.

Before the first durable write, choose the physical destination from the sibling Analysis checkout's [output routing table](../Analysis/docs/project-maintenance/structure.md#routing-generated-outputs). Keep active manuscript inputs in Manuscript and record the producing Manuscript revision when registering an export through Analysis's chat-artifact-review skill.

For current numerical statements and data-bearing artwork, verify the inputs and producer lineage against the [applicable approved processing policy](../Analysis/docs/paper/decisions.md#valid-processed-data-for-current-analyses--6-december-2026). Record older results as historical and flag missing producer lineage.

Start at `main.tex` and follow its active inputs under `sections/`. Its bibliography command loads `main.bib`. Preserve manual changes and draft placeholders.

ClassicalConditioning owns scientific definitions, results and scoped figure selections. The same project can be named Analysis on another computer. Use the supplied analysis checkout when provided; otherwise inspect the sibling ClassicalConditioning or Analysis checkout. Confirm the project from its figure index, Methods and selection records. Resolve ambiguity before attributing a claim. Missing evidence leaves the claim unverified.

In the combined **Analysis + Paper** Codex project, the shared workflow map lives at `docs/project-maintenance/analysis-and-paper.md` in the analysis checkout. For requested writing, follow the active TeX input, verify scientific statements there against the analysis evidence and edit the corresponding manuscript section here.

For a named claim review, trace the TeX line to its exact panel, scientific selection, measure, comparator and recorded result. For a handoff, pair the selected export with its matching legend, source identity and approval status. Distinguish proposed panels and active presentation drafts from accepted scientific results.

For requested citation checks, use [literature review](../Analysis/docs/running-analysis/candidates/literature-review/SKILL.md) and resolve questionable bibliography entries by title and identifier. For disputed claims, use [scientific review](../Analysis/docs/running-analysis/candidates/scientific-review/SKILL.md). When a measure is disputed, spell out each transformation and aggregation in order, naming the unit at each step. Distinguish any similarly named stored alternative and the model from what the panel displays. Keep the [workflow test cases](Helpers/AI-workflow-review.md) separate from the evidence for a new claim.

The four drafts in `Helpers/Agent_Prompts/` are dormant. Reconcile their assumptions against current scoped evidence before any future activation. Begin a requested manuscript pilot with a read-only Figure 2 Results review. Language edits are a separate request.

At release, verify required graphics, references, citations, export provenance and rendered PDF. Draft builds can omit optional graphics. Before an explicitly requested Overleaf sync, inspect actual hook configuration, host tools, source commit, path casing and which tracked files the mirror would publish.

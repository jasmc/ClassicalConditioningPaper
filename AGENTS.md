# Manuscript instructions

For every new or resumed task, read the [shared startup procedure](../Analysis/docs/project-maintenance/analysis-and-paper.md#locate-the-workspace) and [Analysis instructions](../Analysis/AGENTS.md). Use this Manuscript Git root for writing and builds. Run code and numerical producers from Analysis, with computed data in Processed Data and figure packages in Paper Figures/Workspace. Pass the same verified paths to workers. On this PC use the sibling Analysis checkout’s `scripts/maintenance/check_work_locations.py` for planned destinations.

The Windows D:\ drive and the physical paper raw-data HDD are permanently read-only, including mount aliases. Read evidence there or copy it out. Keep every generated file, rename, move and deletion off that drive.

Use the supplied Analysis checkout or locate the sibling `Analysis` or `ClassicalConditioning`. Confirm its identity from the [paper index](../Analysis/docs/paper/README.md), Methods and selection records. Resolve `../Analysis/` links against that verified checkout when its name differs. Check the [current storage record](../Analysis/docs/project-maintenance/storage.md) for historical sources.

Before the first durable write, choose the physical destination from the sibling Analysis checkout's [output routing table](../Analysis/docs/project-maintenance/structure.md#routing-generated-outputs). Keep active manuscript inputs in Manuscript and record the producing Manuscript revision when registering an export through Analysis's chat-artifact-review skill.

For current numerical statements and data-bearing artwork, verify the inputs and producer lineage against the [applicable approved processing policy](../Analysis/docs/paper/decisions.md#valid-processed-data-for-current-analyses--6-december-2026). Record older results as historical and flag missing producer lineage.

## Start with the request

Use [one record per subject](../Analysis/docs/project-maintenance/analysis-and-paper.md#one-record-per-subject) for notes and decisions. Follow the [shared claim and editing procedure](../Analysis/docs/project-maintenance/analysis-and-paper.md#carry-a-result-into-the-manuscript) for reviews and writing. Start at [main.tex](main.tex) and follow its active inputs under `sections/` and [main.bib](main.bib). Keep manual edits, placeholders and commented drafts intact unless the request covers them.

## Files and names

Check Git status and existing files, including ignored outputs, before and after the task. Reuse an existing record. Create a permanent file only when its purpose, path and name fit the rules below. Ask the author before adding another permanent file or folder outside this structure. Use lowercase names with hyphens and Git history for revisions. Preserve required names such as `AGENTS.md` and journal dependencies.

| Location | Permitted use |
|---|---|
| Root | Active `main.tex`, `main.bib`, required LaTeX dependencies, `AGENTS.md` and Git infrastructure. Keep reusable manuscript automation in `scripts/` and Git hooks in `.githooks/`. |
| `sections/` | New TeX sections use two digits in reading order and a descriptive name, e.g. `03-results-protocols.tex`. Check the input order in `main.tex` and links in both repositories before any approved rename. |
| `figures/` | Track one selected export per included figure, e.g. `figure-01.pdf` or `figure-s01.png`. Use the actual format. Before replacement verify the source revision, approval status and matching legend. Keep alternatives and editable artwork in Paper Figures. |
| `docs/` | Only the four documents below, tracked in Git. Create each only when needed. Any additional document requires author approval. |
| `variants/delay-trace/` | One [manifest](variants/delay-trace/manifest.json) and only the numbered `sections/` and `figures/` files it replaces. Use the same relative path, spelling and extension as the original. |
| `build/` | Local proofs `main.pdf` and `delay-trace.pdf`. Keep temporary files under `build/checks/`. Preserve each last successful proof on failure and report which one is stale. |

### Approved documents

- [docs/outline.md](docs/outline.md) holds the section plan and narrative. Link to the relevant Analysis figure records.
- [docs/notes.md](docs/notes.md) holds open writing ideas by section. For the Discussion, start with the [primary order](docs/notes.md#primary-narrative) or [Delay–Trace order](docs/notes.md#delaytrace-narrative). Update the shared question once. Follow the [drafting pause](docs/notes.md#drafting-pause) and [evidence by topic](../Analysis/docs/paper/review.md). Keep routine comments in chat.
- [docs/editorial-decisions.md](docs/editorial-decisions.md) records author-approved wording, terminology and rationale. Reference the scientific source where needed.
- [docs/reviews/citations.md](docs/reviews/citations.md) holds lasting citation findings and unresolved reference issues.

Find earlier drafts and the Git recovery instructions in [notes](docs/notes.md#earlier-material). Report misplaced files and get author approval before moving or deleting them.

## Two manuscript drafts

Follow the [outline](docs/outline.md) for what each narrative shares and what differs. Keep a single [main.tex](main.tex), [bibliography](main.bib) and journal layout. Treat `main` as the baseline and `delay-trace` as exploratory unless the author decides otherwise. Building or displaying a draft does not adopt its science.

1. Identify the target before editing. A shared correction belongs in the common source. A primary-only edit belongs in the original file once a replacement exists. For an alternative-only edit, put the changed file under `variants/delay-trace/` and list its ordinary path, e.g. `sections/03-results-protocols.tex`, in the manifest's `replace` array. With an empty array both builds use exactly the same sources.
2. Keep the two sets of active TeX paths identical so either version can replace the other on Overleaf without deleting files. Use the same numbered slots for differing figures, captions and supplements. When a title or caption first diverges, move the variable text into a numbered input or a macro defined in one. Keep shared layout in `main.tex`. Review the matched legend and export for each draft.
3. Use literal braced paths relative to the project root in both versions. Never write a `variants/` path into TeX. Missing, empty, unlisted or inactive replacements block the commit. The [input resolver](scripts/inputs.py) supplies only active files to each isolated build and to Overleaf.

## Local checks and builds

Run from the Manuscript root with Python 3.10+ and Git. On this PC use `..\Analysis\.venv\Scripts\python.exe` for `python` below. Use the build script for drafts, including from an editor. Plain LaTeX commands can still write loose files into the root.

| Command | Purpose |
|---|---|
| `python -B scripts/check.py --audit` | Check the full index. Also report untracked or ignored files outside `build/`. |
| `python -B scripts/build.py` | Build only the primary proof with pdfLaTeX and BibTeX, regardless of the Overleaf choice. Read the output only on success. |
| `python -B scripts/build.py --draft delay-trace` | Build only the alternative proof. |
| `python -B scripts/build.py --draft all` | Build and check both drafts separately. Review both after shared edits. Add `--release` to any build to require all optional graphics. The author decides release. |
| `python -B scripts/overleaf.py --commit <full-commit-id>` | Preview the committed selection and active paths offline. Add `--draft main` or `--draft delay-trace` to inspect either draft without switching. |
| `python -B scripts/test-workflow.py` | Exercise hooks against disposable local repositories under `build/checks/`. No network access is needed. |

Verify `git config --get core.hooksPath` returns `.githooks` on each checkout. Inspect the hooks before enabling them with `git config --local core.hooksPath .githooks`. Keep both executable in Git. The [commit hook](.githooks/pre-commit) runs [the staged check](scripts/check.py) and blocks violations anywhere in the index. The push hook repeats the check on the outgoing main commit.

## Switching the one Overleaf project

Only switch at the author's request. Build both drafts, check the intended proof and preview both input sets. Change only `overleaf` in the [manifest](variants/delay-trace/manifest.json) to `delay-trace` or back to `main`. Commit the switch on `main` and preview that exact commit again. A switch keeps branch names, local proof names and the Overleaf entry point unchanged.

On the next authorized push, the hook compares the previous GitHub commit's own selection with the outgoing commit's selection. Only the selected inputs travel to Overleaf at their ordinary paths. The selector and variant directory stay in Git. Review any online edits, deletions or changes to the managed file set before proceeding. A preview flag cannot override publication.

## An explicitly requested GitHub-only push

Keep the normal hooks enabled. For a push that the author wants held back from Overleaf, add a final commit trailer `Overleaf-Deferred-From: <full-id>` with the previous GitHub main ID. If that tip already carries the trailer, repeat its original ID. Set `MANUSCRIPT_GITHUB_ONLY=1` for that push only and clear it immediately afterwards. Both signals must agree or the hook stops. Verify the GitHub tip and the hook's hold message. The next ordinary authorized main push compares the selected files against that retained base, so deferred changes and online conflicts are checked together.

## Review and release

For requested citation checks, use [literature review](../Analysis/docs/running-analysis/candidates/literature-review/SKILL.md) and resolve questionable bibliography entries by title and identifier. For disputed claims, use [scientific review](../Analysis/docs/running-analysis/candidates/scientific-review/SKILL.md). When a measure is disputed, spell out each transformation and aggregation in order, naming the unit at each step. Distinguish any similarly named stored alternative and the model from what the panel displays. Keep the [workflow test cases](../Analysis/records/scientific-evidence/audits/2026-12-13-workflow.md#manuscript-ai-review-checks) separate from the evidence for a new claim.

The [Figure 2 Results pilot](../Analysis/records/scientific-evidence/audits/2026-12-13-workflow.md#figure-2-results-pilot-27-december-2026) found no scoring advantage for an extra checklist. Use the existing shared review procedure. Keep automatic drafting disabled. The original reviewer prompts are historical material only. Check current scoped evidence for each review. Language edits are a separate request.

Follow the [approved Current Biology working layout](docs/editorial-decisions.md#27-december-2026--current-biology-working-draft). Check the [opening section](sections/01-summary.tex), resource availability, [bibliography style](current-biology.bst) and [STAR Methods](sections/09-star-methods.tex) against that decision before a layout change. Report missing details and leave unconfirmed identifiers and statements open. Obtain author review before changing templates.

Direct all builds under `build/` and check for stray files. Report missing optional draft figures. At release, verify all required graphics, references, citations, export provenance and the rendered PDF. The local formatter supports articles and books. Check other entry types before adding them to the bibliography.

An authorized local `main` push to `origin/main` triggers Overleaf sync before GitHub accepts the push. Work and commit directly on `main`, the only branch in both repositories, following the [shared workflow](../Analysis/docs/project-maintenance/analysis-and-paper.md). A request to edit or build does not authorize a push. Before pushing, inspect the [hook](.githooks/pre-push), [sync script](scripts/overleaf.py), tools, exact commit, path casing and remote changes. Only active TeX inputs, bibliography, necessary dependencies and selected graphics may transfer.

The mirror preserves the existing Overleaf spelling `Sections/` when present. New projects use `sections/`. Remote-only files stay untouched. For the numbered section migration, the hook checks the six former active inputs against their previous contents before adding their replacements. Stop for conflicting edits, missing managed files or unapproved removals. Compare both remote tips after a push. If only Overleaf advanced, reconcile GitHub before retrying. Never force a sync or use a hook bypass to resolve a conflict.

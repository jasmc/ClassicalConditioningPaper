"""Check staged or outgoing manuscript paths. Run at the repository root."""

import argparse
from functools import cache
import re
import subprocess
import sys

from inputs import FIGURE, MANIFEST, NAME, PREFIX, SECTION, resolve, selection


ROOT = {"main.tex", "main.bib", "AGENTS.md", ".gitignore", ".gitattributes",
        ".githooks/pre-commit", ".githooks/pre-push"}
DOCS = {"docs/outline.md", "docs/notes.md", "docs/editorial-decisions.md",
        "docs/reviews/citations.md"}
OUTPUT = re.compile(r"\.(?:aux|bbl|blg|fls|log|out|pdf|suppinfo|synctex(?:\.gz)?|toc|fdb_latexmk)$", re.I)


def git(*args):
    return subprocess.check_output(["git", "-c", "core.fsmonitor=false", *args])


def files(commit=None):
    """Read Git objects directly, including partial commits and names with spaces."""
    data = git("ls-tree", "-rz", f"{commit}^{{commit}}") if commit else git("ls-files", "-sz")
    result = {}
    for row in data.split(b"\0"):
        if not row:
            continue
        meta, name = row.split(b"\t", 1)
        mode, second, third = meta.split()
        if not commit and third != b"0":
            raise ValueError(f"Unmerged path: {name!r}. Resolve conflicts before committing.")
        result[name.decode("utf-8")] = (mode, third if commit else second)
    return result


def read_blob(tree, path):
    mode, oid = tree[path]
    if mode not in (b"100644", b"100755"):
        raise ValueError(f"{path}: expected a regular file")
    return git("cat-file", "blob", oid.decode())


def violation(path):
    if path == MANIFEST:
        return None
    if path.startswith(PREFIX):
        name = path.removeprefix(PREFIX)
        if SECTION.fullmatch(name) or FIGURE.fullmatch(name):
            return None
        return "only declared numbered section and figure replacements are allowed"
    if path in ROOT or path in DOCS or SECTION.fullmatch(path) or FIGURE.fullmatch(path):
        return None
    if re.fullmatch(rf"{NAME}\.(?:cls|sty|bst)|scripts/{NAME}\.(?:py|ps1|sh)", path):
        return None
    folder = path.partition("/")[0].lower()
    if folder == "figures":
        return "use figures/figure-01.pdf or figures/figure-s01.png (PDF, PNG or JPEG)"
    if folder == "build" or OUTPUT.search(path):
        return "keep generated files untracked under build/"
    if folder == "sections":
        return "use sections/01-descriptive-name.tex with lowercase words"
    if folder == "docs" or path.lower().endswith(".md"):
        return "use an approved record: " + ", ".join(sorted(DOCS))
    if folder == "scripts":
        return "use scripts/lowercase-name.py, .ps1 or .sh"
    return "unapproved location or name; see AGENTS.md for permitted paths"


def check(after):
    errors = []
    seen = {}
    for path, entry in sorted(after.items()):
        reason = violation(path)
        regular = entry[0] in (b"100644", b"100755")
        if not regular:
            reason = "use a regular file, not a link or submodule"
        if reason:
            errors.append(f"{path!r}: {reason}")
            continue
        match = SECTION.fullmatch(path) or FIGURE.fullmatch(path)
        if match:
            key = (path.partition("/")[0], match[1])
            other = seen.setdefault(key, path)
            if other != path:
                errors.append(f"{path!r} duplicates {other!r}: keep one file per number in {key[0]}/")
    if not errors:
        @cache
        def read(path):
            return read_blob(after, path)

        try:
            _, replacements = selection(after, read)
            if replacements:
                # Both directions must work without retiring remote files.
                primary = resolve(after, read, {})
                alternate = resolve(after, read, replacements)
                changed = primary.keys() ^ alternate.keys()
                if changed:
                    errors.append(f"Drafts need matching active paths to switch on Overleaf: {sorted(changed)}")
        except ValueError as exc:
            errors.append(str(exc))
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--staged", action="store_true", help="check the full index")
    mode.add_argument("--audit", action="store_true", help="also report local files outside build/")
    mode.add_argument("--commit", help="full outgoing commit ID")
    parser.add_argument("--base", help="previous remote commit ID, all zeros for a new branch")
    args = parser.parse_args()
    if git("rev-parse", "--show-prefix").strip():
        parser.error("run from the manuscript repository root")
    if args.commit is not None:
        if not all(re.fullmatch(r"[a-f0-9]{40}|[a-f0-9]{64}", s or "") for s in (args.commit, args.base)):
            parser.error("--commit and --base require full Git IDs")
        after = files(args.commit)
        if args.base.strip("0"):
            git("cat-file", "-e", f"{args.base}^{{commit}}")
    else:
        if args.base is not None:
            parser.error("--base requires --commit")
        after = files()
    errors = check(after)
    if args.audit:
        for label, flags in (("Untracked", []), ("Ignored", ["--ignored"])):
            local = git("ls-files", "-oz", *flags, "--exclude-standard", "--", ":(top,exclude)build/**")
            for name in local.split(b"\0"):
                if name:
                    print(f"{label}: {name.decode('utf-8')!r}")
    for error in errors:
        print(f"Blocked {error}", file=sys.stderr)
    return int(bool(errors))


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        sys.exit(f"Manuscript check failed: {error}")

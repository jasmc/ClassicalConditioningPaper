"""Check staged or outgoing manuscript paths. Run at the repository root."""

import argparse
import re
import subprocess
import sys


ROOT = {"main.tex", "main.bib", "AGENTS.md", ".gitignore", ".gitattributes",
        ".githooks/pre-commit", ".githooks/pre-push"}
DOCS = {"docs/outline.md", "docs/notes.md", "docs/editorial-decisions.md",
        "docs/reviews/citations.md"}
NAME = r"[a-z0-9]+(?:-[a-z0-9]+)*"
NUMBER = r"(?!00)[0-9]{2}"
SECTION = re.compile(rf"sections/({NUMBER})-{NAME}\.tex")
FIGURE = re.compile(rf"figures/figure-(s?{NUMBER})\.(?:pdf|png|jpe?g)")
OUTPUT = re.compile(r"\.(?:aux|bbl|blg|fls|log|out|pdf|suppinfo|synctex(?:\.gz)?|toc|fdb_latexmk)$", re.I)

# The pre-policy develop commit already contains changes missing from origin/main.
# Only use this baseline for the transition push or a new branch with that history.
OLD_MAIN = "0bc1e5c0a15b43c38664d9e6b6af2f2c62cf6bdb"
BASELINE = "7fde1b3749729c95c7cccbf93b08d995f9f1346f"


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


def violation(path):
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


def check(before, after, audit=False):
    errors = []
    seen = {}
    for path, entry in sorted(after.items()):
        changed = before.get(path) != entry
        reason = violation(path)
        regular = entry[0] in (b"100644", b"100755")
        if not regular:
            reason = "use a regular file, not a link or submodule"
        if reason:
            generated = OUTPUT.search(path) or path.lower().startswith("build/")
            if path not in before or (changed and (generated or not regular or before[path][0] != entry[0])):
                errors.append(f"{path!r}: {reason}")
            elif audit:
                print(f"Existing exception: {path!r} ({reason})")
            continue
        match = SECTION.fullmatch(path) or FIGURE.fullmatch(path)
        if match:
            key = (path.partition("/")[0], match[1])
            other = seen.setdefault(key, path)
            if other != path and (path not in before or other not in before):
                errors.append(f"{path!r} duplicates {other!r}: keep one file per number in {key[0]}/")
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--staged", action="store_true", help="check the index against HEAD")
    mode.add_argument("--audit", action="store_true", help="also report existing exceptions and local files")
    mode.add_argument("--commit", help="full outgoing commit ID")
    parser.add_argument("--base", help="previous remote commit ID, all zeros for a new branch")
    args = parser.parse_args()
    if git("rev-parse", "--show-prefix").strip():
        parser.error("run from the manuscript repository root")
    if args.commit is not None:
        if not all(re.fullmatch(r"[a-f0-9]{40}|[a-f0-9]{64}", s or "") for s in (args.commit, args.base)):
            parser.error("--commit and --base require full Git IDs")
        after = files(args.commit)
        new_branch = not args.base.strip("0")
        before = {} if new_branch else files(args.base)
        if new_branch or args.base == OLD_MAIN:
            if subprocess.run(["git", "merge-base", "--is-ancestor", BASELINE, args.commit],
                              stderr=subprocess.DEVNULL).returncode == 0:
                before.update(files(BASELINE))
    else:
        if args.base is not None:
            parser.error("--base requires --commit")
        head = subprocess.run(["git", "rev-parse", "--quiet", "--verify", "HEAD"], stdout=subprocess.PIPE)
        if head.returncode not in (0, 1):
            raise ValueError("Cannot determine the current HEAD")
        before = {} if head.returncode else files(head.stdout.decode().strip())
        after = files()
    errors = check(before, after, args.audit)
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

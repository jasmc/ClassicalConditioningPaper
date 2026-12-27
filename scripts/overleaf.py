"""Preview the TeX inputs of an exact commit. The main hook also applies the sync."""

import argparse
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile

from build import checks_dir
from check import files, git, read_blob
from inputs import DRAFTS, resolve, selection

ROOT = Path(__file__).resolve().parents[1]
REMOTE = 'https://git@git.overleaf.com/6ab2946d7d8c506a0a1b36d9'
ZERO = "0" * 40
# Only the six active input renames. Never rename or delete files on the mirror.
SECTION_RENAMES = {
    "1_Abstract.tex": "01-summary.tex",
    "2_Introduction.tex": "02-introduction.tex",
    "3_Results_1.tex": "03-results-protocols.tex",
    "4_Results_2.tex": "04-results-population.tex",
    "Discussion.tex": "08-discussion.tex",
    "Materialsandmethods.tex": "09-star-methods.tex",
}


def inputs(commit, draft=None, *, legacy=False):
    tree = files(commit)

    def read(path):
        return read_blob(tree, path)

    selected, replacements = selection(tree, read, legacy=legacy)
    target = draft or selected
    print(f"Overleaf selection at {commit}: {selected}. Resolving {target}.", flush=True)
    return resolve(tree, read, replacements if target == "delay-trace" else {},
                   warn=lambda message: print(message, file=sys.stderr))


def legacy_layout(package):
    """Match the original mirror's Sections/ directory without deleting or renaming it."""
    return {
        name.replace("sections/", "Sections/", 1): (
            re.sub(rb"(\\(?:input|include)\s*\{\s*)sections/", rb"\1Sections/", data)
            if name.endswith(".tex") else data
        )
        for name, data in package.items()
    }


def sync(directory, commit, prior, package):
    # Use a private bare index. No checkout, filters or 'git add -A' of remote content.
    env = os.environ.copy()
    for key in git("rev-parse", "--local-env-vars").decode().splitlines():
        env.pop(key, None)

    def remote(*args, data=None):
        return subprocess.check_output(
            ["git", "-c", "core.fsmonitor=false", "-c", "core.hooksPath=disabled-hooks",
             "-c", "core.ignorecase=false", *args], cwd=directory, env=env, input=data
        )

    remote("init", "--quiet", "--bare")
    remote("fetch", "--quiet", "--no-tags", REMOTE, "refs/heads/*:refs/remotes/overleaf/*")
    refs = remote("for-each-ref", "--format=%(refname)", "refs/remotes/overleaf").splitlines()
    tip = None
    if b"refs/remotes/overleaf/main" in refs:
        tip = remote("rev-parse", "refs/remotes/overleaf/main").decode().strip()
        remote("read-tree", tip)
    elif refs or prior:
        raise ValueError("Overleaf main is missing. Check the project and its history.")
    print(f"Overleaf main before sync: {tip or 'empty'}", flush=True)
    current = {}
    entries = remote("ls-tree", "-rz", tip) if tip else b""
    for entry in entries.split(b"\0"):
        if entry:
            meta, name = entry.split(b"\t", 1)
            current[name.decode()] = meta.split()

    folders = {p.split("/")[0] for p in current if p.lower().startswith("sections/")}
    if folders == {"Sections"}:
        prior, package = legacy_layout(prior), legacy_layout(package)
    elif folders - {"sections"}:
        raise ValueError("Ambiguous remote section casing. Review Overleaf first.")

    # Compare against what the last GitHub main would have supplied. Never
    # infer permission to delete or overwrite a collaborator's work.
    removed = (prior.keys() - package.keys()) & current.keys()
    # Keep inactive files outside the update. A missing or edited former
    # section is a conflict, even if its new name would not collide.
    for path in prior.keys() - package.keys():
        folder, _, name = path.partition("/")
        if folder not in {"sections", "Sections"} or name not in SECTION_RENAMES:
            continue
        replacement = folder + "/" + SECTION_RENAMES[name]
        if replacement not in package or replacement in prior:
            continue
        if path not in current:
            raise ValueError(f"Remote deletion: {path}")
        mode, kind, oid = current[path]
        if (mode != b"100644" or kind != b"blob"
                or remote("cat-file", "blob", oid.decode()) != prior[path]):
            raise ValueError(f"Remote edit to former section: {path}")
        removed.remove(path)
        print(f"Using {replacement} instead of {path}. Former remote file unchanged.")

    if "current-biology.bst" in package and "current-biology.bst" not in prior:
        for path in sorted(removed):
            if not re.fullmatch(r"[\w-]+\.(?:cls|bst)", path):
                continue
            mode, kind, oid = current[path]
            if (mode == b"100644" and kind == b"blob"
                    and remote("cat-file", "blob", oid.decode()) == prior[path]):
                removed.remove(path)
                print(f"Outside active inputs, no remote changes: {path}")
    if removed:
        raise ValueError(f"Review removed inputs before sync: {sorted(removed)}")
    changes = []
    for path, data in sorted(package.items()):
        if any(p != path and p.casefold() == path.casefold() for p in current):
            raise ValueError(f"Remote path case conflict: {path}")
        if path in current:
            mode, kind, oid = current[path]
            if mode != b"100644" or kind != b"blob":
                raise ValueError(f"Unexpected remote file mode: {path}")
            existing = remote("cat-file", "blob", oid.decode())
            if existing == data:
                continue  # Also handles retries after the GitHub push failed.
            if existing != prior.get(path):
                raise ValueError(f"Remote edit or conflicting file: {path}")
        elif path in prior:
            raise ValueError(f"Remote deletion: {path}")
        changes.append(path)

    if not changes:
        print("Overleaf inputs already match.")
        return
    print("Overleaf changes:", *changes, sep="\n  ", flush=True)
    for path in changes:
        oid = remote("hash-object", "-w", "--stdin", data=package[path]).decode().strip()
        remote("update-index", "--add", "--cacheinfo", "100644", oid, path)
    tree = remote("write-tree").decode().strip()
    who, email = git("var", "GIT_AUTHOR_IDENT").decode().rsplit(" <", 1)
    env["GIT_COMMITTER_NAME"] = env["GIT_AUTHOR_NAME"] = who
    env["GIT_COMMITTER_EMAIL"] = env["GIT_AUTHOR_EMAIL"] = email.split(">")[0]
    parents = ["-p", tip] if tip else []
    new = remote("commit-tree", tree, *parents, "-m", f"Sync manuscript {commit}").decode().strip()
    remote("push", REMOTE, f"{new}:refs/heads/main")
    print(f"Overleaf updated to {new} from {commit}. Check the GitHub push separately.")


def deferred_from(commit):
    """Keep the original comparison point through GitHub-only pushes."""
    if commit == ZERO:
        return None
    fields = git("log", "-1", "--format=%(trailers:key=Overleaf-Deferred-From,valueonly)",
                 commit).decode().strip()
    if not fields:
        return None
    if not re.fullmatch("[0-9a-f]{40}", fields) or fields in (commit, ZERO):
        raise ValueError("Invalid Overleaf-Deferred-From trailer")
    git("merge-base", "--is-ancestor", fields, commit)
    return fields


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--commit", required=True, help="full source commit ID")
    parser.add_argument("--base", help="previous origin/main commit ID")
    parser.add_argument("--apply", action="store_true", help="publish during an authorized main push")
    parser.add_argument("--draft", choices=DRAFTS, help="preview a draft without publishing")
    args = parser.parse_args()
    if args.apply and args.draft:
        parser.error("publishing always uses the committed Overleaf selection")
    if not re.fullmatch("[0-9a-f]{40}", args.commit) or git("rev-parse", "--show-prefix").strip():
        parser.error("run from Manuscript with a full commit ID")
    package = inputs(args.commit, args.draft, legacy=not args.apply)
    print(f"Manuscript inputs at {args.commit}:", *sorted(package), sep="\n  ", flush=True)
    if not args.apply:
        return
    if not re.fullmatch("[0-9a-f]{40}", args.base or ""):
        parser.error("--apply requires the previous main commit")
    if git("rev-parse", "refs/heads/main").decode().strip() != args.commit:
        raise ValueError("Only the exact local main commit may be mirrored.")
    prior = {}
    if args.base != ZERO:
        git("merge-base", "--is-ancestor", args.base, args.commit)
    baseline = deferred_from(args.base) or args.base
    hold = deferred_from(args.commit)
    if os.environ.get("MANUSCRIPT_GITHUB_ONLY") or hold:
        if os.environ.get("MANUSCRIPT_GITHUB_ONLY") != "1" or hold != baseline:
            raise ValueError("GitHub-only push needs MANUSCRIPT_GITHUB_ONLY=1 and "
                             f"Overleaf-Deferred-From: {baseline}")
        print(f"GitHub only. Overleaf untouched. Retained comparison base {baseline}.")
        return
    if baseline != ZERO:
        prior = inputs(baseline, legacy=True)
    with tempfile.TemporaryDirectory(dir=checks_dir(ROOT), prefix="sync-") as directory:
        sync(directory, args.commit, prior, package)


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        sys.exit(f"Sync stopped: {error}")

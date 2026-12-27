"""Preview the TeX inputs of an exact commit. The main hook also applies the sync."""

import argparse
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile

from build import checks_dir
from check import files, git, FIGURE

ROOT = Path(__file__).resolve().parents[1]
REMOTE = 'https://git@git.overleaf.com/6ab2946d7d8c506a0a1b36d9'
ZERO = "0" * 40
LOCAL_DEPS = {"current-biology.bst"}
# Only the six active input renames. Never rename or delete files on the mirror.
SECTION_RENAMES = {
    "1_Abstract.tex": "01-summary.tex",
    "2_Introduction.tex": "02-introduction.tex",
    "3_Results_1.tex": "03-results-protocols.tex",
    "4_Results_2.tex": "04-results-population.tex",
    "Discussion.tex": "08-discussion.tex",
    "Materialsandmethods.tex": "09-star-methods.tex",
}
# Only literal inputs are supported. Ignore comments and the #2 placeholder
# in the manuscript's optional-figure macro. Never expand arbitrary TeX paths.
COMMAND = re.compile(r"\\(input|include|includegraphics|includeoptionalfigure|bibliography|"
                     r"bibliographystyle|documentclass|usepackage|RequirePackage)\b")
ARGUMENT = re.compile(r"\*?\s*(?:\[[^\]]*\]\s*)?\{([^{}]*)\}")
LEGACY_FIGURE = re.compile(r"Sections/Figures/Fig([1-4])/Fig\1_test1\.png")


def commands(path, text):
    text = re.sub(r"(?<!\\)%[^\n]*", "", text)
    text = text.replace(r"\newcommand{\includeoptionalfigure}", "")
    for token in COMMAND.finditer(text):
        cmd = token[1]
        arg = ARGUMENT.match(text, token.end())
        if arg and cmd == "includeoptionalfigure":
            arg = ARGUMENT.match(text, arg.end())
        if not arg:
            line = text.count("\n", 0, token.start()) + 1
            raise ValueError(f"{path}:{line}: expected a literal braced argument for {cmd}")
        yield cmd, arg[1].strip()


def inputs(commit):
    tree = files(commit)
    result = {}

    def add(path):
        if path in result:
            return
        if path not in tree or tree[path][0] not in (b"100644", b"100755"):
            raise ValueError(f"{path}: missing, wrong case or not a regular file in {commit}")
        blob = result[path] = git("cat-file", "blob", tree[path][1].decode())
        if not path.endswith((".tex", ".cls", ".sty")):
            return
        for cmd, arg in commands(path, blob.decode("utf-8")):
            if cmd in ("input", "include"):
                if path.endswith(".cls") and re.fullmatch(r"\\jobname\.[a-z]+", arg):
                    # A historical class can read its own generated auxiliary.
                    if r"\openoutputfile{" + arg + "}" in blob.decode("utf-8"):
                        continue
                name = arg if arg.endswith(".tex") else arg + ".tex"
                if not re.fullmatch(r"sections/[\w-]+\.tex", name):
                    raise ValueError(f"{path}: unsupported section input {arg!r}")
                add(name)
            elif cmd in ("includegraphics", "includeoptionalfigure"):
                if arg == "#2" and cmd == "includegraphics" and path == "main.tex":
                    continue
                if cmd == "includeoptionalfigure" and arg not in tree:
                    if any(p.casefold() == arg.casefold() for p in tree):
                        raise ValueError(f"{path}: wrong case for {arg}")
                    if FIGURE.fullmatch(arg) or LEGACY_FIGURE.fullmatch(arg):
                        print(f"Optional graphic absent: {arg}", file=sys.stderr)
                        continue
                if not FIGURE.fullmatch(arg):
                    raise ValueError(f"{path}: expected figures/figure-01.pdf or equivalent, got {arg!r}")
                add(arg)
            elif cmd == "bibliography":
                if arg != "main":
                    raise ValueError(f"{path}: use the active main.bib")
                add("main.bib")
            else:
                ext = {"documentclass": ".cls", "bibliographystyle": ".bst"}.get(cmd, ".sty")
                for name in arg.split(","):
                    dep = name.strip() + ext
                    if not re.fullmatch(r"[\w-]+\.(?:cls|bst|sty)", dep):
                        raise ValueError(f"{path}: unsupported dependency {dep!r}")
                    if dep in tree or dep.lower() in LOCAL_DEPS:
                        add(dep)

    add("main.tex")
    return result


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


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--commit", required=True, help="full source commit ID")
    parser.add_argument("--base", help="previous origin/main commit ID")
    parser.add_argument("--apply", action="store_true", help="publish during an authorized main push")
    args = parser.parse_args()
    if not re.fullmatch("[0-9a-f]{40}", args.commit) or git("rev-parse", "--show-prefix").strip():
        parser.error("run from Manuscript with a full commit ID")
    package = inputs(args.commit)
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
        prior = inputs(args.base)
    with tempfile.TemporaryDirectory(dir=checks_dir(ROOT), prefix="sync-") as directory:
        sync(directory, args.commit, prior, package)


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        sys.exit(f"Sync stopped: {error}")

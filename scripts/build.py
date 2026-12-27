"""Compile each requested manuscript in isolation. Publish only successful PDFs."""

import argparse
import os
from pathlib import Path
import re
import stat
import subprocess
import sys
import tempfile

from inputs import DRAFTS, PREFIX, resolve, selection


ROOT = Path(__file__).resolve().parents[1]
BUILD = ROOT / "build"


def check_path(path):
    """Reject symlinks and Windows junctions, including dangling links."""
    try:
        info = path.lstat()
    except FileNotFoundError:
        return None
    if stat.S_ISLNK(info.st_mode) or getattr(info, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT:
        raise ValueError(f"Refusing a redirected path: {path}")
    return info


def checks_dir(root: Path) -> Path:
    """Return a local scratch parent shared by builds, tests and sync checks."""
    root = root.absolute()
    if root.drive.upper() == "D:" or root.resolve(strict=True) != root:
        raise ValueError(f"Refusing a redirected or read-only root: {root}")
    checks = root / "build" / "checks"
    for folder in (checks.parent, checks):
        check_path(folder)
        folder.mkdir(exist_ok=True)
    return checks


def stage_sources(work, draft):
    # Enumerate actual spellings even on Windows. Do not follow directory links
    # or consult the alternative at all when building the primary manuscript.
    folders = ["", "sections", "figures"]
    if draft == "delay-trace":
        folders.extend(["variants", PREFIX.rstrip("/"), PREFIX + "sections", PREFIX + "figures"])
    paths = set()
    for folder in folders:
        base = ROOT / folder
        if folder and folder not in paths:
            continue
        check_path(base)
        paths.update(p.relative_to(ROOT).as_posix() for p in base.iterdir())

    def read(name):
        path = ROOT / name
        info = check_path(path)
        if not info or not stat.S_ISREG(info.st_mode):
            raise ValueError(f"{name}: expected a regular file")
        return path.read_bytes()

    replacements = {}
    if draft == "delay-trace":
        files = paths - set(folders)
        _, replacements = selection(files, read)
    for name, data in resolve(paths, read, replacements).items():
        target = work / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)


def run(work, *command):
    result = subprocess.run(command, cwd=work, stdout=subprocess.PIPE,
                            stderr=subprocess.STDOUT, timeout=180)
    if result.returncode:
        print(result.stdout.decode(errors="replace")[-2000:], file=sys.stderr)
        raise ValueError(f"{command[0]} failed (exit {result.returncode})")


def compile_pdf(work, release):
    latex = ("pdflatex", "-no-shell-escape", "-interaction=nonstopmode",
             "-halt-on-error", "-file-line-error", "main.tex")
    run(work, *latex)
    if b"\\bibdata{" in (work / "main.aux").read_bytes():
        run(work, "bibtex", "main")
        for line in (work / "main.blg").read_text(errors="replace").splitlines():
            if line.startswith("Warning--"):
                print(line, file=sys.stderr)
                if "database entry" in line:
                    raise ValueError("Missing BibTeX entry")
    for _ in range(3):
        run(work, *latex)
    log = (work / "main.log").read_text(errors="replace")
    for line in log.splitlines():
        if line.startswith("Overfull"):
            print(line, file=sys.stderr)
    # TeX wraps longer warnings, sometimes even splitting a word.
    flat = log.replace("\n", "")
    missing = re.findall(r"Package paper Warning: Figure file `([^']+)' not found", flat)
    for name in missing:
        print(f"Missing optional graphic: {name}", file=sys.stderr)
    if missing and release:
        raise ValueError("Release check requires all figures")
    problem = re.search(r"undefined (?:references|citations)|multiply defined|"
                        r"Rerun to get (?:cross-references|citations)|"
                        r"(?:Citation|Reference) .{0,180}? undefined", flat, re.I)
    if problem:
        raise ValueError(f"Unresolved LaTeX warning: {problem.group()}")
    candidate = work / "main.pdf"
    with candidate.open("rb") as stream:
        if stream.read(5) != b"%PDF-":
            raise ValueError("Invalid PDF output")
    return candidate


def build(draft, release=False):
    checks = checks_dir(ROOT)
    pdf = BUILD / f"{draft}.pdf"
    previous = check_path(pdf)
    with tempfile.TemporaryDirectory(prefix=f"latex-{draft}-", dir=checks) as scratch:
        work = Path(scratch)
        stage_sources(work, draft)
        candidate = compile_pdf(work, release)
        if check_path(pdf) != previous:
            raise ValueError(f"{pdf} changed during compilation")
        os.replace(candidate, pdf)
    print(f"Built {pdf}", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--release", action="store_true", help="fail on missing optional graphics")
    parser.add_argument("--draft", choices=(*DRAFTS, "all"), default="main")
    args = parser.parse_args()
    failed = False
    for draft in DRAFTS if args.draft == "all" else (args.draft,):
        try:
            build(draft, args.release)
        except (OSError, ValueError, subprocess.SubprocessError) as error:
            failed = True
            print(f"{draft} build failed: {error}. Any previous build/{draft}.pdf is stale.",
                  file=sys.stderr)
    sys.exit(int(failed))

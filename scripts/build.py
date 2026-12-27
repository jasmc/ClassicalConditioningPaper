"""Compile a clean manuscript draft. Only a checked PDF replaces build/main.pdf."""

import argparse
import os
from pathlib import Path
import re
import shutil
import stat
import subprocess
import sys
import tempfile


ROOT = Path(__file__).resolve().parents[1]
BUILD = ROOT / "build"
PDF = BUILD / "main.pdf"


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


def stage_sources(work):
    # TeX can read stale .aux/.bbl files from the invocation directory even
    # with -output-directory. Run from a fresh inputs-only copy instead.
    patterns = ("main.tex", "main.bib", "*.cls", "*.bst", "*.sty",
                "sections/*.tex", "figures/*", "sections/Figures/*/*")
    for pattern in patterns:
        for path in ROOT.glob(pattern):
            relative = path.relative_to(ROOT)
            for parent in relative.parents:
                check_path(ROOT / parent)
            check_path(path)
            if not path.is_file():
                continue
            if len(relative.parts) > 1 and path.suffix.lower() not in {".tex", ".pdf", ".png", ".jpg", ".jpeg"}:
                continue
            dest = work / relative
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(path, dest)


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


def build(release=False):
    checks = checks_dir(ROOT)
    previous = check_path(PDF)
    with tempfile.TemporaryDirectory(prefix="latex-", dir=checks) as scratch:
        work = Path(scratch)
        stage_sources(work)
        candidate = compile_pdf(work, release)
        if check_path(PDF) != previous:
            raise ValueError("Published PDF changed during compilation")
        os.replace(candidate, PDF)
    print(f"Built {PDF}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--release", action="store_true", help="fail on missing optional graphics")
    try:
        build(parser.parse_args().release)
    except (OSError, ValueError, subprocess.SubprocessError) as error:
        sys.exit(f"Build failed: {error}. Any previous build/main.pdf is stale.")

"""Resolve one manuscript from a worktree or Git snapshot without mixing revisions."""

import json
import re

DRAFTS = ("main", "delay-trace")
PREFIX = "variants/delay-trace/"
MANIFEST = PREFIX + "manifest.json"
NAME = r"[a-z0-9]+(?:-[a-z0-9]+)*"
NUMBER = r"(?!00)[0-9]{2}"
SECTION = re.compile(rf"sections/({NUMBER})-{NAME}\.tex")
FIGURE = re.compile(rf"figures/figure-(s?{NUMBER})\.(?:pdf|png|jpe?g)")
LOCAL_DEPS = {"current-biology.bst"}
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


def unique_keys(pairs):
    if len(dict(pairs)) != len(pairs):
        raise ValueError(f"{MANIFEST}: duplicate key")
    return dict(pairs)


def selection(paths, read, *, legacy=False):
    """Only explicit replacements can shadow a logical section or figure."""
    variants = {p for p in paths if p.startswith("variants/")}
    if legacy and not variants:
        return "main", {}
    if MANIFEST not in paths:
        raise ValueError(f"Missing {MANIFEST}")
    data = json.loads(read(MANIFEST).decode("utf-8"), object_pairs_hook=unique_keys)
    if not isinstance(data, dict) or set(data) != {"overleaf", "replace"}:
        raise ValueError(f"{MANIFEST}: expected only overleaf and replace")
    if data["overleaf"] not in DRAFTS:
        raise ValueError(f"{MANIFEST}: overleaf must be main or delay-trace")
    names = data["replace"]
    if not isinstance(names, list) or not all(isinstance(n, str) for n in names):
        raise ValueError(f"{MANIFEST}: replace must be a list of paths")
    if len(names) != len(set(names)):
        raise ValueError(f"{MANIFEST}: duplicate replacement")
    mapping = {}
    for name in names:
        if not (SECTION.fullmatch(name) or FIGURE.fullmatch(name)):
            raise ValueError(f"{MANIFEST}: invalid replacement {name!r}")
        if name not in paths:
            raise ValueError(f"{MANIFEST}: no original for {name}")
        source = PREFIX + name
        if source not in paths:
            raise ValueError(f"Missing declared replacement: {source}")
        mapping[name] = source
    extra = variants - {MANIFEST} - set(mapping.values())
    if extra:
        raise ValueError(f"Undeclared variant files: {sorted(extra)}")
    return data["overleaf"], mapping


def resolve(paths, read, replacements, *, warn=None):
    """Return only reachable inputs, keyed by their ordinary TeX paths."""
    result = {}

    def add(path):
        if path in result:
            return
        source = replacements.get(path, path)
        if source not in paths:
            raise ValueError(f"{source}: missing or wrong case")
        blob = result[path] = read(source)
        if source != path and not blob.strip():
            raise ValueError(f"Empty replacement: {source}")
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
                if cmd == "includeoptionalfigure" and arg not in paths:
                    if any(p.casefold() == arg.casefold() for p in paths):
                        raise ValueError(f"{path}: wrong case for {arg}")
                    if FIGURE.fullmatch(arg) or LEGACY_FIGURE.fullmatch(arg):
                        if warn:
                            warn(f"Optional graphic absent: {arg}")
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
                    if dep in paths or dep.lower() in LOCAL_DEPS:
                        add(dep)

    add("main.tex")
    unused = replacements.keys() - result.keys()
    if unused:
        raise ValueError(f"Inactive replacements: {sorted(unused)}")
    return result

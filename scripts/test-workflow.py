"""Exercise the real hooks with disposable repositories. Only local Git transport is enabled."""

import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

from build import checks_dir, ROOT

MAIN = r"""\documentclass{sample}
\input{sections/01-summary.tex}
% \input{sections/02-inactive.tex}
\includeoptionalfigure{1}{figures/figure-01.pdf}
\bibliography{main}
"""


ARTICLE = MAIN.replace(r"\documentclass{sample}",
                       "\\documentclass[10pt,letterpaper]{article}\n\\bibliographystyle{current-biology}")


class Workflow(unittest.TestCase):
    def setUp(self):
        scratch = tempfile.TemporaryDirectory(dir=checks_dir(ROOT), prefix="test-")
        self.addCleanup(scratch.cleanup)
        self.root = Path(scratch.name)
        self.local = self.root / "source"
        self.origin = self.root / "origin"
        self.mirror = self.root / "mirror"
        self.env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
        self.env.update(GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1",
                        GIT_ALLOW_PROTOCOL="file", GIT_TERMINAL_PROMPT="0",
                        PATH=str(Path(sys.executable).parent) + os.pathsep + os.environ["PATH"])
        for repo in [self.local, self.origin, self.mirror]:
            repo.mkdir()
            self.git("init", "-b", "main", *([] if repo == self.local else ["--bare"]), cwd=repo)
            self.git("config", "user.name", "Local checks", cwd=repo)
            self.git("config", "user.email", "checks@example.invalid", cwd=repo)
        self.git("remote", "add", "origin", self.origin.as_posix())
        for path in [".gitignore", ".gitattributes", ".githooks/pre-commit", ".githooks/pre-push",
                     "scripts/build.py", "scripts/check.py", "scripts/overleaf.py"]:
            dest = self.local / path
            dest.parent.mkdir(exist_ok=True)
            shutil.copyfile(ROOT / path, dest)
            if path.startswith(".githooks/"):
                dest.chmod(0o755)
        script = self.local / "scripts/overleaf.py"
        text, changes = re.subn("^REMOTE = .*$", lambda _: f"REMOTE = {self.mirror.as_posix()!r}",
                                script.read_text(encoding="utf-8"), flags=re.M)
        self.assertEqual(changes, 1)
        script.write_text(text, encoding="utf-8")
        self.git("config", "core.hooksPath", ".githooks")
        self.write("main.tex", MAIN)
        self.write("main.bib", "references")
        self.write("sample.cls", r"\bibliographystyle{sample}")
        self.write("sample.bst", "style")
        self.write("sections/01-summary.tex", "Keep intersections/ unchanged.")
        self.write("sections/02-inactive.tex", "omit")
        self.write("figures/figure-01.pdf", "selected")
        self.write("figures/figure-s01.png", "unused")
        self.write("docs/outline.md", "internal")
        self.write("AGENTS.md", "local instructions")
        self.git("add", ".")
        self.git("commit", "-m", "baseline")

    def git(self, *args, cwd=None, fail=None):
        p = subprocess.run(["git", *args], cwd=cwd or self.local, env=self.env, stdout=subprocess.PIPE,
                           stderr=subprocess.STDOUT, text=True, errors="replace", timeout=120)
        if fail:
            self.assertNotEqual(p.returncode, 0, args)
            self.assertIn(fail, p.stdout)
        else:
            self.assertEqual(p.returncode, 0, p.stdout)
        return p.stdout.strip()

    def write(self, name, value):
        path = self.local / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(value, encoding="utf-8")

    def collaborator(self, name, content):
        # A separate author editing only the local test mirror.
        work = self.root / "editor"
        self.git("clone", self.mirror.as_posix(), work.as_posix())
        dest = work / name
        dest.parent.mkdir(exist_ok=True)
        dest.write_text(content, encoding="utf-8")
        self.git("add", ".", cwd=work)
        self.git("-c", "user.email=test@example.invalid", "-c", "user.name=Editor",
                 "commit", "-m", "remote work", cwd=work)
        self.git("push", "origin", "main", cwd=work)

    def test_structure(self):
        self.write("build/checks/test.tex", "never tracked")
        self.git("check-ignore", "build/checks/test.tex")
        for path in ("docs/extra.md", "main.log", "sections/Results_new_v2.tex",
                     "sections/01-duplicate.tex", "Helpers/notes.tex", "bibliography.bib",
                     "figures/figure-01.png", "build/checks/test.tex"):
            self.write(path, "bad")
            self.git("add", "-f", path)
            self.git("commit", "-m", "reject", fail=path)
            self.git("restore", "--staged", "--", path)
        self.write("docs/notes.md", "approved")
        self.git("add", "docs/notes.md")
        self.git("commit", "-m", "approved")

    def test_push(self):
        self.git("branch", "develop")
        self.git("push", "origin", "develop")
        self.assertEqual(self.git("branch", cwd=self.mirror), "")
        self.write("main.tex", "unstaged text")
        self.git("push", "origin", "main")
        paths = self.git("ls-tree", "-r", "--name-only", "main", cwd=self.mirror)
        self.assertEqual(set(paths.splitlines()), {"main.tex", "main.bib", "sample.cls",
                         "sample.bst", "sections/01-summary.tex", "figures/figure-01.pdf"})
        self.assertEqual(self.git("show", "main:main.tex", cwd=self.mirror), MAIN.strip())
        self.collaborator("main.bib", "remote edit")
        self.write("main.bib", "different local edit")
        self.git("commit", "-m", "edit", "--", "main.bib")
        before = [self.git("rev-parse", "main", cwd=r) for r in (self.origin, self.mirror)]
        self.git("push", "origin", "main", fail="Remote edit")
        self.assertEqual(before, [self.git("rev-parse", "main", cwd=r) for r in (self.origin, self.mirror)])

    def switch_template(self):
        self.write("main.tex", ARTICLE)
        self.write("current-biology.bst", "numbered")
        self.git("add", "main.tex", "current-biology.bst")
        self.git("commit", "-m", "adopt current biology")

    def test_template_transition(self):
        self.git("push", "origin", "main")
        self.switch_template()
        self.git("push", "origin", "main")
        for path, content in [("sample.cls", r"\bibliographystyle{sample}"),
                              ("sample.bst", "style"), ("current-biology.bst", "numbered"),
                              ("main.tex", ARTICLE.strip())]:
            self.assertEqual(self.git("show", "main:" + path, cwd=self.mirror), content)
        self.write("main.tex", ARTICLE.replace(r"\input{sections/01-summary.tex}", ""))
        self.git("commit", "-am", "retire section")
        self.git("push", "origin", "main", fail="Review removed inputs")

    def test_template_conflict(self):
        self.git("push", "origin", "main")
        self.collaborator("sample.cls", "remote changes")
        self.switch_template()
        self.git("push", "origin", "main", fail="Review removed inputs")
        self.assertEqual(self.git("show", "main:sample.cls", cwd=self.mirror), "remote changes")

    def test_article_inputs(self):
        self.write("main.tex", ARTICLE)
        self.git("commit", "-am", "missing style")
        self.git("push", "origin", "main", fail="current-biology.bst: missing")
        self.write("main.tex", ARTICLE.replace("current-biology", "Current-Biology"))
        self.git("commit", "-am", "incorrect style case")
        self.git("push", "origin", "main", fail="Current-Biology.bst: missing")
        self.switch_template()
        self.git("push", "origin", "main")
        paths = self.git("ls-tree", "-r", "--name-only", "main", cwd=self.mirror)
        self.assertEqual(set(paths.splitlines()), {"main.tex", "main.bib", "current-biology.bst",
                                                   "sections/01-summary.tex", "figures/figure-01.pdf"})

    def test_section_migration(self):
        # A local fixture for the approved move. Seed the prior input as
        # remote content, so obsolete section names never enter a new commit.
        self.collaborator("Sections/1_Abstract.tex", "old summary")
        for name, content, expected in [("Discussion.tex", "missing", "Remote deletion"),
                                        ("1_Abstract.tex", "changed summary", "Remote edit to former section"),
                                        ("1_Abstract.tex", "old summary", None)]:
            check = (
                "import overleaf, tempfile\n"
                "from build import checks_dir, ROOT\n"
                f"assert overleaf.REMOTE == {self.mirror.as_posix()!r}\n"
                "with tempfile.TemporaryDirectory(dir=checks_dir(ROOT)) as dest:\n"
                f"    overleaf.sync(dest, 'local', {{'sections/{name}': {content.encode()!r}}}, "
                f"{{'sections/' + overleaf.SECTION_RENAMES[{name!r}]: b'new summary'}})\n"
            )
            result = subprocess.run([sys.executable, "-B", "-c", check], cwd=self.local,
                                    env=dict(self.env, PYTHONPATH=str(self.local / "scripts")),
                                    capture_output=True, text=True, timeout=120)
            if expected:
                self.assertNotEqual(result.returncode, 0)
                self.assertIn(expected, result.stderr)
            else:
                self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(self.git("show", "main:Sections/1_Abstract.tex", cwd=self.mirror), "old summary")
        self.assertEqual(self.git("show", "main:Sections/01-summary.tex", cwd=self.mirror), "new summary")

    def test_bad_dependencies(self):
        for line, reason in [
            (r"\input sections/missing", "literal braced argument"),
            (r"\input{docs/notes.md}", "unsupported section input"),
            (r"\includeoptionalfigure{1}{Figures/figure-01.pdf}", "wrong case"),
        ]:
            self.write("main.tex", MAIN + line)
            self.git("commit", "-am", "bad dependency")
            self.git("push", "origin", "main", fail=reason)
        self.assertEqual(self.git("branch", cwd=self.mirror), "")
        self.assertEqual(self.git("branch", cwd=self.origin), "")

    def test_legacy_and_removals(self):
        self.collaborator("Sections/old.tex", "preserve")
        self.git("push", "origin", "main")
        self.assertIn("Sections/01-summary", self.git("show", "main:main.tex", cwd=self.mirror))
        self.assertEqual(self.git("show", "main:Sections/01-summary.tex", cwd=self.mirror),
                         "Keep intersections/ unchanged.")
        self.write("docs/notes.md", "private")
        self.git("add", "docs/notes.md")
        self.git("commit", "-m", "internal only")
        self.assertIn("already match", self.git("push", "origin", "main"))
        self.write("main.tex", MAIN.replace(r"\input{sections/01-summary.tex}", ""))
        self.git("commit", "-am", "retire section")
        self.git("push", "origin", "main", fail="Review removed inputs")
        self.assertEqual(self.git("show", "main:Sections/old.tex", cwd=self.mirror), "preserve")


if __name__ == "__main__":
    unittest.main(verbosity=2)

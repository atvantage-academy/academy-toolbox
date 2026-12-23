"""Verhalten: Die Seiten der Musterlösungen folgen der Schulung.

    python -m unittest discover -s tests

WARUM: Lernende wählen eine Lösung nach der Übung, die sie aus der Unterlage kennen. Die
Versionsauswahl zeigt die Lösungen deshalb in der Reihenfolge der Schulung und mit den Titeln der
Übungen – beides aus .github/pages/config.yml des Lösungs-Repos, nicht aus PR-Nummern. Die Seite
einer Lösung liegt unter ihrem Branch, damit Verweise aus einer Übung tragen, wenn die Lösungen neu
aufgesetzt werden. Diese Entscheidungen laufen sonst nur in der Pipeline eines Lösungs-Repos, wo
niemand eine Lösung an der falschen Stelle bemerkt.

ABGEDECKT: load_config, load_prs und pr_version von actions/solution-pages/generate.py gegen ein
Probe-Repo mit gestapelten Lösungsbranches, Kopf und Suchfeld mit und ohne subtitle und
search_placeholder, die zusammengeführte Ignore-Liste und ein ganzer Lauf
mit --with-prs (lädt Bootstrap und die Schrift, braucht Netz). Braucht Git und Python mit den
Paketen aus actions/solution-pages/requirements.txt.
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

TOOL = Path(__file__).resolve().parents[1] / "actions" / "solution-pages"
GENERATE = TOOL / "generate.py"


def run(cwd: Path, *args: str, env: dict | None = None, check: bool = True) -> subprocess.CompletedProcess:
  result = subprocess.run(
    list(args), cwd=cwd, text=True, capture_output=True, env={**os.environ, **(env or {})},
  )
  if check and result.returncode != 0:
    raise AssertionError(f"{' '.join(args)}:\n{result.stdout}\n{result.stderr}")
  return result


def repository(branches: list[tuple[str, str]], config: str | None, pages_ignore: str | None = None) -> Path:
  """Ein Lösungs-Repo mit den Branches (name, basis), je mit einem Commit."""
  root = Path(tempfile.mkdtemp(prefix="solution-pages-"))
  git = lambda *args: run(root, "git", *args)
  git("init", "-q", "-b", "main")
  git("config", "user.email", "test@example.org")
  git("config", "user.name", "Test")
  pages = root / ".github" / "pages"
  pages.mkdir(parents=True)
  if config is not None:
    (pages / "config.yml").write_text(config, encoding="utf-8")
  if pages_ignore is not None:
    (pages / ".pages-ignore").write_text(pages_ignore, encoding="utf-8")
  (root / "README.md").write_text("# Startstand\n", encoding="utf-8")
  (root / "Start.java").write_text("class Start {}\n", encoding="utf-8")
  (root / "geheim.txt").write_text("nicht zeigen\n", encoding="utf-8")
  git("add", "-A")
  git("commit", "-qm", "Startstand")
  for name, base in branches:
    git("checkout", "-q", "-b", f"loesung/{name}", "main" if base == "main" else f"loesung/{base}")
    (root / f"{name}.txt").write_text(f"{name}\n", encoding="utf-8")
    git("add", "-A")
    git("commit", "-qm", name)
  git("checkout", "-q", "main")
  return root


def prs(root: Path, items: list[tuple]) -> Path:
  """Die PRs, wie gh pr list sie ausgibt: (nummer, branch, basis, titel[, weitere Felder])."""
  out = []
  for number, branch, base, title, *extra in items:
    sha = run(root, "git", "rev-parse", branch).stdout.strip()
    out.append({
      "number": number, "title": title, "state": "OPEN", "isCrossRepository": False,
      "headRefName": branch, "headRefOid": sha, "baseRefName": base, **(extra[0] if extra else {}),
    })
  path = Path(tempfile.mkdtemp(prefix="runner-")) / "prs.json"
  path.write_text(json.dumps(out), encoding="utf-8")
  return path


def env_for(root: Path, prs_file: Path | None = None) -> dict:
  env = {
    "GITHUB_REPOSITORY": "org/code-template-kurs",
    "SOLUTION_PAGES_TMP": str(Path(tempfile.mkdtemp(prefix="site-"))),
  }
  if prs_file is not None:
    env["SOLUTION_PAGES_PRS"] = str(prs_file)
  return env


def solutions(root: Path, prs_file: Path) -> dict:
  """Ruft load_prs auf und gibt (branch, titel) je Lösung, die Adresse der ersten und die Ausgabe."""
  script = "\n".join([
    "import sys, json",
    f"sys.path.insert(0, {str(TOOL)!r})",
    "import generate as g",
    "g.CONFIG = g.load_config()",
    "found = g.load_prs()",
    "url = g.pr_version(found[0]['branch'], 'x', 'x', g.Source(), g.Source()).url if found else ''",
    "print(json.dumps({'solutions': [[p['branch'], p['title']] for p in found], 'url': url}))",
  ])
  result = run(root, sys.executable, "-c", script, env=env_for(root, prs_file))
  lines = result.stdout.strip().split("\n")
  return {**json.loads(lines.pop()), "log": "\n".join(lines)}


def header_and_search(root: Path) -> str:
  """Kopf und Suchfeld einer Seite, wie render_shell und render_search_box sie mit der config.yml bauen."""
  script = "\n".join([
    "import sys, types",
    f"sys.path.insert(0, {str(TOOL)!r})",
    "import generate as g",
    "g.CONFIG = g.load_config()",
    "version = types.SimpleNamespace(sidebar=g.render_search_box(), url='/')",
    "print(g.render_shell('Titel', version, ''))",
  ])
  return run(root, sys.executable, "-c", script, env=env_for(root)).stdout


STACK = [("a", "main"), ("b", "a"), ("c", "main")]
PRS = [(1, "loesung/a", "main", "Musterlösung: A"), (3, "loesung/b", "loesung/a", "B"), (2, "loesung/c", "main", "C")]

# Eine config.yml, wie die Kommandozeile des Didaktikons sie schreibt (did solutions config):
# je Eintrag zusätzlich exercise, das der Generator nicht liest.
DID_CONFIG = """\
# Seitenfassung der Musterlösungen – erzeugt mit did solutions config aus der Schulung content/kurs
title: "Kurs"
intro: "Start"
search: [".txt"]
solutions:
  - exercise: "kurs.c-uebung"
    branch: "loesung/c"
    title: "Erste Übung"
  - exercise: "kurs.a-uebung"
    branch: "loesung/a"
    title: "Zweite Übung"
"""


class SolutionPagesTest(unittest.TestCase):

  def test_config_sets_order_and_titles_missing_follow_and_are_named(self):
    root = repository(STACK, "\n".join([
      "title: Kurs",
      "solutions:",
      "  - { branch: loesung/c, title: '1.1 Erste Übung' }",
      "  - { branch: loesung/a, title: '1.2 Zweite Übung' }",
      "  - { branch: loesung/fehlt, title: Fehlt }",
    ]))
    result = solutions(root, prs(root, PRS))
    self.assertEqual(result["solutions"], [
      ["loesung/c", "1.1 Erste Übung"],
      ["loesung/a", "1.2 Zweite Übung"],
      ["loesung/b", "B"],
    ])
    self.assertIn("loesung/fehlt", result["log"])
    self.assertIn("loesung/b", result["log"])

  def test_config_written_by_did_is_read_exercise_aside(self):
    root = repository(STACK, DID_CONFIG)
    self.assertEqual(solutions(root, prs(root, PRS))["solutions"], [
      ["loesung/c", "Erste Übung"], ["loesung/a", "Zweite Übung"], ["loesung/b", "B"],
    ])

  def test_config_sets_line_above_title_and_search_placeholder(self):
    root = repository(STACK, "\n".join([
      "title: Kurs",
      "subtitle: Kubernetes & OpenShift",
      "search_placeholder: Manifeste durchsuchen …",
    ]))
    page = header_and_search(root)
    self.assertIn(
      '<div class="small text-body-secondary">Kubernetes &amp; OpenShift</div>\n'
      '                <h1 class="h3 mb-0">Titel</h1>',
      page,
    )
    self.assertIn('placeholder="Manifeste durchsuchen …"', page)

  def test_without_subtitle_and_search_placeholder_page_stays_as_before(self):
    root = repository(STACK, DID_CONFIG)
    page = header_and_search(root)
    self.assertIn('<div>\n                <h1 class="h3 mb-0">Titel</h1>', page)
    self.assertIn('placeholder="Dateien durchsuchen …"', page)

  def test_without_config_the_stack_decides(self):
    root = repository(STACK, None)
    self.assertEqual(solutions(root, prs(root, PRS))["solutions"], [
      ["loesung/a", "A"], ["loesung/b", "B"], ["loesung/c", "C"],
    ])

  def test_without_config_title_loses_index_and_solution_prefix(self):
    root = repository(STACK, None)
    titles = [(1, "loesung/a", "main", "[2.4] Musterlösung: A"), (3, "loesung/b", "loesung/a", "Lösung: B"),
              (2, "loesung/c", "main", "[15] Lösung: C")]
    self.assertEqual(solutions(root, prs(root, titles))["solutions"], [
      ["loesung/a", "A"], ["loesung/b", "B"], ["loesung/c", "C"],
    ])

  def test_page_lies_under_branch_not_pr_number(self):
    root = repository(STACK, None)
    self.assertEqual(solutions(root, prs(root, PRS))["url"], "/code-template-kurs/loesung/a/")

  def test_forks_and_other_branches_are_no_solutions(self):
    root = repository([*STACK, ("d", "main")], None)
    run(root, "git", "branch", "feature/x", "loesung/d")
    result = solutions(root, prs(root, [
      *PRS,
      (4, "loesung/d", "main", "Fork", {"isCrossRepository": True}),
      (5, "feature/x", "main", "Feature"),
    ]))
    self.assertEqual([branch for branch, _ in result["solutions"]], ["loesung/a", "loesung/b", "loesung/c"])

  def test_branch_outside_loesung_is_an_error(self):
    root = repository(STACK, "solutions:\n  - { branch: main, title: Start }\n")
    script = f"import sys; sys.path.insert(0, {str(TOOL)!r}); import generate as g; g.load_config()"
    result = run(root, sys.executable, "-c", script, env=env_for(root), check=False)
    self.assertNotEqual(result.returncode, 0)
    self.assertIn("loesung/", result.stderr)

  def test_full_run_builds_pages_with_ignore_list_of_tool_and_repo(self):
    root = repository(STACK, DID_CONFIG, pages_ignore="/geheim.txt\n")
    env = env_for(root, prs(root, PRS))
    run(root, sys.executable, str(GENERATE), "--with-prs", env=env)
    site = Path(env["SOLUTION_PAGES_TMP"]) / "_site"
    for page in ("index.html", "style.css", "site.js", "Start.java.html", "loesung/a/index.html", "loesung/b/index.html"):
      self.assertTrue((site / page).is_file(), page)
    # Vorgabe des Werkzeugs: .github/ und README.md fehlen; die Liste des Repos: geheim.txt.
    for page in ("README.md.html", "geheim.txt.html", ".github/pages/config.yml.html"):
      self.assertFalse((site / page).exists(), page)
    self.assertFalse((site / "prs.json").exists())
    # Die Darstellung nennt keine Technik, die das Repo vielleicht nicht hat.
    index = (site / "index.html").read_text(encoding="utf-8")
    self.assertNotIn("Java / Maven", index)
    self.assertNotIn("Java-Dateien", index)
    self.assertFalse(any(root.joinpath(".github", "pages").glob(".tmp")), "nothing is written into the repository")


if __name__ == "__main__":
  unittest.main()

# academy-toolbox

Werkzeuge für die veröffentlichten Repos der ATVANTAGE Academy auf github.com – die
Lösungs-Repos (`code-template-«kurs»`) und die Lernenden-Repos (`training-material-«thema»`)
in der Organisation `atvantage-academy`. Ein Repo ruft ein Werkzeug über die Marke seiner
Hauptversion auf, statt eine Kopie zu tragen; eine Verbesserung erreicht so jedes Repo mit dem
nächsten Release.

**Abgrenzung:** Hier liegt nur, was mehrere veröffentlichte Repos gemeinsam brauchen und ohne
Zugangsdaten zu einer privaten Registry läuft. Die Konfiguration eines Werkzeugs bleibt im
nutzenden Repo.

## Werkzeuge

| Anwendungsfall | Wiederverwendbarer Workflow | Bausteine (Composite Actions) |
| --- | --- | --- |
| [Seiten der Musterlösungen aus den Pull Requests](#seiten-der-musterlösungen) | `.github/workflows/solution-pages.yml` | `actions/solution-pages` |

Je Anwendungsfall gibt es einen wiederverwendbaren Workflow; seine Schritte liegen als
Composite Actions unter `actions/` und lassen sich auch einzeln verwenden.

## Versionen

SemVer, Änderungen im [CHANGELOG](CHANGELOG.md). Jede Version hat eine Marke `v1.2.3`, die nie
verschoben wird; die Marke der Hauptversion `v1` folgt jedem Release. Ruf die Werkzeuge über
`@v1` auf – so kommt jede verträgliche Verbesserung ohne Zutun. Ein Bruch erscheint als neue
Hauptversion; `v1` bleibt dann stehen.

## Seiten der Musterlösungen

Je offenem Pull Request aus einem Branch `loesung/…` entsteht eine Seite mit Dateibaum, Suche,
Diff und Kopierknöpfen, abgelegt unter dem Branch:
`https://atvantage-academy.github.io/«repo»/loesung/«übung»/`. Gemergte Pull Requests und solche
aus Forks erscheinen nicht.

### Im Lösungs-Repo

Das Lösungs-Repo trägt nur zwei Dateien:

- `.github/workflows/pages.yml` – der Aufruf, unten.
- `.github/pages/config.yml` – `title` und `intro` der Startseite, `search` (Dateiendungen der
  Suche, ohne Angabe alle Textdateien), `subtitle` (optional, kurze Zeile über dem Titel jeder
  Seite, etwa die Technik des Repos; ohne Angabe keine), `search_placeholder` (optional, Text im
  Suchfeld; ohne Angabe „Dateien durchsuchen …“) und `solutions`: je Lösung `branch` und `title`
  der Übung in der Reihenfolge der Schulung. Offene PRs, die dort fehlen, folgen am Ende in der Reihenfolge des
  Stapels; der Lauf nennt sie. Weitere Schlüssel je Lösung (etwa `exercise`) werden überlesen.

Optional ergänzt `.github/pages/.pages-ignore` (Syntax wie `.gitignore`, Pfade relativ zum
Wurzelverzeichnis) die [Vorgabe](actions/solution-pages/pages-ignore) um weitere Pfade, die nicht
erscheinen sollen. Was `.gitignore` ausschließt, fehlt ohnehin.

```yaml
name: Publish Pages

on:
  push:
    branches:
      - main
  pull_request_target:
    branches:
      - main
      - 'loesung/**'
    types: [opened, synchronize, reopened, edited, closed]
  workflow_dispatch:

permissions:
  contents: read
  pages: write
  id-token: write
  pull-requests: read

concurrency:
  group: pages
  cancel-in-progress: false

jobs:
  pages:
    uses: atvantage-academy/academy-toolbox/.github/workflows/solution-pages.yml@v1
```

### Sicherheit

- **`pull_request_target`**, weil nur im Kontext des Hauptzweigs in die Umgebung `github-pages`
  deployt werden darf. Der Workflow checkt immer den Hauptzweig aus; der Inhalt der Pull Requests
  wird nur gelesen, nie ausgeführt.
- **Rechte gibt der Aufrufer** – genau die vier oben. Der wiederverwendbare Workflow kann keine
  weiteren bekommen und teilt sie auf seine Jobs auf: Bauen liest, nur das Deployment schreibt in
  die Pages.

### Einrichten, einmal je Repo

1. **Actions-Einstellung:** Actions und wiederverwendbare Workflows aus `atvantage-academy`
   müssen erlaubt sein (Settings → Actions → General).
2. **Pages:** Quelle „GitHub Actions“.
3. **Actions-Policy:** Ohne sie sperrt GitHub `pull_request_target` in öffentlichen Repos, der
   Lauf endet mit *startup_failure*. Die [Policy](actions/solution-pages/actions-policy.json)
   erlaubt dem aufrufenden Workflow alle drei Ereignisse – nur `pull_request_target` einzutragen,
   sperrte `push` und `workflow_dispatch`:

   ```bash
   curl -fsSL https://raw.githubusercontent.com/atvantage-academy/academy-toolbox/v1/actions/solution-pages/actions-policy.json | gh api -X POST -H "X-GitHub-Api-Version: 2026-03-10" repos/atvantage-academy/«repo»/actions/policies --input -
   ```

### Lokale Vorschau

Voraussetzungen: ein Klon dieses Repos, Python 3.11+ mit
`pip install -r actions/solution-pages/requirements.txt`, Git. Im Wurzelverzeichnis des
Lösungs-Repos:

```bash
python /pfad/zu/academy-toolbox/actions/solution-pages/preview.py
```

Sie zeigt den Stand des Arbeitsverzeichnisses unter <http://127.0.0.1:8000/>; `--port 8080` wählt
einen anderen Port. Lokal gibt es keine Pull Requests: `--simulate-pr` legt einen Probe-PR an, der
das Arbeitsverzeichnis mit dem Abzweig von `main` vergleicht (`--simulate-pr HEAD~3` mit einer
anderen Basis). Die erzeugte Seite liegt im temporären Verzeichnis, nicht im Repo.

## Mitarbeit

Regeln für Änderungen, Prüfungen, Versionen und Releases: [AGENTS.md](AGENTS.md).

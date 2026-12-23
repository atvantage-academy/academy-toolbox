# Changelog

Je Version, was sich für ein nutzendes Repo ändert und was dort zu tun ist. Versionen nach
SemVer; Marken `v«version»` und `v«major»` ([AGENTS.md](AGENTS.md#release)).

## 1.0.0

Erstes Release mit dem Werkzeug **Seiten der Musterlösungen aus den Pull Requests**:
wiederverwendbarer Workflow `.github/workflows/solution-pages.yml` und Composite Action
`actions/solution-pages` mit Generator, Darstellung und lokaler Vorschau.

Ein Lösungs-Repo, das bisher eine eigene Kopie des Generators trägt, stellt so um:

- `.github/workflows/pages.yml` durch den Aufruf aus der [README](README.md#im-lösungs-repo)
  ersetzen.
- Unter `.github/pages/` nur `config.yml` und, falls nötig, `.pages-ignore` behalten; alles
  andere (`generate.py`, `site.js`, `style.css`, `template.html`, `preview.py`,
  `requirements.txt`, …) löschen. Die `.pages-ignore` ergänzt jetzt die
  [Vorgabe](actions/solution-pages/pages-ignore) (`/.github/`, `/.idea/`, `/.run/`, `/eclipse/`,
  `/README.md`), statt sie zu ersetzen.
- Den Eintrag `.github/pages/.tmp/` in der `.gitignore` braucht es nicht mehr: Die Seite entsteht
  im temporären Verzeichnis.
- In den Actions-Einstellungen Actions und wiederverwendbare Workflows aus `atvantage-academy`
  erlauben; die Actions-Policy bleibt.

Der Workflow baut immer aus dem Hauptzweig, auch bei einem Pull Request gegen eine andere
Lösung.

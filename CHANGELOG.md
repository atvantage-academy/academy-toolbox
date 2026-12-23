# Changelog

Je Version, was sich für ein nutzendes Repo ändert und was dort zu tun ist. Versionen nach
SemVer; Marken `v«version»` und `v«major»` ([AGENTS.md](AGENTS.md#release)).

## 1.1.0

Die Seiten der Musterlösungen lassen sich in der `config.yml` um zwei optionale Schlüssel
ergänzen:

- `subtitle` – eine kurze Zeile über dem Titel jeder Seite, etwa die Technik des Repos
  („Jakarta EE“, „Kubernetes“).
- `search_placeholder` – der Text im Suchfeld, etwa „Manifeste durchsuchen …“.

Ohne die Schlüssel bleibt die Seite wie in 1.0.1: keine Zeile über dem Titel, im Suchfeld
„Dateien durchsuchen …“. Im nutzenden Repo ist nichts zu tun; wer die Angaben möchte, trägt sie
in `.github/pages/config.yml` ein.

## 1.0.1

Die Seiten der Musterlösungen nennen keine Technik mehr, die ein Repo vielleicht nicht hat – in
einem Repo mit Kubernetes-Manifesten stand bisher „Java / Maven“ im Kopf und „Java-Dateien
durchsuchen …“ im Suchfeld:

- Der Kopf der Seite zeigt nur noch den `title` aus der `config.yml`, ohne die Zeile
  „Java / Maven“ darüber.
- Das Suchfeld heißt „Dateien durchsuchen …“; welche Dateien es durchsucht, legt weiter
  `search` fest.
- Fehlt eine Lösung in `solutions` der `config.yml`, verliert der Titel ihres PR in der
  Versionsauswahl jetzt auch einen Index der Übung in eckigen Klammern (`[15] `, `[2.4] `) und
  den Vorspann `Lösung:` – bisher nur `Musterlösung:`.

Im nutzenden Repo ist nichts zu tun.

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

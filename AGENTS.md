# AGENTS.md – Leitfaden für Mitarbeit und KI-Assistenten

Dieses Repo liefert Werkzeuge für die veröffentlichten Repos der ATVANTAGE Academy auf
github.com (Lösungs- und Lernenden-Repos in `atvantage-academy`). Zweck, Werkzeuge und Aufruf
stehen in der [README](README.md).

## Aufbau

- `.github/workflows/«anwendungsfall».yml` – je Anwendungsfall ein wiederverwendbarer Workflow
  (`on: workflow_call`). Das ist die Schnittstelle, die nutzende Repos aufrufen.
- `actions/«baustein»/` – Composite Actions mit ihren Dateien; ein Workflow ruft sie über
  `atvantage-academy/academy-toolbox/actions/«baustein»@v«major»` auf, also über die Marke
  derselben Hauptversion. Ein neuer Major zieht diese Verweise mit.
- `tests/` – Tests der Werkzeuge (`python -m unittest discover -s tests`).
- `.github/workflows/ci.yml` – Prüfungen; `.github/workflows/release.yml` – Release von Hand.

## Regeln für Werkzeuge

- **Ein neuer Anwendungsfall** bekommt einen wiederverwendbaren Workflow und seine Bausteine als
  Composite Actions, einen Eintrag in der Tabelle der README und Tests oder einen Probelauf in
  der CI.
- **Konfiguration bleibt im nutzenden Repo.** Ein Werkzeug liest sie von dort und bringt nur
  Vorgaben mit; es schreibt nichts in das Repo, das es aufruft.
- **Rechte gibt der Aufrufer.** Ein wiederverwendbarer Workflow setzt `permissions: {}` und je
  Job nur, was der Job braucht; die README nennt die Rechte, die der Aufrufer geben muss.
- **Inhalt aus Pull Requests wird nie ausgeführt**, nur gelesen – die Workflows laufen über
  `pull_request_target` mit Schreibrechten.
- **Fremde Actions** über ihre Major-Marke (`actions/checkout@v7`).
- **Kein Bezug auf andere Repos der Academy** außer auf die nutzenden Repos und ihre
  Konfiguration; dieses Repo ist eigenständig und erbt keine Regeln von anderswo.

## Prüfen

| Zweck | Aufruf |
| --- | --- |
| Tests | `python -m unittest discover -s tests` (Python 3.11+ mit `actions/*/requirements.txt`) |
| Workflows | `actionlint` (in der CI als Job „Workflows prüfen“) |
| Probelauf | Job „Probelauf …“ der CI ruft jede Action aus dem Checkout auf |

## Versionen

Das Repo hat eine Version für alle Werkzeuge, nach SemVer:

| Stufe | Wann |
| --- | --- |
| Major | Ein nutzendes Repo muss etwas ändern: Aufruf, Eingaben, nötige Rechte, Form der Konfiguration, Adressen der erzeugten Seiten |
| Minor | Neues Werkzeug, neue optionale Eingabe oder Funktion, verträglich |
| Patch | Fehlerbehebung, Darstellung ohne neue Funktion, aktualisierte Abhängigkeiten |
| keine | Doku, Tests, CI, `AGENTS.md` – nichts, was ein nutzendes Repo erreicht |

- Jeder Pull Request mit Versionsfolge trägt einen Eintrag im [CHANGELOG](CHANGELOG.md) unter
  der Überschrift der nächsten Version (`## 1.2.3`), gezählt gegen das letzte Release. Steht der
  Abschnitt schon, kommt der Eintrag hinein; eine höhere Stufe benennt ihn um. Der Eintrag sagt,
  was sich für ein nutzendes Repo ändert und was dort zu tun ist.
- Die Beschreibung des Pull Requests nennt die Stufe mit Begründung.

## Merge (verbindlich)

| Stufe | Merge |
| --- | --- |
| keine Version betroffen | selbst, nach grüner CI |
| Patch | selbst, nach grüner CI |
| Minor, Major | **nur mit ausdrücklicher Bestätigung der Stufe** |

Das gilt auch nach grüner CI und auch dann, wenn die Aufgabe lautet, selbständig zu arbeiten:
Bestätigt werden muss die Stufe („Diese Änderung ist ein Minor, weil …“), nicht der Merge. Grund:
Über die Marke `v«major»` erreicht jedes Release alle nutzenden Repos, ohne dass dort jemand
etwas tut. Eine veröffentlichte Marke kommt nicht zurück.

Änderungen laufen über Pull Requests auf `main`; gemergt wird per Squash.

## Release

Ein Merge veröffentlicht nichts. Veröffentlicht wird von Hand mit dem Workflow `release`, erst
als Probelauf, dann echt:

```bash
gh workflow run release.yml -f version=1.2.3 -f dry-run=true
gh workflow run release.yml -f version=1.2.3 -f dry-run=false
```

Er prüft Version und CHANGELOG, setzt `v1.2.3` auf `main`, zieht `v1` nach und legt das GitHub
Release mit dem Abschnitt aus dem CHANGELOG an. `v1.2.3` wird nie verschoben, `v«major»` nur
vom Release. Ein neuer Major setzt seine eigene Marke; die alte bleibt stehen, bis alle nutzenden
Repos umgestellt sind.

## Konventionen

- **Sprache:** Doku, Kommentare, Meldungen, Commit-Betreffzeilen deutsch, in der „Du“-Form;
  Namen, die jemand tippt oder konfiguriert (Workflows, Eingaben, Dateien, Schlüssel), englisch.
- **Textdateien** UTF-8 ohne BOM, Umlaute ausgeschrieben (`ü`, nicht `ue`), deutsche
  Anführungszeichen „…“ und Gedankenstrich –.
- **Commits** im Imperativ („Füge … hinzu“), ein Thema je Commit.
- **Befehle zum Kopieren** als Einzeiler, ohne `\`-Fortsetzung.

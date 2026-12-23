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

Je Anwendungsfall gibt es einen wiederverwendbaren Workflow; seine Schritte liegen als
Composite Actions unter `actions/` und lassen sich auch einzeln verwenden.

## Versionen

SemVer, Änderungen im [CHANGELOG](CHANGELOG.md). Jede Version hat eine Marke `v1.2.3`, die nie
verschoben wird; die Marke der Hauptversion `v1` folgt jedem Release. Ruf die Werkzeuge über
`@v1` auf – so kommt jede verträgliche Verbesserung ohne Zutun. Ein Bruch erscheint als neue
Hauptversion; `v1` bleibt dann stehen.

## Mitarbeit

Regeln für Änderungen, Prüfungen, Versionen und Releases: [AGENTS.md](AGENTS.md).

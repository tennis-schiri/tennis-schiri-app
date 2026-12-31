# AGENTS.md — Entwicklungsstandard 1.0

## Zusammenarbeit und Umfang
- Lies vor Änderungen die relevanten Projektdateien, aktuellen Branch und bestehenden Entscheidungen. Projektbezogene Ergänzungen unten und spezifischere AGENTS.md-Dateien gelten für ihren Bereich.
- Erfülle den Auftrag vollständig mit kleinen, überprüfbaren Änderungen. Erhalte bestehende Funktionen, Regeln, Design, Datenformate und Schnittstellen, sofern der Auftrag nichts anderes verlangt.
- Plane bei komplexen, riskanten oder mehrstufigen Aufgaben zuerst Änderungen, Risiken und Tests. Unterscheide gesicherte Fakten von Annahmen; weise auf Widersprüche hin. Frage nur bei einer echten Blockade oder einer notwendigen Entscheidung nach.
- Nutze bestehende Tools, Komponenten und Tests zuerst. Neue Abhängigkeiten, große Refactorings und Formatierungsänderungen nur bei begründetem Bedarf. Keine ungefragten Funktions-, Preis-, Marken- oder Versionsänderungen.

## Qualität und Sicherheit
- Prüfe den Diff und den aktuellen Stand vor jedem Commit bzw. PR. Bestehende fremde oder lokale Änderungen erhalten; keine unerwarteten Änderungen überschreiben.
- Führe die passenden vorhandenen Tests aus und prüfe betroffene Grenzfälle. UI: mobil/desktop bzw. native Zielgeräte, relevante Zustände, Lesbarkeit, Bedienbarkeit und reduzierte Bewegung. Reale Geräte- oder Browserprüfung ehrlich von statischen Tests unterscheiden.
- Tests mit Beispieldaten oder isolierten Testdiensten durchführen. Keine echten Buchungen, Nachrichten, Zahlungen oder produktiven Datenänderungen durch Tests auslösen.
- Keine Zugangsdaten, Tokens, private personenbezogene Daten oder Sessiondaten in Code, Git, Logs oder öffentlichen Artefakten. Nur bereits genehmigte Zugänge nutzen; Zugriffsbeschränkungen respektieren.
- Fehler untersuchen und sinnvoll beheben; nicht durch Abschalten von Tests oder Umgehen der Ursache kaschieren. Nicht ausgeführte oder fehlgeschlagene Prüfungen benennen.

## Auslieferung
- Vor einem Push Workflow-Trigger, Branch, Zielumgebung und Seiteneffekte prüfen; bei Unsicherheit einen isolierten Branch verwenden. Produktiv-Deployments, irreversible Aktionen und externe Veröffentlichungen nur entsprechend dem konkreten Auftrag; nie allein zur Demonstration auslösen.
- Nach autorisierter Veröffentlichung Ziel, Ausführungsstatus und tatsächliches Ergebnis prüfen. Ein Commit oder grüner Build ist kein Nachweis einer Live-Aktualisierung.
- Abschluss knapp berichten: Änderungen, Tests/Ergebnisse, offene Punkte und tatsächlicher Deployment-/Release-Status.

## Projektspezifische Ergänzung
### TENNILO Tournament / Tennis-Schiri Turniermanager
- Beginn: README.md, ENTSCHEIDUNGEN.md, PROJEKTSTATUS.md und die betroffenen Format-/Backend-Konzepte lesen. Historische Statusangaben nicht als aktuellen Live-Stand behandeln. Frontend unter site/, Backend unter backend/, Roadmap unter roadmap-site/.
- Zählweisen, Doppel-/Mixed-Paarungen, OPC-Sonderregeln, Setzlisten, Platz-/Zeitplanung und Teilnehmerstatus unverändert lassen, außer ausdrücklich beauftragt. Regeln nach Format trennen, Grenzfälle (Freilose, Ausfälle, Undo/Neuberechnung, Gleichstand) testen, Termine/Teilnehmer aus autorisierten Quellen bestätigen. Keine echten Turnierdaten oder Buchungen im Test.
- Bestehende Authentifizierung, Rollen, private persistente Daten und öffentliche Demo-Daten trennen. Keine privaten Daten in JSON-Seeds oder öffentlichen Artefakten.
- Prüfen: Node und PHP 8.2+ gemäß .github/workflows/verify.yml; node --test tests/*.test.mjs, php tests/roadmap.php, php tests/roadmap-storage.php; bei Roadmap node --test roadmap-site/product-sections.test.mjs roadmap-site/daily-review.test.mjs; Backend-Tests anhand des aktuellen Workflows.
- Test-App, Roadmap-Subdomain und Produktivdaten getrennt behandeln. deploy.yml, roadmap-subdomain.yml und roadmap-sync.yml vor jeder Auslösung auf Bedingungen/Ziel prüfen. Keine Realveröffentlichung oder Versand im Test. Social-Tools (Buffer) und geplante Beiträge/Storys nicht ohne Auftrag verändern; Metricool/Buffer-Aufteilung beibehalten, bestehende Abgleichlogik beachten.

# TODO-Liste: User Stories als GitHub Issues integrieren

## Ziel
Die User Stories aus der Datei "UserStories.md" inklusive ihrer Tasks (Akzeptanzkriterien) als Issues in GitHub integrieren.

---

1. **GitHub Repository vorbereiten**
   - [ ] Stelle sicher, dass du ein GitHub Repository besitzt, in das die Issues integriert werden sollen.
   - [ ] Erstelle einen GitHub-Personal-Access-Token mit "repo"-Rechten.

2. **UserStories.md überprüfen**
   - [ ] Kontrolliere, ob alle User Stories korrekt und aus Sicht echter Nutzer formuliert sind.
   - [ ] Prüfe, ob die Akzeptanzkriterien als Aufgaben (Tasks) klar und vollständig sind.

3. **Skript zum Erstellen der Issues vorbereiten**
   - [ ] Installiere Python 3 auf deinem System.
   - [ ] Installiere die Bibliothek "requests" mit `pip install requests`.
   - [ ] Kopiere das bereitgestellte Python-Skript in eine Datei, z.B. `create_github_issues.py`.
   - [ ] Trage deinen GitHub-Token und den Repository-Namen im Skript ein.

4. **Skript ausführen**
   - [ ] Stelle sicher, dass sich die Datei "UserStories.md" im gleichen Verzeichnis wie das Skript befindet.
   - [ ] Führe das Skript aus: `python create_github_issues.py`
   - [ ] Überprüfe die Ausgaben des Skripts und achte auf Fehlermeldungen.

5. **Ergebnisse in GitHub kontrollieren**
   - [ ] Öffne dein GitHub Repository und prüfe, ob alle User Stories als Issues angelegt wurden.
   - [ ] Kontrolliere, ob die Akzeptanzkriterien als Task-Listen im Issue-Body erscheinen.
   - [ ] Überprüfe, ob Labels und Assignees korrekt übernommen wurden.

6. **Issues im Projektmanagement nutzen**
   - [ ] Ordne die Issues in GitHub Projects oder einem Kanban-Board.
   - [ ] Ergänze ggf. weitere technische Tasks oder verlinke Subtasks als eigene Issues.

---

**Hinweis:**
Falls du Anpassungen an den User Stories oder am Skript vornehmen möchtest, wiederhole die entsprechenden Schritte.

Damit kannst du deine User Stories inklusive Tasks Schritt für Schritt in GitHub integrieren und für die weitere Entwicklung nutzen.

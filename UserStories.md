---
name: "User Story"
about: "Erstelle eine neue User Story mit Subtasks"
title: "Story: Projekte abrufen"
labels: [Story]
assignees: ""
---

## User Story
Als **angemeldeter Nutzer** möchte ich **alle Kundenprojekte über die Weboberfläche abrufen können**, damit **ich einen Überblick über alle vorhandenen Projekte erhalte**.

---

## Akzeptanzkriterien
- [ ] Kriterium 1: Es existiert ein REST-Endpunkt zum Abrufen aller Projekte.
- [ ] Kriterium 2: Die Antwort enthält alle relevanten Projektdaten.
- [ ] Kriterium 3: Der Endpunkt ist nur für authentifizierte Nutzer mit gültigem JWT erreichbar.

---

---
name: "User Story"
about: "Erstelle eine neue User Story mit Subtasks"
title: "Story: Projekt anlegen"
labels: [Story]
assignees: ""
---

## User Story
Als **angemeldeter Nutzer** möchte ich **neue Kundenprojekte über die Weboberfläche anlegen können**, damit **ich neue Projekte in der Datenbank erfassen kann**.

---

## Akzeptanzkriterien
- [ ] Kriterium 1: Es existiert ein REST-Endpunkt zum Anlegen eines Projekts.
- [ ] Kriterium 2: Die Projektdaten werden validiert und in der Datenbank gespeichert.
- [ ] Kriterium 3: Der Endpunkt ist nur für authentifizierte Nutzer mit gültigem JWT erreichbar.

---

---
name: "User Story"
about: "Erstelle eine neue User Story mit Subtasks"
title: "Story: Projekt bearbeiten"
labels: [Story]
assignees: ""
---

## User Story
Als **angemeldeter Nutzer** möchte ich **bestehende Kundenprojekte über die Weboberfläche bearbeiten können**, damit **ich Projektdaten aktualisieren kann**.

---

## Akzeptanzkriterien
- [ ] Kriterium 1: Es existiert ein REST-Endpunkt zum Bearbeiten eines Projekts.
- [ ] Kriterium 2: Die Änderungen werden validiert und in der Datenbank gespeichert.
- [ ] Kriterium 3: Der Endpunkt ist nur für authentifizierte Nutzer mit gültigem JWT erreichbar.

---

---
name: "User Story"
about: "Erstelle eine neue User Story mit Subtasks"
title: "Story: Projekt löschen"
labels: [Story]
assignees: ""
---

## User Story
Als **angemeldeter Nutzer** möchte ich **Kundenprojekte über die Weboberfläche löschen können**, damit **ich nicht mehr benötigte Projekte entfernen kann**.

---

## Akzeptanzkriterien
- [ ] Kriterium 1: Es existiert ein REST-Endpunkt zum Löschen eines Projekts.
- [ ] Kriterium 2: Das Projekt wird aus der Datenbank entfernt.
- [ ] Kriterium 3: Der Endpunkt ist nur für authentifizierte Nutzer mit gültigem JWT erreichbar.

---

---
name: "User Story"
about: "Erstelle eine neue User Story mit Subtasks"
title: "Story: Authentifizierung mit JWT"
labels: [Story]
assignees: ""
---

## User Story
Als **Nutzer der Weboberfläche** möchte ich **mich per JWT authentifizieren**, damit **nur berechtigte Nutzer Zugriff auf die Endpunkte haben**.

---

## Akzeptanzkriterien
- [ ] Kriterium 1: Die Anwendung prüft bei jedem Request das JWT.
- [ ] Kriterium 2: Ohne gültiges JWT sind die Endpunkte nicht erreichbar.
- [ ] Kriterium 3: Die Authentifizierung ist dokumentiert und getestet.

---

---
name: "User Story"
about: "Erstelle eine neue User Story mit Subtasks"
title: "Story: Rollen und Rechte (später)"
labels: [Story]
assignees: ""
---

## User Story
Als **Admin oder Projektleiter** möchte ich **die Rechte für die Bearbeitung von Projektdaten einschränken können**, damit **nur berechtigte Nutzer bestimmte Aktionen ausführen dürfen**.

---

## Akzeptanzkriterien
- [ ] Kriterium 1: Es existiert ein Konzept für Rollen und Rechte.
- [ ] Kriterium 2: Die Endpunkte sind entsprechend der Rolle zugänglich.
- [ ] Kriterium 3: Die Umsetzung ist dokumentiert und getestet.

---


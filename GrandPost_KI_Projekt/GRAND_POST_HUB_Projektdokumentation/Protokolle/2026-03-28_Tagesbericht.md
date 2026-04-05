# Tagesbericht — 28.03.2026

**Projekt:** Zeiterfassung-App (MVP)  
**Entwickler:** Christoph  
**Arbeitszeit:** ca. 11:18 – 16:15 (laufend)

---

## Erledigte Aufgaben

### Bug-Fixes (Hoch)
- **Feierabend-Flow repariert** — Timer lief nach Tagesabschluss weiter, Entry hatte leere Beschreibung
  - Root Cause: `saveEntry` POST/PUT-Logik fehlerhaft (`knownEntryIds` State)
  - Fix: `saveEntry` auf reines PUT (Upsert) vereinfacht
  - Fix: `confirmDayEnd` mit Retry + State-Reset vor `fetchEntries`
  - Fix: `DayEndDialog` bekommt jetzt `currentEntry.description` statt leere Variable
  - Stuck Entry von Marco manuell abgeschlossen

### CSV Export (Hoch)
- **CSV statt TSV** — zurück auf Komma-getrennt wie gewünscht
- **Task-Details im Export** — Beschreibung enthält Tasks mit Status, Priorität + Zeiten
  - Format: `[erledigt] E-Mails [Hoch, 45 Min] | [offen] Planung [Mittel]`

### Beschreibungs-Generierung (Hoch)
- **Auto-Beschreibung aus Tasks** — bei Feierabend wird aus Tasks generiert:
  - `28.03.2026: E-Mails [Hoch, 45 Min], Projektplanung [Mittel, 120 Min]`
- **Prioritäten** (Hoch/Mittel/Niedrig) + Zeiten in Todos + CSV

### Dokument-Upload (Mittel)
- **Upload-Button in Navigation** — Büroklammer-Icon für alle Mitarbeiter
- **Upload pro Task** — Büroklammer bei jedem aktiven Task, aufklappbar
  - Dokument wird mit `taskId` verknüpft
  - Kompakt-Ansicht direkt im Task

### UI-Verbesserungen
- **Entry-Bearbeitung** — Textarea vergrößert (3 Zeilen), resize erlaubt, Placeholder
- **Task-Zeiten robuster** — 3 Fälle abgedeckt (duration, end_time, laufend)

---

## Getestete User
- **Marco** — Feierabend-Flow, Timer-Stop, Entry-Beschreibung
- **Chris** — Zeiterfassung, Task-Tracking

## Offene Punkte
- End-to-End Test des kompletten Feierabend-Flows mit neuen Fixes
- Marco hat noch einen aktiven Entry (Test läuft)
- Chris hat 2 aktive Entries (Cleanup nötig bei nächstem Test)

---

*Erstellt: 28.03.2026, 16:15*

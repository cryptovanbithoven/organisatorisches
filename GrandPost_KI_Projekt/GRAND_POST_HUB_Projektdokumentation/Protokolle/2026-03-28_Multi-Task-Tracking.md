# Tagesprotokoll — 28.03.2026
# Multi-Task-Tracking + Bugfixes + Port-Strategie

## Zusammenfassung
Multi-Task-Tracking Feature implementiert und getestet. Mehrere kritische Bugs gefunden und behoben.
Port-Strategie fuer alle Workspaces dokumentiert.

---

## ERLEDIGT

### 1. Multi-Task-Tracking — Backend (DB + API)
- **Tabelle:** `task_time_segments` in SQLite erstellt
- **CRUD-Funktionen:** create, end, get, update, delete, get_active
- **API-Endpunkte:** POST, GET, PUT, DELETE fuer Task-Segmente
- **Auto-Status:** Task-Status wechselt automatisch auf `in_progress` beim Start, zurueck auf `open` beim Stop
- **Dateien:** `database.py`, `main.py`

### 2. Multi-Task-Tracking — Frontend
- **TaskTabs Komponente:** Anzeige aller Tasks mit Play/Stop Buttons und Echtzeit-Timer
- **Auto-Switch-Logik:** Paralleles Multi-Tasking moeglich (mehrere Tasks gleichzeitig)
- **Tagesende-Dialog:** Task-Segment Zeit-Korrektur mit Warnungen bei Abweichungen
- **Dateien:** `TaskTabs.jsx`, `App.jsx`, `DayEndDialog.jsx`

### 3. Chef-Ansicht Verbesserungen
- **Task-Filter-Tabs:** Aktiv / Erledigt / Alle (Tasks verschwinden nicht mehr)
- **Optimistisches UI-Update:** Sofortige Status-Aenderungen ohne Flackern
- **Auto-Refresh:** Alle 15 Sekunden automatische Aktualisierung
- **Datei:** `ChefView.jsx`

### 4. Bug: Service Worker hat API-Headers gekillt
- **Root Cause:** SW ueberschrieb Original-Headers (Content-Type ging verloren)
- **Auswirkung:** Login + Task-Erstellung komplett kaputt (422 Errors)
- **Fix:** API-Requests direkt durchreichen ohne Header-Manipulation
- **React Render Error:** FastAPI Validation Errors (Objects) werden jetzt zu Strings konvertiert
- **Cache:** Version auf v3 gebumpt, Cache-Groesse auf max 50 Eintraege begrenzt
- **Datei:** `sw.js`, `App.jsx`

### 5. Weitere Bugfixes
- **Login:** Password nur senden wenn gesetzt (kein null)
- **Task-Erstellung:** Leere Strings zu null konvertiert fuer Backend-Validation
- **Description-Input:** onBlur entfernt (Text blieb nach Enter stehen)
- **fetchMyTasks:** Laedt alle zugewiesenen Tasks (nicht nur status=open)

### 6. Port-Strategie (Global Rules)
- **Dokumentiert in:** `WINDSURF_GLOBAL_RULES.md`
- **WS-07 Organisatorisches:** Backend 8042, Frontend 3070
- **WS-04 Audiotools:** Backend 8200-8299, Frontend 3200-3299
- **Vite Config:** Port 3070 + host:true fuer Netzwerk-Zugang
- **Handy-URL:** http://192.168.31.100:3070

---

## OFFEN / NAECHSTE SCHRITTE

### Prioritaet HOCH
1. **Task-Erstellung Chef-Seite:** Final testen (nach SW-Fix sollte funktionieren)
2. **Multi-Task-Tracking:** Paralleles Tracking vollstaendig testen
3. **Tagesende-Dialog:** Task-Zeit-Korrektur testen

### Prioritaet MITTEL
4. ~~**Dokument-Upload:**~~ ERLEDIGT (siehe unten)
5. **Kalender:** Urlaub/Kranktage/Feiertage Verwaltung
6. **Real-time Sync:** WebSocket fuer Live-Updates (aktuell: 15s Polling)

### Prioritaet NIEDRIG
7. **Studio/Raum-Zuweisung:** Wer arbeitet wann wo
8. **Global Rules:** In Windsurf Settings kopieren (Port-Strategie)
9. **PWA Optimierung:** Offline-Faehigkeit, Push-Notifications

---

## GEAENDERTE DATEIEN

### Backend
- `zeiterfassung-backend/main.py` — Task-Segment API + Auto-Status + Dokument-Upload API
- `zeiterfassung-backend/database.py` — task_time_segments + documents Tabellen + CRUD

### Frontend
- `zeiterfassung-app/src/App.jsx` — TaskTabs Integration, Login-Fix, fetchMyTasks, View-Refresh
- `zeiterfassung-app/src/components/TaskTabs.jsx` — NEU: Task-Timer Komponente
- `zeiterfassung-app/src/components/DayEndDialog.jsx` — Task-Zeit-Korrektur
- `zeiterfassung-app/src/components/ChefView.jsx` — Filter-Tabs, Auto-Refresh, Error-Handling, Dokumente-View
- `zeiterfassung-app/src/components/DocumentUpload.jsx` — NEU: Dokument-Upload mit Drag&Drop
- `zeiterfassung-app/public/sw.js` — Cache v3, API-Header Fix, Cache-Limit
- `zeiterfassung-app/vite.config.js` — Port 3070 + host:true

### Dokumentation
- `WINDSURF_GLOBAL_RULES.md` — Port-Strategie hinzugefuegt

---

## NACHTRAG: Dokument-Upload Feature

### Backend
- `documents` Tabelle: id, user_id, doc_type, title, filename, original_filename, mime_type, file_size, task_id, entry_id, notes, created_at
- Upload-Endpoint: POST /api/documents (multipart/form-data, max 10MB)
- Liste: GET /api/documents?user_id=&doc_type=&task_id=
- Download: GET /api/documents/{id}/download
- Loeschen: DELETE /api/documents/{id} (Datei wird archiviert, nicht geloescht)
- Erlaubte Typen: PDF, JPG, PNG, HEIC, WEBP, Word, Excel, TXT
- Dokumenttypen: krankmeldung, urlaubsantrag, beleg, vertrag, sonstiges
- Dateien: data/uploads/ (geloeschte → data/uploads/archiv/)

### Frontend
- DocumentUpload.jsx: Volle Ansicht (ChefView) + Kompakte Ansicht (fuer Tasks)
- Drag & Drop Upload
- Typ-Auswahl mit farbigen Labels
- Download + Loeschen mit Bestaetigung
- In ChefView als eigener View-Tab "Dokumente" integriert

---

## TECHNISCHE NOTIZEN

### Port-Strategie
| Workspace | Backend | Frontend |
|-----------|---------|----------|
| WS-01 HUB | 8000-8099 | 3000-3099 |
| WS-03 Bildtools | 8100-8199 | 3100-3199 |
| WS-04 Audiotools | 8200-8299 | 3200-3299 |
| WS-05 KI | 8300-8399 | 3300-3399 |
| WS-06 Infrastruktur | 8400-8499 | 3400-3499 |
| WS-07 Organisatorisches | 8042 | 3070 |
| PRIVAT Wertschmiede | 8500-8599 | 3500-3599 |

### Service Worker Lessons Learned
- NIEMALS Original-Headers von API-Requests ueberschreiben
- API-Requests immer direkt durchreichen (kein Cache, keine Modifikation)
- Statische Assets: Stale-While-Revalidate + Cache-Limit (max 50)

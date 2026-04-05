# GRAND POST HUB — Backend

## Lokaler Server für das GRAND POST HUB Projektmanagement-System

**Version:** 1.0 — 14. Februar 2026  
**Autor:** Christoph Egger  
**Technologie:** Python, FastAPI, SQLite

---

## Schnellstart

```bash
# 1. Abhängigkeiten installieren
pip install -r requirements.txt

# 2. Server starten
python -m uvicorn main:app --reload --port 8000

# 3. Im Browser öffnen
# API: http://localhost:8000
# Docs: http://localhost:8000/docs
# Demo: http://localhost:8000 (serviert die HTML-Demo)
```

Beim ersten Start wird die SQLite-Datenbank automatisch erstellt und mit Demo-Daten befüllt.

---

## API-Endpoints

### Dashboard
- `GET /api/dashboard` — Übersicht (Projekte, Tasks, Rechnungen, Team)

### Projekte
- `GET /api/projekte` — Alle Projekte
- `GET /api/projekte/{id}` — Einzelnes Projekt
- `POST /api/projekte` — Neues Projekt

### Zeiterfassung
- `GET /api/zeiterfassung` — Alle Einträge (Filter: mitarbeiter_id, projekt_id, datum_von, datum_bis)
- `POST /api/zeiterfassung` — Neuer Eintrag / Timer starten
- `PUT /api/zeiterfassung/{id}` — Eintrag aktualisieren
- `POST /api/zeiterfassung/timer-stop/{id}` — Timer stoppen
- `GET /api/zeiterfassung/stats` — Statistiken (Stunden pro Projekt/Person)

### Rechnungen & Invoicing
- `GET /api/rechnungen` — Alle Rechnungen (Filter: status)
- `POST /api/rechnungen` — Neue Rechnung / Angebot
- `PUT /api/rechnungen/{id}/status` — Status ändern
- `GET /api/rechnungen/stats` — Rechnungs-Statistiken
- `GET /api/rate-cards` — Rate Cards (Preisliste)

### Budgets
- `GET /api/budgets` — Alle Projekt-Budgets mit Positionen

### Equipment
- `GET /api/equipment` — Alle Geräte (Filter: kategorie)
- `POST /api/equipment` — Neues Gerät
- `PUT /api/equipment/{id}` — Gerät aktualisieren

### Kontakte
- `GET /api/kunden` — Alle Kunden (mit Projekte-Count und Umsatz)
- `POST /api/kunden` — Neuer Kunde
- `GET /api/freelancer` — Alle Freelancer

### Studios
- `GET /api/studios` — Alle Studios
- `GET /api/studios/buchungen` — Buchungen (Filter: datum, studio_id)
- `POST /api/studios/buchungen` — Neue Buchung (mit Konflikt-Check)

### Ideenschmiede
- `GET /api/ideen` — Alle Ideen
- `POST /api/ideen` — Neue Idee einreichen

### Team
- `GET /api/mitarbeiter` — Alle Mitarbeiter

---

## Datenbank

- **Datei:** `grand_post_hub.db` (SQLite, wird automatisch erstellt)
- **Tabellen:** 17 Tabellen für alle Module
- **Demo-Daten:** 10 Mitarbeiter, 6 Freelancer, 6 Kunden, 10 Projekte, 8 Studios, 8 Rechnungen, 15 Equipment, 17 Zeiteinträge, 18 Budget-Positionen, 9 Rate Cards

### Tabellen-Übersicht

| Tabelle | Beschreibung |
|---------|-------------|
| `mitarbeiter` | Team-Mitglieder |
| `freelancer` | Externe Freelancer |
| `kunden` | Kunden-Datenbank |
| `projekte` | Alle Projekte |
| `projekt_team` | Projekt ↔ Mitarbeiter Zuordnung |
| `tasks` | Aufgaben |
| `subtasks` | Unter-Aufgaben |
| `studios` | Studios (Kaiserstraße + Seidengasse) |
| `studio_buchungen` | Studio-Reservierungen |
| `rechnungen` | Rechnungen & Angebote |
| `rechnungspositionen` | Einzelpositionen einer Rechnung |
| `rate_cards` | Preisliste (Studios + Personal) |
| `budget_positionen` | Budget-Positionen pro Projekt |
| `zeiteintraege` | Zeiterfassung (manuell + Auto-Tracking) |
| `equipment` | Geräte-Inventar |
| `equipment_log` | Check-in/out Protokoll |
| `ideen` | Ideenschmiede-Einreichungen |
| `kalender_events` | Kalender-Einträge |
| `nachrichten` | Chat-Nachrichten |

---

## Architektur

```
GRAND_POST_HUB_Backend/
├── main.py              ← FastAPI Server + alle Endpoints
├── database.py          ← SQLite Schema + Demo-Daten
├── requirements.txt     ← Python-Dependencies
├── README.md            ← Diese Datei
└── grand_post_hub.db    ← SQLite-Datenbank (wird beim Start erstellt)
```

### Nächste Schritte

- [ ] HTML-Demo mit Backend verbinden (fetch statt statische Daten)
- [ ] Auth (Login, Rollen: GF, MA, Kunde)
- [ ] Drag & Drop Studio-Buchung
- [ ] ProTools Auto-Tracking Integration
- [ ] Export (CSV, PDF, BMD/DATEV)
- [ ] WebSocket für Live-Updates
- [ ] Desktop-App (Electron/Tauri)
- [ ] Mobile PWA

---

**100% Lokal · DSGVO-konform · Kein Cloud-Dependency**

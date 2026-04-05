---
title: "ROADMAP: VOM PROTOTYP ZUR PLATTFORM"
date: "Maerz 2026"
---


GRAND POST HUB — Roadmap & Phasenplan
Version: 1.1 — 16. Februar 2026
Autor: Christoph Egger


# ROADMAP: VOM PROTOTYP ZUR PLATTFORM

## Strategie: Infrastruktur → Frontend → Backend → KI

> **Prinzip:** Zuerst die Basis schaffen (Hardware, Netzwerk, Server), dann die Oberfläche verfeinern (Frontend), dann die Daten-Logik (Backend), und ERST DANN die KI-Module. Ohne Infrastruktur kein Backend. Ohne Backend keine echten Daten. Ohne echte Daten keine sinnvolle KI.

---

## AKTUELLER STAND (14. Februar 2026)

| Was | Status |
|-----|--------|
| Interaktive Demo (HTML, 30+ Module, standalone) |  Fertig |
| Backend-Prototyp (FastAPI + SQLite, erste Endpunkte) |  Begonnen |
| Alle Dokumente + Förderanträge aktualisiert |  Fertig |
| Demo praesentieren übergeben |  Heute |

---

## PHASE 0: KONZEPT & PROTOTYP  ABGESCHLOSSEN
**Zeitraum:** November 2025 — Februar 2026

| Deliverable | Status |
|-------------|--------|
| Masterplan V3 |  |
| Interaktive Demo V2 (30+ Module, 3 Perspektiven) |  |
| Backend-Prototyp (SQLite + FastAPI) |  Begonnen |
| 6 Förderanträge vorbereitet |  |
| Projektdokumentation mit allen Dokumenten |  |
| FarmersWife-Vergleich + Ersatz-Strategie |  |

---

## PHASE 1: INFRASTRUKTUR (Monate 1–2)
**Ziel:** Grand Post hat die Hardware und das Netzwerk, auf dem alles läuft.

### 1.1 Hardware beschaffen

| Gerät | Funktion | Budget |
|-------|----------|--------|
| Mac Studio M3 Ultra 96GB | Inference Server (KI-Modelle, API, 24/7) | 3.700 € |
| Mac Studio M4 Max 128GB | Training Server (Fine-Tuning, Batch-Jobs) | 3.500 € |
| Mac Mini M4 Pro 48GB | Office Server (HUB Backend, Zeiterfassung, Monitoring) | 1.800 € |
| 10GbE Switch + USV | Netzwerk + Ausfallsicherheit | 1.500 € |

**Gesamt Hardware: ~10.500 €**

>  Hardware-Empfehlungen müssen vor Beschaffung validiert werden. Prüfung: Welche Hardware ist bereits vorhanden? Was kann man wiederverwenden?

### 1.2 Netzwerk & Sicherheit

| Aufgabe | Details |
|---------|---------|
| VLAN einrichten | KI-Server in separatem Netzwerksegment |
| Firewall/Zugriff | Nur internes Netz, kein Internet-Zugang für KI-Server |
| 10GbE Anbindung | Alle 3 Server + bestehende Workstations |
| Backup-Strategie | RAID + NAS (Synology, bereits vorhanden?) |
| SSL/TLS | Interne Zertifikate für verschlüsselte Kommunikation |

### 1.3 Server aufsetzen

| Server | Software | Funktion |
|--------|----------|----------|
| **Office Server** | Docker, FastAPI, PostgreSQL, Traefik | GRAND POST HUB Backend |
| **Inference Server** | Docker, Ollama/vLLM, Whisper, YOLO | KI-Modelle hosten |
| **Training Server** | Docker, PyTorch, Notebooks | Fine-Tuning, Experimente |

### 1.4 Design-Prinzip: KI-ready von Anfang an

Bereits in Phase 1 wird die Architektur so aufgebaut, dass KI-Agenten später über dieselben REST-APIs wie menschliche Nutzer auf die Daten zugreifen können. **Kein Umbau nötig in Phase 4** — die KI steckt sich einfach ein.

### 1.5 Deliverables Phase 1

- [ ] 3 Server beschafft und eingerichtet
- [ ] VLAN + 10GbE funktional
- [ ] PostgreSQL läuft auf Office Server
- [ ] FastAPI Backend erreichbar im lokalen Netz
- [ ] API-Struktur: Saubere REST-Endpoints für alle Module (KI-ready)
- [ ] Backup-System funktional
- [ ] Alle Mitarbeiter können den HUB im Browser aufrufen

---

## PHASE 2: FRONTEND OPTIMIEREN (Monate 2–4)
**Ziel:** Die Demo wird zur echten Web-App. Responsive, bedienbar, professionell.

### 2.1 Technologie-Wechsel

| Von | Zu |
|-----|----|
| Einzige HTML-Datei (statisch) | React/Vue SPA (dynamisch) |
| Statische Demo-Daten | Echte Daten aus dem Backend |
| Nur Desktop | Responsive (Desktop + Tablet + Mobil) |
| Kein Login | Auth-System (GF, MA, Kunde) |

### 2.2 Prioritäts-Reihenfolge Frontend

| Prio | Modul | Warum zuerst? |
|------|-------|---------------|
| 1 | **Zeiterfassung** | Sofort nutzbar, täglicher Mehrwert, ersetzt sofort Zettel/Excel |
| 2 | **Studio-Buchung** | Drag & Drop Kalender, ersetzt sofort FarmersWife |
| 3 | **Rechnungen** | Direkt Geld-relevant, Rate Cards, Zahlungsstatus |
| 4 | **Dashboard** | Übersicht für die Geschaeftsfuehrung — zeigt den Mehrwert |
| 5 | **Projekte** | Kern-Modul, wird von allem anderen referenziert |
| 6 | **Equipment** | Relativ eigenständig, schnell umsetzbar |
| 7 | **Kontakte** | Relativ eigenständig, schnell umsetzbar |
| 8 | **Kalender** | Team + persönlich, ersetzt Papier |
| 9 | **HUB Messenger** | Echtzeit-Chat, Projekt-Kanäle, ersetzt WhatsApp für Geschäftliches |
| 10 | **Ideenschmiede** | Niedrigere Prio, aber motivierend für Mitarbeiter |
| 11 | **KI-Module** | Erst wenn Infrastruktur + Daten stehen |

### 2.3 Deliverables Phase 2

- [ ] React/Vue Projekt aufgesetzt
- [ ] Auth-System (Login, 3 Rollen)
- [ ] Zeiterfassung funktional (Timer, Einträge, Auswertung)
- [ ] Studio-Buchung funktional (Drag & Drop)
- [ ] Rechnungen funktional (CRUD, Rate Cards)
- [ ] Dashboard mit Live-Daten
- [ ] HUB Messenger Stufe 1 (Echtzeit-Chat, Kanäle, Direkt-Nachrichten)
- [ ] Responsive auf Tablet/Mobil nutzbar

---

## PHASE 3: BACKEND AUSBAUEN (Monate 3–6)
**Ziel:** Alle Module voll funktional mit echten Daten, Export, Import.

### 3.1 Datenbank-Migration

| Von | Zu |
|-----|----|
| SQLite (Prototyp) | PostgreSQL (Produktion) |
| Lokale Datei | Server-basiert, Multi-User |
| Keine Backups | Tägliche automatische Backups |

### 3.2 Backend-Features pro Modul

| Modul | Features |
|-------|----------|
| **Zeiterfassung** | Auto-Tracking Vorbereitung (ProTools Metadata), Export CSV/PDF |
| **Rechnungen** | PDF-Generierung, BMD/DATEV-Export, Zahlungserinnerung |
| **Budgets** | Automatische Befüllung aus Zeiterfassung × Rate Cards |
| **Equipment** | QR-Code Check-in/out, Wartungs-Erinnerungen |
| **Kontakte** | vCard-Import/Export, Freelancer-Verfügbarkeitskalender |
| **Kalender** | iCal-Integration, Abwesenheits-Workflow (Antrag → Genehmigung) |
| **Projekt-Dossier** | IMAP E-Mail-Integration, automatische Zuordnung |
| **KI-Ordnungsagent** | File-Watcher für Projekt-Ordner auf K:/ |
| **HUB Messenger** | WebSocket-basiert, Echtzeit, Projekt-Kanäle, Datei-Sharing, @Mentions, E-Mail-Bridge |

### 3.3 Cross-Platform Vorbereitung

| Plattform | Technologie | Priorität |
|-----------|-------------|-----------|
| Browser (LAN) | React SPA |  Phase 2 |
| Progressive Web App | PWA Manifest + Service Worker | Phase 3 |
| Desktop Mac | Tauri oder Electron | Phase 3 |
| Desktop Windows | Tauri oder Electron | Phase 3 |
| Mobile iOS/Android | PWA (kein nativer Build nötig) | Phase 3 |

### 3.4 Deliverables Phase 3

- [ ] PostgreSQL Migration abgeschlossen
- [ ] PDF-Export für Rechnungen
- [ ] BMD/DATEV-Schnittstelle (für Buchhaltung)
- [ ] E-Mail-Integration (IMAP)
- [ ] PWA installierbar auf Handys
- [ ] Desktop-App für Mac + Windows
- [ ] HUB Messenger Stufe 2 (E-Mail-Bridge, Push-Notifications, Datei-Sharing)
- [ ] Alle Module voll funktional mit echten Daten

---

## PHASE 4: KI-MODULE (Monate 6–18)
**Ziel:** Die KI-Tools, für die alles gebaut wurde.

> **Erst jetzt** haben wir die Infrastruktur (Phase 1), die Oberfläche (Phase 2) und die Datengrundlage (Phase 3), um KI sinnvoll einzusetzen.

### 4.1 KI-Module Reihenfolge

| Prio | Modul | Abhängigkeit |
|------|-------|-------------|
| 1 | **Auto-Zeiterfassung** | Pro Tools Session-Tracking → Zeiterfassung im HUB |
| 2 | **KI-Ordnungsagent** | File-Watcher → Ordnerstruktur erzwingen |
| 3 | **Smart Scene Detection** | Audio/Video Analyse → Projekt-Dossier |
| 4 | **Loudness Automation** | Audio-KI → QC-Reports |
| 5 | **Intelligent Asset Tagging** | CLAP Embeddings → Suche |
| 6 | **Auto-Ambience Filler** | Audio-KI → Foley/Sound Design |
| 7 | **Smart Dailies** | Video-KI → Dailies-Modul |
| 8 | **Color Matching** | Video-KI → Color Suite |
| 9 | **TTS mit Akzenten** | Voice-KI |
| 10 | **Akquise-Empfehlungen** | Workflow-KI → Akquise-Tracking |
| 11 | **Prädiktives Scheduling** | Workflow-KI → Kalender |

### 4.2 Warum Auto-Zeiterfassung zuerst?

```
ProTools Session öffnen → HUB erkennt: "Karim arbeitet an Nachtfalter"
                         → Zeiterfassung startet automatisch
                         → Session schließen → Timer stoppt
                         → Stunden fließen in Budget-Actuals
                         → Monatsende: Export für Lohnverrechnung

VORTEIL: Sofort sichtbarer Mehrwert für ALLE Mitarbeiter + GF
         Kein manuelles Eintragen mehr
         Budget-Tracking wird automatisch gefüttert
```

### 4.3 Deliverables Phase 4

- [ ] ProTools Auto-Tracking funktional
- [ ] KI-Ordnungsagent überwacht Projektordner
- [ ] Mindestens 3 Audio/Video-KI-Tools in Beta
- [ ] CO2/Green Filming Tracker
- [ ] Plugin-Integration (VST3/AU/AAX)
- [ ] Team-Schulung abgeschlossen

---

## PHASE 5: ERWEITERUNGEN (ab Monat 12)
**Ziel:** Modulare Erweiterungen basierend auf Bedarf.

### 5.1 Geplante Module

| Modul | Beschreibung | Abhängigkeit |
|-------|-------------|-------------|
| **Raumsteuerung** | Loxone (Licht, Heizung), Vaillant (Gastherme), Thermostate | Loxone REST-API, Modbus, CCU3 |
| **Energiemonitoring** | Stromverbrauch pro Studio/Server, CO2-Bilanz | Smart Meter Anbindung |
| **Workflow-Builder** | Mitarbeiter können eigene Automationen bauen (Node-Editor) | n8n Integration |
| **SaaS-Version** | HUB als Produkt für andere Studios anbieten | Multi-Tenancy, Cloud-Option |

### 5.2 Raumsteuerung Detail

```
GRAND POST HUB → Raumsteuerung
 Loxone Miniserver (REST-API)
    Licht ein/aus/dimmen
    Jalousien
    Klimaanlage
    Szenen (z.B. "Mischung" = Licht gedimmt, Klima leise)
 Vaillant Controller (Modbus/RS485)
    Gastherme Status
    Druck-Monitoring
 Thermostate (Homematic IP → CCU3 → xmlrpc)
     Raumtemperatur pro Studio
     Sollwert setzen
     Heiz-Historien

INTEGRATION: "Studio gebucht → Licht + Klima automatisch an"
             "Studio frei → Standby-Modus"
```

> **Hinweis Thermostate:** Der Homematic IP Access Point 2 nutzt Cloud. Empfehlung: CCU3 oder RaspberryMatic als lokale Bridge installieren, dann lokale API (xmlrpc) verfügbar.

---

## TIMELINE ÜBERSICHT

```
2026

FEB  MAR  APR  MAI  JUN  JUL  AUG  SEP  OKT  NOV  DEZ


PHASE 0 


PHASE 1: INFRASTRUKTUR
      
      Hardware  Netzwerk  Server

PHASE 2: FRONTEND
          
          React SPA  Auth  Zeiterfassung  Studio  Rechnungen

PHASE 3: BACKEND AUSBAUEN
              
              PostgreSQL  Export  E-Mail  PWA  Desktop-App

PHASE 4: KI-MODULE
                      
                      Auto-Tracking  Ordnungsagent  Audio-KI  Video-KI

PHASE 5: ERWEITERUNGEN
                                              
                                              Raumsteuerung  SaaS
```

---

## MEILENSTEINE FÜR FÖRDERGEBER

| Meilenstein | Monat | Deliverable | Förder-relevant |
|-------------|-------|-------------|-----------------|
| **MS0** | 0 | Prototyp (Demo + Backend begonnen) |  Demo fertig, Backend in Arbeit |
| **MS1** | 2 | Infrastruktur steht | Hardware-Nachweis |
| **MS2** | 4 | Frontend funktional (Zeiterfassung, Studios, Rechnungen) | Zwischen-Report |
| **MS3** | 6 | Backend komplett, alle Module funktional | **Meilenstein 1 Abnahme** |
| **MS4** | 9 | Erste KI-Module in Beta | Zwischen-Report |
| **MS5** | 12 | KI-Module produktiv, Auto-Tracking | Zwischen-Report |
| **MS6** | 15 | Erweiterungen (Raumsteuerung, Desktop-App) | Zwischen-Report |
| **MS7** | 18 | Alles produktiv, Team geschult | **Projektabschluss** |

---

## KOSTEN PRO PHASE

| Phase | Hauptkosten | Geschätzt |
|-------|-------------|-----------|
| Phase 1: Infrastruktur | Hardware, Netzwerk | ~12.000 € |
| Phase 2: Frontend | Personalkosten (Christoph) | ~24.000 € |
| Phase 3: Backend | Personalkosten + ext. Entwickler | ~48.000 € |
| Phase 4: KI-Module | Personalkosten + ext. Entwickler | ~96.000 € |
| Phase 5: Erweiterungen | Personalkosten + Hardware (Raumsteuerung) | ~70.000 € |
| **GESAMT** | | **~250.000 €** |

---

## RISIKOMANAGEMENT

| Risiko | Wahrscheinlichkeit | Maßnahme |
|--------|-------------------|----------|
| Hardware-Lieferzeit | Mittel | Frühzeitig bestellen, Alternativen prüfen |
| Förderung verzögert | Mittel | Anfangen mit vorhandener Hardware, Cloud-Fallback |
| One-Man-Development | Hoch | Externe Unterstützung in Phase 3-4, Modularisierung |
| Mitarbeiter-Akzeptanz | Niedrig | Ideenschmiede, frühes Einbeziehen, Schulung |
| Scope Creep | Hoch | Strikte Priorisierung, Module einzeln abschließen |

---

## DEIN NÄCHSTER SCHRITT (HEUTE)

1. **Demo praesentieren** (GRAND_POST_OS_Demo_V2.html)
2. **FFG-Beratungstermin vereinbaren** (→ Hardware-Budget freigeben)
3. **Bestehende Hardware inventarisieren** (Was hat Grand Post schon? Server, NAS, Netzwerk?)
4. **Mitarbeiter-Interviews planen** (Wer braucht was zuerst? → Priorisierung validieren)

---


GRAND POST HUB — Roadmap V1.0
Erstellt: 14. Februar 2026
Autor: Christoph Egger


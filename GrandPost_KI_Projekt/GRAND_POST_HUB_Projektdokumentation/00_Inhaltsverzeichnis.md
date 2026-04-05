---
title: "INHALTSVERZEICHNIS"
date: "Maerz 2026"
---


GRAND POST HUB — Projektdokumentation
Zusammengestellt: 14. Februar 2026
Autor: Christoph Egger
Version: 3.1 (aktualisiert 16. Februar 2026)


# INHALTSVERZEICHNIS

## Kern-Dokumente

| Nr. | Dokument | Inhalt | Seiten |
|-----|----------|--------|--------|
| **01** | `01_Projektvorstellung_fuer_die Geschaeftsfuehrung.md` | Projektuebersicht, direkt  gerichtet | 6 |
| **02** | `02_GRAND_POST_HUB_Konzept.docx` | Alles zum HUB: 29 Module, Architektur, Vision, Cross-Platform | 12+ |
| **03** | `03_Technischer_Tiefgang.md` | HUB-Architektur, KI-Modelle, Sicherheit, Systemdesign | 15+ |
| **04** | `04_Masterplan_KI_Innovation.docx` | Gesamtstrategie, Phasenplan, Kosten, Ethik | 10+ |
| **05** | `05_Roadmap_Phasenplan.docx` | Konkreter Umsetzungsplan: Infrastruktur → Frontend → Backend → KI | 8+ |
| **06** | `06_Executive_Summary.docx` | Kompakte Zusammenfassung auf 2 Seiten — für Schnell-Leser | 2 |

## Interaktive Demo

| Datei | Beschreibung |
|-------|-------------|
| `GRAND_POST_OS_Demo_V2.html` | **Vollständige interaktive Demo** — einfach Doppelklick im Browser öffnen. Kein Server nötig, keine Installation. 30+ Module, 3 Perspektiven (GF, MA, Kunde). |

### Was ist in der Demo?

**Übersicht & Finanzen:**
Dashboard, Finanzen, Rechnungen & Invoicing ( NEU), Projekt-Budgets ( NEU)

**Produktion:**
10 Projekte, Projekt-Dossier, Dreh, Dailies, Studios

**Postproduktion:**
Tasks (mit Detail-Ansicht), Datenaustausch, System-Logs

**Organisation:**
Team & Planung, Kalender, Zeiterfassung ( NEU), Kontakte & Freelancer ( NEU), Equipment ( NEU), HUB Messenger (Echtzeit-Chat), Essensgruppe, Green Producing

**Management:**
Förderanträge, GRAND AI, KI-Transparenz, Akquise-Tracking, GRAND Engine, Ideenschmiede ( NEU)

**Mitarbeiter-Perspektive:**
Meine Aufgaben (mit Subtask-Detail), Meine Projekte, Studio-Buchung, Meine Zeiterfassung ( NEU), Ideenschmiede

**Kunden-Portal:**
Mein Projekt, Dailies & Review, Freigaben, Downloads, Nachrichten

## Förderanträge

| Datei | Fördergeber | Summe |
|-------|-------------|-------|
| `FFG_Basisprogramm_Antrag.md` | FFG | 125.000 € |
| `aws_Digitalisierung_Antrag.md` | aws | 50.000 € |
| `Wirtschaftsagentur_Wien_Digitalisierung.md` | WA Wien | 10.000 € |
| `Wirtschaftsagentur_Wien_Innovation.md` | WA Wien | 50.000 € |
| `Forschungspraemie_Antrag.md` | BMF | 14% Prämie |
| `EU_Creative_Europe_MEDIA_Pilot.md` | EU | 150.000 € |

## Anhänge

| Datei | Inhalt |
|-------|--------|
| `IP_Rechte_Marktanalyse_V2.md` | Marktanalyse IP-Rechte, Beteiligungsmodelle |
| `Mitarbeiter_Wunsch_Formular.md` | Vorlage für Mitarbeiter-Feedback |
| `Neuronale_Netzwerke_Erklaerung.md` | KI-Grundlagen verständlich erklärt |
| `Neuronale_Netzwerke_FAQ_Tiefgang.md` | Tiefgehende FAQ zu neuronalen Netzen |
| `Rollen_Projektstruktur_V2.md` | Rollen, Verantwortlichkeiten, Projektstruktur |
| `Technologie_Stack_Komplett.md` | Vollständiger Tech-Stack mit Alternativen |

## Tabellen (CSV/XLSX)

| Datei | Inhalt |
|-------|--------|
| `Kostenplan_GRAND_AI.xlsx` | Detaillierter Kostenplan |
| `Foerderungen_Uebersicht.csv` | Alle Förderungen mit Status |
| `Finanzierungsplan.csv` | Finanzierungsstruktur |
| `Personal_Kosten.csv` | Personalkosten-Aufstellung |
| `Hardware_Kosten.csv` | Hardware-Budget |
| `Kostenplan_Uebersicht.csv` | Kostenplan-Zusammenfassung |
| `EU_Partner_Potenzial.csv` | Potenzielle EU-Kooperationspartner |
| `Konzept_Arbeitszeiterfassung.csv` | Arbeitszeiterfassungs-Konzept |

---

## Wichtige Neuerungen (V3.0 — 14. Februar 2026)

### Farmer's Wife Ersatz
Der GRAND POST HUB ersetzt vollständig die externe Software "Farmer's Wife" durch eigene Module:
- **Rechnungen & Invoicing** — Angebote, Rechnungen, Rate Cards, Zahlungsstatus
- **Projekt-Budgets** — Actuals vs. Plan pro Projekt, Margen-Tracking
- **Equipment-Management** — Inventar, Standort, Wartung, Seriennummern
- **Zeiterfassung** — Team-Timesheets + persönliche Zeiterfassung, Live-Tracking
- **Kontakte & Freelancer** — Kunden-DB, Freelancer-Pool mit Skills und Verfügbarkeit

### Modulare Architektur
Der HUB ist modular aufgebaut — neue Module können jederzeit angedockt werden:
- **Raumsteuerung** (Loxone, Vaillant, Thermostate) — geplant
- **Gebäudemanagement** (Licht, Heizung, Klima) — geplant
- **Weitere Integrationen** je nach Bedarf

### Cross-Platform
Ziel: Browser + Desktop-App (Windows & Mac) + Mobile App (iOS & Android)
Technologie: Progressive Web App (PWA) + Electron/Tauri für Desktop

### HUB Messenger
Interner Echtzeit-Chat mit Projekt-Kanälen, Direkt-Nachrichten, Datei-Sharing, @Mentions, Gelesen-Status und Push-Notifications. Ersetzt WhatsApp für geschäftliche Kommunikation. E-Mail-Bridge für externe Kontakte. Separate leichte Chat-App geplant (PWA/Tauri).

### KI-ready Architektur
Der HUB funktioniert komplett ohne KI. Jedes Modul läuft zuverlässig ohne KI-Abhängigkeit. Die KI kommt später als optionale Erweiterung dazu — über dieselben APIs wie menschliche Nutzer. Kein Umbau nötig.

### KI-Ideenschmiede
Mitarbeiter können Tool-Wünsche einreichen → KI generiert strukturierte Prompts und Projektpläne → wird umgesetzt

---


Stand: 16. Februar 2026
Alle Dokumente aktualisiert auf V3.1


---
title: "TECHNOLOGIE-STACK KOMPLETT"
date: "Maerz 2026"
---


GRAND POST HUB & GRAND-AI
Konzept & Entwicklung: Christoph Egger
Version: 2.0 (aktualisiert 16. Februar 2026)


# TECHNOLOGIE-STACK KOMPLETT
## Alle Tools, Frameworks und Systeme im Überblick

---

## 1. ENTWICKLUNGSUMGEBUNG

### 1.1 Code-Editor & KI-Assistenz

| Tool | Funktion | Status |
|------|----------|--------|
| **Windsurf (Codeium)** | KI-gestützter Code-Editor |  Aktuell in Verwendung |
| **Cursor** | Alternative KI-IDE |  Backup/Alternative |
| **VS Code** | Basis-Editor |  Installiert |

**Warum Windsurf?**
- KI-Assistenz für schnellere Entwicklung
- Versteht Kontext über mehrere Dateien
- Hilft bei Python, JavaScript, Docker
- **Wichtig:** Nur für Entwicklung, nicht für sensible Daten

### 1.2 Windsurf Kosten & Abo-Modelle

| Plan | Preis | Features |
|------|-------|----------|
| **Free** | 0€/Monat | Basis-Funktionen, limitierte Credits |
| **Pro** | ~14€/Monat ($15) | Unlimited Autocomplete, mehr Credits |
| **Teams** | ~28€/User/Monat ($30) | Team-Features, Admin-Dashboard |
| **Enterprise** | Auf Anfrage | SSO, Compliance, Support |

**Realistische Kosten für GRAND-AI (basierend auf Erfahrungswerten):**

| Position | Rechnung |
|----------|----------|
| Windsurf Pro Basis | 14€/Monat |
| Add-on Credits (realistisch) | 80-130€/Monat |
| **Gesamt pro Monat** | **~100-150€/Monat** |
| **18 Monate Projekt** | **1.800-2.700€** |

**Im Budget berücksichtigt:**

```
Software/Lizenzen (aktuell):     3.150€
Davon Windsurf (18 Monate):    ~2.250€ (Mittelwert)
Sonstige Lizenzen:               ~900€
```

**Warum so viel?**
- Bei komplexen Projekten werden Credits schnell verbraucht
- Token-basierte Abrechnung bei leistungsstarken Modellen (Claude, etc.)
- Auto-Refill kann Kosten in die Höhe treiben
- Erfahrungswert: Teilweise täglicher Nachkauf nötig

**Hinweis zur EU-Souveränität:**
- Windsurf/Codeium ist ein US-Unternehmen
- Wird NUR für Code-Entwicklung verwendet
- Sensibles Filmmaterial geht NIEMALS durch Windsurf
- Für Produktion werden 100% lokale/EU-Tools verwendet
- Umstieg auf EU-Alternative (falls verfügbar) wird geprüft

### 1.2 Versionskontrolle

| Tool | Funktion |
|------|----------|
| **Git** | Versionskontrolle |
| **GitHub/GitLab** | Repository (privat) |

---

## 2. WORKFLOW-AUTOMATION

### 2.1 Node-basierte Systeme

| Tool | Herkunft | Funktion | Lokal? |
|------|----------|----------|--------|
| **n8n** |  Deutschland | Workflow-Automation |  Ja |
| **Windmill** |  Frankreich | Scripts & Workflows |  Ja |
| **Node-RED** | Open Source | IoT & Automation |  Ja |

### Was ist n8n?

```

 n8n - WORKFLOW AUTOMATION                                                   

                                                                             
                                         
  Trig-File Whis-Mis- Pro-                        
  ger      Read     per      tral     Tools                       
                                         
                                                                             
  Beispiel: Neue Datei erkannt → Audio extrahieren → Transkribieren →       
            Zusammenfassung generieren → Marker in ProTools                  
                                                                             
  VORTEILE:                                                                  
  • Visueller Editor (keine Programmierung nötig)                            
  • 400+ Integrationen                                                       
  • Self-hosted (Daten bleiben lokal)                                        
  • Open Source                                                              
                                                                             

```

### Was ist Windmill?

```

 WINDMILL - SCRIPTS & WORKFLOWS                                              

                                                                             
  Ähnlich wie n8n, aber:                                                     
  • Fokus auf Code-Ausführung (Python, TypeScript, Go, Bash)                 
  • Besser für komplexe Logik                                                
  • Scheduling (Cron-Jobs)                                                   
  • API-Endpunkte automatisch                                                
                                                                             
  VERWENDUNG BEI GRAND-AI:                                                   
  • Batch-Jobs (nachts große Dateien verarbeiten)                            
  • API-Endpoints für ProTools-Integration                                   
  • Scheduled Reports (CO2, Zeiterfassung)                                   
                                                                             

```

### Wann welches Tool?

| Aufgabe | Tool | Warum |
|---------|------|-------|
| Einfache Automation | **n8n** | Visuell, schnell gebaut |
| Komplexe Logik | **Windmill** | Mehr Code-Kontrolle |
| Echtzeit-Trigger | **n8n** | Webhooks, File-Watch |
| Batch-Verarbeitung | **Windmill** | Scheduling, Queues |
| Mitarbeiter baut selbst | **n8n** | Einfacher zu lernen |

---

## 3. KI-MODELLE (Inference)

### 3.1 Sprache (LLM)

| Modell | Größe | RAM | Aufgabe |
|--------|-------|-----|---------|
| **Mistral 7B** | 4-8 GB | 16 GB | Text verstehen, generieren |
| **Mixtral 8x7B** | 25-50 GB | 64 GB | Komplexere Aufgaben |
| **Llama 3 8B** | 5-10 GB | 16 GB | Alternative zu Mistral |

### 3.2 Audio

| Modell | Größe | RAM | Aufgabe |
|--------|-------|-----|---------|
| **Whisper** | 0.04-3 GB | 4-8 GB | Speech-to-Text |
| **CLAP** | 0.6 GB | 4 GB | Audio-Embeddings |
| **XTTS-v2 / Piper TTS** | 2 GB | 8 GB | Text-to-Speech |

### 3.3 Video/Bild

| Modell | Größe | RAM | Aufgabe |
|--------|-------|-----|---------|
| **YOLO v8** | 0.006-0.14 GB | 2 GB | Objekt-Erkennung |
| **SAM** | 0.1-2.5 GB | 4-16 GB | Segmentierung |

---

## 4. DATENBANKEN

| Datenbank | Typ | Funktion |
|-----------|-----|----------|
| **Qdrant** | Vektor | Embeddings speichern, ähnliche finden |
| **PostgreSQL** | Relational | Strukturierte Daten |
| **SQLite** | File-basiert | Einfache Anwendungen |
| **Redis** | Key-Value | Cache, Sessions, WebSocket-Pub/Sub |

---

## 5. CONTAINER & DEPLOYMENT

### 5.1 Docker

```

 DOCKER ARCHITEKTUR                                                          

                                                                             
                   
   Container:         Container:         Container:                   
   Whisper API        Mistral API        YOLO API                     
   Port: 8001         Port: 8002         Port: 8003                   
                   
                                                                          
                                  
                                                                            
                                                          
                        Docker Network                                     
                        (intern)                                           
                                                          
                                                                            
                                                          
                        Reverse Proxy                                      
                        (Traefik/Nginx)                                    
                        Port: 443                                          
                                                          
                                                                             

```

### 5.2 Container-Liste

| Container | Basis-Image | Funktion |
|-----------|-------------|----------|
| `grandai-whisper` | Python 3.11 | Speech-to-Text API |
| `grandai-mistral` | Python 3.11 | LLM API |
| `grandai-yolo` | Python 3.11 | Vision API |
| `grandai-clap` | Python 3.11 | Audio-Embedding API |
| `grandai-n8n` | n8n | Workflow-Automation |
| `grandai-windmill` | Windmill | Script-Ausführung |
| `grandai-qdrant` | Qdrant | Vektor-Datenbank |
| `grandai-postgres` | PostgreSQL | Relationale DB |

---

## 6. API-FRAMEWORK

### 6.1 FastAPI (Python)

```python
# Beispiel: Whisper API Endpoint
from fastapi import FastAPI, UploadFile
import whisper

app = FastAPI()
model = whisper.load_model("medium")

@app.post("/transcribe")
async def transcribe(file: UploadFile):
    # Audio verarbeiten
    result = model.transcribe(file.file)
    return {"text": result["text"], "segments": result["segments"]}
```

### 6.2 API-Struktur

**KI-Endpunkte:**

| Endpoint | Methode | Funktion |
|----------|---------|----------|
| `/transcribe` | POST | Audio → Text |
| `/embed/audio` | POST | Audio → Embedding |
| `/embed/text` | POST | Text → Embedding |
| `/search` | POST | Ähnliche Sounds finden |
| `/detect/scene` | POST | Video → Szenen-Tags |
| `/generate/text` | POST | Prompt → Text |
| `/generate/speech` | POST | Text → Audio |

**HUB-Endpunkte (Auswahl):**

| Endpoint | Methode | Funktion |
|----------|---------|----------|
| `/api/v1/projekte` | CRUD | Projekte verwalten |
| `/api/v1/tasks` | CRUD | Aufgaben verwalten |
| `/api/v1/chat` | CRUD + WS | HUB Messenger (WebSocket für Echtzeit) |
| `/api/v1/zeiterfassung` | CRUD | Stundenerfassung |
| `/api/v1/equipment` | CRUD | Geräte-Inventar |

---

## 7. ECHTZEIT-KOMMUNIKATION & CROSS-PLATFORM

### 7.1 HUB Messenger

| Technologie | Funktion |
|-------------|----------|
| **WebSockets** | Echtzeit-Nachrichten (bidirektional) |
| **Redis Pub/Sub** | Nachrichtenverteilung über Server-Instanzen |
| **Push API** | Browser-Notifications + PWA |

### 7.2 Cross-Platform

| Technologie | Funktion | Plattform |
|-------------|----------|-----------|
| **SPA (React/Svelte)** | Web-Frontend | Browser |
| **PWA** | Installierbare Web-App | Mobil (iOS/Android) |
| **Tauri** | Native Desktop-App | Windows, macOS |

---

## 8. AUDIO/VIDEO SOFTWARE

### 8.1 Professionelle Software (im Studio verwendet)

| Software | Hersteller | Integration | Verwendung |
|----------|------------|-------------|------------|
| **ProTools** | Avid | AAX Plugins, Session-Tracking | Haupt-DAW |
| **DaVinci Resolve** | Blackmagic | Python/Lua Scripting | Color, Edit |
| **Avid Media Composer** | Avid | AAF/OMF, Scripting | Schnitt (viele Projekte) |
| **ADR Master** | Non-Lethal Applications | ADR Recording, Cue Management | ADR-Workflows |

**Hinweis ADR (Automated Dialog Replacement/Recording):**
- ADR ist einer der Hauptarbeitsbereiche bei Grand Post
- ADR Master ermöglicht effizientes ADR-Management und Cue-Handling
- KI-Potenzial: Automatische Lippensync-Erkennung, Take-Bewertung

### 8.2 Plugin-Entwicklung

| Framework | Format | Für |
|-----------|--------|-----|
| **JUCE** | VST3/AAX | ProTools, andere DAWs |
| **DaVinci Scripting** | Python/Lua | Resolve Automation |

---

## 9. MONITORING & LOGGING

| Tool | Funktion |
|------|----------|
| **Grafana** | Dashboards, Visualisierung |
| **Prometheus** | Metriken sammeln |
| **Loki** | Log-Aggregation |
| **Uptime Kuma** | Service-Monitoring |

---

## 10. SICHERHEIT

| Komponente | Tool/Maßnahme |
|------------|---------------|
| **Reverse Proxy** | Traefik / Nginx |
| **SSL** | Let's Encrypt (intern: self-signed) |
| **Auth** | API-Keys pro Service |
| **Firewall** | macOS Firewall + VLAN |
| **Backup** | Time Machine + externe Kopie |

---

## 11. HARDWARE-ZUWEISUNG

### Mac Studio M3 Ultra (Inference)

**Specs (Apple 2025):** 96GB Standard, konfigurierbar bis 256GB oder 512GB

| Service | RAM | GPU |
|---------|-----|-----|
| Mistral 7B | 16 GB |  |
| Whisper large | 8 GB |  |
| YOLO v8 | 2 GB |  |
| TTS (z.B. XTTS-v2) | 8 GB |  |
| **Reserve** | 62 GB+ | |

**Hinweis:** Bei 96GB Basis-Konfiguration. Mit 256GB deutlich mehr Reserve.

### Mac Studio M4 Max (Training/Batch)

**Specs (Apple 2025):** 128GB konfiguriert

| Service | RAM |
|---------|-----|
| Fine-Tuning Jobs | 64 GB |
| Batch-Processing | 32 GB |
| Experimente | 32 GB |

### Mac Mini M4 Pro (Office)

**Specs (Apple 2025):** 48GB konfiguriert

| Service | RAM |
|---------|-----|
| n8n | 4 GB |
| Windmill | 4 GB |
| Qdrant | 8 GB |
| PostgreSQL | 4 GB |
| Monitoring | 4 GB |
| **Reserve** | 24 GB |

---

## 12. ZUSAMMENFASSUNG

### Der vollständige Stack

```

                         GRAND-AI TECHNOLOGIE-STACK                          

                                                                             
  ENTWICKLUNG         AUTOMATION          KI-MODELLE         DATEN          
                                        
  • Windsurf          • n8n               • Mistral          • Qdrant       
  • Git               • Windmill          • Whisper          • PostgreSQL   
  • Docker            • Node-RED          • YOLO             • Redis        
  • FastAPI                               • CLAP                            
  • JUCE                                  • Coqui                           
                                                                             
  INFRASTRUKTUR       MONITORING          SICHERHEIT         AUDIO/VIDEO    
                                
  • Docker            • Grafana           • Traefik          • ProTools     
  • Traefik           • Prometheus        • API-Keys         • DaVinci      
  • macOS             • Uptime Kuma       • VLAN             • Media Comp.  
                                                             • ADR Master   
                                                                             
  100% EU-SOUVERÄN / OPEN SOURCE / LOKAL BETREIBBAR                         
                                                                             

```

---


© 2026 Christoph Egger | Grand Post KI-Innovation


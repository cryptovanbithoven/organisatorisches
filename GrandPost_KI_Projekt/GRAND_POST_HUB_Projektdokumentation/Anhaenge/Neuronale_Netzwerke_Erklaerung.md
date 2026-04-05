---
title: "NEURONALE NETZWERKE"
date: "Maerz 2026"
---


GRAND POST HUB & GRAND-AI
Konzept & Entwicklung: Christoph Egger
Projektstart: 20. November 2025


# NEURONALE NETZWERKE
## Was sie sind, wie sie funktionieren, und wie wir sie nutzen

---

## 1. WAS SIND NEURONALE NETZWERKE?

### Einfache Erklärung

Ein **neuronales Netzwerk** ist eine KI-Technologie, die dem menschlichen Gehirn nachempfunden ist.

```
MENSCHLICHES GEHIRN NEURONALES NETZWERK
             
Neuronen (Nervenzellen)    →     Künstliche Neuronen
Synapsen (Verbindungen)    →     Gewichtete Verbindungen
Lernen durch Erfahrung     →     Training mit Daten
Muster erkennen            →     Muster erkennen
```

### Wie es funktioniert (vereinfacht)

```

                    SO FUNKTIONIERT EIN NEURONALES NETZWERK                  

                                                                             
     INPUT              HIDDEN LAYERS              OUTPUT                    
    (Eingabe)         (Verarbeitung)             (Ausgabe)                   
                                                                             
                                            
      /\             /\             /\                                    
     /  \           /  \           /  \                                   
                → "Das ist eine Katze"     
     \  /           \  /           \  /                                   
      \/             \/             \/                                    
                                            
                                                                             
   [Bild einer        [Erkennt          [Kombiniert        [Entscheidung]   
    Katze]            Kanten, Formen]   alles]                               
                                                                             

```

### Analogie: Wie ein Kind lernt

1. **Training:** Du zeigst einem Kind 1000 Bilder von Katzen und sagst "Das ist eine Katze"
2. **Lernen:** Das Kind merkt sich Muster (Ohren, Schnurrhaare, Form)
3. **Anwendung:** Bei einem neuen Bild erkennt es: "Das ist auch eine Katze!"

**Neuronale Netzwerke machen genau das – nur mit Millionen von Beispielen.**

---

## 2. TYPEN VON NEURONALEN NETZWERKEN

### Übersicht

| Typ | Wofür | Beispiel |
|-----|-------|----------|
| **CNN** | Bilder erkennen | "Das ist eine Katze" |
| **RNN** | Sequenzen (Text, Audio) | "Der nächste Buchstabe ist..." |
| **Transformer** | Sprache verstehen | ChatGPT, Mistral |
| **GAN** | Bilder generieren | Deepfakes, Midjourney |
| **Diffusion** | Bilder/Audio generieren | Stable Diffusion |

---

### 2.1 CNN – Convolutional Neural Network

**Wofür:** Bilder und Videos analysieren

```
Beispiel: Szenen-Erkennung in Videos

INPUT                    CNN                      OUTPUT
                                          
[Bild aus Video]  →  [Analyse der Pixel]  →  "Dialog-Szene"
                                              "Action-Szene"
                                              "Außenaufnahme"
```

**Für GRAND-AI:**
- Szenen-Erkennung (AP1)
- Objekt-Erkennung in Videos
- Color-Matching Analyse

**Lokal möglich:**  Ja (YOLO läuft auf Mac Studio)

---

### 2.2 RNN / LSTM – Recurrent Neural Network

**Wofür:** Sequenzen verstehen (zeitliche Abfolgen)

```
Beispiel: Audio-Analyse

INPUT                    RNN                      OUTPUT
                                          
[Audio-Waveform]  →  [Versteht zeitlichen   →  "Sprache"
                      Verlauf]                  "Musik"
                                                "Stille"
```

**Für GRAND-AI:**
- Audio-Klassifizierung
- Musik vs. Dialog erkennen
- Beat-Detection

**Lokal möglich:**  Ja

---

### 2.3 Transformer (das Wichtigste!)

**Wofür:** Sprache verstehen und generieren

```
Beispiel: LLM (Large Language Model)

INPUT                    TRANSFORMER              OUTPUT
                                  
"Beschreibe diesen   →  [Versteht Kontext,  →  "Eine ruhige
 Sound"                  Beziehungen]            Waldatmosphäre
                                                 mit Vogelgezwitscher"
```

**Für GRAND-AI:**
- Mistral (unser LLM)
- Whisper (Speech-to-Text)
- Text-Generierung
- Zusammenfassungen

**Lokal möglich:**  Ja (Mistral 7B läuft auf Mac Studio)

---

### 2.4 Diffusion Models

**Wofür:** Bilder und Audio generieren

```
Beispiel: Audio-Generierung

INPUT                    DIFFUSION                OUTPUT
                                    
"Generiere Raumton   →  [Startet mit Rauschen, →  [Raumton-
 für ein Büro"           formt es zu Audio]        Audio-Datei]
```

**Für GRAND-AI:**
- Auto-Ambience Filler (AP1.2)
- Sound-Generierung
- Potentiell: Stimmen-Generierung

**Lokal möglich:**  Teilweise (braucht viel GPU)

---

## 3. KONKRETE MODELLE FÜR GRAND-AI

### Was wir verwenden (alle lokal möglich!)

| Modell | Typ | Aufgabe | Hardware |
|--------|-----|---------|----------|
| **Mistral 7B** | Transformer | Sprache verstehen, Texte | Mac Studio M3 |
| **Whisper** | Transformer | Audio → Text | Mac Studio M2/M3 |
| **YOLO v8** | CNN | Objekte in Video erkennen | Mac Studio M2/M3 |
| **CLAP** | Transformer | Audio beschreiben/suchen | Mac Studio M2 |
| **Coqui XTTS** | Transformer | Text → Sprache | Mac Studio M3 |
| **Stable Audio** | Diffusion | Audio generieren | Mac Studio M3 (langsam) |

---

### 3.1 Mistral 7B (unser Haupt-LLM)

```

 MISTRAL 7B                                                                  

                                                                             
 Herkunft:       Frankreich (Mistral AI)                                  
 Parameter:     7 Milliarden                                                 
 Größe:         ~4-8 GB (je nach Quantisierung)                              
 Läuft auf:     Mac Studio M2/M3                                           
                                                                             
 Was es kann:                                                                
 • Texte verstehen und generieren                                            
 • Fragen beantworten                                                        
 • Code schreiben                                                            
 • Zusammenfassen                                                            
 • Übersetzen                                                                
                                                                             
 Für GRAND-AI:                                                               
 • Projekt-Struktur aus Feedback generieren                                  
 • Dokumentation erstellen                                                   
 • Untertitel übersetzen                                                     
                                                                             

```

---

### 3.2 Whisper (Speech-to-Text)

```

 WHISPER                                                                     

                                                                             
 Herkunft:      OpenAI (aber Open Source!)                                   
 Modelle:       tiny, base, small, medium, large                             
 Größe:         39 MB - 3 GB                                                 
 Läuft auf:     Mac Studio  (sogar auf MacBook)                            
                                                                             
 Was es kann:                                                                
 • Sprache in Text umwandeln (STT)                                           
 • 99 Sprachen erkennen                                                      
 • Timestamps generieren                                                     
 • Dialekt/Akzent erkennen                                                   
                                                                             
 Für GRAND-AI:                                                               
 • Untertitel-Generierung (AP3.2)                                            
 • Dialog-Transkription                                                      
 • Sprache von Musik unterscheiden                                           
                                                                             

```

---

### 3.3 YOLO (You Only Look Once)

```

 YOLO v8                                                                     

                                                                             
 Herkunft:      Ultralytics (Open Source)                                    
 Typ:           CNN (Convolutional Neural Network)                           
 Größe:         6 MB - 140 MB                                                
 Läuft auf:     Mac Studio  (sehr schnell!)                                
                                                                             
 Was es kann:                                                                
 • Objekte in Bildern/Videos erkennen                                        
 • Personen, Autos, Tiere, etc. identifizieren                               
 • In Echtzeit (30+ FPS)                                                     
                                                                             
 Für GRAND-AI:                                                               
 • Szenen-Klassifizierung (AP1.1)                                            
 • "Wie viele Personen im Bild?"                                             
 • "Ist das eine Innen- oder Außenszene?"                                    
                                                                             

```

---

### 3.4 CLAP (Audio-Embeddings)

```

 CLAP (Contrastive Language-Audio Pretraining)                               

                                                                             
 Herkunft:      Microsoft/LAION (Open Source)                                
 Typ:           Transformer                                                  
 Größe:         ~600 MB                                                      
 Läuft auf:     Mac Studio                                                 
                                                                             
 Was es kann:                                                                
 • Audio in Zahlen (Embeddings) umwandeln                                    
 • "Verstehen" was ein Sound ist                                             
 • Ähnliche Sounds finden                                                    
 • Sounds mit Text beschreiben                                               
                                                                             
 Für GRAND-AI:                                                               
 • Intelligente SFX-Suche (AP1.3)                                            
 • "Finde mir einen Sound wie Regen auf Blech"                               
 • Auto-Tagging von Sound-Bibliotheken                                       
                                                                             

```

---

### 3.5 Coqui XTTS (Text-to-Speech)

```

 COQUI XTTS                                                                  

                                                                             
 Herkunft:      Coqui AI (Open Source)                                       
 Typ:           Transformer + Vocoder                                        
 Größe:         ~2 GB                                                        
 Läuft auf:     Mac Studio M3                                              
                                                                             
 Was es kann:                                                                
 • Text in Sprache umwandeln                                                 
 • Stimme klonen (mit 6 Sekunden Sample)                                     
 • Verschiedene Sprachen/Akzente                                             
                                                                             
 Für GRAND-AI:                                                               
 • Crowd Voice Tool (AP3.1)                                                  
 • Wienerisch, Bayerisch, Standard-Deutsch                                   
 • Hintergrund-Stimmen generieren                                            
                                                                             

```

---

## 4. WORKFLOWS MIT NEURONALEN NETZWERKEN

### Workflow 1: Intelligente Szenen-Erkennung

```

 WORKFLOW: SZENEN-ERKENNUNG                                                  

                                                                             
  VIDEO INPUT                                                                
                                                                            
                                                                            
                                                              
   YOLO v8      → "2 Personen, Innenraum, Büro"                         
   (CNN)                                                                   
                                                              
                                                                            
                                                                            
                                                              
   Whisper      → "Dialog erkannt: 'Guten Morgen...'"                   
   (Transformer)                                                           
                                                              
                                                                            
                                                                            
                                                              
   Mistral      → "Szenentyp: DIALOG_INNEN_BÜRO"                        
   (LLM)            "Empfohlen: Ruhiger Raumton"                          
                                                              
                                                                            
                                                                            
  OUTPUT: ProTools-Marker mit Tags                                           
                                                                             

```

---

### Workflow 2: Semantische Sound-Suche

```

 WORKFLOW: SOUND-SUCHE                                                       

                                                                             
  EINMALIG (beim Einrichten):                                                
                                                                             
  Sound-Archiv (10.000 Dateien)                                              
                                                                            
                                                                            
                                                              
   CLAP         → Jeder Sound wird in Zahlen (Embedding) umgewandelt    
   (Embedding)                                                             
                                                              
                                                                            
                                                                            
                                                              
   Qdrant       → Embeddings werden gespeichert                         
   (Vektor-DB)                                                             
                                                              
                                                                             
   
                                                                             
  BEI SUCHE:                                                                 
                                                                             
  User: "Finde Regen auf Metalldach"                                         
                                                                            
                                                                            
                                                              
   CLAP         → Text wird in Embedding umgewandelt                    
                                                              
                                                                            
                                                                            
                                                              
   Qdrant       → Findet ähnlichste Sound-Embeddings                    
                                                              
                                                                            
                                                                            
  OUTPUT: Top 5 passende Sounds                                              
                                                                             

```

---

### Workflow 3: Automatische Untertitel

```

 WORKFLOW: UNTERTITEL                                                        

                                                                             
  VIDEO/AUDIO INPUT                                                          
                                                                            
                                                                            
                                                              
   Whisper      → "Hallo, wie geht es dir?" (mit Timestamps)            
   (STT)            [00:01:23 - 00:01:25]                                 
                                                              
                                                                            
                                                                            
                                                              
   Mistral      → "Hello, how are you?" (Übersetzung)                   
   (LLM)                                                                   
                                                              
                                                                            
                                                                            
  OUTPUT: SRT-Datei mit Untertiteln                                          
                                                                             

```

---

## 5. LOKALER BETRIEB – WAS GEHT?

### Übersicht: Was läuft auf unserer Hardware?

| Modell | Mac Mini M2 Pro | Mac Studio M2 Ultra | Mac Studio M3 Ultra |
|--------|-----------------|---------------------|---------------------|
| **Whisper (small)** |  Schnell |  Sehr schnell |  Sehr schnell |
| **Whisper (large)** |  Langsam |  OK |  Schnell |
| **YOLO v8** |  Schnell |  Sehr schnell |  Sehr schnell |
| **CLAP** |  OK |  Schnell |  Schnell |
| **Mistral 7B** |  Langsam |  OK |  Schnell |
| **Mistral 8x7B** |  Zu groß |  Langsam |  OK |
| **Coqui XTTS** |  Langsam |  OK |  Schnell |
| **Stable Audio** |  Zu langsam |  Langsam |  OK |

### Warum lokal wichtig ist

1. **NDA-Compliance:** Filmmaterial verlässt das Haus nicht
2. **Geschwindigkeit:** Keine Internet-Latenz
3. **Kosten:** Keine laufenden Cloud-Gebühren
4. **Datenschutz:** DSGVO automatisch erfüllt
5. **Verfügbarkeit:** Funktioniert auch offline

---

## 6. ZUSAMMENFASSUNG

### Die wichtigsten Punkte für das Management-Gespräch

> **"Neuronale Netzwerke sind KI-Systeme die wie das Gehirn funktionieren – sie lernen aus Beispielen.**
>
> **Wir nutzen 5 verschiedene Modelle:**
> - **Mistral** (versteht Sprache)
> - **Whisper** (Audio → Text)
> - **YOLO** (erkennt Objekte in Videos)
> - **CLAP** (versteht Sounds)
> - **Coqui** (generiert Sprache)
>
> **Das Besondere: Alle laufen LOKAL auf unseren Mac Studios. Kein Cloud-Zwang, keine Datenschutz-Probleme.**
>
> **Das ist der technische Kern von GRAND-AI."**

---

## 7. GLOSSAR (Kurz)

| Begriff | Bedeutung |
|---------|-----------|
| **Neuronales Netzwerk** | KI die wie das Gehirn funktioniert |
| **Training** | Der KI beibringen |
| **Inference** | Die trainierte KI benutzen |
| **Parameter** | "Gehirnzellen" der KI (mehr = schlauer) |
| **Embedding** | Daten in Zahlen umwandeln |
| **Transformer** | Moderner Netzwerk-Typ (für Sprache) |
| **CNN** | Netzwerk-Typ für Bilder |
| **Quantisierung** | Modell kleiner machen (weniger Speicher) |

---


Grand Post KI-Innovation | Maerz 2026


*Dokument erstellt: Februar 2026*
*Projektstart: 20. November 2025*

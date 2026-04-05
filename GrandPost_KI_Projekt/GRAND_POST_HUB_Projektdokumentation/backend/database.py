"""
GRAND POST HUB — Datenbank
SQLite für lokalen Betrieb, später PostgreSQL für Produktion
Version: 1.0 — 14. Februar 2026
"""

import sqlite3
import os
from datetime import datetime

DB_PATH = os.path.join(os.path.dirname(__file__), "grand_post_hub.db")


def get_db():
    """Datenbankverbindung holen"""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    conn.execute("PRAGMA journal_mode = WAL")
    return conn


def init_db():
    """Datenbank-Schema erstellen"""
    conn = get_db()
    cursor = conn.cursor()

    # ===== PERSONEN & ROLLEN =====
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS mitarbeiter (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        kuerzel TEXT UNIQUE NOT NULL,
        vorname TEXT NOT NULL,
        nachname TEXT NOT NULL,
        rolle TEXT,
        abteilung TEXT,
        email TEXT,
        telefon TEXT,
        stundensatz_intern REAL DEFAULT 0,
        aktiv INTEGER DEFAULT 1,
        erstellt_am TEXT DEFAULT (datetime('now')),
        aktualisiert_am TEXT DEFAULT (datetime('now'))
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS freelancer (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        vorname TEXT NOT NULL,
        nachname TEXT NOT NULL,
        skill TEXT,
        stundensatz REAL DEFAULT 0,
        verfuegbarkeit TEXT DEFAULT 'Verfügbar',
        email TEXT,
        telefon TEXT,
        notizen TEXT,
        aktiv INTEGER DEFAULT 1,
        erstellt_am TEXT DEFAULT (datetime('now')),
        aktualisiert_am TEXT DEFAULT (datetime('now'))
    )
    """)

    # ===== KUNDEN =====
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS kunden (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        firma TEXT NOT NULL,
        ansprechpartner TEXT,
        email TEXT,
        telefon TEXT,
        adresse TEXT,
        notizen TEXT,
        aktiv INTEGER DEFAULT 1,
        erstellt_am TEXT DEFAULT (datetime('now')),
        aktualisiert_am TEXT DEFAULT (datetime('now'))
    )
    """)

    # ===== PROJEKTE =====
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS projekte (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        kunde_id INTEGER REFERENCES kunden(id),
        status TEXT DEFAULT 'In Planung',
        fortschritt INTEGER DEFAULT 0,
        deadline TEXT,
        budget_total REAL DEFAULT 0,
        budget_verbraucht REAL DEFAULT 0,
        beschreibung TEXT,
        erstellt_am TEXT DEFAULT (datetime('now')),
        aktualisiert_am TEXT DEFAULT (datetime('now'))
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS projekt_team (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        projekt_id INTEGER REFERENCES projekte(id) ON DELETE CASCADE,
        mitarbeiter_id INTEGER REFERENCES mitarbeiter(id),
        rolle TEXT,
        UNIQUE(projekt_id, mitarbeiter_id)
    )
    """)

    # ===== TASKS =====
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS tasks (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        projekt_id INTEGER REFERENCES projekte(id),
        zugewiesen_an INTEGER REFERENCES mitarbeiter(id),
        titel TEXT NOT NULL,
        beschreibung TEXT,
        status TEXT DEFAULT 'Offen',
        prioritaet TEXT DEFAULT 'Mittel',
        deadline TEXT,
        erstellt_am TEXT DEFAULT (datetime('now')),
        aktualisiert_am TEXT DEFAULT (datetime('now'))
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS subtasks (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        task_id INTEGER REFERENCES tasks(id) ON DELETE CASCADE,
        titel TEXT NOT NULL,
        erledigt INTEGER DEFAULT 0,
        auto_tracking TEXT,
        erstellt_am TEXT DEFAULT (datetime('now'))
    )
    """)

    # ===== STUDIOS =====
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS studios (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        standort TEXT,
        typ TEXT,
        ausstattung TEXT,
        aktiv INTEGER DEFAULT 1
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS studio_buchungen (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        studio_id INTEGER REFERENCES studios(id),
        projekt_id INTEGER REFERENCES projekte(id),
        mitarbeiter_id INTEGER REFERENCES mitarbeiter(id),
        datum TEXT NOT NULL,
        von TEXT NOT NULL,
        bis TEXT NOT NULL,
        beschreibung TEXT,
        status TEXT DEFAULT 'Bestätigt',
        erstellt_am TEXT DEFAULT (datetime('now'))
    )
    """)

    # ===== RECHNUNGEN & INVOICING =====
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS rechnungen (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nummer TEXT UNIQUE NOT NULL,
        kunde_id INTEGER REFERENCES kunden(id),
        projekt_id INTEGER REFERENCES projekte(id),
        typ TEXT DEFAULT 'Rechnung',
        betrag_netto REAL NOT NULL,
        betrag_brutto REAL NOT NULL,
        mwst_satz REAL DEFAULT 20.0,
        datum TEXT NOT NULL,
        faellig TEXT,
        status TEXT DEFAULT 'Offen',
        notizen TEXT,
        erstellt_am TEXT DEFAULT (datetime('now')),
        aktualisiert_am TEXT DEFAULT (datetime('now'))
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS rechnungspositionen (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        rechnung_id INTEGER REFERENCES rechnungen(id) ON DELETE CASCADE,
        beschreibung TEXT NOT NULL,
        menge REAL DEFAULT 1,
        einheit TEXT DEFAULT 'Stück',
        einzelpreis REAL NOT NULL,
        gesamt REAL NOT NULL
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS rate_cards (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        kategorie TEXT,
        preis_verkauf REAL NOT NULL,
        preis_einkauf REAL DEFAULT 0,
        einheit TEXT DEFAULT 'Tag',
        aktiv INTEGER DEFAULT 1
    )
    """)

    # ===== BUDGETS =====
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS budget_positionen (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        projekt_id INTEGER REFERENCES projekte(id) ON DELETE CASCADE,
        bezeichnung TEXT NOT NULL,
        budget REAL NOT NULL,
        actual REAL DEFAULT 0,
        erstellt_am TEXT DEFAULT (datetime('now'))
    )
    """)

    # ===== ZEITERFASSUNG =====
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS zeiteintraege (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        mitarbeiter_id INTEGER REFERENCES mitarbeiter(id),
        projekt_id INTEGER REFERENCES projekte(id),
        task_id INTEGER REFERENCES tasks(id),
        datum TEXT NOT NULL,
        von TEXT NOT NULL,
        bis TEXT,
        stunden REAL,
        beschreibung TEXT,
        auto_tracking TEXT,
        live INTEGER DEFAULT 0,
        erstellt_am TEXT DEFAULT (datetime('now')),
        aktualisiert_am TEXT DEFAULT (datetime('now'))
    )
    """)

    # ===== EQUIPMENT =====
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS equipment (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        kategorie TEXT,
        standort TEXT,
        seriennummer TEXT,
        status TEXT DEFAULT 'In Betrieb',
        naechste_wartung TEXT,
        anschaffungsdatum TEXT,
        anschaffungspreis REAL,
        notizen TEXT,
        erstellt_am TEXT DEFAULT (datetime('now')),
        aktualisiert_am TEXT DEFAULT (datetime('now'))
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS equipment_log (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        equipment_id INTEGER REFERENCES equipment(id),
        mitarbeiter_id INTEGER REFERENCES mitarbeiter(id),
        aktion TEXT NOT NULL,
        datum TEXT DEFAULT (datetime('now')),
        notizen TEXT
    )
    """)

    # ===== IDEENSCHMIEDE =====
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS ideen (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        eingereicht_von INTEGER REFERENCES mitarbeiter(id),
        titel TEXT NOT NULL,
        bereich TEXT,
        problem TEXT,
        loesung TEXT,
        profitiert TEXT,
        zeitverlust TEXT,
        prioritaet TEXT DEFAULT 'Mittel',
        referenz_tools TEXT,
        status TEXT DEFAULT 'Eingereicht',
        ki_prompt TEXT,
        projekt_struktur TEXT,
        erstellt_am TEXT DEFAULT (datetime('now')),
        aktualisiert_am TEXT DEFAULT (datetime('now'))
    )
    """)

    # ===== KALENDER =====
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS kalender_events (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        mitarbeiter_id INTEGER REFERENCES mitarbeiter(id),
        typ TEXT DEFAULT 'Termin',
        titel TEXT NOT NULL,
        datum TEXT NOT NULL,
        von TEXT,
        bis TEXT,
        ganztaegig INTEGER DEFAULT 0,
        status TEXT DEFAULT 'Geplant',
        notizen TEXT,
        erstellt_am TEXT DEFAULT (datetime('now'))
    )
    """)

    # ===== CHAT / NACHRICHTEN =====
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS nachrichten (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        von_mitarbeiter_id INTEGER REFERENCES mitarbeiter(id),
        kanal TEXT DEFAULT 'Allgemein',
        projekt_id INTEGER REFERENCES projekte(id),
        nachricht TEXT NOT NULL,
        erstellt_am TEXT DEFAULT (datetime('now'))
    )
    """)

    conn.commit()
    conn.close()
    print(f"✅ Datenbank initialisiert: {DB_PATH}")


def seed_demo_data():
    """Demo-Daten einfügen (gleiche Daten wie in der HTML-Demo)"""
    conn = get_db()
    c = conn.cursor()

    # Prüfen ob bereits Daten existieren
    c.execute("SELECT COUNT(*) FROM mitarbeiter")
    if c.fetchone()[0] > 0:
        print("ℹ️  Demo-Daten existieren bereits")
        conn.close()
        return

    # ===== MITARBEITER =====
    mitarbeiter = [
        ('MZ', 'Marco', 'Zinz', 'Geschäftsführer', 'Management', 'marco@grandpost.at', None, 0),
        ('CE', 'Christoph', 'Egger', 'KI-Entwicklung & Architektur', 'KI / F&E', 'christoph@grandpost.at', None, 95),
        ('KW', 'Karim', 'Waheed', 'Superv. Sound Designer', 'Sound', 'karim@grandpost.at', None, 95),
        ('AK', 'Alexander', 'Koller', 'Mischtonmeister 5.1/Atmos', 'Sound', 'alexander@grandpost.at', None, 120),
        ('FR', 'Flora', 'Richter', 'Foley Artist & Sound', 'Sound', 'flora@grandpost.at', None, 85),
        ('MT', 'Matthias', 'Thurner', 'Senior Colorist', 'Bild', 'matthias@grandpost.at', None, 130),
        ('KK', 'Karl', 'Koch', 'Cutter / Conform', 'Bild', 'karl@grandpost.at', None, 95),
        ('RD', 'Rudolf', 'Doppler', 'Mastering Engineer', 'Sound', 'rudolf@grandpost.at', None, 110),
        ('MA', 'Maria', 'Ascher', 'Office & Koordination', 'Organisation', 'maria@grandpost.at', None, 45),
        ('RO', 'Robert', 'Ortner', 'IT & Systemadmin', 'IT', 'robert@grandpost.at', None, 75),
    ]
    c.executemany("""INSERT INTO mitarbeiter (kuerzel, vorname, nachname, rolle, abteilung, email, telefon, stundensatz_intern) 
                     VALUES (?,?,?,?,?,?,?,?)""", mitarbeiter)

    # ===== FREELANCER =====
    freelancer_data = [
        ('Georg', 'Steiner', 'Colorist', 130, 'Verfügbar', 'georg@steiner.at', None, None),
        ('Kira', 'Lehmann', 'VFX / Conform', 110, 'Gebucht bis 28.02.', 'kira@lehmann.at', None, None),
        ('Tom', 'Wallner', 'Foley Artist', 95, 'Verfügbar', 'tom@wallner.at', None, None),
        ('Nina', 'Hofer', 'ADR Supervisor', 100, 'Verfügbar ab 01.03.', 'nina@hofer.at', None, None),
        ('Patrick', 'Kern', 'Dolby Atmos Mixing', 150, 'Gebucht', 'patrick@kern.at', None, None),
        ('Sandra', 'Wolf', 'Dialog Edit', 85, 'Verfügbar', 'sandra@wolf.at', None, None),
    ]
    c.executemany("""INSERT INTO freelancer (vorname, nachname, skill, stundensatz, verfuegbarkeit, email, telefon, notizen) 
                     VALUES (?,?,?,?,?,?,?,?)""", freelancer_data)

    # ===== KUNDEN =====
    kunden_data = [
        ('Aurora Film GmbH', 'Thomas Berger', 'office@aurorafilm.at', '+43 1 234 5678', 'Wien', None),
        ('Alpenglow Films', 'Sophie Hartmann', 'info@alpenglow.at', '+43 1 345 6789', 'Wien', None),
        ('Nebelhorn Productions', 'Max Gruber', 'produktion@nebelhorn.at', '+43 1 456 7890', 'Wien', None),
        ('Bergfilm Wien', 'Lisa Maier', 'office@bergfilm.at', '+43 1 567 8901', 'Wien', None),
        ('Stadtkind Film', 'Florian Eder', 'f.eder@stadtkind.at', '+43 1 678 9012', 'Wien', None),
        ('Donau Medien AG', 'Andrea Novak', 'a.novak@donaumedien.at', '+43 1 789 0123', 'Wien', None),
    ]
    c.executemany("""INSERT INTO kunden (firma, ansprechpartner, email, telefon, adresse, notizen) 
                     VALUES (?,?,?,?,?,?)""", kunden_data)

    # ===== PROJEKTE =====
    projekte_data = [
        ('Nachtfalter', 1, 'In Arbeit', 68, '2026-03-15', 95000, 68400, 'Spielfilm — Mischung 5.1 & Atmos, Sound Design, Foley'),
        ('Winterreise', 2, 'In Arbeit', 44, '2026-06-30', 120000, 52800, 'Serie 6 Episoden — Color, Mischung, Sound'),
        ('Stille Wasser', 4, 'In Arbeit', 31, '2026-07-15', 78000, 24200, 'Dokumentarfilm — Sound Design, Mischung'),
        ('Sommergold', 5, 'Review', 90, '2026-02-28', 62000, 55800, 'Kurzfilm — Color Grading, Mischung Stereo'),
        ('Morgenrot', 3, 'In Arbeit', 55, '2026-04-30', 45000, 24750, 'Spielfilm — Foley, Sound Design'),
        ('Dämmerung', 4, 'Abnahme', 95, '2026-02-20', 52000, 49400, '5.1 Upmix, QC, Delivery'),
        ('Glashaus', 6, 'Abgeschlossen', 100, '2026-01-31', 67200, 67200, 'Fertig — Rechnung gestellt'),
        ('Lichtkinder', 2, 'In Planung', 5, '2026-09-30', 38000, 1900, 'Neues Projekt — Angebot läuft'),
        ('Schatten & Licht', 2, 'In Planung', 0, None, 29500, 0, 'Angebotsphase'),
        ('Bergecho', 4, 'In Planung', 10, '2026-08-15', 42000, 4200, 'Doku — In Vorbereitung'),
    ]
    c.executemany("""INSERT INTO projekte (name, kunde_id, status, fortschritt, deadline, budget_total, budget_verbraucht, beschreibung) 
                     VALUES (?,?,?,?,?,?,?,?)""", projekte_data)

    # ===== STUDIOS =====
    studios_data = [
        ('Cinema Suite 2K/4K', 'Kaiserstraße', 'Mischstudio', 'Avid S6 M40, Neumann KH 420, Dolby Atmos 7.1.4'),
        ('Garden Suite', 'Kaiserstraße', 'Mischstudio', 'Avid S4, Neumann KH 310, 7.1'),
        ('Silent Suite', 'Kaiserstraße', 'Mischstudio', 'Avid Dock, Genelec 8351B, 5.1'),
        ('Grand Foley Stage', 'Kaiserstraße', 'Foley', 'Diverse Oberflächen, Sennheiser MKH 8060, Schoeps'),
        ('Edit Suite 1', 'Seidengasse', 'Edit', 'Pro Tools, Avid S1'),
        ('Edit Suite 2', 'Seidengasse', 'Edit', 'Pro Tools, Avid S1'),
        ('Color Suite', 'Seidengasse', 'Grading', 'DaVinci Resolve, Tangent Panel, Flanders Scientific'),
        ('ADR Booth', 'Kaiserstraße', 'ADR', 'Neumann U87, Vocal Booth'),
    ]
    c.executemany("""INSERT INTO studios (name, standort, typ, ausstattung) VALUES (?,?,?,?)""", studios_data)

    # ===== RATE CARDS =====
    rate_cards_data = [
        ('Cinema Suite 2K/4K', 'Studio', 1200, 960, 'Tag'),
        ('Garden Suite', 'Studio', 950, 760, 'Tag'),
        ('Silent Suite', 'Studio', 800, 640, 'Tag'),
        ('Edit Suite', 'Studio', 450, 360, 'Tag'),
        ('Mischtonmeister', 'Personal', 120, 96, 'Stunde'),
        ('Sound Designer', 'Personal', 95, 76, 'Stunde'),
        ('Colorist', 'Personal', 130, 104, 'Stunde'),
        ('Foley Artist', 'Personal', 85, 68, 'Stunde'),
        ('Cutter / Conform', 'Personal', 95, 76, 'Stunde'),
    ]
    c.executemany("""INSERT INTO rate_cards (name, kategorie, preis_verkauf, preis_einkauf, einheit) VALUES (?,?,?,?,?)""", rate_cards_data)

    # ===== RECHNUNGEN =====
    rechnungen_data = [
        ('RE-2026-041', 1, 1, 'Rechnung', 23750, 28500, 20, '2026-02-10', '2026-03-10', 'Offen'),
        ('RE-2026-040', 2, 2, 'Rechnung', 37500, 45000, 20, '2026-02-03', '2026-03-03', 'Offen'),
        ('RE-2026-039', 3, 5, 'Rechnung', 10666.67, 12800, 20, '2026-01-28', '2026-02-28', 'Teilbezahlt'),
        ('RE-2026-038', 6, 7, 'Rechnung', 56000, 67200, 20, '2026-01-15', '2026-02-15', 'Bezahlt'),
        ('RE-2026-037', 5, 4, 'Rechnung', 28416.67, 34100, 20, '2026-01-10', '2026-02-10', 'Bezahlt'),
        ('RE-2026-036', 4, 6, 'Rechnung', 44000, 52800, 20, '2025-12-20', '2026-01-20', 'Bezahlt'),
        ('ANG-2026-012', 2, 8, 'Angebot', 31666.67, 38000, 20, '2026-02-12', None, 'Angebot'),
        ('ANG-2026-011', 2, 9, 'Angebot', 24583.33, 29500, 20, '2026-02-08', None, 'Angebot'),
    ]
    c.executemany("""INSERT INTO rechnungen (nummer, kunde_id, projekt_id, typ, betrag_netto, betrag_brutto, mwst_satz, datum, faellig, status) 
                     VALUES (?,?,?,?,?,?,?,?,?,?)""", rechnungen_data)

    # ===== EQUIPMENT =====
    equipment_data = [
        ('Avid S6 M40', 'Mischpulte & Controller', 'Cinema Suite 2K', 'S6-2019-001', 'In Betrieb', '2026-04-15'),
        ('Avid S4', 'Mischpulte & Controller', 'Garden Suite', 'S4-2021-003', 'In Betrieb', '2026-03-22'),
        ('Avid S1', 'Mischpulte & Controller', 'Edit 2', 'S1-2023-007', 'In Betrieb', '2026-05-10'),
        ('Avid Dock', 'Mischpulte & Controller', 'Silent Suite', 'DOCK-2020-002', 'In Betrieb', '2026-04-01'),
        ('Neumann KH 420 (5x)', 'Lautsprecher', 'Cinema Suite 2K', 'KH420-SET-001', 'In Betrieb', '2026-04-15'),
        ('Neumann KH 310 (7x)', 'Lautsprecher', 'Garden Suite', 'KH310-SET-002', 'In Betrieb', '2026-03-22'),
        ('Genelec 8351B (5x)', 'Lautsprecher', 'Silent Suite', 'GEN-SET-003', 'In Betrieb', '2026-04-01'),
        ('Sennheiser MKH 8060', 'Mikrofone', 'Grand Foley Stage', 'MKH-2022-004', 'In Betrieb', None),
        ('Schoeps CMC6/MK4', 'Mikrofone', 'Grand Foley Stage', 'SCHOEPS-001', 'In Betrieb', None),
        ('DPA 4006 Stereo Set', 'Mikrofone', 'Lager', 'DPA-2021-002', 'Verfügbar', None),
        ('Neumann U87 Ai', 'Mikrofone', 'ADR Booth', 'U87-2018-001', 'In Reparatur', None),
        ('Avid NEXIS E4', 'Server & IT', 'Server-Raum', 'NEXIS-2022-001', 'In Betrieb', '2026-06-01'),
        ('GPU Server (4x RTX 4090)', 'Server & IT', 'Server-Raum', 'GPU-2024-001', 'In Betrieb', '2026-06-01'),
        ('10Gbit Switch (Cisco)', 'Server & IT', 'Server-Raum', 'NET-2023-001', 'In Betrieb', '2026-06-01'),
        ('Backup NAS (Synology)', 'Server & IT', 'Server-Raum', 'NAS-2023-002', 'In Betrieb', '2026-06-01'),
    ]
    c.executemany("""INSERT INTO equipment (name, kategorie, standort, seriennummer, status, naechste_wartung) 
                     VALUES (?,?,?,?,?,?)""", equipment_data)

    # ===== ZEITEINTRÄGE (aktuelle Woche) =====
    zeit_data = [
        (3, 1, None, '2026-02-13', '09:00', None, 6.75, 'SD Reel 4 — Foley Recording', None, 1),
        (4, 1, None, '2026-02-13', '09:00', '12:00', 3, 'Atmos-Render Check', None, 1),
        (5, 3, None, '2026-02-13', '10:00', None, 4, 'Atmo-Library Vorbereitung', None, 1),
        (3, 3, None, '2026-02-12', '09:00', '13:00', 4, 'Hydrophon-Aufnahmen', None, 0),
        (3, 1, None, '2026-02-12', '14:00', '17:00', 3, 'Review Reel 1 Feedback', None, 0),
        (4, 2, None, '2026-02-12', '09:00', '16:00', 6, 'ADR Mischung', None, 0),
        (5, 5, None, '2026-02-12', '10:00', '15:00', 4.5, 'Foley QC', None, 0),
        (6, 2, None, '2026-02-12', '09:00', '18:00', 8, 'Color Ep.4', None, 0),
        (3, 1, None, '2026-02-11', '09:00', '17:30', 7.5, 'SD Reel 4 — Atmo', None, 0),
        (4, 1, None, '2026-02-11', '09:00', '18:00', 8, 'Mischung Reel 3', None, 0),
        (5, 5, None, '2026-02-11', '09:00', '15:00', 5, 'Foley Edit & Cleanup', None, 0),
        (8, 6, None, '2026-02-11', '10:00', '17:00', 6, '5.1 Upmix', None, 0),
        (3, 1, None, '2026-02-10', '09:00', '13:00', 4, 'SD Reel 3 — Foley Edit', None, 0),
        (3, 3, None, '2026-02-10', '14:00', '18:00', 4, 'Unterwasser-Atmo', None, 0),
        (4, 1, None, '2026-02-10', '09:00', '17:00', 7, 'Mischung Reel 2', None, 0),
        (5, 5, None, '2026-02-10', '10:00', '16:00', 5.5, 'Foley Recording', None, 0),
        (6, 4, None, '2026-02-10', '09:00', '18:00', 8, 'Color Reel 3', None, 0),
    ]
    c.executemany("""INSERT INTO zeiteintraege (mitarbeiter_id, projekt_id, task_id, datum, von, bis, stunden, beschreibung, auto_tracking, live) 
                     VALUES (?,?,?,?,?,?,?,?,?,?)""", zeit_data)

    # ===== BUDGET-POSITIONEN =====
    budget_data = [
        (1, 'Mischung 5.1/Atmos', 32000, 24800),
        (1, 'Sound Design', 28000, 22100),
        (1, 'Foley', 15000, 11500),
        (1, 'ADR', 8000, 4200),
        (1, 'QC & Delivery', 12000, 5800),
        (2, 'Color Grading', 35000, 18200),
        (2, 'Mischung 5.1', 28000, 12600),
        (2, 'Sound Design', 22000, 9800),
        (2, 'VFX Supervision', 20000, 8400),
        (2, 'QC & Delivery', 15000, 3800),
        (3, 'Sound Design', 30000, 12400),
        (3, 'Mischung 5.1', 25000, 6800),
        (3, 'Foley', 13000, 3200),
        (3, 'QC & Delivery', 10000, 1800),
        (4, 'Color Grading', 22000, 21400),
        (4, 'Mischung Stereo', 18000, 16200),
        (4, 'Conform', 12000, 10800),
        (4, 'QC & Delivery', 10000, 7400),
    ]
    c.executemany("""INSERT INTO budget_positionen (projekt_id, bezeichnung, budget, actual) VALUES (?,?,?,?)""", budget_data)

    conn.commit()
    conn.close()
    print("✅ Demo-Daten eingefügt (10 MA, 6 FL, 6 Kunden, 10 Projekte, 8 Studios, 8 RE, 15 EQ, 17 ZE, 18 BP)")


if __name__ == "__main__":
    init_db()
    seed_demo_data()

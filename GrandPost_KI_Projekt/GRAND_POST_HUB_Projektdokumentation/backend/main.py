"""
GRAND POST HUB — Backend API
FastAPI Server mit CRUD-Endpoints für alle Module
Version: 1.0 — 14. Februar 2026
"""

from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime, date
import os

from database import get_db, init_db, seed_demo_data

app = FastAPI(
    title="GRAND POST HUB API",
    description="Backend für das GRAND POST HUB Projektmanagement-System",
    version="1.0.0"
)

# CORS für lokale Entwicklung (HTML-Demo kann auf API zugreifen)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ===== PYDANTIC MODELS =====

class ZeiteintragCreate(BaseModel):
    mitarbeiter_id: int
    projekt_id: int
    task_id: Optional[int] = None
    datum: str
    von: str
    bis: Optional[str] = None
    stunden: Optional[float] = None
    beschreibung: Optional[str] = None

class ZeiteintragUpdate(BaseModel):
    bis: Optional[str] = None
    stunden: Optional[float] = None
    beschreibung: Optional[str] = None
    live: Optional[int] = None

class RechnungCreate(BaseModel):
    kunde_id: int
    projekt_id: int
    typ: str = "Rechnung"
    betrag_netto: float
    mwst_satz: float = 20.0
    datum: str
    faellig: Optional[str] = None
    notizen: Optional[str] = None

class RechnungStatusUpdate(BaseModel):
    status: str

class EquipmentCreate(BaseModel):
    name: str
    kategorie: Optional[str] = None
    standort: Optional[str] = None
    seriennummer: Optional[str] = None
    status: str = "In Betrieb"
    naechste_wartung: Optional[str] = None

class IdeeCreate(BaseModel):
    eingereicht_von: int
    titel: str
    bereich: Optional[str] = None
    problem: Optional[str] = None
    loesung: Optional[str] = None
    profitiert: Optional[str] = None
    zeitverlust: Optional[str] = None
    prioritaet: str = "Mittel"
    referenz_tools: Optional[str] = None

class StudioBuchungCreate(BaseModel):
    studio_id: int
    projekt_id: int
    mitarbeiter_id: int
    datum: str
    von: str
    bis: str
    beschreibung: Optional[str] = None

class ProjektCreate(BaseModel):
    name: str
    kunde_id: Optional[int] = None
    status: str = "In Planung"
    deadline: Optional[str] = None
    budget_total: float = 0
    beschreibung: Optional[str] = None

class KontaktCreate(BaseModel):
    firma: str
    ansprechpartner: Optional[str] = None
    email: Optional[str] = None
    telefon: Optional[str] = None
    adresse: Optional[str] = None
    notizen: Optional[str] = None


# ===== STARTUP =====

@app.on_event("startup")
def startup():
    init_db()
    seed_demo_data()


# ===== HELPER =====

def rows_to_dicts(rows):
    return [dict(r) for r in rows]

def row_to_dict(row):
    return dict(row) if row else None

def next_rechnung_nr(typ="Rechnung"):
    conn = get_db()
    prefix = "RE" if typ == "Rechnung" else "ANG"
    c = conn.execute(f"SELECT nummer FROM rechnungen WHERE nummer LIKE '{prefix}-%' ORDER BY id DESC LIMIT 1")
    row = c.fetchone()
    conn.close()
    if row:
        last_num = int(row["nummer"].split("-")[-1])
        return f"{prefix}-2026-{last_num + 1:03d}"
    return f"{prefix}-2026-001"


# ===== DASHBOARD =====

@app.get("/api/dashboard")
def get_dashboard():
    conn = get_db()
    projekte = conn.execute("SELECT COUNT(*) as c FROM projekte WHERE status != 'Abgeschlossen'").fetchone()["c"]
    tasks_offen = conn.execute("SELECT COUNT(*) as c FROM tasks WHERE status = 'Offen'").fetchone()["c"]
    rechnungen_offen = conn.execute("SELECT SUM(betrag_brutto) as s FROM rechnungen WHERE status = 'Offen'").fetchone()["s"] or 0
    team_online = conn.execute("SELECT COUNT(DISTINCT mitarbeiter_id) as c FROM zeiteintraege WHERE live = 1").fetchone()["c"]
    studios_belegt = conn.execute("""SELECT COUNT(*) as c FROM studio_buchungen 
                                    WHERE datum = date('now') AND status = 'Bestätigt'""").fetchone()["c"]
    conn.close()
    return {
        "projekte_aktiv": projekte,
        "tasks_offen": tasks_offen,
        "rechnungen_offen_betrag": rechnungen_offen,
        "team_online": team_online,
        "studios_belegt": studios_belegt
    }


# ===== PROJEKTE =====

@app.get("/api/projekte")
def get_projekte():
    conn = get_db()
    rows = conn.execute("""
        SELECT p.*, k.firma as kunde_name 
        FROM projekte p LEFT JOIN kunden k ON p.kunde_id = k.id 
        ORDER BY p.status, p.name
    """).fetchall()
    conn.close()
    return rows_to_dicts(rows)

@app.get("/api/projekte/{projekt_id}")
def get_projekt(projekt_id: int):
    conn = get_db()
    row = conn.execute("SELECT p.*, k.firma as kunde_name FROM projekte p LEFT JOIN kunden k ON p.kunde_id = k.id WHERE p.id = ?", (projekt_id,)).fetchone()
    conn.close()
    if not row:
        raise HTTPException(status_code=404, detail="Projekt nicht gefunden")
    return row_to_dict(row)

@app.post("/api/projekte")
def create_projekt(p: ProjektCreate):
    conn = get_db()
    c = conn.execute("""INSERT INTO projekte (name, kunde_id, status, deadline, budget_total, beschreibung) 
                        VALUES (?,?,?,?,?,?)""",
                     (p.name, p.kunde_id, p.status, p.deadline, p.budget_total, p.beschreibung))
    conn.commit()
    pid = c.lastrowid
    conn.close()
    return {"id": pid, "message": "Projekt erstellt"}


# ===== ZEITERFASSUNG =====

@app.get("/api/zeiterfassung")
def get_zeiteintraege(
    mitarbeiter_id: Optional[int] = None,
    projekt_id: Optional[int] = None,
    datum_von: Optional[str] = None,
    datum_bis: Optional[str] = None
):
    conn = get_db()
    query = """SELECT z.*, m.vorname || ' ' || m.nachname as mitarbeiter_name, m.kuerzel,
               p.name as projekt_name
               FROM zeiteintraege z 
               LEFT JOIN mitarbeiter m ON z.mitarbeiter_id = m.id
               LEFT JOIN projekte p ON z.projekt_id = p.id
               WHERE 1=1"""
    params = []
    if mitarbeiter_id:
        query += " AND z.mitarbeiter_id = ?"
        params.append(mitarbeiter_id)
    if projekt_id:
        query += " AND z.projekt_id = ?"
        params.append(projekt_id)
    if datum_von:
        query += " AND z.datum >= ?"
        params.append(datum_von)
    if datum_bis:
        query += " AND z.datum <= ?"
        params.append(datum_bis)
    query += " ORDER BY z.datum DESC, z.von DESC"
    rows = conn.execute(query, params).fetchall()
    conn.close()
    return rows_to_dicts(rows)

@app.post("/api/zeiterfassung")
def create_zeiteintrag(z: ZeiteintragCreate):
    conn = get_db()
    c = conn.execute("""INSERT INTO zeiteintraege (mitarbeiter_id, projekt_id, task_id, datum, von, bis, stunden, beschreibung, live) 
                        VALUES (?,?,?,?,?,?,?,?,?)""",
                     (z.mitarbeiter_id, z.projekt_id, z.task_id, z.datum, z.von, z.bis, z.stunden, z.beschreibung,
                      1 if z.bis is None else 0))
    conn.commit()
    zid = c.lastrowid
    conn.close()
    return {"id": zid, "message": "Zeiteintrag erstellt"}

@app.put("/api/zeiterfassung/{eintrag_id}")
def update_zeiteintrag(eintrag_id: int, z: ZeiteintragUpdate):
    conn = get_db()
    updates = []
    params = []
    if z.bis is not None:
        updates.append("bis = ?")
        params.append(z.bis)
    if z.stunden is not None:
        updates.append("stunden = ?")
        params.append(z.stunden)
    if z.beschreibung is not None:
        updates.append("beschreibung = ?")
        params.append(z.beschreibung)
    if z.live is not None:
        updates.append("live = ?")
        params.append(z.live)
    if not updates:
        raise HTTPException(status_code=400, detail="Keine Felder zum Aktualisieren")
    updates.append("aktualisiert_am = datetime('now')")
    params.append(eintrag_id)
    conn.execute(f"UPDATE zeiteintraege SET {', '.join(updates)} WHERE id = ?", params)
    conn.commit()
    conn.close()
    return {"message": "Zeiteintrag aktualisiert"}

@app.post("/api/zeiterfassung/timer-stop/{eintrag_id}")
def stop_timer(eintrag_id: int):
    """Timer stoppen: Endzeit setzen, Stunden berechnen, live=0"""
    conn = get_db()
    row = conn.execute("SELECT von, datum FROM zeiteintraege WHERE id = ? AND live = 1", (eintrag_id,)).fetchone()
    if not row:
        conn.close()
        raise HTTPException(status_code=404, detail="Kein aktiver Timer gefunden")
    now = datetime.now()
    bis = now.strftime("%H:%M")
    von_parts = row["von"].split(":")
    stunden = round((now.hour + now.minute/60) - (int(von_parts[0]) + int(von_parts[1])/60), 2)
    conn.execute("UPDATE zeiteintraege SET bis = ?, stunden = ?, live = 0, aktualisiert_am = datetime('now') WHERE id = ?",
                 (bis, stunden, eintrag_id))
    conn.commit()
    conn.close()
    return {"message": "Timer gestoppt", "bis": bis, "stunden": stunden}

@app.get("/api/zeiterfassung/stats")
def get_zeit_stats(datum_von: Optional[str] = None, datum_bis: Optional[str] = None):
    conn = get_db()
    where = "WHERE 1=1"
    params = []
    if datum_von:
        where += " AND datum >= ?"
        params.append(datum_von)
    if datum_bis:
        where += " AND datum <= ?"
        params.append(datum_bis)
    total = conn.execute(f"SELECT SUM(stunden) as s FROM zeiteintraege {where}", params).fetchone()["s"] or 0
    pro_projekt = conn.execute(f"""SELECT p.name, SUM(z.stunden) as stunden 
                                  FROM zeiteintraege z LEFT JOIN projekte p ON z.projekt_id = p.id 
                                  {where} GROUP BY z.projekt_id ORDER BY stunden DESC""", params).fetchall()
    pro_person = conn.execute(f"""SELECT m.vorname || ' ' || m.nachname as name, SUM(z.stunden) as stunden 
                                 FROM zeiteintraege z LEFT JOIN mitarbeiter m ON z.mitarbeiter_id = m.id 
                                 {where} GROUP BY z.mitarbeiter_id ORDER BY stunden DESC""", params).fetchall()
    conn.close()
    return {
        "total_stunden": total,
        "pro_projekt": rows_to_dicts(pro_projekt),
        "pro_person": rows_to_dicts(pro_person)
    }


# ===== RECHNUNGEN =====

@app.get("/api/rechnungen")
def get_rechnungen(status: Optional[str] = None):
    conn = get_db()
    query = """SELECT r.*, k.firma as kunde_name, p.name as projekt_name 
               FROM rechnungen r 
               LEFT JOIN kunden k ON r.kunde_id = k.id
               LEFT JOIN projekte p ON r.projekt_id = p.id"""
    params = []
    if status:
        query += " WHERE r.status = ?"
        params.append(status)
    query += " ORDER BY r.datum DESC"
    rows = conn.execute(query, params).fetchall()
    conn.close()
    return rows_to_dicts(rows)

@app.post("/api/rechnungen")
def create_rechnung(r: RechnungCreate):
    conn = get_db()
    nummer = next_rechnung_nr(r.typ)
    betrag_brutto = round(r.betrag_netto * (1 + r.mwst_satz / 100), 2)
    c = conn.execute("""INSERT INTO rechnungen (nummer, kunde_id, projekt_id, typ, betrag_netto, betrag_brutto, mwst_satz, datum, faellig, status, notizen)
                        VALUES (?,?,?,?,?,?,?,?,?,?,?)""",
                     (nummer, r.kunde_id, r.projekt_id, r.typ, r.betrag_netto, betrag_brutto, r.mwst_satz,
                      r.datum, r.faellig, "Offen" if r.typ == "Rechnung" else "Angebot", r.notizen))
    conn.commit()
    rid = c.lastrowid
    conn.close()
    return {"id": rid, "nummer": nummer, "betrag_brutto": betrag_brutto, "message": "Rechnung erstellt"}

@app.put("/api/rechnungen/{rechnung_id}/status")
def update_rechnung_status(rechnung_id: int, s: RechnungStatusUpdate):
    conn = get_db()
    conn.execute("UPDATE rechnungen SET status = ?, aktualisiert_am = datetime('now') WHERE id = ?",
                 (s.status, rechnung_id))
    conn.commit()
    conn.close()
    return {"message": f"Status auf '{s.status}' geändert"}

@app.get("/api/rechnungen/stats")
def get_rechnungen_stats():
    conn = get_db()
    offen = conn.execute("SELECT COUNT(*) as c, SUM(betrag_brutto) as s FROM rechnungen WHERE status IN ('Offen', 'Teilbezahlt')").fetchone()
    bezahlt = conn.execute("SELECT COUNT(*) as c, SUM(betrag_brutto) as s FROM rechnungen WHERE status = 'Bezahlt'").fetchone()
    angebote = conn.execute("SELECT COUNT(*) as c, SUM(betrag_brutto) as s FROM rechnungen WHERE status = 'Angebot'").fetchone()
    conn.close()
    return {
        "offen": {"anzahl": offen["c"], "betrag": offen["s"] or 0},
        "bezahlt": {"anzahl": bezahlt["c"], "betrag": bezahlt["s"] or 0},
        "angebote": {"anzahl": angebote["c"], "betrag": angebote["s"] or 0}
    }

@app.get("/api/rate-cards")
def get_rate_cards():
    conn = get_db()
    rows = conn.execute("SELECT * FROM rate_cards WHERE aktiv = 1 ORDER BY kategorie, name").fetchall()
    conn.close()
    return rows_to_dicts(rows)


# ===== BUDGETS =====

@app.get("/api/budgets")
def get_budgets():
    conn = get_db()
    projekte = conn.execute("""SELECT p.id, p.name, p.budget_total, p.budget_verbraucht, k.firma as kunde_name
                               FROM projekte p LEFT JOIN kunden k ON p.kunde_id = k.id
                               WHERE p.budget_total > 0 ORDER BY p.name""").fetchall()
    result = []
    for p in projekte:
        positionen = conn.execute("SELECT * FROM budget_positionen WHERE projekt_id = ?", (p["id"],)).fetchall()
        result.append({**dict(p), "positionen": rows_to_dicts(positionen)})
    conn.close()
    return result


# ===== EQUIPMENT =====

@app.get("/api/equipment")
def get_equipment(kategorie: Optional[str] = None):
    conn = get_db()
    query = "SELECT * FROM equipment WHERE 1=1"
    params = []
    if kategorie:
        query += " AND kategorie = ?"
        params.append(kategorie)
    query += " ORDER BY kategorie, name"
    rows = conn.execute(query, params).fetchall()
    conn.close()
    return rows_to_dicts(rows)

@app.post("/api/equipment")
def create_equipment(e: EquipmentCreate):
    conn = get_db()
    c = conn.execute("""INSERT INTO equipment (name, kategorie, standort, seriennummer, status, naechste_wartung)
                        VALUES (?,?,?,?,?,?)""",
                     (e.name, e.kategorie, e.standort, e.seriennummer, e.status, e.naechste_wartung))
    conn.commit()
    eid = c.lastrowid
    conn.close()
    return {"id": eid, "message": "Gerät erfasst"}

@app.put("/api/equipment/{equipment_id}")
def update_equipment(equipment_id: int, e: EquipmentCreate):
    conn = get_db()
    conn.execute("""UPDATE equipment SET name=?, kategorie=?, standort=?, seriennummer=?, status=?, naechste_wartung=?, aktualisiert_am=datetime('now')
                    WHERE id=?""",
                 (e.name, e.kategorie, e.standort, e.seriennummer, e.status, e.naechste_wartung, equipment_id))
    conn.commit()
    conn.close()
    return {"message": "Gerät aktualisiert"}


# ===== KONTAKTE =====

@app.get("/api/kunden")
def get_kunden():
    conn = get_db()
    rows = conn.execute("""SELECT k.*, 
                          (SELECT COUNT(*) FROM projekte p WHERE p.kunde_id = k.id) as projekte_count,
                          (SELECT COALESCE(SUM(r.betrag_brutto), 0) FROM rechnungen r WHERE r.kunde_id = k.id AND r.status = 'Bezahlt') as umsatz
                          FROM kunden k WHERE k.aktiv = 1 ORDER BY k.firma""").fetchall()
    conn.close()
    return rows_to_dicts(rows)

@app.post("/api/kunden")
def create_kunde(k: KontaktCreate):
    conn = get_db()
    c = conn.execute("""INSERT INTO kunden (firma, ansprechpartner, email, telefon, adresse, notizen)
                        VALUES (?,?,?,?,?,?)""",
                     (k.firma, k.ansprechpartner, k.email, k.telefon, k.adresse, k.notizen))
    conn.commit()
    kid = c.lastrowid
    conn.close()
    return {"id": kid, "message": "Kunde erstellt"}

@app.get("/api/freelancer")
def get_freelancer():
    conn = get_db()
    rows = conn.execute("SELECT * FROM freelancer WHERE aktiv = 1 ORDER BY nachname").fetchall()
    conn.close()
    return rows_to_dicts(rows)


# ===== STUDIOS =====

@app.get("/api/studios")
def get_studios():
    conn = get_db()
    rows = conn.execute("SELECT * FROM studios WHERE aktiv = 1 ORDER BY standort, name").fetchall()
    conn.close()
    return rows_to_dicts(rows)

@app.get("/api/studios/buchungen")
def get_studio_buchungen(datum: Optional[str] = None, studio_id: Optional[int] = None):
    conn = get_db()
    query = """SELECT sb.*, s.name as studio_name, p.name as projekt_name, 
               m.vorname || ' ' || m.nachname as mitarbeiter_name
               FROM studio_buchungen sb
               LEFT JOIN studios s ON sb.studio_id = s.id
               LEFT JOIN projekte p ON sb.projekt_id = p.id
               LEFT JOIN mitarbeiter m ON sb.mitarbeiter_id = m.id
               WHERE 1=1"""
    params = []
    if datum:
        query += " AND sb.datum = ?"
        params.append(datum)
    if studio_id:
        query += " AND sb.studio_id = ?"
        params.append(studio_id)
    query += " ORDER BY sb.datum, sb.von"
    rows = conn.execute(query, params).fetchall()
    conn.close()
    return rows_to_dicts(rows)

@app.post("/api/studios/buchungen")
def create_studio_buchung(b: StudioBuchungCreate):
    conn = get_db()
    # Konflikt-Check
    conflict = conn.execute("""SELECT id FROM studio_buchungen 
                               WHERE studio_id = ? AND datum = ? AND status = 'Bestätigt'
                               AND ((von < ? AND bis > ?) OR (von < ? AND bis > ?))""",
                            (b.studio_id, b.datum, b.bis, b.von, b.bis, b.von)).fetchone()
    if conflict:
        conn.close()
        raise HTTPException(status_code=409, detail="Studio ist zu diesem Zeitpunkt bereits gebucht")
    c = conn.execute("""INSERT INTO studio_buchungen (studio_id, projekt_id, mitarbeiter_id, datum, von, bis, beschreibung)
                        VALUES (?,?,?,?,?,?,?)""",
                     (b.studio_id, b.projekt_id, b.mitarbeiter_id, b.datum, b.von, b.bis, b.beschreibung))
    conn.commit()
    bid = c.lastrowid
    conn.close()
    return {"id": bid, "message": "Studio gebucht"}


# ===== IDEENSCHMIEDE =====

@app.get("/api/ideen")
def get_ideen():
    conn = get_db()
    rows = conn.execute("""SELECT i.*, m.vorname || ' ' || m.nachname as eingereicht_von_name
                          FROM ideen i LEFT JOIN mitarbeiter m ON i.eingereicht_von = m.id
                          ORDER BY i.erstellt_am DESC""").fetchall()
    conn.close()
    return rows_to_dicts(rows)

@app.post("/api/ideen")
def create_idee(i: IdeeCreate):
    conn = get_db()
    c = conn.execute("""INSERT INTO ideen (eingereicht_von, titel, bereich, problem, loesung, profitiert, zeitverlust, prioritaet, referenz_tools, status)
                        VALUES (?,?,?,?,?,?,?,?,?,?)""",
                     (i.eingereicht_von, i.titel, i.bereich, i.problem, i.loesung, i.profitiert,
                      i.zeitverlust, i.prioritaet, i.referenz_tools, 'Eingereicht'))
    conn.commit()
    iid = c.lastrowid
    conn.close()
    return {"id": iid, "message": "Idee eingereicht"}


# ===== MITARBEITER =====

@app.get("/api/mitarbeiter")
def get_mitarbeiter():
    conn = get_db()
    rows = conn.execute("SELECT * FROM mitarbeiter WHERE aktiv = 1 ORDER BY nachname").fetchall()
    conn.close()
    return rows_to_dicts(rows)


# ===== SERVE DEMO HTML =====

DEMO_PATH = os.path.join(os.path.dirname(__file__), "..", "GRAND_POST_OS_Chef_Paket", "GRAND_POST_OS_Demo_V2.html")

@app.get("/")
def serve_demo():
    if os.path.exists(DEMO_PATH):
        return FileResponse(DEMO_PATH, media_type="text/html")
    return {"message": "GRAND POST HUB API läuft. Demo-HTML nicht gefunden.", "docs": "/docs"}

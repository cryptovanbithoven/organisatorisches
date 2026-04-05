import json
from datetime import datetime, timezone
from typing import List, Dict, Any


def export_mindmap(notes: List[Dict]) -> Dict:
    now = datetime.now(timezone.utc).isoformat()
    nodes = [
        {
            "id": "n-root",
            "title": "Voice Notes",
            "text": f"Exportiert am {datetime.now().strftime('%d.%m.%Y %H:%M')}",
            "collapsed": False,
            "position": {"x": 0, "y": 0},
            "style": {"color": "#5B9BD5"},
            "groupIds": [],
            "layerId": "layer-main"
        }
    ]
    edges = []
    for i, note in enumerate(notes):
        node_id = f"n-note-{note['id']}"
        ts = note.get("timestamp", "")[:16].replace("T", " ")
        category = note.get("category", "idee")
        tags = ", ".join(note.get("tags", []))
        label = f"[{ts}] {note['raw_text'][:60]}{'...' if len(note['raw_text']) > 60 else ''}"
        detail = note["raw_text"]
        if tags:
            detail += f"\n\nTags: {tags}"
        nodes.append({
            "id": node_id,
            "title": label,
            "text": detail,
            "collapsed": False,
            "position": {"x": 300, "y": i * 120 - (len(notes) * 60)},
            "style": {"color": _category_color(category)},
            "groupIds": [],
            "layerId": "layer-main"
        })
        edges.append({
            "id": f"e-root-{node_id}",
            "source": "n-root",
            "target": node_id
        })

    return {
        "schemaVersion": "1.1",
        "kind": "mindmap-project",
        "meta": {
            "title": "Voice Notes Export",
            "savedAt": now
        },
        "mindmap": {
            "schemaVersion": "1.0",
            "meta": {"title": "Voice Notes", "createdAt": now},
            "nodes": nodes,
            "edges": edges,
            "groups": [],
            "layers": [{"id": "layer-main", "name": "Notizen", "visible": True}],
            "drafts": []
        }
    }


def export_llm_prompt(notes: List[Dict], task: str = "zusammenfassen") -> str:
    lines = ["Du bist mein persönlicher Assistent. Hier sind meine Ideen und Notizen:\n"]
    for i, note in enumerate(notes, 1):
        ts = note.get("timestamp", "")[:16].replace("T", " ")
        tags = f" [Tags: {', '.join(note['tags'])}]" if note.get("tags") else ""
        cat = f" [{note.get('category', 'idee')}]" if note.get("category") else ""
        lines.append(f"{i}. ({ts}){cat}{tags}")
        lines.append(f"   {note['raw_text']}\n")

    task_map = {
        "zusammenfassen": "Fasse alle Ideen strukturiert zusammen und gruppiere sie nach Themen.",
        "ausarbeiten": "Arbeite jede Idee weiter aus und gib konkrete nächste Schritte an.",
        "priorisieren": "Priorisiere die Ideen nach Umsetzbarkeit und Impact. Erkläre deine Bewertung.",
        "mindmap": "Erstelle eine strukturierte Mindmap-Gliederung aus diesen Ideen.",
        "konzept": "Entwickle aus diesen Ideen ein kohärentes Konzept-Dokument.",
    }
    task_text = task_map.get(task, task)
    lines.append(f"\nAufgabe: {task_text}")
    return "\n".join(lines)


def export_windsurf_prompt(notes: List[Dict], goal: str = "") -> str:
    lines = [
        "# Windsurf / Cascade Kontext-Prompt\n",
        "## Person",
        "Christoph Egger, Creative Technologist & Developer, Wien, Österreich",
        "Projekte: Grand Post Hub, VoiceNotes App, Wertschmiede Startup\n",
        "## Aktuelle Ideen & Notizen",
    ]
    for i, note in enumerate(notes, 1):
        ts = note.get("timestamp", "")[:16].replace("T", " ")
        tags = f" [Tags: {', '.join(note['tags'])}]" if note.get("tags") else ""
        lines.append(f"{i}. ({ts}){tags}")
        lines.append(f"   {note['raw_text']}\n")

    if goal:
        lines.append(f"## Ziel\n{goal}\n")
    else:
        lines.append("## Ziel\nBitte analysiere meine Ideen und hilf mir beim nächsten Schritt.\n")

    lines.append("## Bitte")
    lines.append("- Verstehe den Kontext aus meinen Notizen")
    lines.append("- Identifiziere das Kernproblem oder die Kernidee")
    lines.append("- Gib mir einen konkreten Umsetzungsplan")
    lines.append("- Frage nach wenn etwas unklar ist")
    return "\n".join(lines)


def export_markdown(notes: List[Dict], title: str = "Meine Ideen") -> str:
    now = datetime.now().strftime("%d.%m.%Y %H:%M")
    lines = [
        f"# {title}",
        f"*Exportiert am {now} | {len(notes)} Einträge*\n",
        "---\n",
    ]
    by_cat: Dict[str, List] = {}
    for note in notes:
        cat = note.get("category", "idee")
        by_cat.setdefault(cat, []).append(note)

    for cat, cat_notes in by_cat.items():
        lines.append(f"## {cat.capitalize()}\n")
        for note in cat_notes:
            ts = note.get("timestamp", "")[:16].replace("T", " ")
            tags = " · ".join(f"`{t}`" for t in note.get("tags", []))
            status = note.get("workflow_status", "neu")
            lines.append(f"### {ts}")
            if tags:
                lines.append(f"**Tags:** {tags}  ")
            lines.append(f"**Status:** {status}  ")
            if note.get("share_with"):
                lines.append(f"**Teilen mit:** {', '.join(note['share_with'])}  ")
            if note.get("share_date"):
                lines.append(f"**Teilen am:** {note['share_date'][:10]}  ")
            if note.get("reminder_date"):
                lines.append(f"**Erinnerung:** {note['reminder_date'][:10]}  ")
            lines.append(f"\n{note.get('doc_text') or note.get('raw_text', '')}\n")
            lines.append("---\n")

    return "\n".join(lines)


def _category_color(category: str) -> str:
    colors = {
        "idee": "#FF9800",
        "aufgabe": "#4CAF50",
        "frage": "#2196F3",
        "problem": "#F44336",
        "konzept": "#9C27B0",
        "notiz": "#607D8B",
    }
    return colors.get(category, "#5B9BD5")

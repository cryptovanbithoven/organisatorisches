#!/usr/bin/env python3
"""
Konvertierungsskript: Chef-Paket → Team-Paket (Allgemein)
- Entfernt persoenliche Referenzen (Marco, Chef-Anreden, Gehaltsforderungen)
- Entfernt alle Emojis und Unicode-Symbole
- Konvertiert MD → DOCX + PDF via pandoc
- Kopiert nicht-MD Dateien (CSV, XLSX, HTML, Backend)
"""

import os
import re
import shutil
import subprocess
import unicodedata

# Pfade
SRC = "/Users/che/KI_Projekte/Organisatorisches/GrandPost_KI_Projekt/GRAND_POST_OS_Chef_Paket"
DST = "/Users/che/KI_Projekte/Organisatorisches/GrandPost_KI_Projekt/GRAND_POST_HUB_Projektdokumentation"

# Datei 01 wird NICHT verarbeitet (wurde manuell neu geschrieben)
SKIP_FILES = ["01_Projektvorstellung_fuer_Marco.txt"]

# Umbenennungen
RENAME_MAP = {
    "00_INHALTSVERZEICHNIS.md": "00_Inhaltsverzeichnis.md",
    "02_GRAND_POST_HUB_Konzept.md": "02_GRAND_POST_HUB_Konzept.md",
    "03_Technischer_Tiefgang_CEO.md": "03_Technischer_Tiefgang.md",
    "04_Masterplan_KI_Innovation.md": "04_Masterplan_KI_Innovation.md",
    "05_Roadmap_Phasenplan.md": "05_Roadmap_Phasenplan.md",
    "06_Executive_Summary.md": "06_Executive_Summary.md",
}


def remove_emojis(text):
    """Entfernt alle Emojis und spezielle Unicode-Symbole."""
    # Emoji-Regex (breite Abdeckung)
    emoji_pattern = re.compile(
        "["
        "\U0001F600-\U0001F64F"  # Emoticons
        "\U0001F300-\U0001F5FF"  # Symbole & Piktogramme
        "\U0001F680-\U0001F6FF"  # Transport & Karten
        "\U0001F1E0-\U0001F1FF"  # Flaggen
        "\U00002702-\U000027B0"  # Dingbats
        "\U000024C2-\U0001F251"  # Enclosed chars
        "\U0001f926-\U0001f937"  # Supplemental
        "\U00010000-\U0010ffff"  # Supplemental
        "\u200d"  # Zero width joiner
        "\u2640-\u2642"  # Gender
        "\u2600-\u2B55"  # Misc symbols
        "\u23cf"
        "\u23e9"
        "\u231a"
        "\ufe0f"  # Variation selector
        "\u3030"
        "]+",
        flags=re.UNICODE,
    )
    text = emoji_pattern.sub("", text)

    # Spezifische Symbole einzeln entfernen
    specific_symbols = [
        "🔧", "✅", "❌", "⚠️", "🔴", "💡", "📄", "📊", "🤝", "⭐",
        "📋", "🔮", "💰", "📈", "🔒", "🇫🇷", "🇩🇪", "🚨", "🖥️", "💻",
        "📱", "✓", "✗", "⚡", "🎯", "🏆", "🎬", "🎵", "🎨", "⭕",
        "🟡", "🟢", "♻️", "🌱", "🔥", "💎", "🛡️", "⬆️", "⬇️", "➡️",
        "⚙️", "🏗️", "📝", "🎤", "🔑", "🌐", "🏢", "📌",
    ]
    for s in specific_symbols:
        text = text.replace(s, "")

    return text


def neutralize_personal_references(text):
    """Entfernt/neutralisiert persoenliche Referenzen."""

    replacements = [
        # Marco-Referenzen
        (r"Marco Zinz", "die Geschaeftsfuehrung"),
        (r"Marco,\s*", ""),
        (r"an Marco\b", ""),
        (r"fuer Marco\b", "fuer die Geschaeftsfuehrung"),
        (r"Marco\s*\(GF\)", "Geschaeftsfuehrung"),
        (r"Marco\b(?!\s*Zinz)", "die Geschaeftsfuehrung"),
        (r"\bMarcos\b", "der Geschaeftsfuehrung"),
        # "Chef"-Referenzen im Kontext
        (r"Chef-Paket", "Projektdokumentation"),
        (r"an Chef senden", "praesentieren"),
        (r"Demo an Chef", "Demo praesentieren"),
        (r"Wichtig fuer Marco:", "Wichtig:"),
        (r"Wichtig für Marco:", "Wichtig:"),
        # Titel-Bereinigung
        (r"TECHNISCHER TIEFGANG FÜR CEO", "TECHNISCHER TIEFGANG"),
        (r"Technischer_Tiefgang_CEO", "Technischer_Tiefgang"),
        (r"Chef-Paket", "Projektdokumentation"),
        # Persoenliche Gehalts-/Vertragsreferenzen
        (r"4\.000 Euro netto im Monat\. Plus 13\. und 14\. Gehalt\.", ""),
        (r"4\.000€ netto", "marktkonform"),
        (r"Fair bezahlter Job \(4\.000€ netto\), sinnvolle Arbeit",
         "Sinnvolle Projektarbeit mit fairer Verguetung"),
        # Persoenliche Appelle
        (r"> \*\*Marco, ich glaube.*?\*\*\n", ""),
        (r"> \*\*Was ich brauche.*?\*\*\n", ""),
        (r"Dein Vertrauen", "das Vertrauen der Geschaeftsfuehrung"),
        (r"Stell dir vor", "Beispiel"),
        # Copyright-Zeilen persoenlich
        (r"© 2026 Christoph Egger \| Grand Post KI-Innovation\n"
         r"Dieses Konzept wurde eigenständig entwickelt\.",
         "Grand Post KI-Innovation | Maerz 2026"),
        # "Christoph setzt um" -> neutraler
        (r"Christoph setzt um", "wird umgesetzt"),
        (r"Christoph prüft", "wird geprueft"),
        (r"Christoph \(wird wöchentlich geprüft\)", "Projektleitung (woechentliche Pruefung)"),
        (r"Info an\*\*: Christoph", "Info an**: Projektleitung"),
        # 01_Projektvorstellung_fuer_Marco.md Referenzen
        (r"01_Projektvorstellung_fuer_Marco\.md", "01_Projektuebersicht.docx"),
        (r"01_Projektvorstellung_fuer_Marco\.txt", "01_Projektuebersicht.docx"),
        (r"\*\*START HIER\*\* — Projektvorstellung & Argumentation, direkt an Marco gerichtet",
         "Projektuebersicht und Einfuehrung"),
        (r"Projektvorstellung & Argumentation", "Projektuebersicht"),
        # Dateiendungen in Referenzen
        (r"00_INHALTSVERZEICHNIS\.md", "00_Inhaltsverzeichnis.docx"),
        (r"02_GRAND_POST_HUB_Konzept\.md", "02_GRAND_POST_HUB_Konzept.docx"),
        (r"03_Technischer_Tiefgang_CEO\.md", "03_Technischer_Tiefgang.docx"),
        (r"04_Masterplan_KI_Innovation\.md", "04_Masterplan_KI_Innovation.docx"),
        (r"05_Roadmap_Phasenplan\.md", "05_Roadmap_Phasenplan.docx"),
        (r"06_Executive_Summary\.md", "06_Executive_Summary.docx"),
        # GF (Marco) in Architektur-Diagrammen
        (r"GF \(Marco\)", "GF"),
        (r"MA \(Karim\)", "MA"),
        (r"Perspektive  │\n│  │  │ GF \(Marco\)", "Perspektive  |\n|  |  | GF"),
        # Uebersicht fuer Marco
        (r"Übersicht für Marco", "Uebersicht fuer Geschaeftsfuehrung"),
        (r"Dashboard für Marco", "Dashboard fuer Geschaeftsfuehrung"),
        (r"Schnelle Übersicht für Marco", "Schnelle Uebersicht"),
        # Vertrauen-Referenz im Rollenkonzept
        (r"Vertrauen: Marco sieht", "Vertrauen: Die Geschaeftsfuehrung sieht"),
        (r"Vertrauen: die Geschaeftsfuehrung sieht", "Vertrauen: Die Geschaeftsfuehrung sieht"),
        # Alles (Marco)
        (r"Alles \(Marco\)", "Alles (Geschaeftsfuehrung)"),
        (r"│ admin          │ → Alles \(Marco\)", "| admin          | -> Alles (Geschaeftsfuehrung)"),
    ]

    for pattern, replacement in replacements:
        text = re.sub(pattern, replacement, text)

    return text


def clean_formatting(text):
    """Bereinigt Formatierung fuer professionelles Erscheinungsbild."""
    # Doppelte Leerzeilen reduzieren
    text = re.sub(r"\n{4,}", "\n\n\n", text)
    # "START HIER" Marker entfernen
    text = text.replace("**START HIER** — ", "")
    text = text.replace("**START HIER**", "")
    # NEU-Marker bereinigen (waren mit Emoji)
    text = re.sub(r"\s*NEU\s*", " NEU", text)
    return text


def add_yaml_frontmatter(text, title, subtitle=""):
    """Fuegt YAML-Frontmatter fuer pandoc hinzu."""
    # Bestehende Frontmatter entfernen falls vorhanden
    if text.startswith("---"):
        end = text.find("---", 3)
        if end > 0:
            text = text[end + 3:].lstrip()

    frontmatter = f"""---
title: "{title}"
"""
    if subtitle:
        frontmatter += f'subtitle: "{subtitle}"\n'
    frontmatter += f'date: "Maerz 2026"\n---\n\n'

    return frontmatter + text


def get_title_from_content(text):
    """Extrahiert den Titel aus dem ersten Markdown-Header."""
    for line in text.split("\n"):
        line = line.strip()
        if line.startswith("# ") and not line.startswith("##"):
            return line.lstrip("# ").strip()
    return "GRAND POST HUB"


def process_md_file(src_path, dst_path):
    """Verarbeitet eine MD-Datei: bereinigt und speichert."""
    with open(src_path, "r", encoding="utf-8") as f:
        content = f.read()

    content = remove_emojis(content)
    content = neutralize_personal_references(content)
    content = clean_formatting(content)

    title = get_title_from_content(content)
    content = add_yaml_frontmatter(content, title)

    os.makedirs(os.path.dirname(dst_path), exist_ok=True)
    with open(dst_path, "w", encoding="utf-8") as f:
        f.write(content)

    return dst_path


def convert_to_docx(md_path):
    """Konvertiert MD zu DOCX via pandoc."""
    docx_path = md_path.replace(".md", ".docx")
    cmd = [
        "pandoc", md_path,
        "-o", docx_path,
        "--from", "markdown",
        "--to", "docx",
        "--standalone",
        "--table-of-contents",
        "--toc-depth=2",
    ]
    try:
        subprocess.run(cmd, check=True, capture_output=True, text=True)
        print(f"  DOCX: {os.path.basename(docx_path)}")
        return docx_path
    except subprocess.CalledProcessError as e:
        print(f"  FEHLER DOCX: {e.stderr}")
        return None


def convert_to_pdf(md_path):
    """Konvertiert MD zu PDF via pandoc + xelatex."""
    pdf_path = md_path.replace(".md", ".pdf")
    cmd = [
        "pandoc", md_path,
        "-o", pdf_path,
        "--from", "markdown",
        "--pdf-engine=xelatex",
        "--standalone",
        "--table-of-contents",
        "--toc-depth=2",
        "-V", "geometry:margin=2.5cm",
        "-V", "fontsize=11pt",
        "-V", "documentclass=article",
        "-V", "mainfont=Helvetica",
        "-V", "monofont=Menlo",
        "-V", "linkcolor=blue",
        "-V", "urlcolor=blue",
        "-V", "header-includes=\\usepackage{fancyhdr}\\pagestyle{fancy}\\fancyhead[L]{GRAND POST HUB}\\fancyhead[R]{\\thepage}\\fancyfoot[C]{Grand Post -- Projektdokumentation}",
    ]
    try:
        subprocess.run(cmd, check=True, capture_output=True, text=True)
        print(f"  PDF:  {os.path.basename(pdf_path)}")
        return pdf_path
    except subprocess.CalledProcessError as e:
        print(f"  FEHLER PDF: {e.stderr[:500]}")
        return None


def copy_non_md_files(src_dir, dst_dir):
    """Kopiert nicht-MD Dateien (CSV, XLSX, HTML, etc.)."""
    for item in os.listdir(src_dir):
        src_path = os.path.join(src_dir, item)
        dst_path = os.path.join(dst_dir, item)

        if item.startswith("."):
            continue

        if os.path.isdir(src_path):
            if item == "backend":
                shutil.copytree(src_path, dst_path, dirs_exist_ok=True)
                print(f"  Ordner kopiert: {item}/")
            continue

        if not item.endswith(".md") and not item.endswith(".txt"):
            os.makedirs(dst_dir, exist_ok=True)
            shutil.copy2(src_path, dst_path)
            print(f"  Kopiert: {item}")


def main():
    print("=" * 60)
    print("GRAND POST HUB -- Konvertierung Chef-Paket -> Team-Paket")
    print("=" * 60)

    os.makedirs(DST, exist_ok=True)

    # 1. Haupt-MD-Dateien verarbeiten
    print("\n--- Haupt-Dokumente ---")
    for src_name in sorted(os.listdir(SRC)):
        if src_name in SKIP_FILES:
            continue
        if not (src_name.endswith(".md") or src_name.endswith(".txt")):
            continue
        if os.path.isdir(os.path.join(SRC, src_name)):
            continue

        dst_name = RENAME_MAP.get(src_name, src_name)
        if not dst_name.endswith(".md"):
            dst_name = dst_name.rsplit(".", 1)[0] + ".md"

        src_path = os.path.join(SRC, src_name)
        dst_path = os.path.join(DST, dst_name)

        print(f"\nVerarbeite: {src_name} -> {dst_name}")
        process_md_file(src_path, dst_path)
        convert_to_docx(dst_path)
        convert_to_pdf(dst_path)

    # 2. Datei 01 (bereits manuell erstellt) konvertieren
    print("\n--- Datei 01 (manuell erstellt) ---")
    f01 = os.path.join(DST, "01_Projektuebersicht.md")
    if os.path.exists(f01):
        print(f"\nKonvertiere: 01_Projektuebersicht.md")
        convert_to_docx(f01)
        convert_to_pdf(f01)

    # 3. Unterordner: Anhaenge
    print("\n--- Anhaenge ---")
    anhaenge_src = os.path.join(SRC, "Anhaenge")
    anhaenge_dst = os.path.join(DST, "Anhaenge")
    os.makedirs(anhaenge_dst, exist_ok=True)

    for fname in sorted(os.listdir(anhaenge_src)):
        if fname.endswith(".md"):
            src_path = os.path.join(anhaenge_src, fname)
            dst_path = os.path.join(anhaenge_dst, fname)
            print(f"\nVerarbeite: Anhaenge/{fname}")
            process_md_file(src_path, dst_path)
            convert_to_docx(dst_path)
            convert_to_pdf(dst_path)

    # 4. Unterordner: Foerderantraege
    print("\n--- Foerderantraege ---")
    foerder_src = os.path.join(SRC, "Foerderantraege")
    foerder_dst = os.path.join(DST, "Foerderantraege")
    os.makedirs(foerder_dst, exist_ok=True)

    for fname in sorted(os.listdir(foerder_src)):
        if fname.endswith(".md"):
            src_path = os.path.join(foerder_src, fname)
            dst_path = os.path.join(foerder_dst, fname)
            print(f"\nVerarbeite: Foerderantraege/{fname}")
            process_md_file(src_path, dst_path)
            convert_to_docx(dst_path)
            convert_to_pdf(dst_path)

    # 5. Tabellen kopieren + MD konvertieren
    print("\n--- Tabellen ---")
    tabellen_src = os.path.join(SRC, "Tabellen")
    tabellen_dst = os.path.join(DST, "Tabellen")
    os.makedirs(tabellen_dst, exist_ok=True)

    for fname in sorted(os.listdir(tabellen_src)):
        src_path = os.path.join(tabellen_src, fname)
        dst_path = os.path.join(tabellen_dst, fname)
        if fname.endswith(".md"):
            print(f"\nVerarbeite: Tabellen/{fname}")
            process_md_file(src_path, dst_path)
            convert_to_docx(dst_path)
            convert_to_pdf(dst_path)
        elif not fname.startswith("."):
            shutil.copy2(src_path, dst_path)
            print(f"  Kopiert: Tabellen/{fname}")

    # 6. Nicht-MD Dateien aus Root kopieren
    print("\n--- Sonstige Dateien ---")
    copy_non_md_files(SRC, DST)

    # 7. Backend kopieren
    backend_src = os.path.join(SRC, "backend")
    backend_dst = os.path.join(DST, "backend")
    if os.path.exists(backend_src):
        shutil.copytree(backend_src, backend_dst, dirs_exist_ok=True)
        print("  Backend-Ordner kopiert")

    print("\n" + "=" * 60)
    print("FERTIG!")
    print(f"Ausgabe: {DST}")
    print("=" * 60)

    # Zusammenfassung
    docx_count = 0
    pdf_count = 0
    for root, dirs, files in os.walk(DST):
        for f in files:
            if f.endswith(".docx"):
                docx_count += 1
            elif f.endswith(".pdf"):
                pdf_count += 1

    print(f"\nErstellt: {docx_count} DOCX-Dateien, {pdf_count} PDF-Dateien")


if __name__ == "__main__":
    main()

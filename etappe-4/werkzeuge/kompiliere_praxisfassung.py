#!/usr/bin/env python3
"""Setzt die Gesamtdatei der Praxisfassung aus den Teildateien zusammen.

Die Teildateien in etappe-4/praxisfassung/ sind die Arbeitsquelle. Die
Gesamtdatei Gesamthandbuch-Praxisfassung.md entsteht daraus und ist die
Quelle für build_praxisfassung.py (PDF und Word).

Aufruf:  python3 kompiliere_praxisfassung.py
"""
from datetime import date
from pathlib import Path
import re

ORDNER = Path(__file__).resolve().parent.parent / "praxisfassung"
TEILE = [
    "Teil-0-und-1-Einstieg-Summary.md",
    "Teil-2-Unterrichtsleitfaden.md",
    "Teil-3A-Hintergrund-Kap-3-1-bis-3-5.md",
    "Teil-3B-Hintergrund-Kap-3-6-bis-3-10.md",
    "Teil-4-Glossar.md",
    "Teil-5-Werkzeuge.md",
    "Teil-6-Quellen.md",
]
MONATE = ["Januar", "Februar", "März", "April", "Mai", "Juni", "Juli",
          "August", "September", "Oktober", "November", "Dezember"]


def kopf() -> str:
    heute = date.today()
    stand = f"{heute.day}. {MONATE[heute.month - 1]} {heute.year}"
    glossar = (ORDNER / "Teil-4-Glossar.md").read_text(encoding="utf-8")
    begriffe = len(re.findall(r"^### ", glossar, flags=re.M))
    return (
        "# Hilbert Meyer: Gesamthandbuch mit Praxisleitfaden\n\n"
        f"**Praxisfassung für Lehrpersonen** · Stand: {stand}\n\n"
        "## Inhaltsübersicht\n"
        "- **Teil 0:** Einstieg – Wozu dieses Handbuch dient und wie du es nutzt\n"
        "- **Teil 1:** Management Summary – Fünf Grundgedanken in zwei Minuten\n"
        "- **Teil 2:** Unterrichtsleitfaden – Vier Phasen, elf Schritte (Schritt 0 bis Schritt 10)\n"
        "- **Teil 3:** Hintergrund – Meyers Kernaussagen (Kapitel 3.1 bis 3.10, "
        "inkl. Kasten «Forschungszahlen richtig lesen»)\n"
        f"- **Teil 4:** Glossar – {begriffe} zentrale Fachbegriffe\n"
        "- **Teil 5:** Werkzeuge – Checklisten, Planungsraster, Beobachtungsbögen und Musterentwürfe\n"
        "- **Teil 6:** Belege und Literatur\n\n---\n\n"
    )


def main() -> None:
    teile = []
    for name in TEILE:
        text = (ORDNER / name).read_text(encoding="utf-8").strip("\n")
        if name.startswith("Teil-3A"):
            text = re.sub(r"\A# Teil 3:[^\n]*", "# Teil 3: Hintergrund – Meyers Kernaussagen", text)
        elif name.startswith("Teil-3B"):
            text = re.sub(r"\A# Teil 3:[^\n]*\n+", "", text)
            teile[-1] += "\n\n" + text
            continue
        teile.append(text)
    gesamt = kopf() + "\n\n---\n\n".join(teile) + "\n"
    ziel = ORDNER / "Gesamthandbuch-Praxisfassung.md"
    ziel.write_text(gesamt, encoding="utf-8")
    print(f"{ziel.name}: {len(gesamt.split())} Wörter, {gesamt.count(chr(10))} Zeilen")


if __name__ == "__main__":
    main()

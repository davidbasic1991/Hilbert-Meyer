#!/usr/bin/env bash
# Baut die Übergangsfassung für Lesende neu: Filter, Markdown, Word, Messung.
# Aufruf aus dem Repository-Wurzelordner:
#   bash unterrichtsmethoden-teil-2/handbuch/werkzeuge/bauen_uebergangsfassung.sh ["Übergangsfassung · Stand: 15. Dezember 2026"]
# Ohne Argument wird «Übergangsfassung · Stand: <heutiges Datum>» gesetzt.
# Voraussetzungen: python3, node mit globalem Paket «docx» (NODE_PATH wird gesetzt), pandoc für die Messung.
set -euo pipefail
T2=unterrichtsmethoden-teil-2
W=$T2/handbuch/werkzeuge
U=$T2/handbuch/uebergangsfassung
STAND=${1:-$(python3 -c "import datetime as d;m=['Januar','Februar','März','April','Mai','Juni','Juli','August','September','Oktober','November','Dezember'];t=d.date.today();print(f'Übergangsfassung · Stand: {t.day}. {m[t.month-1]} {t.year}')")}
export NODE_PATH=${NODE_PATH:-$(npm root -g)}

python3 "$W/leserfilter.py" --regeln "$W/leserfilter_regeln_methodenhandbuch.py" \
  --quellen "$T2" --ziel "$U/quellen" --protokoll "$U/Filterprotokoll.md"
python3 "$W/build_markdown.py" --leser "$STAND"
node "$W/build_handbuch.js" . "$U/Methodenhandbuch-Uebergangsfassung.docx" "$STAND" --leser
python3 "$W/messung.py" "$U/Methodenhandbuch-Uebergangsfassung.docx" > "$U/Messung-Uebergangsfassung.txt"
echo "Fertig: $U"

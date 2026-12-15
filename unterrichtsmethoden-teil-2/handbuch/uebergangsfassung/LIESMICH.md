# Übergangsfassung des Methodenhandbuchs

Die Übergangsfassung ist die Lesefassung des Methodenhandbuchs (Methodenlandkarte und Karten T0 bis T11) ohne interne Projektvermerke. Der Text ist sonst unverändert. Sie ist ein Zwischenstand bis zur Praxisfassung (Arbeitspaket AP1).

## Was hier liegt

| Datei | Inhalt |
|---|---|
| `Methodenhandbuch-Uebergangsfassung.docx` | Word-Fassung für Lesende |
| `Methodenhandbuch-Uebergangsfassung.md` | dieselbe Fassung als Markdown (erzeugt) |
| `quellen/` | gefilterte Kopien von `M2-Methodenlandkarte.md` und `karten/T0` bis `T11` (erzeugt) |
| `Filterprotokoll.md` | Kürzungsprotokoll: je Datei entfernte Abschnitte und Zeilen sowie Ersetzungen mit Zahlen (erzeugt) |
| `Messung-Uebergangsfassung.txt` | Ausgabe von `werkzeuge/messung.py` für die Word-Datei (erzeugt) |

Alles ausser dieser Datei wird erzeugt und nicht von Hand bearbeitet. Massgeblich bleiben die Arbeitsquellen `unterrichtsmethoden-teil-2/M2-Methodenlandkarte.md` und `karten/`. Der Filter ändert sie nie. Korrekturen am Text gehören in die Arbeitsquellen; danach wird neu gebaut.

## Neu bauen

Aus dem Repository-Wurzelordner:

```
bash unterrichtsmethoden-teil-2/handbuch/werkzeuge/bauen_uebergangsfassung.sh "Übergangsfassung · Stand: 15. Dezember 2026"
```

Ohne Argument setzt das Skript das heutige Datum. Voraussetzungen: Python 3, Node.js mit globalem Paket `docx` (das Skript setzt `NODE_PATH`) und `pandoc` für die Messung.

Das Skript führt der Reihe nach aus:

1. `werkzeuge/leserfilter.py` mit den Regeln aus `werkzeuge/leserfilter_regeln_methodenhandbuch.py` schreibt `quellen/` und `Filterprotokoll.md`.
2. `werkzeuge/build_markdown.py --leser "<Stand>"` erzeugt die Markdown-Gesamtdatei.
3. `werkzeuge/build_handbuch.js . <Zieldatei> "<Stand>" --leser` erzeugt die Word-Datei.
4. `werkzeuge/messung.py` misst die Word-Datei (Test T1: interne Vermerke, Ziel 0).

Die Arbeitsfassung wird wie bisher ohne Zusatzoptionen gebaut (`build_markdown.py "<Stand>"`, `build_handbuch.js . <Zieldatei> "<Stand>"`).

## Wie der Filter arbeitet

- Die Engine `leserfilter.py` ist buchunabhängig. Alle Regeln für dieses Buch stehen in `leserfilter_regeln_methodenhandbuch.py`. Für ein weiteres Buch genügt eine neue Regeldatei.
- Regeltypen: `drop_section` (Abschnitt ab einer Überschrift bis zur nächsten gleich hohen oder höheren), `drop_line` (Zeile, genau oder per regulärem Ausdruck) und `replace` (Textteil oder regulärer Ausdruck, auf eine Datei beschränkbar).
- Jede Regel nennt die erwartete Trefferzahl. Weicht die tatsächliche Zahl ab, bricht der Filter mit einer Fehlermeldung ab und schreibt nichts. Ebenso bricht er ab, wenn nach dem Filtern ein verbotenes Muster (PDF, Dateiendungen, Inventar, Q3, Commit-Nummern und weitere) im Text steht.
- Wird eine Arbeitsquelle so geändert, dass eine Regel nicht mehr passt, ist die Regeldatei anzupassen. Die Fehlermeldung nennt die Regel und die Trefferzahlen.

## Prüfung nach dem Bauen

- `Messung-Uebergangsfassung.txt`: Abschnitt «Interne Vermerke» muss überall 0 zeigen. Der Abschnitt «Aufteilung der Kartendateien» liest die Arbeitsquellen und nicht die Übergangsfassung; seine Zahlen sind hier nicht massgeblich.
- `Filterprotokoll.md`: Wortzahl vorher und nachher je Datei.

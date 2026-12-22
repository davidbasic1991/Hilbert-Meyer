# Hilbert Meyer: Gesamthandbuch mit Praxisleitfaden

Aus drei Büchern von Hilbert Meyer und einem Dokument zur Unterrichtsvorbereitung entsteht in vier Etappen ein Gesamthandbuch mit Praxisleitfaden für Lehrpersonen.

> **Nächste Schritte:** siehe `UEBERGABE.md` (Praxisfassungen von Methodenhandbuch und Gesamthandbuch).

## Etappen

1. **Einzel-Extraktion**: pro Quelle eine geprüfte Notiz (N1 bis N4)
2. **Synthese**: die Notizen werden zusammengeführt
3. **Praxis-Transfer**: Anwendung im Unterricht
4. **Gesamthandbuch**

## Quellen

| Kürzel | Quelle | Notiz |
|---|---|---|
| Q1 | Hilbert Meyer: *Was ist guter Unterricht?* | N1 |
| Q2 | Hilbert Meyer: *Unterrichtsmethoden I* | N2 |
| Q3 | Hilbert Meyer: *Unterrichtsmethoden II* | N3 |
| Q4 | Dokument zur Unterrichtsvorbereitung / Unterrichtsplanung (Meyer) | N4 |

Die Quellen selbst (urheberrechtlich geschützte Bücher) sind bewusst nicht in diesem Repository.

## Status

| Etappe | Stand |
|---|---|
| 1: N1, N2, N3, N4 | fertig, siehe `etappe-1/` |
| 1: Prüfbericht | deckt N1 bis N4 ab (Detailberichte n1a bis n4e); N3 wurde nach der Prüfung korrigiert |
| 2: Synthese | überarbeitete Fassung in `etappe-2/Synthese.md` (Entwurf von Gemini, gegen N1 bis N4 geprüft und korrigiert; die erste Fassung bleibt in der Git-Historie), wartet auf Freigabe |
| 3: Praxis-Transfer | Unterrichtsleitfaden geprüft und überarbeitet (Etappe 3 zur Freigabe) |
| 4: Gesamthandbuch | Gesamthandbuch (Word-Fassung und Markdown mit Quellen nach Meyer, gestaltete PDF-Fassung) inhaltlich fertig; Einschätzung nach dem Acht-Punkte-Leitfaden ≈ 53 %, für Lesende so nicht einsetzbar; Überarbeitung zur Praxisfassung offen (`etappe-4/Abarbeitungsplan-Praxisfassung.md`) |

## Inhalt von `etappe-1/`

- `N1-was-ist-guter-unterricht.md`
- `N2-unterrichtsmethoden-1.md`
- `N3-unterrichtsmethoden-2.md`
- `N4-unterrichtsplanung.md`
- `Pruefbericht-Etappe-1.md`: Gesamtprüfbericht (N1 bis N4; der Titel im Dokument nennt N3 nicht, der Inhalt schon)
- `pruefberichte/`: Detailberichte pro Kapitelblock (n1a bis n4e)

## Inhalt von `etappe-2/`

- `Synthese.md`: Synthese der vier Notizen (Entwurf, in Prüfung)

## Inhalt von `etappe-3/`

- `Leitfaden-Struktur.md`: Vorkonzept zur Struktur des Praxisleitfadens

## Inhalt von `etappe-4/`

- `Gesamthandbuch.md`: das Gesamthandbuch mit Praxisleitfaden (Teil 0 bis 6), Original
- `Gesamthandbuch-Bauplan.md`: Bauplan (Gemini-Entwurf, unverändert)
- `Pruefbericht-Bauplan.md`: Prüfung des Bauplans mit Korrekturen und Strukturänderungen
- `Qualitaetscheck-Gesamthandbuch.md`: Entstehung, Prüfung und offene Punkte
- `Gesamthandbuch_Quellen-Meyer.md`: Markdown mit Quellenangaben nach Meyer
- `Gesamthandbuch.docx`: Word-Fassung
- `word-build/`: Skripte, mit denen die Word-Fassung gebaut wurde
- `Gesamthandbuch.pdf`: gestaltete PDF-Fassung
- `pdf-build/`: Skripte, Stylesheet, Schriften und Grafiken, mit denen die PDF-Fassung gebaut wurde
- `Einschaetzung-Leitfaden-Lesbarkeit.md`: Bewertung nach dem Acht-Punkte-Leitfaden mit Kennzahlen (≈ 53 %)
- `praxisfassung/Methodenhandbuch.pdf` und `.docx`: **fertiges Methodenhandbuch** (Dezember 2026, Design Basix, mit FaBe-Beispielen). Quelltexte im selben Ordner, neu bauen mit `python3 handbuch/werkzeuge/build_praxis.py --pdf --md`.
- `Abarbeitungsplan-Praxisfassung.md`: Befunde, Entscheidungen, Arbeitspakete und Tests für die Praxisfassung
- `werkzeuge/messung.py`: Messskript für die Kennzahlen und Tests

## Zusatzmodul Methodenhandbuch: `unterrichtsmethoden-teil-2/`

Methodeninventar zu Q3 (*Unterrichtsmethoden II*, Praxisband): `Methodeninventar-Q3.md` (Inhaltsverzeichnis, Ordnung der Methoden, Fundstellen, Threadvorschlag, Qualitätscheck), Detailtabellen in `inventar/`, Prüfprotokolle in `pruefung/`. Status: Entwurf zur Kontrolle der Seitenzahlen gegen das gedruckte Buch; keine Ausarbeitung der Methoden gestartet.

- `M2-Methodenlandkarte.md` (Etappe M2): Übersichtstabelle aller 119 Methodenkarten, Ordnung nach Unterrichtsphasen und Zielen, Verwandtschaften und Meyers Grundgedanken zur Methodenwahl; zur Freigabe.
- `handbuch/`: Gesamtbuch (Methodenlandkarte + Karten T0–T11) als Markdown und Word sowie die Landkarte als Word, **Arbeitsfassung mit internen Vermerken, nicht zur Weitergabe**; dazu Build- und Messwerkzeuge.
- `Abarbeitungsplan-Praxisfassung.md`: Befunde, Entscheidungen, Arbeitspakete und Tests für die Überarbeitung zur Praxisfassung für Lehrpersonen. Bewertung nach dem Acht-Punkte-Leitfaden in `pruefung/Einschaetzung-Leitfaden-Lesbarkeit.md` (rund 50 %, so nicht einsetzbar).

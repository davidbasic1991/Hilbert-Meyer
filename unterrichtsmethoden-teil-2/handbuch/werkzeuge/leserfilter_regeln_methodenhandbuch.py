"""Regeln des Leserfilters für das Methodenhandbuch (Landkarte M2 und Karten T0 bis T11).

Wird von ``leserfilter.py`` geladen. Die Regeln entfernen interne Projektvermerke aus den
Arbeitsquellen; der übrige Text bleibt unverändert. Jede Regel nennt die erwartete
Trefferzahl (``erwartet``). Weicht die tatsächliche Zahl ab, bricht der Filter ab.

Entscheidungen (AP1, bereinigte Übergangsfassung):
- Qualitätschecks und Teil 6 der Landkarte entfallen samt Inhaltsverzeichniszeilen.
- T0 Abschnitt 10 (Verweisliste) bleibt als Register; entfallen nur die Dateitabelle (10.1)
  und die Rahmensätze mit Inventar- und Dateibezügen, die Rahmensätze werden neutral gefasst.
- «Block» für Kartengruppen T0 bis T11 wird zu «Kapitel»; buch­eigene Blöcke («Block IV»,
  «Block 1» der Gesprächsformen) bleiben.
- Dateipfade, Inventar-, PDF-, Bildlese- und Kürzelvermerke (Q3, N7, Etappe M2, Commit) entfallen.
"""

TITEL = 'Filterprotokoll Übergangsfassung Methodenhandbuch (Kürzungsprotokoll)'

LANDKARTE = 'M2-Methodenlandkarte.md'
KARTEN = [
    'T0-Rahmen.md', 'T1-Mikromethodik.md', 'T2-Einstiegsmethoden.md', 'T3-Erarbeitung-Sicherung-Ueben.md',
    'T4-Vortrags-und-Gespraechsformen.md', 'T5-Arbeitsblaetter-und-Kooperatives-Lernen.md',
    'T6-Spielformen-und-Komplexmethoden.md', 'T7-Feedback-und-Reflexion.md', 'T8-Plenumsunterricht.md',
    'T9-Gruppenunterricht-und-hybrider-Mix.md', 'T10-Tandem-und-Einzelarbeit.md', 'T11-Makromethodik.md',
]
DATEIEN = [LANDKARTE] + ['karten/' + k for k in KARTEN]

T0 = 'karten/T0-Rahmen.md'
T1 = 'karten/T1-Mikromethodik.md'
T2 = 'karten/T2-Einstiegsmethoden.md'
T3 = 'karten/T3-Erarbeitung-Sicherung-Ueben.md'
T5 = 'karten/T5-Arbeitsblaetter-und-Kooperatives-Lernen.md'
T6 = 'karten/T6-Spielformen-und-Komplexmethoden.md'
T7 = 'karten/T7-Feedback-und-Reflexion.md'
T8 = 'karten/T8-Plenumsunterricht.md'
T9 = 'karten/T9-Gruppenunterricht-und-hybrider-Mix.md'
T11 = 'karten/T11-Makromethodik.md'


def abschnitt(datei, ebene, text, grund, trenner=True):
    return {'typ': 'drop_section', 'datei': datei, 'ebene': ebene, 'text': text, 'erwartet': 1,
            'trenner_davor': trenner, 'grund': grund}


def ersetze(datei, alt, neu, grund, erwartet=1):
    return {'typ': 'replace', 'datei': datei, 'alt': alt, 'neu': neu, 'erwartet': erwartet, 'grund': grund}


def ersetze_re(datei, regex, neu, grund, erwartet=1):
    return {'typ': 'replace', 'datei': datei, 'regex': regex, 'neu': neu, 'erwartet': erwartet, 'grund': grund}


QC = 'Qualitätscheck: Prüfvermerke, Abgedeckt/Nicht abgedeckt, Abgleich, Rückfragen'

REGELN = [
    # ---------- 1. Ganze Abschnitte ----------
    abschnitt(LANDKARTE, 2, '6. Qualitätscheck', 'Teil 6 der Landkarte: Qualitätscheck, Gegenprüfung, Commit, Q3'),
    *[abschnitt('karten/' + k, 2, 'Qualitätscheck', QC) for k in KARTEN],
    abschnitt(T0, 3, '10.1 Block-Themen und Dateien', 'Tabelle der Kartendateien (Dateipfade); Register 10.2 und 10.3 bleiben',
              trenner=False),

    # ---------- 2. Einzelne Zeilen ----------
    {'typ': 'drop_line', 'datei': LANDKARTE, 'zeile': '6. [Qualitätscheck](#6-qualitätscheck)', 'erwartet': 1,
     'grund': 'Inhaltsverzeichnis: Eintrag des entfallenen Teils 6'},
    {'typ': 'drop_line', 'datei': T11, 'zeile': '22. Qualitätscheck', 'erwartet': 1,
     'grund': 'Inhaltsverzeichnis: Eintrag des entfallenen Qualitätschecks'},
    {'typ': 'drop_line', 'datei': T0, 'regex': r'^\*\*Grundlage der Zuordnung:\*\*', 'erwartet': 1,
     'grund': 'Herkunftsvermerk zum Inventar (Methodeninventar, Blockdateien); nur intern'},

    # ---------- 3. Methodenlandkarte ----------
    ersetze_re(LANDKARTE, r'^# M2 – Methodenlandkarte$', '# Methodenlandkarte', 'Projektkürzel M2 im Titel'),
    ersetze_re(LANDKARTE, r'^\*\*Zusatzmodul Methodenhandbuch, Etappe M2\*\* · .*$',
               '**Quelle:** Meyer/Junghans, *Unterrichtsmethoden II – Praxisband*, gedruckte Seitenzahlen.',
               'Kopfzeile: Etappe M2, N7, Stand main, Commit, Prüfquelle, Q3 durch Quellenangabe ersetzt'),
    ersetze(LANDKARTE, ' in `karten/` (z. B. T5-09 = Datei `T5-Arbeitsblaetter-und-Kooperatives-Lernen.md`, Karte 09)',
            ' (z. B. Karte T5-09)', 'Legende: Dateipfad durch Kartennummer ersetzt'),
    ersetze(LANDKARTE, ', geprüft gegen das Buch. Zusammenfassung', '. Zusammenfassung', 'Prüfvermerk'),
    ersetze(LANDKARTE, '`karten/T0-Rahmen.md`', 'Kapitel T0 (Rahmen)', 'Dateipfad durch Kapitelname ersetzt'),
    ersetze(LANDKARTE, 'S. 442 ist eine Leerseite, S. 443 das Titelblatt «Teil IV – Zukunft des Unterrichts»; die Zwölfte',
            'Die Zwölfte', 'Notiz zur Seitenprüfung (Leerseite, Titelblatt); Satzanfang angepasst'),

    # ---------- 4. T0 Rahmen ----------
    ersetze(T0, '**Zusatzmodul Methodenhandbuch, Block T0 (Rahmenkapitel, keine Methodenkarten)**',
            '**Rahmenkapitel, keine Methodenkarten**', 'Projektlabel'),
    ersetze(T0, '(Blöcke T1 bis T11)', '(Kapitel T1 bis T11)', 'Block → Kapitel'),
    ersetze(T0, ' (PDF-Seite minus 2)', '', 'PDF-Hinweis'),
    ersetze(T0, 'wurden als Bild gelesen:', 'sind im Buch zu finden:', 'Arbeitsvermerk Bild gelesen'),
    ersetze(T0, '(Ausklapptafeln auf PDF-Seite 499 und 501, Abbildung auf S. 44)', '(Ausklapptafeln, Abbildung auf S. 44)',
            'PDF-Seitenzahlen der Ausklapptafeln'),
    ersetze(T0, ' Was auf den dichten Landkarten nicht sicher lesbar war, ist im Text vermerkt.', '',
            'Arbeitsvermerk Lesbarkeit'),
    ersetze(T0, 'zu den Methodenblöcken dieses Handbuchs:', 'zu den Kapiteln dieses Handbuchs:', 'Block → Kapitel'),
    ersetze(T0, '| Methodenblock |', '| Kartenteil |', 'Spaltenkopf Methodenblock → Kartenteil'),
    ersetze(T0, 'steht in welchem Block? | 10 (Verweisliste) |', 'steht in welcher Karte? | 10 (Verweisliste) |',
            'Wegweiser-Tabelle: Block → Karte'),
    ersetze(T0, ' Einige sehr klein geschriebene Begriffe der Grafik (etwa «Silentium / A&Ü-Stunden» oder '
                '«Arbeitsgemeinschaften») sind nur unsicher lesbar.', '', 'Arbeitsvermerk Lesbarkeit der Grafik'),
    ersetze(T0, ' (Schreibweise nach Ausklapptafel / `block00c_Landkarte-Nr2.md`)',
            ' (Schreibweise nach Ausklapptafel)', 'Dateiname der Inventardatei'),
    # T0 Abschnitt 10: Rahmen neutral fassen, Tabellen unverändert
    ersetze(T0, '## 10. Verweisliste: Welche Methode steht in welchem Block?',
            '## 10. Verweisliste: Welche Methode steht in welcher Karte?', 'Überschrift ohne Block'),
    ersetze(T0, 'Diese Liste ordnet **alle 348 Einträge der Inventar-Blöcke 1 bis 3** (`block01_L1-2.md`: 112 Einträge, '
                '`block02_L3-4.md`: 104, `block03_L5-6.md`: 132) den Methodenblöcken T1 bis T11 oder diesem Rahmenkapitel zu.',
            'Diese Liste ordnet **alle 348 Einträge der Lektionen 1 bis 6** (Lektion 1 und 2: 112 Einträge, Lektion 3 und 4: 104, '
            'Lektion 5 und 6: 132) den Karten der Kapitel T1 bis T11 oder diesem Rahmenkapitel zu.',
            'Rahmensatz: Inventar-Blöcke und Dateinamen entfernt, gleiche Aussage'),
    ersetze(T0, 'in Block Tn eine ausführliche Methodenkarte (so die Einstufung «ausführlich» in der Blockdatei der Lektionen 7 bis 11).',
            'in Kapitel Tn eine ausführliche Methodenkarte.', 'Legende: Block → Kapitel, Blockdatei entfernt'),
    ersetze(T0, 'steht in Block Tn nur als Kurzeintrag', 'steht in Kapitel Tn nur als Kurzeintrag', 'Legende: Block → Kapitel'),
    ersetze(T0, 'verwandtes Thema in Block Tn.', 'verwandtes Thema in Kapitel Tn.', 'Legende: Block → Kapitel'),
    ersetze(T0, 'steht nur im Inventar. Die Einträge wurden damit nicht gelöscht, sondern bewusst nicht in ein Block-Thema übernommen.',
            'wird in keiner Karte behandelt und steht nur in dieser Liste.',
            'Legende: Inventar → «in dieser Liste», Block-Thema → Kapitel'),
    ersetze(T0, '### 10.2 Umgekehrte Sicht: Was aus den Lektionen 1 bis 6 landet in welchem Block?',
            '### 10.1 Umgekehrte Sicht: Was aus den Lektionen 1 bis 6 landet in welchem Kapitel?',
            'Nummerierung nach Wegfall von 10.1; Block → Kapitel'),
    ersetze(T0, 'in den Blöcken T1 bis T11. Eine Methode kann in mehreren Blöcken vorkommen;',
            'in den Kapiteln T1 bis T11. Eine Methode kann in mehreren Kapiteln vorkommen;', 'Block → Kapitel'),
    ersetze(T0, '### 10.3 Vollständige Zuordnung', '### 10.2 Vollständige Zuordnung', 'Nummerierung nach Wegfall von 10.1'),
    ersetze_re(T0, r'^#### Inventar-Block \d: ', '#### ', 'Zwischenüberschriften ohne «Inventar-Block»', erwartet=3),
    ersetze_re(T0, r'\| Eintrag im Inventar \(block0\d\) \|', '| Eintrag |', 'Tabellenkopf ohne Dateiname', erwartet=3),
    ersetze(T0, 'nur im Inventar', 'nur in dieser Liste', 'Zuordnungsspalte: «Inventar» → «dieser Liste»', erwartet=35),

    # ---------- 5. Karten T1 bis T11 ----------
    ersetze(T1, ' Die Abbildungen auf S. 198 (Familien der Inszenierungstechniken), S. 230 (Reflexionsspirale) und '
                'S. 232 (Neun-Felder-Matrix) wurden am Seitenbild gelesen.', '',
            'Arbeitsvermerk Seitenbild (ganzer Satz)'),
    ersetze(T1, '**T2 Karte 17** und **T7.2**', '**Karte T2-17** und **Karte T7-02**', 'Kartenverweis in einheitlicher Schreibweise'),
    ersetze(T2, '**Zusatzmodul Methodenhandbuch, Ausarbeitung Gruppe T2** · ', '', 'Projektlabel'),
    ersetze(T2, 'Q3 gibt für das Würfeln', 'Das Buch gibt für das Würfeln', 'Kürzel Q3'),
    ersetze(T3, ' gemäss Inventar `block05_L8.md` nach Seitenbild S. 263', '', 'Inventardatei, Seitenbild'),
    ersetze(T3, ' Die Handschrift ist teilweise schwer lesbar, deshalb sind die weiteren Unterpunkte hier nicht wiedergegeben.', '',
            'Arbeitsvermerk Lesbarkeit der Handschrift'),
    ersetze(T3, 'gehört nicht zu diesem Block.', 'gehört nicht zu diesem Kapitel.', 'Block → Kapitel'),
    ersetze(T5, 'gehört nicht zu diesem Block.', 'gehört nicht zu diesem Kapitel.', 'Block → Kapitel'),
    ersetze(T6, '## Übersicht über diesen Block', '## Übersicht über dieses Kapitel', 'Block → Kapitel'),
    ersetze(T6, ', handgezeichnet, visuell gelesen', '', 'Arbeitsvermerk Bild gelesen'),
    ersetze(T6, 'Die Grafik ist handgezeichnet und wurde visuell gelesen; die Schreibweise einzelner Wörter ist deshalb nicht '
                'in jedem Fall ganz sicher. ', '', 'Arbeitsvermerk Bild gelesen'),
    ersetze(T7, '## Worum es in diesem Block geht', '## Worum es in diesem Kapitel geht', 'Block → Kapitel'),
    ersetze(T7, '(keine eigenen Karten in diesem Block)', '(keine eigenen Karten in diesem Kapitel)', 'Block → Kapitel'),
    ersetze(T8, '; PDF-Seite = gedruckte Seite plus 2)', ')', 'PDF-Hinweis'),
    ersetze(T9, 'Sie wurde visuell vom PDF abgelesen und bildet', 'Sie bildet', 'PDF-Hinweis, Arbeitsvermerk Bild gelesen'),
    ersetze(T11, ' sind im Text nicht lesbar und wurden am Seitenbild gelesen; sie sind', ' sind',
            'Arbeitsvermerk Seitenbild'),
    ersetze(T11, '**Umfang dieses Blocks.**', '**Umfang dieses Kapitels.**', 'Block → Kapitel'),
    ersetze(T11, ' (am Seitenbild gelesen, nicht aus dem Text)', '', 'Arbeitsvermerk Seitenbild'),
    ersetze(T11, ' Die Position oben ergibt sich aus der Abbildung (am Seitenbild gelesen).',
            ' Die Position oben ergibt sich aus der Abbildung.', 'Arbeitsvermerk Seitenbild'),
    ersetze(T11, 'In der Abbildung (Seitenbild) liegen', 'In der Abbildung liegen', 'Arbeitsvermerk Seitenbild'),
    ersetze(T11, '; die Angaben zur Abbildung stammen aus dem Seitenbild)', ')', 'Arbeitsvermerk Seitenbild'),
    ersetze(T11, ' Die Abbildungen S. 420 und S. 432 wurden am Seitenbild gelesen.', '', 'Arbeitsvermerk Seitenbild (ganzer Satz)'),
    ersetze(T11, ' (beide am Seitenbild gelesen)', '', 'Arbeitsvermerk Seitenbild'),
    ersetze(T11, ' (am Seitenbild gelesen)', '', 'Arbeitsvermerk Seitenbild', erwartet=4),
    ersetze(T11, 'Hinweis: Die Abbildung S. 447 ist im Text nicht lesbar. S. 447 beginnt mit einem Satzfragment; übernommen ist '
                 'nur die folgende Kernaussage (Akteurskonstellation). ', '',
            'Editorialnotiz zur Lesbarkeit der Vorlage'),
    # ---------- Nachträge nach unabhängiger Prüfung (AP1) ----------
    {'typ': 'drop_line', 'datei': LANDKARTE, 'regex': r'^\*Hinweis zur Seitenangabe:\* Abschnitt 11\.4 endet auf S\. 441\.',
     'erwartet': 1, 'grund': 'Seitenprüfvermerk (ganze Zeile)'},
    ersetze(T1, 'keine eigene Karte, siehe Ende der Datei', 'keine eigene Karte, siehe Ende des Kapitels', 'Dateibezug → Kapitel'),
    ersetze(T3, 'Hilbert Meyer / Junghans', 'Hilbert Meyer / Carola Junghans', 'Vorname der Mitautorin ergänzt (einheitlich mit Landkarte)'),
]

# Muster, die im Ergebnis nicht mehr vorkommen dürfen (Abbruch bei Treffer). Bewusst schärfer
# oder gleich wie die Muster der Messung (werkzeuge/messung.py, INTERNE_MUSTER).
VERBOTEN = [
    ('PDF', r'PDF'),
    ('Repository/GitHub', r'Repository|github|davidbasic'),
    ('Commit', r'\bCommit\b|`main`'),
    ('Branch main', r'\bmain\b'),
    ('Dateiendungen', r'\.(md|js|py|docx)\b'),
    ('Inventar', r'Inventar|\bblock\d'),
    ('Kürzel', r'\bQ3\b|\bN7\b|Etappe M\d|Zusatzmodul'),
    ('Gemini/Prüfbericht', r'Gemini|Gegenprüfung|Prüfbericht'),
    ('Qualitätscheck', r'Qualitätscheck'),
    ('Abgedeckt', r'^\*{0,2}Abgedeckt'),
    ('Prüfvermerke', r'Zusätzlich gelesen|Nicht übernommen|Abgleich mit dem gedruckten|Platzhalter|per Skript|Prüfung erfolgte per'),
    ('Bildlese-Vermerke', r'Seitenbild|visuell gelesen|Bild gelesen|Textlayer'),
    ('Commit-Hash', r'\b(?=[0-9a-f]*\d)[0-9a-f]{7,}\b'),
]

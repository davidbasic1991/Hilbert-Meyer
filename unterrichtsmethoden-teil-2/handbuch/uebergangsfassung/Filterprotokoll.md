# Filterprotokoll Übergangsfassung Methodenhandbuch (Kürzungsprotokoll)

Erzeugt von `werkzeuge/leserfilter.py` mit den Regeln aus `werkzeuge/leserfilter_regeln_methodenhandbuch.py`. Die Arbeitsquellen bleiben unverändert; die gefilterten Kopien liegen in `quellen/`. Zeilennummern beziehen sich auf die Arbeitsquellen.

Regeln: 74 (alle mit erwarteter Trefferzahl; jede Abweichung bricht den Lauf ab). Treffer insgesamt: 115.

## Übersicht je Datei

| Datei | Wörter vorher | Wörter nachher | entfernt | Abschnitte | Zeilen | Ersetzungen |
|---|---|---|---|---|---|---|
| `M2-Methodenlandkarte.md` | 9213 | 8668 | 545 | 1 | 2 | 6 |
| `karten/T0-Rahmen.md` | 23132 | 22492 | 640 | 2 | 1 | 61 |
| `karten/T1-Mikromethodik.md` | 19928 | 19560 | 368 | 1 | 0 | 3 |
| `karten/T2-Einstiegsmethoden.md` | 14006 | 13564 | 442 | 1 | 0 | 2 |
| `karten/T3-Erarbeitung-Sicherung-Ueben.md` | 11220 | 10880 | 340 | 1 | 0 | 4 |
| `karten/T4-Vortrags-und-Gespraechsformen.md` | 12640 | 12263 | 377 | 1 | 0 | 0 |
| `karten/T5-Arbeitsblaetter-und-Kooperatives-Lernen.md` | 11774 | 11342 | 432 | 1 | 0 | 1 |
| `karten/T6-Spielformen-und-Komplexmethoden.md` | 11421 | 11149 | 272 | 1 | 0 | 3 |
| `karten/T7-Feedback-und-Reflexion.md` | 7181 | 6865 | 316 | 1 | 0 | 2 |
| `karten/T8-Plenumsunterricht.md` | 9382 | 9150 | 232 | 1 | 0 | 1 |
| `karten/T9-Gruppenunterricht-und-hybrider-Mix.md` | 10659 | 10472 | 187 | 1 | 0 | 1 |
| `karten/T10-Tandem-und-Einzelarbeit.md` | 8723 | 8372 | 351 | 1 | 0 | 0 |
| `karten/T11-Makromethodik.md` | 22152 | 21730 | 422 | 1 | 1 | 13 |
| **Summe** | 171431 | 166507 | 4924 | 14 | 4 | 97 |

Wörter werden als durch Leerraum getrennte Einheiten gezählt (`split()`); Ersetzungen können die Zahl leicht verändern.

## Einzelheiten je Datei

### `M2-Methodenlandkarte.md`

- **Abschnitt entfernt** (Regel 1, 1 Treffer, Wörter -477): Teil 6 der Landkarte: Qualitätscheck, Gegenprüfung, Commit, Q3
  - Abschnitt «## 6. Qualitätscheck», Zeilen 466 bis 492 (477 Wörter)
- **Zeile entfernt** (Regel 15, 1 Treffer, Wörter -2): Inhaltsverzeichnis: Eintrag des entfallenen Teils 6
  - Zeile 14: «6. [Qualitätscheck](#6-qualitätscheck)» (2 Wörter)
- **Ersetzung** (Regel 18, 1 Treffer, Wörter -2): Projektkürzel M2 im Titel
  - «^# M2 – Methodenlandkarte$» → «# Methodenlandkarte»: 1× in Zeile 1
- **Ersetzung** (Regel 19, 1 Treffer, Wörter -17): Kopfzeile: Etappe M2, N7, Stand main, Commit, Prüfquelle, Q3 durch Quellenangabe ersetzt
  - «^\*\*Zusatzmodul Methodenhandbuch, Etappe M2\*\* · .*$» → «**Quelle:** Meyer/Junghans, *Unterrichtsmethoden II – Praxisband*, gedruckte Seitenzahlen.»: 1× in Zeile 3
- **Ersetzung** (Regel 20, 1 Treffer, Wörter -6): Legende: Dateipfad durch Kartennummer ersetzt
  - « in `karten/` (z. B. T5-09 = Datei `T5-Arbeitsblaetter-und-Kooperatives-Lernen.md`, Karte…» → « (z. B. Karte T5-09)»: 1× in Zeile 18
- **Ersetzung** (Regel 21, 1 Treffer, Wörter -4): Prüfvermerk
  - «, geprüft gegen das Buch. Zusammenfassung» → «. Zusammenfassung»: 1× in Zeile 378
- **Ersetzung** (Regel 22, 1 Treffer, Wörter +2): Dateipfad durch Kapitelname ersetzt
  - «`karten/T0-Rahmen.md`» → «Kapitel T0 (Rahmen)»: 1× in Zeile 378
- **Ersetzung** (Regel 23, 1 Treffer, Wörter -15): Notiz zur Seitenprüfung (Leerseite, Titelblatt); Satzanfang angepasst
  - «S. 442 ist eine Leerseite, S. 443 das Titelblatt «Teil IV – Zukunft des Unterrichts»; die…» → «Die Zwölfte»: 1× in Zeile 435
- **Zeile entfernt** (Regel 72, 1 Treffer, Wörter -24): Seitenprüfvermerk (ganze Zeile)
  - Zeile 435: «*Hinweis zur Seitenangabe:* Abschnitt 11.4 endet auf S. 441. Die Zwölfte Lektion beginnt auf S. 444. Weitere …» (24 Wörter)

### `karten/T0-Rahmen.md`

- **Abschnitt entfernt** (Regel 2, 1 Treffer, Wörter -457): Qualitätscheck: Prüfvermerke, Abgedeckt/Nicht abgedeckt, Abgleich, Rückfragen
  - Abschnitt «## Qualitätscheck», Zeilen 1095 bis 1118 (457 Wörter)
- **Abschnitt entfernt** (Regel 14, 1 Treffer, Wörter -114): Tabelle der Kartendateien (Dateipfade); Register 10.2 und 10.3 bleiben
  - Abschnitt «### 10.1 Block-Themen und Dateien», Zeilen 624 bis 640 (114 Wörter)
- **Zeile entfernt** (Regel 17, 1 Treffer, Wörter -39): Herkunftsvermerk zum Inventar (Methodeninventar, Blockdateien); nur intern
  - Zeile 622: «**Grundlage der Zuordnung:** die Aufteilung der Ausarbeitung auf die Blöcke T1 bis T11 in Abschnitt 6 des Met…» (39 Wörter)
- **Ersetzung** (Regel 24, 1 Treffer, Wörter -4): Projektlabel
  - «**Zusatzmodul Methodenhandbuch, Block T0 (Rahmenkapitel, keine Methodenkarten)**» → «**Rahmenkapitel, keine Methodenkarten**»: 1× in Zeile 3
- **Ersetzung** (Regel 25, 1 Treffer, Wörter +0): Block → Kapitel
  - «(Blöcke T1 bis T11)» → «(Kapitel T1 bis T11)»: 1× in Zeile 8
- **Ersetzung** (Regel 26, 1 Treffer, Wörter -3): PDF-Hinweis
  - « (PDF-Seite minus 2)» → «» (entfällt): 1× in Zeile 10
- **Ersetzung** (Regel 27, 1 Treffer, Wörter +1): Arbeitsvermerk Bild gelesen
  - «wurden als Bild gelesen:» → «sind im Buch zu finden:»: 1× in Zeile 11
- **Ersetzung** (Regel 28, 1 Treffer, Wörter -5): PDF-Seitenzahlen der Ausklapptafeln
  - «(Ausklapptafeln auf PDF-Seite 499 und 501, Abbildung auf S. 44)» → «(Ausklapptafeln, Abbildung auf S. 44)»: 1× in Zeile 11
- **Ersetzung** (Regel 29, 1 Treffer, Wörter -13): Arbeitsvermerk Lesbarkeit
  - « Was auf den dichten Landkarten nicht sicher lesbar war, ist im Text vermerkt.» → «» (entfällt): 1× in Zeile 11
- **Ersetzung** (Regel 30, 1 Treffer, Wörter +0): Block → Kapitel
  - «zu den Methodenblöcken dieses Handbuchs:» → «zu den Kapiteln dieses Handbuchs:»: 1× in Zeile 17
- **Ersetzung** (Regel 31, 1 Treffer, Wörter +0): Spaltenkopf Methodenblock → Kartenteil
  - «\| Methodenblock \|» → «\| Kartenteil \|»: 1× in Zeile 19
- **Ersetzung** (Regel 32, 1 Treffer, Wörter +0): Wegweiser-Tabelle: Block → Karte
  - «steht in welchem Block? \| 10 (Verweisliste) \|» → «steht in welcher Karte? \| 10 (Verweisliste) \|»: 1× in Zeile 43
- **Ersetzung** (Regel 33, 1 Treffer, Wörter -17): Arbeitsvermerk Lesbarkeit der Grafik
  - « Einige sehr klein geschriebene Begriffe der Grafik (etwa «Silentium / A&Ü-Stunden» oder …» → «» (entfällt): 1× in Zeile 130
- **Ersetzung** (Regel 34, 1 Treffer, Wörter -2): Dateiname der Inventardatei
  - « (Schreibweise nach Ausklapptafel / `block00c_Landkarte-Nr2.md`)» → « (Schreibweise nach Ausklapptafel)»: 1× in Zeile 268
- **Ersetzung** (Regel 35, 1 Treffer, Wörter +0): Überschrift ohne Block
  - «## 10. Verweisliste: Welche Methode steht in welchem Block?» → «## 10. Verweisliste: Welche Methode steht in welcher Karte?»: 1× in Zeile 611
- **Ersetzung** (Regel 36, 1 Treffer, Wörter +11): Rahmensatz: Inventar-Blöcke und Dateinamen entfernt, gleiche Aussage
  - «Diese Liste ordnet **alle 348 Einträge der Inventar-Blöcke 1 bis 3** (`block01_L1-2.md`: …» → «Diese Liste ordnet **alle 348 Einträge der Lektionen 1 bis 6** (Lektion 1 und 2: 112 Eint…»: 1× in Zeile 613
- **Ersetzung** (Regel 37, 1 Treffer, Wörter -12): Legende: Block → Kapitel, Blockdatei entfernt
  - «in Block Tn eine ausführliche Methodenkarte (so die Einstufung «ausführlich» in der Block…» → «in Kapitel Tn eine ausführliche Methodenkarte.»: 1× in Zeile 617
- **Ersetzung** (Regel 38, 1 Treffer, Wörter +0): Legende: Block → Kapitel
  - «steht in Block Tn nur als Kurzeintrag» → «steht in Kapitel Tn nur als Kurzeintrag»: 1× in Zeile 618
- **Ersetzung** (Regel 39, 1 Treffer, Wörter +0): Legende: Block → Kapitel
  - «verwandtes Thema in Block Tn.» → «verwandtes Thema in Kapitel Tn.»: 1× in Zeile 619
- **Ersetzung** (Regel 40, 1 Treffer, Wörter -6): Legende: Inventar → «in dieser Liste», Block-Thema → Kapitel
  - «steht nur im Inventar. Die Einträge wurden damit nicht gelöscht, sondern bewusst nicht in…» → «wird in keiner Karte behandelt und steht nur in dieser Liste.»: 1× in Zeile 620
- **Ersetzung** (Regel 41, 1 Treffer, Wörter +0): Nummerierung nach Wegfall von 10.1; Block → Kapitel
  - «### 10.2 Umgekehrte Sicht: Was aus den Lektionen 1 bis 6 landet in welchem Block?» → «### 10.1 Umgekehrte Sicht: Was aus den Lektionen 1 bis 6 landet in welchem Kapitel?»: 1× in Zeile 641
- **Ersetzung** (Regel 42, 1 Treffer, Wörter +0): Block → Kapitel
  - «in den Blöcken T1 bis T11. Eine Methode kann in mehreren Blöcken vorkommen;» → «in den Kapiteln T1 bis T11. Eine Methode kann in mehreren Kapiteln vorkommen;»: 1× in Zeile 643
- **Ersetzung** (Regel 43, 1 Treffer, Wörter +0): Nummerierung nach Wegfall von 10.1
  - «### 10.3 Vollständige Zuordnung» → «### 10.2 Vollständige Zuordnung»: 1× in Zeile 688
- **Ersetzung** (Regel 44, 3 Treffer, Wörter -6): Zwischenüberschriften ohne «Inventar-Block»
  - «^#### Inventar-Block \d: » → «#### »: 3× in Zeile 690, 807, 916
- **Ersetzung** (Regel 45, 3 Treffer, Wörter -9): Tabellenkopf ohne Dateiname
  - «\\| Eintrag im Inventar \(block0\d\) \\|» → «\| Eintrag \|»: 3× in Zeile 692, 809, 918
- **Ersetzung** (Regel 46, 35 Treffer, Wörter +35): Zuordnungsspalte: «Inventar» → «dieser Liste»
  - «nur im Inventar» → «nur in dieser Liste»: 35× in Zeile 775, 780, 781, 788, 789, 790, 791, 792, 793, 794, 795, 796, 797, 798, 799, 800, 801, 802, 803, 804, 805, 811, 812, 813, 814, 815, 816, 817, 818, 843, 844, 845, 847, 851, 852

### `karten/T1-Mikromethodik.md`

- **Abschnitt entfernt** (Regel 3, 1 Treffer, Wörter -349): Qualitätscheck: Prüfvermerke, Abgedeckt/Nicht abgedeckt, Abgleich, Rückfragen
  - Abschnitt «## Qualitätscheck», Zeilen 1082 bis 1099 (349 Wörter)
- **Ersetzung** (Regel 47, 1 Treffer, Wörter -19): Arbeitsvermerk Seitenbild (ganzer Satz)
  - « Die Abbildungen auf S. 198 (Familien der Inszenierungstechniken), S. 230 (Reflexionsspir…» → «» (entfällt): 1× in Zeile 7
- **Ersetzung** (Regel 48, 1 Treffer, Wörter +0): Kartenverweis in einheitlicher Schreibweise
  - «**T2 Karte 17** und **T7.2**» → «**Karte T2-17** und **Karte T7-02**»: 1× in Zeile 800
- **Ersetzung** (Regel 73, 1 Treffer, Wörter +0): Dateibezug → Kapitel
  - «keine eigene Karte, siehe Ende der Datei» → «keine eigene Karte, siehe Ende des Kapitels»: 1× in Zeile 66

### `karten/T2-Einstiegsmethoden.md`

- **Abschnitt entfernt** (Regel 4, 1 Treffer, Wörter -437): Qualitätscheck: Prüfvermerke, Abgedeckt/Nicht abgedeckt, Abgleich, Rückfragen
  - Abschnitt «## Qualitätscheck», Zeilen 834 bis 856 (437 Wörter)
- **Ersetzung** (Regel 49, 1 Treffer, Wörter -6): Projektlabel
  - «**Zusatzmodul Methodenhandbuch, Ausarbeitung Gruppe T2** · » → «» (entfällt): 1× in Zeile 3
- **Ersetzung** (Regel 50, 1 Treffer, Wörter +1): Kürzel Q3
  - «Q3 gibt für das Würfeln» → «Das Buch gibt für das Würfeln»: 1× in Zeile 331

### `karten/T3-Erarbeitung-Sicherung-Ueben.md`

- **Abschnitt entfernt** (Regel 5, 1 Treffer, Wörter -320): Qualitätscheck: Prüfvermerke, Abgedeckt/Nicht abgedeckt, Abgleich, Rückfragen
  - Abschnitt «## Qualitätscheck», Zeilen 843 bis 859 (320 Wörter)
- **Ersetzung** (Regel 51, 1 Treffer, Wörter -7): Inventardatei, Seitenbild
  - « gemäss Inventar `block05_L8.md` nach Seitenbild S. 263» → «» (entfällt): 1× in Zeile 46
- **Ersetzung** (Regel 52, 1 Treffer, Wörter -14): Arbeitsvermerk Lesbarkeit der Handschrift
  - « Die Handschrift ist teilweise schwer lesbar, deshalb sind die weiteren Unterpunkte hier …» → «» (entfällt): 1× in Zeile 99
- **Ersetzung** (Regel 53, 1 Treffer, Wörter +0): Block → Kapitel
  - «gehört nicht zu diesem Block.» → «gehört nicht zu diesem Kapitel.»: 1× in Zeile 830
- **Ersetzung** (Regel 74, 1 Treffer, Wörter +1): Vorname der Mitautorin ergänzt (einheitlich mit Landkarte)
  - «Hilbert Meyer / Junghans» → «Hilbert Meyer / Carola Junghans»: 1× in Zeile 3

### `karten/T4-Vortrags-und-Gespraechsformen.md`

- **Abschnitt entfernt** (Regel 6, 1 Treffer, Wörter -377): Qualitätscheck: Prüfvermerke, Abgedeckt/Nicht abgedeckt, Abgleich, Rückfragen
  - Abschnitt «## Qualitätscheck», Zeilen 704 bis 725 (377 Wörter)

### `karten/T5-Arbeitsblaetter-und-Kooperatives-Lernen.md`

- **Abschnitt entfernt** (Regel 7, 1 Treffer, Wörter -432): Qualitätscheck: Prüfvermerke, Abgedeckt/Nicht abgedeckt, Abgleich, Rückfragen
  - Abschnitt «## Qualitätscheck», Zeilen 670 bis 694 (432 Wörter)
- **Ersetzung** (Regel 54, 1 Treffer, Wörter +0): Block → Kapitel
  - «gehört nicht zu diesem Block.» → «gehört nicht zu diesem Kapitel.»: 1× in Zeile 10

### `karten/T6-Spielformen-und-Komplexmethoden.md`

- **Abschnitt entfernt** (Regel 8, 1 Treffer, Wörter -249): Qualitätscheck: Prüfvermerke, Abgedeckt/Nicht abgedeckt, Abgleich, Rückfragen
  - Abschnitt «## Qualitätscheck», Zeilen 668 bis 688 (249 Wörter)
- **Ersetzung** (Regel 55, 1 Treffer, Wörter +0): Block → Kapitel
  - «## Übersicht über diesen Block» → «## Übersicht über dieses Kapitel»: 1× in Zeile 5
- **Ersetzung** (Regel 56, 1 Treffer, Wörter -3): Arbeitsvermerk Bild gelesen
  - «, handgezeichnet, visuell gelesen» → «» (entfällt): 1× in Zeile 512
- **Ersetzung** (Regel 57, 1 Treffer, Wörter -20): Arbeitsvermerk Bild gelesen
  - «Die Grafik ist handgezeichnet und wurde visuell gelesen; die Schreibweise einzelner Wörte…» → «» (entfällt): 1× in Zeile 638

### `karten/T7-Feedback-und-Reflexion.md`

- **Abschnitt entfernt** (Regel 9, 1 Treffer, Wörter -316): Qualitätscheck: Prüfvermerke, Abgedeckt/Nicht abgedeckt, Abgleich, Rückfragen
  - Abschnitt «## Qualitätscheck», Zeilen 532 bis 550 (316 Wörter)
- **Ersetzung** (Regel 58, 1 Treffer, Wörter +0): Block → Kapitel
  - «## Worum es in diesem Block geht» → «## Worum es in diesem Kapitel geht»: 1× in Zeile 5
- **Ersetzung** (Regel 59, 1 Treffer, Wörter +0): Block → Kapitel
  - «(keine eigenen Karten in diesem Block)» → «(keine eigenen Karten in diesem Kapitel)»: 1× in Zeile 26

### `karten/T8-Plenumsunterricht.md`

- **Abschnitt entfernt** (Regel 10, 1 Treffer, Wörter -226): Qualitätscheck: Prüfvermerke, Abgedeckt/Nicht abgedeckt, Abgleich, Rückfragen
  - Abschnitt «## Qualitätscheck», Zeilen 597 bis 615 (226 Wörter)
- **Ersetzung** (Regel 60, 1 Treffer, Wörter -6): PDF-Hinweis
  - «; PDF-Seite = gedruckte Seite plus 2)» → «)»: 1× in Zeile 3

### `karten/T9-Gruppenunterricht-und-hybrider-Mix.md`

- **Abschnitt entfernt** (Regel 11, 1 Treffer, Wörter -181): Qualitätscheck: Prüfvermerke, Abgedeckt/Nicht abgedeckt, Abgleich, Rückfragen
  - Abschnitt «## Qualitätscheck», Zeilen 558 bis 571 (181 Wörter)
- **Ersetzung** (Regel 61, 1 Treffer, Wörter -6): PDF-Hinweis, Arbeitsvermerk Bild gelesen
  - «Sie wurde visuell vom PDF abgelesen und bildet» → «Sie bildet»: 1× in Zeile 8

### `karten/T10-Tandem-und-Einzelarbeit.md`

- **Abschnitt entfernt** (Regel 12, 1 Treffer, Wörter -351): Qualitätscheck: Prüfvermerke, Abgedeckt/Nicht abgedeckt, Abgleich, Rückfragen
  - Abschnitt «## Qualitätscheck», Zeilen 415 bis 437 (351 Wörter)

### `karten/T11-Makromethodik.md`

- **Abschnitt entfernt** (Regel 13, 1 Treffer, Wörter -340): Qualitätscheck: Prüfvermerke, Abgedeckt/Nicht abgedeckt, Abgleich, Rückfragen
  - Abschnitt «## Qualitätscheck», Zeilen 1209 bis 1226 (340 Wörter)
- **Zeile entfernt** (Regel 16, 1 Treffer, Wörter -2): Inhaltsverzeichnis: Eintrag des entfallenen Qualitätschecks
  - Zeile 34: «22. Qualitätscheck» (2 Wörter)
- **Ersetzung** (Regel 62, 1 Treffer, Wörter -11): Arbeitsvermerk Seitenbild
  - « sind im Text nicht lesbar und wurden am Seitenbild gelesen; sie sind» → « sind»: 1× in Zeile 3
- **Ersetzung** (Regel 63, 1 Treffer, Wörter +0): Block → Kapitel
  - «**Umfang dieses Blocks.**» → «**Umfang dieses Kapitels.**»: 1× in Zeile 5
- **Ersetzung** (Regel 64, 1 Treffer, Wörter -7): Arbeitsvermerk Seitenbild
  - « (am Seitenbild gelesen, nicht aus dem Text)» → «» (entfällt): 1× in Zeile 112
- **Ersetzung** (Regel 65, 1 Treffer, Wörter -3): Arbeitsvermerk Seitenbild
  - « Die Position oben ergibt sich aus der Abbildung (am Seitenbild gelesen).» → « Die Position oben ergibt sich aus der Abbildung.»: 1× in Zeile 134
- **Ersetzung** (Regel 66, 1 Treffer, Wörter -1): Arbeitsvermerk Seitenbild
  - «In der Abbildung (Seitenbild) liegen» → «In der Abbildung liegen»: 1× in Zeile 246
- **Ersetzung** (Regel 67, 1 Treffer, Wörter -8): Arbeitsvermerk Seitenbild
  - «; die Angaben zur Abbildung stammen aus dem Seitenbild)» → «)»: 1× in Zeile 540
- **Ersetzung** (Regel 68, 1 Treffer, Wörter -11): Arbeitsvermerk Seitenbild (ganzer Satz)
  - « Die Abbildungen S. 420 und S. 432 wurden am Seitenbild gelesen.» → «» (entfällt): 1× in Zeile 606
- **Ersetzung** (Regel 69, 1 Treffer, Wörter -4): Arbeitsvermerk Seitenbild
  - « (beide am Seitenbild gelesen)» → «» (entfällt): 1× in Zeile 687
- **Ersetzung** (Regel 70, 4 Treffer, Wörter -12): Arbeitsvermerk Seitenbild
  - « (am Seitenbild gelesen)» → «» (entfällt): 4× in Zeile 706, 795, 866, 956
- **Ersetzung** (Regel 71, 1 Treffer, Wörter -23): Editorialnotiz zur Lesbarkeit der Vorlage
  - «Hinweis: Die Abbildung S. 447 ist im Text nicht lesbar. S. 447 beginnt mit einem Satzfrag…» → «» (entfällt): 1× in Zeile 1033

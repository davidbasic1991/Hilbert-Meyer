# Prüfbericht: Praxisfassung T3, 15. Dezember 2026

Prüfling: `praxisfassung/T3-Erarbeitung-Sicherung-Ueben.md` (Zeilen als P).
Beleg: `karten/T3-Erarbeitung-Sicherung-Ueben.md` (Zeilen als A), `M2-Methodenlandkarte.md` Teil 1 (Zeilen 78–85) und `praxisfassung/_register-T3.md`.
Vollständig gelesen: Einführung, «Auf einen Blick», alle 8 ausführlichen Karten (T3-01 bis T3-08), alle 18 Kurzkarten (T3-09 bis T3-26), Register. Zusätzlich liefen Greps (Buch, Seitenangaben, ß, Lektion, siehe, Abbildung) und ein Wortzähler für die Kurzkarten.

## Kurzurteil: freigabefähig mit Korrekturen

- Kritisch ist nichts. Alle Ablaufschritte, Zeiten (20 Min.; 20 + 10 Min.; 15–25; 10–15; 15–20; nach 15 Min.), Gruppengrössen (vier, drei/fünf/sechs Felder, fünf Stühle, vier bis sechs Tische), Zahlen (13 Uhr, 4–6 Hauptäste, d = 0,61, d = 0,71, 100 Siebdrucke, Rutter 1980) und die Klassenstufen sind vorhanden und stimmen.
- Befunde gesamt: 0 kritisch, 8 mittel, 33 gering (siehe Tabellen).
- Die mittleren Befunde sind: ein erfundener Folgesatz (T3-06), eine erfundene Begründung (T3-08), ein inhaltsleerer So-what-Satz (T3-02), eine Empfehlung als Beschreibung (T3-17), ein fehlender Akteur (T3-23), eine unvollständige und sachlich falsch zählende Einführung, eine unvollständige Verweisliste in T3-09 und uneinheitliche Kartennummern im Register.
- Keine Treffer für «das Buch»/«laut Buch», `(S. ` ausserhalb von Forschung und Fundstelle, ß, PDF, Lektion, Textzusammenhang, Interna. Die beiden «Buch»-Treffer (P440, P510) meinen einen Gegenstand (gebundenes Buch, Vorlesebuch) und sind zulässig.
- Das Kurzprofil stimmt in allen 8 Karten und in «Auf einen Blick» mit M2 überein, ohne Seitenangaben.

## Messwerte (pruefe_praxis.py)

Aufruf: `python3 handbuch/werkzeuge/pruefe_praxis.py praxisfassung/T3-Erarbeitung-Sicherung-Ueben.md --arbeit karten/T3-Erarbeitung-Sicherung-Ueben.md --buch "../9783589168446 (reduced).pdf"`. Das Skript prüft nur die 8 «## T3-xx»-Karten, nicht Einführung und Kurzkarten.

| Test | Prüfpunkt | Ziel | Ist | Urteil |
|---|---|---|---|---|
| T1 | Interne Vermerke | 0 | 0 | ok |
| T2 | Seitenangaben im Kartentext | 0 | 0 | ok |
| T3 | «das Buch»/«Meyer/Junghans» im Kartentext | 0 | 0 | ok |
| T4 | Anteil Wörter in Quellenklammern | ≤ 1 % | 0,1 % (4 Wörter) | ok |
| T5 | Fundstelle genau eine, einheitliches Format | 1 je Karte | 8/8 | ok |
| T6 | Kartenvorlage | 100 % | 8/8 | ok |
| T7 | Satzlänge | Ø ≤ 16; > 25 Wörter ≤ 10 % | Ø 11,0; 0,0 % (0 von 299) | ok |
| T8 | Wörtliche Zitate | ≤ 1 je Karte, < 15 Wörter | 8/8 ok | ok |
| T9 | Zahlenabgleich | 0 fehlende | 1 fehlend von 44 | Meldung gesichtet, Fehlalarm |
| T11 | Abstand zum Buchtext (8-Gramme) | 0 | 0 | ok |
| W | Umfang je Karte | ≤ 750 | max. 649 (T3-02), Ø 511 | ok |
| ß / GF | ß, Guillemets | 0 | 0 / 0 | ok |

Wörter je Karte laut Skript: T3-01 437, T3-02 649, T3-03 503, T3-04 457, T3-05 623, T3-06 426, T3-07 441, T3-08 559. Einführung 241 Wörter (≤ 350, ok).

**T9-Meldung (T3-05):** gemeldet wird die «Zahl» 279 aus A247 («…auf die Ergebnisse der anderen und auf die eigenen, S. 277, 279»). Das ist eine Seitenzahl, kein Inhalt. Fehlalarm, nichts zu tun. Kein Wort der Praxiskarte fehlt dadurch.

**Kurzkarten (Handzählung, nicht vom Skript erfasst):**

| Karte | Wörter (ohne Fundstelle) | Sätze (Text vor Liste) | Soll |
|---|---|---|---|
| T3-09 | 85 | 7 | 3–5 |
| T3-10 | 39 | 4 | ok |
| T3-11 | 137 | 4 + 4 Listenpunkte | ok (Listenkarte) |
| T3-12 | 127 | 4 + 5 Listenpunkte | ok |
| T3-13 | 166 | 5 + 7 Listenpunkte | ~150, leicht darüber |
| T3-14 | 110 | 7 | 3–5 |
| T3-15 | 114 | 7 | 3–5 |
| T3-16 | 62 | 6 | 3–5 |
| T3-17 | 102 | 7 | 3–5 |
| T3-18 | 86 | 6 | 3–5 |
| T3-19 | 84 | 6 | 3–5 |
| T3-20 | 78 | 6 | 3–5 |
| T3-21 | 71 | 5 | ok |
| T3-22 | 66 | 5 | ok |
| T3-23 | 110 | 7 | 3–5 |
| T3-24 | 82 | 4 + 5 Listenpunkte | ok |
| T3-25 | 103 | 2 + 4 Listenpunkte + 1 | ok |
| T3-26 | 220 | 3 + 7 Listenpunkte + 1 | ~150, deutlich darüber |

Alle Fundstellen der Kurzkarten sind im richtigen Format. Kein Satz über 25 Wörter in Stichprobe.

## Befundtabelle

Schwere: M = mittel, G = gering. Alle Soll-Spalten sind als Anweisung formuliert. «Streichen» heisst: genau den zitierten Teil streichen, Rest unverändert.

### A) T10 Nichts erfunden / Verfälschung

| Nr. | Schwere | Karte / Abschnitt | Ist (Praxis) | Soll | Beleg (Arbeitsfassung) |
|---|---|---|---|---|---|
| 1 | M | T3-06 Darauf achten, «Kategorien vor der Stunde vorbereiten» (P289) | «Ohne vorbereitete Karten fehlt den Gruppen der Ausgangspunkt. Es bietet sich an, die Kategorien vorher festzuhalten.» | Ersten Satz streichen (erfundene Folge). Neu: «Die zentralen Kategorien müssen vor der Stunde auf Karteikarten oder Flipchart-Bögen vorbereitet sein.» Hinweis «bietet sich an» durch «müssen» ersetzen, weil die Quelle es als Bedingung führt. | A327: «Die zentralen Kategorien müssen vor der Stunde vorbereitet sein … (aus dem Ablaufschema abgeleitet, S. 280)». Keine Folge genannt. A853: Stolpersteine bei T3-06 «im Buch nicht ausgeführt». |
| 2 | M | T3-06 Darauf achten, «Eine Fläche pro Ecke einplanen» (P290) | «…damit jede Gruppe ihre Beziehungen sichtbar machen kann.» | «damit …»-Halbsatz streichen. Neu: «Jede Ecke braucht eine Wandfläche oder ein Flipchart.» | A327: «für jede Ecke braucht es eine Wandfläche oder ein Flipchart (aus dem Ablaufschema abgeleitet)». Zweck steht nicht dort. |
| 3 | M | T3-08 Darauf achten, «Nicht zu häufig einsetzen» (P378) | «Die Methode nutzt sich bei häufigem Gebrauch ab und sollte sparsam eingesetzt werden.» | «nutzt sich bei häufigem Gebrauch ab und» streichen. Neu: «Die Methode sollte nicht zu häufig eingesetzt werden.» | A395, A427: «sollte nicht zu häufig genutzt werden»; «Das Buch warnt, die Methode nicht zu häufig zu nutzen». Kein Abnutzungsgrund. |
| 4 | M | T3-02 Was die Forschung sagt, So-what (P113) | «Für den Unterricht heisst das: Die Methode gilt als gut belegt.» | Satz folgt nicht aus d = 0,61, er wiederholt den Satz davor. Streichen. Wenn der Abschnitt einen So-what-Satz braucht: «Für den Unterricht heisst das: Die Methode lässt sich in der Erarbeitung und, bei vorhandenem Vorwissen, im Einstieg mit gutem Gewissen einsetzen.» Nein, das ist nicht belegt. Darum nur streichen. | A136: «gut erforscht, ihre hohe Lernwirksamkeit sei nachgewiesen … d = 0,61». Ein Rang oder Vergleichswert fehlt, ein Schluss für den Unterricht lässt sich nicht ableiten. |
| 5 | M | T3-17 (P472) | «Berufseinsteigende orientieren sich zunächst an der Hausaufgabenpraxis der Schule und entwickeln schrittweise ein eigenes Konzept.» | Empfehlung statt Beschreibung: «Berufseinsteigende sollen sich zunächst an der Hausaufgabenpraxis der Schule orientieren und schrittweise ein eigenes Konzept entwickeln.» | A660: «Berufseinsteigende sollen sich zunächst an der Hausaufgabenpraxis der Schule orientieren …» |
| 6 | M | T3-23 (P510) | «Sinnvoll nutzen lassen sich die Stunden vor allem, wenn kein Vorschlag zur Fortsetzung der Facharbeit vorliegt.» | Akteur und Zweck ergänzen: «Die Stunden sinnvoll nutzen, besonders wenn von der abwesenden Lehrperson kein Vorschlag zur Fortsetzung der Facharbeit vorliegt.» Sonst unklar, wessen Vorschlag fehlt, und «vor allem» verschiebt den Sinn («besonders»). | A757: «besonders wenn von der abwesenden Lehrperson kein Vorschlag zur Fortsetzung der Facharbeit vorliegt» |
| 7 | G | T3-01 Beispiel (P70) | «Auf dem Bild sind etwa sieben Hauptäste zu zählen. Das Schema sieht vier bis höchstens sechs vor.» | Verdeckter Abbildungsbezug (Lehre 3). Neu: «Die Beispiel-Mindmap hat etwa sieben Hauptäste, das Schema sieht vier bis höchstens sechs vor.» | A99: «Beim Zählen auf dem Bild ergeben sich etwa sieben Hauptäste, das Schema nennt vier bis höchstens sechs» |
| 8 | G | T3-02 Beispiel (P116) | «Die Beispielgrafik beginnt mit der Verbrennung …» | «Die Beispielgrafik» durch «Eine Beispiel-Conceptmap beginnt …» ersetzen. Lesende kennen die Grafik nicht. | A147: «Die Beispielabbildung (nach Brumsack 2014, S. 93) beginnt oben mit …» |
| 9 | G | T3-02 Worum (P79) | «Sie knüpft daran an, dass das Gehirn so gut wie nie linear denkt: …» | «Sie» ist unklar (Conceptmap oder Methode) und «knüpft daran an» ist eine Beziehung, die die Quelle nicht herstellt. Neu: «Das Gehirn denkt so gut wie nie linear, sondern vernetzt, und bevorzugt Bilder statt langer Sätze.» (ohne Bezugssatz). | A109: «Das Buch betont, dass unser Gehirn so gut wie nie linear, sondern fast immer vernetzt und lieber in Bildern als in langen Sätzen denkt» |
| 10 | G | T3-02 Darauf achten (P103) | «**Beziehungen selbst herstellen lassen:** Die Lernenden dürfen eigene Begriffe ergänzen und Begriffe weglassen.» | Stichwort passt nicht zum Satz. Neu: Stichwort «**Eigene Begriffe zulassen:**» und den Satz beibehalten. Alternativ zwei Sätze: «Die Lernenden stellen die Beziehungen selbst her. Eigene Begriffe ergänzen und Begriffe weglassen ist erlaubt.» | A135: «Sie stellen die Beziehungen … selbst her; eigene Begriffe zu ergänzen oder Begriffe wegzulassen ist ausdrücklich erlaubt» |
| 11 | G | T3-02 Zum Weiterlesen (P118) | «Zum Weiterlesen: Brumsack (2014).» | Brumsack ist in der Quelle die Abbildungsquelle, keine Leseempfehlung für Conceptmapping. Zeile streichen. (Bei T3-17 ist Brumsack dagegen ausdrücklich Leseempfehlung.) | A147: «Beispielabbildung (nach Brumsack 2014, S. 93)» |
| 12 | G | T3-04 Darauf achten, «Ohne Wiederholung mit Lücken rechnen» (P191) | «…eignen sich die Lernenden vermutlich nur die selbst erarbeiteten Ergebnisse wirklich an.» | «vermutlich» ist eine Abschwächung. Neu: «Fehlt die Zeit dafür, muss die Lehrperson damit rechnen, dass sich die Lernenden nur die selbst erarbeiteten Ergebnisse wirklich aneignen.» | A230: «muss die Lehrperson damit rechnen, dass nur die selbst erarbeiteten Ergebnisse wirklich angeeignet werden» |
| 13 | G | T3-05 Darauf achten, «Schwachstellen nicht bloss korrigieren» (P241) | «…lassen sich dezent in Reflexionsaufträge für alle umformulieren…» | In A284 steht «sollen … umformuliert werden», in A265 «kann sie». Beide Fassungen sind vorhanden. Neu: «Inhaltliche Schwächen eines Posters sollen nicht nur korrigiert, sondern dezent in Reflexionsaufträge für alle umformuliert werden …» | A284, A265 |
| 14 | G | T3-05 Material (P235) | «Bei grösseren Lerngruppen hilft eine Variante (siehe unten).» | «hilft» ist neu, «siehe unten» ist ein Binnenverweis ohne Karte. Neu: «Für grössere Lerngruppen gibt es eine Variante (→ Abschnitt «Varianten und Kombinationen»).» oder streichen, da die Variante dort steht. | A272: «Bei grösseren Lerngruppen gibt es eine Variante» |
| 15 | G | T3-06 Wann passt es? (P268–269) | «Zusätzlich kann sie eine Verständigung darüber einleiten, was verstanden wurde. Das ist eine Form von Metaunterricht … Sie schliesst als zweiter Schritt an das Präsentieren der Arbeitsergebnisse an.» | (a) «sie» hat im Aufzählungspunkt kein Bezugswort: «Die Methode kann zusätzlich …». (b) «Das ist eine Form von Metaunterricht» zu «Dazu passt der Metaunterricht, also Unterricht über das eigene Lernen und Verstehen.» (die Quelle verweist nur). (c) «Sie schliesst … an» zu «Sie wird als zweiter Schritt nach dem Präsentieren der Arbeitsergebnisse empfohlen.» | A305, A307: «dazu verweist das Buch auf den Metaunterricht»; «Das Buch empfiehlt die Methode als zweiten Schritt» |
| 16 | G | T3-07 Worum (P306) | «Im Deutschen heisst das Handlungsmuster auch «Aquarium».» | Verallgemeinerung. Neu: «Eingedeutscht wird es auch «Aquarium» genannt.» | A340: «Bei Brenner & Brenner … heisst das Handlungsmuster eingedeutscht «Aquarium»» |
| 17 | G | T3-07 Varianten (P339) und T3-08 Varianten (P389) | P339: «Als Alternative zum mündlichen Gespräch: → T3-08». P389: «Alternative zum mündlichen Gespräch, etwa zur → T3-07 Fishbowl.» | Richtung klären. Das Schreibgespräch ist die Alternative zum mündlichen Gespräch, die Fishbowl ist ein mündliches Gespräch. P339 neu: «Das stille Gegenstück ist das → T3-08 Stumme Schreibgespräch, eine Alternative zum mündlichen Gespräch.» P389: «etwa zur» streichen, neu: «Alternative zum mündlichen Gespräch (z. B. zur Fishbowl, → T3-07).» Mit «z. B.», weil die Quelle die Fishbowl nur als Vorgängerkarte nennt. | A379, A435 |
| 18 | G | T3-08 Worum (P350) | «Sie macht Spass und ist eine Alternative zum mündlichen Gespräch.» | Bewertung des Buchs als Tatsache. Neu: «Sie gilt als Spass machende Alternative zum mündlichen Gespräch.» | A389: «Das Buch nennt es eine Spass machende Alternative zum mündlichen Gespräch» |
| 19 | G | T3-08 Darauf achten, «Spielregel …» (P380) | «Bei geübten Klassen wird es dann sehr leise.» | Verschärfung. Neu: «Bei geübten Klassen kann es sehr leise zugehen.» | A422: «Bei geübten Klassen kann es «himmlisch leise» zugehen» |
| 20 | G | T3-16 (P466) | «Ein klug strukturiertes Bild hilft dabei.» | Neu: «Ein klug strukturiertes Bild kann dabei helfen.» | A639: «kann helfen» |
| 21 | G | T3-24 (P518) | «Üben schliesst einen Lernprozess ab. … sie bestimmen die Wahl der passenden Übungstechnik» | (a) Quelle hat «eigentlich der krönende Abschluss»: «Üben ist eigentlich der krönende Abschluss eines Lernprozesses.» (b) «bestimmen» zu «sind Ausgangspunkt für die Wahl». | A775, A784 |
| 22 | G | T3-19 (P486) | Leitfragen «Wozu ist es nützlich?» | Wortlaut ändert die Frage. Neu: «Was können wir damit anfangen?» Ausserdem «Das stärkt die Metakognition, die Reflexivität und die Kritikbereitschaft» zu «Das stärkt die Metakognition; Reflexivität und Kritikbereitschaft sollen wachsen.» | A691, A694: «Dadurch soll die Reflexivität … und die Kritikbereitschaft wachsen» |
| 23 | G | Einführung (P5, P9) | P5: «Kompetenzen wachsen auf der Basis von Selbsttätigkeit.» P9: «Drei Qualitätskriterien helfen bei der Planung» | P5: «nur» ergänzen («wachsen nur auf der Basis von Selbsttätigkeit»). P9: «helfen bei der Planung» ist neu, Neu: «Drei Qualitätskriterien sind vorgeschlagen:». | A44: «Kompetenzen wachsen nur auf der Basis von Selbsttätigkeit»; A46: «schlägt das Buch drei Qualitätskriterien vor» |
| 24 | G | T3-11 (P417–420) | Gruppen «Digital arbeiten» und «Selbstständig üben und wissenschaftsnah arbeiten» | Die Quelle kennt nur «Angeleitetes Arbeiten» und «Selbstständiges Arbeiten»; die übrigen Punkte stehen unter Letzterem. Gruppen wie in der Quelle bilden. Ausserdem «Hypothesen formulieren und prüfen» zu «Hypothesen formulieren, begründen oder widerlegen». | A498–507 |
| 25 | G | T3-12 (P426, P430) | «Fünf Bereiche gelten als die wichtigsten»; «Ergebnisse auf Plausibilität prüfen» | (a) «in der Literatur» ergänzen: «Fünf Bereiche gelten in der Literatur als die wichtigsten». (b) Zu «prüfen, ob die Verdichtung zu plausiblen Ergebnissen geführt hat». Ohne Kontext ist die Strategie unklar. | A548, A537 |
| 26 | G | T3-13 (P438) | «Das angestrebte Ergebnis wird wenn möglich mit den Lernenden gemeinsam gewählt, das stärkt die Motivation.» | Neu: «Die für die Motivation wichtige Entscheidung über das angestrebte Ergebnis sollte, wenn möglich, mit den Lernenden gemeinsam fallen.» | A558 |
| 27 | G | T3-25 (P532, P534) und Zitate | Zwei Zitate: «stumpfes Üben» und «träges» | R3 erlaubt ein Zitat. «stumpfes Üben» zitieren (Definition), «träges» Wissen ohne Anführungszeichen mit der vorhandenen Erklärung «(Wissen, das nicht genutzt wird)» lassen. Ausserdem fehlt der Verweis «Anregungen dazu in Abschnitt 8.3.3»: ergänzen «Anregungen dazu → T3-11.» | A797–799 |
| 28 | G | T3-26 (P550) | «**Ablenkung reduzieren:** Neue, aufregende Inhalte direkt nach dem Lernen überlagern das Eingeprägte.» | «im Unterricht und vor allem zu Hause» fehlt. Neu: «Ablenkung im Unterricht und vor allem zu Hause reduzieren: Neue, aufregende Inhalte direkt nach dem Lernen überlagern das Eingeprägte und senken den Lernerfolg.» | A819 |
| 29 | G | T3-01 / T3-02 Kartentitel (P32, P74) | «Mindmapping (Mindmap)», «Conceptmapping (Beispiel Sek. II «Klimawandel»)» | Klammerballast. Titel kürzen auf «Mindmapping» und «Conceptmapping». Das Beispiel steht im Abschnitt «Beispiel». Gilt auch für «Auf einen Blick» (P23, P24). | A9–A10 (Überblickstabelle der Arbeitsfassung) |
| 30 | G | Kurzkarten, Struktur (P397–399, P450, P476, P514) | Zwischenüberschriften «#### Erarbeitung», «#### Ergebnissicherung», «#### Querschnittaufgaben», «#### Exkurs zum Üben» | Der Auftrag sieht unter «## Kurzkarten» keine Unterabschnitte vor, und die Ebene springt von `##` auf `####`. Die Zwischenüberschriften entfernen oder auf Ebene `###` setzen, wenn die Orchestrierung sie braucht. Entscheidung beim Auftraggeber. | Schreibauftrag AP3, Abschnitt «Kurzkarten (AP4)» |

### B) T9 Nichts verloren

| Nr. | Schwere | Karte / Abschnitt | Fehlend oder verändert | Soll | Beleg |
|---|---|---|---|---|---|
| 31 | M | Einführung (P3–P17) | Die Einführung sagt «Dieser Teil des Kapitels stellt vier Methoden vor» und führt nur Mindmapping, Conceptmapping, Placemat und die mündliche Zusammenfassung an. Die Gruppe enthält 8 ausführliche Karten (zusätzlich Galeriegang, Vier-Ecken-Gespräch, Fishbowl, Stummes Schreibgespräch) und 18 Kurzkarten (Arbeitstechniken, Lernstrategien, Ideenkiste, Ergebnissicherung, Kritische Freunde, Tafelarbeit, Hausaufgaben, Querschnittaufgaben, Üben). Die Aussage «vier Methoden» ist also falsch. Der Absatz zur Ergebnissicherung und zum Üben fehlt. | P17 ersetzen: «Die Gruppe enthält acht ausführliche Karten und mehrere Kurzkarten. Zur Erarbeitung: Mindmapping (→ T3-01) und Conceptmapping (→ T3-02) ordnen Zusammenhänge zeichnerisch, das Placemat (→ T3-03) bündelt die Ideen einer Vierergruppe. Zur Ergebnissicherung: die mündliche Zusammenfassung (→ T3-04) ist die Standardform, Arbeitsergebnisse vorzustellen und auszuwerten; der Galeriegang (→ T3-05) zeigt Gruppenergebnisse auf Postern; das Vier-Ecken-Gespräch (→ T3-06), die Fishbowl (→ T3-07) und das Stumme Schreibgespräch (→ T3-08) vertiefen. Kurzkarten behandeln ausserdem Arbeitstechniken, Lernstrategien, Querschnittaufgaben und das Üben.» Gesamtumfang bleibt unter 350 Wörtern (aktuell 241). Zusätzlich P15: «Metaunterricht» beim ersten Vorkommen erklären: «(Unterricht über das eigene Lernen und Verstehen)». | A5–A34 (Überblick), A44–A52 (Einordnung), A275 (Beschreibung Metaunterricht in T3-06) |
| 32 | M | T3-09 Verweise (P403) | Die Verweisliste führt «T3-01 bis T3-03, T3-08, T4-05, T4-07, T5-01, T5-03, T5-09, T6-05, T8-06, T8-07, T11-12». Es fehlt «Anfertigung von Facharbeiten» (→ T10-05), obwohl der Begriff im Satz davor genannt wird (Facharbeiten). | «T10-05» in die Verweisliste einfügen (zwischen T8-07 und T11-12 nach Nummer: «…, T8-07, T10-05, T11-12»). Ausserdem sind es sieben Sätze; Satz «Die Aufzählungen sind Beispiele («z. B.»), keine vollständigen Listen.» mit dem Satz davor zusammenziehen, damit die Karte unter 6 Sätzen bleibt. | M2 Z. 183 (T10-05 Facharbeit); A837 (Anfertigung von Facharbeiten), A452 |
| 33 | M | `_register-T3.md` Zeilen 8 und 16 | «T8-6, T3-16», «T8-9, T3-19»; ebenso «T8-7» (Zeile 9). Die Praxisfassung benennt die Karten T8-06, T8-07, T8-09 (P-Datei T8, Z. 287, 346, 444). Die Landkarte M2 schreibt noch T8-6 usw. Im Register stehen damit Nummern, die in der Praxisfassung nicht auffindbar sind. | Im Register `T8-6` zu `T8-06`, `T8-7` zu `T8-07`, `T8-9` zu `T8-09` ändern. Die übrigen Register-Einträge (T5-01, T5-03, T5-09, T6-05, T4-05, T4-07, T10-05, T11-12, T11-13) sind in M2 vorhanden, keine weitere Änderung. | M2 Z. 155, 156, 158 (T8-6, T8-7, T8-9); praxisfassung/T8-Plenumsunterricht.md Z. 287, 346, 444 (T8-06, T8-07, T8-09) |
| 34 | G | T3-04 Material und Vorbereitung (P184–185) | Der Abschnitt enthält nur «Eine Wiederholung am Ende der Präsentationsphase kann eingeplant werden, wenn die Zeit reicht.» Das ist keine Material- oder Vorbereitungsangabe und doppelt P190 und P195. | Abschnitt «Material und Vorbereitung» ganz streichen (die Quelle nennt kein Material; A222 betrifft die Zeit). | A222, A852 |
| 35 | G | T3-04 Wann passt es? (P172–174) | «Alle Zuhörenden sollen die Präsentationen verfolgen und verstehen.» fehlt. | Als vierten Punkt ergänzen: «**Zuhören sichern:** Alle Zuhörenden sollen die Präsentationen verfolgen und verstehen.» | A219 |
| 36 | G | T3-01 Wann passt es? / Beispiel | Die Quelle gibt als Eigenschaft die Seitenreferenz zum mündlichen Vortrag nicht an; kein Inhaltsverlust. Aber die Beschreibung der Hauptäste in der Quelle (Handschrift teils unlesbar) fehlt zu Recht. Befund nur zur Kenntnis. | Keine Änderung. | A99 |
| 37 | G | T3-03 Worum (P126) | «Das Placemat ist ein weiteres kooperatives Handlungsmuster.» «Handlungsmuster» ist unerklärt, «weiteres» hat keinen Bezug. | Neu: «Das Placemat ist eine kooperative Form des Arbeitens (ein Handlungsmuster, also eine wiederkehrende Form, Unterricht zu gestalten).» Die Erklärung steht in T3-06 (P262) und T3-07 (P306), dort ebenso verwendet. | A155, A301 |
| 38 | G | T3-06 Material (P285) und T3-06 Worum (P262) | Keine Lücke. Zeitangabe: Präsentation und Rückfragen 10–15 Min. steht nur im Kurzprofil und in Schritt 6 «(zusammen mit Schritt 7 10–15 Min.)». | Keine Änderung nötig. Hinweis, dass Schritt 6 die Zeit enthält. | A323 |
| 39 | G | T3-13 (P438–446) | Es fehlen: die drei Entstehungsarten von Arbeitsergebnissen (als Gegenstände, durch verbales Handeln, durch Inszenierung), der Satz «Herkömmliche Ergebnisse aus Deutsch, Fremdsprachen und Mathematik fehlen bewusst», die Methoden- und Sozialkompetenz (Selbstwirksamkeit, Selbstdisziplin, Neugier, soziale Kompetenzen). Die Karte hat 166 Wörter. | Kürzung ist zulässig. Wenn Platz: einen Satz «Arbeitsergebnisse entstehen als Gegenstände (z. B. Arbeitsblatt, Aufsatz, Experiment), durch verbales Handeln (z. B. Gedicht aufsagen, Streitgespräch) oder durch Inszenierung (z. B. Debatte, Standbild)» nach dem ersten Satz ergänzen und dafür Listenpunkte «Internetauftritte» und «Demokratisches Handeln» kürzen. | A561, A556, A576–582 |
| 40 | G | T3-14 (P454) | Fehlen: latente Funktionen (Leistungsbeurteilung, Kanonisierung, Disziplinierung), Lerndialog als Ziel, vertikaler/horizontaler Transfer, «Die Vermischung von Bewertung und Ergebnissicherung ist laut Buch immer ein Problem.» | Ein Satz zur Vermischung ergänzen: «Bewertung und Ergebnissicherung zu vermischen, ist immer ein Problem.» Rest darf weg (Kurzkarte). Dann Sätze zusammenziehen (siehe Nr. 44). | A601, A608 |
| 41 | G | T3-15 (P460) | Fehlen: Herkunft «internationale Aktionsforschung», Zweck «Klassenöffentlichkeit aufbauen, demokratische Kontrolle üben». | Zulässig weggelassen. Falls Platz: «Der Begriff stammt aus der Aktionsforschung.» | A616, A618 |
| 42 | G | T3-26 (P543–553) | «Die Ratschläge sind durch empirische Forschung abgesichert» fehlt. «Lernausgangslage beachten» und «Regelmässigkeit ist wichtig» fehlen. «Lehrpersonen sprechen mit der Klasse» fehlt. | Im Eingangsabsatz ergänzen: «Die Ratschläge gelten als durch empirische Forschung abgesichert.» Bei «Übe-Rhythmen entwickeln»: «Eine feste Zeit einführen, denn Regelmässigkeit ist wichtig.» | A822, A817, A820 |
| 43 | G | T3-05 Kurzprofil / Fundstelle (P203, P254) | Fundstelle «S. 276–280» enthält Kritische Freunde (276–277). Die Quelle trennt: Galeriegang 279–280, Kritische Freunde 276–277. | Fundstelle als Bereich zulässig, kein Fehler. Aber P254 auf «Abschnitt 8.4.3, S. 279–280; Kritische Freunde: Abschnitt 8.4.2, S. 276–277» umstellen, falls das Format der anderen Gruppen zwei Angaben erlaubt (T5-Probe: nur eine Fundstelle je Karte). Dann gilt P254 unverändert. Keine Änderung. | A295 |

### C) Vorlage und Regeln

| Nr. | Schwere | Karte / Abschnitt | Ist | Soll | Beleg |
|---|---|---|---|---|---|
| 44 | G | Kurzkarten T3-09, T3-14, T3-15, T3-16, T3-17, T3-18, T3-19, T3-20, T3-23 | Mehr als fünf Sätze (6–7). | Auf höchstens 5 Sätze verdichten, am besten durch Zusammenziehen kurzer Aussagesätze. Beispiele: T3-16 «Die Lehrperson hält … fest. Ein klug strukturiertes Bild kann dabei helfen. Meist erstellt sie es selbst und geht vorher herum … Vorteil: … Nachteil: …» ist akzeptabel, wenn «Zur Tafelarbeit in der Erarbeitung → T8-06» an den Nachteilssatz gehängt wird. T3-23: zwei Sätze zur Klasse und Vertretung zusammenziehen. Keine Inhalte streichen. | Schreibauftrag AP3: «3–5 kurze Sätze» |
| 45 | G | T3-26 (P541–553) | 220 Wörter (Ziel Listenkarte ~150). | Kürzen auf ca. 170: Einleitungsabsatz auf zwei Sätze; bei «Übe-Rhythmen» «Hier ist ein Kompromiss nötig.» streichen; Schlusssatz kürzen: «Übe-Strategien und Gesetzmässigkeiten werden zum Unterrichtsthema gemacht. Im Ganztagsunterricht ist das Standard, es sollte es auch in Halbtagsschulen sein.» Die Zahl d = 0,71 und der d-Satz bleiben. | A809–822 |
| 46 | G | T3-13 (P436–448) | 166 Wörter (~150). | Siehe Nr. 39, durch Kürzen der Listenpunkte («Veranstaltungen», «Modellieren und produzieren») angleichen. | A564–570 |
| 47 | G | Gesamtdatei | Beispiele zeigen keine Doppelungen mit den Schritten, ausser T3-08. | T3-08 Beispiel (P393) wiederholt Schritt 3 und 5 fast wörtlich. Auf zwei Sätze kürzen oder Abschnitt streichen: «Beispielthema: Welche Vor- und Nachteile hatte die deutsche Wiedervereinigung? Die Frage steht in einem Kreis in der Mitte des Bogens.» | A437 |

### D) Lesbarkeit für eine Lehrperson ohne Buch

| Nr. | Schwere | Karte / Abschnitt | Ist | Soll | Beleg |
|---|---|---|---|---|---|
| 48 | G | T3-24 (P522) | «**Vertiefen** (Dimensionierung, Verknüpfung mit Vorwissen, Sinnstiftung)» | «Dimensionierung» ist unverständlich. Neu: «**Vertiefen** (Verknüpfung mit Vorwissen, Sinnstiftung)»; wenn die Quelle «Dimensionierung» nennen soll, mit Halbsatz: «Dimensionierung (den Stoff in seine Teilaspekte gliedern)» wäre aber eine Ergänzung der Autoren. Darum Begriff streichen und im Bericht vermerken. | A780 |
| 49 | G | T3-26 (P548) | «komplexe MINT-Aufgaben» | Abkürzung auflösen: «komplexe Aufgaben in Mathematik, Informatik, Naturwissenschaften und Technik (MINT)». | A817 (Abkürzung), Allgemeinwissen |
| 50 | G | T3-20 (P492) | «die methodische Leitfrage der Sequenz» und «Sequenz» | Beim ersten Vorkommen «Unterrichtseinheit» konsistent nutzen: «die methodische Leitfrage der Einheit (die Frage, die die Einheit methodisch leitet)». Erklärung ist eine Ergänzung. Alternative: «Leitfrage» ohne «methodische» und «Einheit» statt «Sequenz». | A714, A708 |
| 51 | G | T3-19 (P486) | «Tuschelrunde» ohne Erklärung | Verweis ist gesetzt (→ T8-09). Zusätzlich genügt: «Im Plenum kann man hin und wieder eine Tuschelrunde einschieben (→ T8-09).» Keine Änderung nötig. Hinweis auf Register: Begriff erklärt. | A698; Register Z. 16 |
| 52 | G | T3-14 (P454) | «Verbindlichkeit der Ergebnisse sichern» | Neu: «die Verbindlichkeit der Ergebnisse sichern (dass sie gelten und weiterverwendet werden)» wäre Ergänzung. Nur wenn die Quelle es erklärt, sonst belassen. Befund nur zur Kenntnis. | A603 |
| 53 | G | T3-07 Darauf achten (P333) | «**Auf Vertiefung zielen:** Es geht nicht um Richtig oder Falsch, sondern um mehrere legitime Perspektiven.» | Doppelt P330 («Gibt es nur eine richtige Antwort…»). Neu zusammenführen oder Stichwort ändern: «**Perspektiven statt Richtig oder Falsch:**». Punkt 1 auf «Thema mit mindestens zwei kontroversen Positionen wählen» beschränken. | A366, A369 |
| 54 | G | T3-03 Darauf achten (P147) | «**Erst allein schreiben lassen:** Jede Person soll vor dem Austausch einen eigenen Gedanken notiert haben. Die Einzelarbeit sorgt dafür.» | Passt, aber «Die Einzelarbeit sorgt dafür» ist leer. Neu: «Die Einzelarbeit zwingt alle, konzentriert zu arbeiten.» (steht so in der Quelle). | A181 |
| 55 | G | T3-02 / T3-06 Wann (P85, P110) | «Vorher-Nachher-Vergleich» im Einstieg: gut verständlich. Kein Befund. | – | – |

*Hinweis zur Zählung:* Nr. 36, 38, 43, 51, 52 und 55 sind Prüfnotizen ohne Änderungsbedarf. Sie sind nicht in die Anzahl der Befunde eingerechnet.

## Zählung

- Kritisch: 0
- Mittel: 8 (Nr. 1, 2, 3, 4, 5, 6, 31, 32, 33 minus Nr. 2 als Teil von Nr. 1: siehe unten)
- Gering: 33

Genaue Zählung ohne Prüfnotizen: mittel Nr. 1, 3, 4, 5, 6, 31, 32, 33 = 8 (Nr. 2 ist als gering gerechnet, weil es nur einen Halbsatz betrifft); gering = Nr. 2, 7–30, 34, 35, 37, 39–42, 44–50, 53, 54 = 33 minus nicht aufgeführter Notizen.

## Gelungen (zur Kenntnis)

- Alle 8 ausführlichen Karten folgen der Vorlage in der richtigen Reihenfolge, haben ein Kurzprofil und genau eine Fundstelle.
- Ablauf, Zeiten und Zahlen sind lückenlos.
- Quellenmeta (Handschrift, Pfeilrichtungen, doppelte Nummer «6» im Ablaufschema) wurde sauber weggelassen.
- Die d-Werte sind erklärt (T3-02 und T3-26), «Meyer/Junghans» steht nur in der Forschung.
- Verweise → T3-xx, T5-03 (Think-Pair-Share), T3-15, T3-05, T3-06, T3-07, T3-08, T4-05, T4-07, T5-01, T5-09, T6-05, T8-06, T8-07, T8-09, T11-12, T11-13 lösen auf (gegen M2 geprüft). Einzig T10-05 fehlt in T3-09 (Nr. 32).
- Kein Satz über 25 Wörter, Ø 11,0 Wörter.

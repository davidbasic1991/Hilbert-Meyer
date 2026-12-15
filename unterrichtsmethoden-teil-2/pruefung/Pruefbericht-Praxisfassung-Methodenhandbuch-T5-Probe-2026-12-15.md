# Prüfbericht Praxisfassung Methodenhandbuch (Probe T5), 15.12.2026

Unabhängige Gegenprüfung der von Gemini erstellten Probe. Die Texte wurden nicht umgeschrieben. Alle Messwerte sind nachgemessen; jeder Befund ist mit Fundstelle belegt und von mir nachgeprüft.

Abkürzungen: **PF** = `unterrichtsmethoden-teil-2/praxisfassung/T5-Arbeitsblaetter-und-Kooperatives-Lernen.md`, **AF** = `unterrichtsmethoden-teil-2/karten/T5-Arbeitsblaetter-und-Kooperatives-Lernen.md`, **Plan** = `unterrichtsmethoden-teil-2/Abarbeitungsplan-Praxisfassung.md`, **LK** = `unterrichtsmethoden-teil-2/M2-Methodenlandkarte.md`, **Buch** = Meyer/Junghans, *Unterrichtsmethoden II* (Textauszug per pdftotext).

---

## 1 Prüfgegenstand und Umfang

| Punkt | Inhalt |
|---|---|
| Stand | `main`, Commit `01d9d39` (Lieferung Gemini) |
| Geprüft | PF (335 Zeilen, 10 Karten T5-01 bis T5-10), Phase AP2 «Probe» |
| Massstab | Plan Abschnitte 6–8 (Kartenvorlage 6.2, Regeln R1–R8, Tests T1–T16, Acht-Punkte-Leitfaden). Entscheidungen E1–E8 nach Branch `claude/intelligent-ride-3b04ks` (auf `main` ist die Entscheidungstabelle leer) |
| Nicht verwendet | `karten/Lueckenverzeichnis.md` |
| Vorgehen | `messung.py`, Skripterweiterung `pruefung/werkzeuge/pruefe_erweitert.py mh`, Subagenten (formale Tests, Inhaltstreue T5 vollständig gegen AF und Buch, Belege, Abstand, Vorlagen, Blindbewertung, Lesetest), eigene Verifikation |
| Rohdaten | `unterrichtsmethoden-teil-2/pruefung/messwerte-praxisfassung/` |
| Selbstauskünfte Gemini | Keine Testtabelle, kein Kürzungsprotokoll. Vergleichbar nur die Ausgabe von `handbuch/werkzeuge/messung_praxis.py`. |

AF und LK unverändert (`git diff 606e191 01d9d39` leer, **R7 erfüllt**).

## 2 Kurzurteil

**Als Probe mit Korrekturen freigabefähig.**

Die Karten sind deutlich lesbarer als die Arbeitsfassung: keine Seitenangaben, kein «das Buch», kurze Sätze, eine Fundstelle je Karte, und alle Ablaufschritte, Zeiten und Gruppengrössen sind erhalten. Es gibt keinen kritischen Befund. Die Probe weicht aber ohne Dokumentation von der Kartenvorlage ab («Worum geht es – und wann passt es?» zusammengelegt, «Du brauchst» statt «Material und Vorbereitung», du-Anrede). Die von AP2 verlangte Word-Probe fehlt, und der gemeinsame Forschungskasten ist im Methodenhandbuch nicht vorhanden. Einige Forschungseinordnungen sind verschärft oder unbelegt.

## 3 Messwerte

«Arbeitsfassung» = T5-Karten der AF. «Geminis Angabe» = Ausgabe von `messung_praxis.py`.

| Test | Arbeitsfassung | Praxisfassung | Ziel | erfüllt | Geminis Angabe | Abweichung |
|---|---|---|---|---|---|---|
| T1 Interne Vermerke | 2 | 0 | 0 | ja | 0 | keine |
| T2 Seitenangaben im Kartentext | 395 | 0 | 0 | ja | 0 | keine |
| T3 «das Buch» | 117 | 0 | 0 | ja | – | – |
| T4 Wörter in Klammern | 9 % | 0 % | ≤ 1 % | ja | – | – |
| T5 Format / Fundstellen | 4 Formate | 1 Format, 10/10; Zusätze in Klammern bei T5-01, T5-03; ohne «Abschnitt» | 1 Format, 1 je Karte | ja (mit Hinweis G1) | – | – |
| T6 Kartenvorlage | – | 0/10 vollständig nach Vorlage (zusammengelegte Überschrift, kein «Material und Vorbereitung»); T5-02 eigene Struktur | 100 % | **nein** | – | – |
| T7 Satzlänge | Ø 22,2 · 27 % | Ø 12,7 · 1,5 % (ohne Kurzprofil- und Fundstellenzeilen); `messung.py` roh 17,9 · 18 % (Messartefakt) | Ø ≤ 16 · ≤ 10 % | ja | Ø 13,2 · 2,5 % | Ø 4 % (< 10 %) |
| T8 Zitate | 0,6 % | 0,7 % (4); T5-05 hat 3–4 Zitate | ≤ 1 %, ≤ 1 je Karte | **nein** | – | – |
| T9 Nichts verloren | – | Schritte, Zeiten, Gruppengrössen, Effektstärken vollständig; verloren: Gelingensbedingungen T5-01, Methodenreflexion T5-09 | 0 | **nein** (knapp) | – | – |
| T10 Nichts erfunden | – | 6 verschärfte oder unbelegte Aussagen | 0 | **nein** | – | – |
| T11 Abstand (8-Wort-Passagen gegen Buch) | nicht gemessen | 3 Passagen, alle gekennzeichnet oder Titel | 0 ausser Zitaten | ja | P5: 0 | keine |
| T12 Umfang | – | 313–655 Wörter je Karte (PF/AF 37–52 %); Seiten nicht messbar | ≤ 2 S. je Karte | Wörter ja; Seiten offen | – | – |
| T13 Verweise | 119/119 | 37 Verweise, alle auflösbar; «Zukunftswerkstatt (T6)» unscharf | 100 % | ja (mit G7) | – | – |
| T14 Leitfaden | ≈ 50 % | ≈ 75 % | ≥ 80 % (E3 b) | **nein** | – | – |
| T15 Lesetest | – | 1/3 voll gelöst; 2 Aufgaben brauchen Karten ausserhalb der Probe | gelöst | nicht prüfbar in der Probe | – | – |
| T16 Technik | erfüllt | MD sauber; **keine Word-Probe** | Word validiert | **nein** | – | – |

## 4 Neubewertung Leitfaden

«vorher» = Plan Z. 170–177. Gemini hat keine Neubewertung abgelegt. Die Blindbewertung SA7 kam unabhängig auf 76 %.

| Punkt | vorher | Gemini | Prüfung | Ziel | Begründung |
|---|---|---|---|---|---|
| 1 Leitfragen-Filter | 55 % | – | 80 % | ≥ 80 % | Kurzprofil und «Du brauchst» vorn; keine Verweislisten |
| 2 Synthese | 35 % | – | 70 % | ≥ 60 % | eigene Stimme; Querverweise auf T3/T6/T10 |
| 3 Absatz-Logik | 55 % | – | 75 % | ≥ 75 % | Kernsätze vorn; Vorlage abgewandelt |
| 4 Kritische Einordnung | 10 % | – | 55 % | ≥ 60 % (E3 b) | Einordnungen da, aber teils unbelegt (M5–M7); Kasten fehlt im MH |
| 5 «So what?» | 40 % | – | 85 % | ≥ 70 % | «Für deinen Unterricht heisst das» bei jeder Zahl |
| 6 Zitat-Disziplin | 75 % | – | 85 % | ≥ 90 % | T5-05 mit 3–4 Zitaten |
| 7 Lesefluss und Stil | 60 % | – | 80 % | ≥ 80 % | kurze Sätze; einzelne Grammatikfehler |
| 8 Quellen-Audit | 65 % | – | 70 % | ≥ 85 % | eine Fundstelle je Karte; Zusätze in Klammern, Autor-Jahr ohne Seite |
| **Gesamt** | **≈ 50 %** | – | **≈ 75 %** | **≥ 80 %** | |

## 5 Befundtabelle

### Kritisch (0)

Kein kritischer Befund nach Verifikation. Der von SA2/3-d als kritisch gemeldete Befund (T5-10 Z. 331, Niggli 2000 für Gruppenrallye) wurde herabgestuft (G3): Das Buch nennt für Gruppenrallye/-turnier nur Borsch (2015, S. 65–74) und Niggli nur für das Gruppenpuzzle (Buch S. 336, AF Z. 636). Die Formulierung «zu beiden Formen» ist mehrdeutig, aber nicht eindeutig falsch.

### Mittel (12)

| Nr. | Test/Regel | Datei und Stelle | Ist (≤ 25 W.) | Soll | Beleg | verifiziert |
|---|---|---|---|---|---|---|
| M1 | T6, Vorlage 6.2 | PF Z. 10, 76, 108, 145 … | «### Worum geht es – und wann passt es?»; «**Du brauchst:**» | getrennte Abschnitte «Worum geht es?», «Wann passt es?», «Material und Vorbereitung» oder dokumentierte, freigegebene Änderung | Plan Z. 100–103 | ja |
| M2 | T6 | PF T5-02 Z. 51–64 | Teilüberschriften «Der Kern», «Fünf Prinzipien …», «Verwandte Formen» | Vorlage oder dokumentierte Ausnahme für Rahmenkarten | Plan Z. 98–109 | ja |
| M3 | AP2, E8, T16 | `unterrichtsmethoden-teil-2/praxisfassung/` | nur `.md` | Word-Probe | Plan Z. 132 | ja |
| M4 | E3 | PF Z. 62, 300 | «vgl. Kasten «Forschungszahlen richtig lesen»» | Kasten im MH vorhanden (G-E3: «derselbe Kasten»); er liegt nur im Gesamthandbuch | Entscheid E3/G-E3 | ja |
| M5 | T10 | PF Z. 300 | «gilt in der Forschung als stark überschätzter Ausreisser» | AF und Buch: nur «aussergewöhnlich hoher Wert»; Wertung unbelegt | AF T5-09; Buch S. 331 | ja |
| M6 | T10 | PF Z. 62 | «Sie gelten nur, wenn wirklich alle Beteiligten Lehraufgaben tragen» | Bedingung nicht in AF/Buch | AF Z. 141 | ja |
| M7 | T10 | PF Z. 312, 326 | «Genau diese Regel motiviert schwächere Lernende …» | Motivationswirkung nicht belegt | AF T5-10; Buch S. 336 | ja |
| M8 | T10 | PF Z. 31 | «Fertige Arbeitshefte … sind oft ansprechend, passen aber nicht zu deiner konkreten Klasse.» | «können durchaus anspruchsvoll sein»; nur der Vorzug der Anpassung geht verloren | AF Z. 86 | ja |
| M9 | T10 | PF Z. 52 | «Die Klasse durchläuft eine feste Folge aus Einzel-, Tandem-, Gruppen- und Plenumsarbeit.» | Abfolge als Möglichkeit, nicht als feste Folge | AF T5-02 | ja |
| M10 | T9 | PF T5-01 | Gelingensbedingungen fehlen | erhalten | AF Z. 42, 69–72 | ja |
| M11 | T9 | PF T5-09 | Methodenreflexion des Buchs fehlt | erhalten | AF Z. 563 | ja |
| M12 | T8, R3 | PF Z. 150, 153, 159, 160 (T5-05) | «Wie möchtest Du reflektieren, was Du herausgefunden hast?» u. a. | ≤ 1 Zitat je Karte, nur Definition | Plan Z. 119 | ja |

### Gering (11)

| Nr. | Test/Regel | Datei und Stelle | Ist (≤ 25 W.) | Soll | Beleg | verifiziert |
|---|---|---|---|---|---|---|
| G1 | T5, R8 | PF Fundstellen, z. B. Z. 43, 136 | ohne «Abschnitt»; T5-01, T5-03 mit Zusätzen in Klammern | einheitlich wie Vorlage | Plan R8 | ja |
| G2 | R2 | PF Z. 331 | «(im Ausgangswerk nur namentlich erwähnt; …)» | keine Quellen-Meta im Kartentext | Plan Z. 118 | ja |
| G3 | T10 | PF Z. 331 | «vertiefend zu beiden Formen: Borsch 2015, Niggli 2000» | Rallye/Turnier: Borsch 2015, S. 65–74; Niggli nur Gruppenpuzzle | Buch S. 336; AF Z. 636 | ja |
| G4 | R6 | PF Z. 8 ff. | du-Anrede («Du brauchst», «Lege fest») | im Plan nicht vorgesehen; Entscheidung dokumentieren | AF (1× «du») | ja |
| G5 | Kurzprofil = LK | PF Z. 47, 73, 105 … | Zusätze wie «max. 30 Personen», «ab 5. Kl.»; T5-09 ohne «Test in EA» | Werte wie LK | LK T5-Zeilen | ja |
| G6 | R3/T8 | PF Z. 116/119, 126; Z. 34 | «Alles ist möglich», «Ach, du je!», «Und jetzt macht ihr das Arbeitsblatt!» | Zitate nur für Definitionen | Buch S. 321, 326 | ja |
| G7 | T13 | PF Z. 65 | «die Zukunftswerkstatt (T6)» | T6-08 | LK Z. 127 | ja |
| G8 | E5 | PF ganz | Verweisliste der AF (Z. 643–668) in Karten eingearbeitet, kein Register | Register im Anhang (E5) | Entscheid E5 | ja |
| G9 | Darstellung | PF Z. 23 | «Versehe alle Texte und Bilder mit Quellenangaben» | «Versieh» | – | ja |
| G10 | G-R3 | PF Z. 62 vs. Gesamthandbuch Z. 1130 | kooperatives Lernen 0,61 (MH) gegenüber 0,47 (GH) | Ausgabe nennen, Abweichung benennen | Buch S. 171; GH-AF Z. 710 | ja |
| G11 | Werkzeug | `handbuch/werkzeuge/messung_praxis.py` | Docstring nennt `--modus`, argparse lehnt ab | Option umsetzen oder Docstring korrigieren | eigener Lauf | ja |

**Summe nach Verifikation: 23 Befunde (0 kritisch, 12 mittel, 11 gering).**

### Verifikation der Subagenten-Befunde

- Gemeldet: ≈ 70 Zeilen zur T5-Probe (SA1, SA2/3-d, SA4, SA5, SA6, SA7, SA8); 24 Duplikate zusammengefasst.
- **Verworfen: 6.**
  1. T7 «Ø 17,9, Ziel verfehlt»: Das war ein Messartefakt. Kurzprofilzeilen ohne Satzzeichen verschmelzen mit dem Folgeabsatz; korrigiert ergibt sich Ø 12,7. Damit entfällt auch die vermutete Abweichung von über 10 % zu Geminis Wert 13,2.
  2. «So geht's ohne Zeitangaben» (T5-03, 06, 07, 08, 10): Die AF nennt dort auch keine Zeiten (R1).
  3. «Beispiel fehlt» in T5-03/06/08/10: kein Pflichtabschnitt der Vorlage.
  4. «Think-Pair-Share digital ohne Pair/Share» (T5-05): Die Bezeichnung ist die Buchüberschrift «Think-Pair-Share digital und vernetzt» (AF Z. 294), keine Erfindung.
  5. «Freiflug: neun Wörter, aber 3er/4er-Teams» (Z. 118): In Schritt 5 arbeitet eine Dreiergruppe mit je drei Wörtern pro Person (AF Z. 238, 285); das ergibt neun Wörter und ist stimmig.
  6. «Kreditpunkte» unklar (SA7, Z. 321): Der Begriff steht so im Buch (Buch S. 336; AF Z. 612). «Sekundärquellen ohne Seite»: Autor-Jahr ohne Seite ist nach E4 bei Effektstärken zulässig.
- **Herabgestuft: 1** (G3, siehe oben).

## 6 Inhaltstreue

| Punkt | Ergebnis |
|---|---|
| Geprüfte Einheiten | 10/10 Karten vollständig gegen AF; Zahlen, Zeiten, Gruppengrössen gegen Buch |
| Fehlende Inhalte | M10, M11; Verweisliste ohne Register (G8). Keine Ablaufschritte, Zeiten, Gruppengrössen oder Effektstärken verloren. |
| Erfundene oder verschärfte Inhalte | M5–M9, G3 |
| Nicht protokollierte Kürzungen | M10, M11 (kein Kürzungsprotokoll vorhanden) |

## 7 Lesetest-Protokoll

Subagent SA8 als Testperson, Markdown.

| Aufgabe | Ergebnis | Beobachtung |
|---|---|---|
| (a) Arbeitsblatt für eine Übungsphase gestalten | gelöst, knapp | T5-01 gefunden; Teilzeiten fehlen |
| (b) Ergebnisse von Gruppen präsentieren | nicht gelöst | Passende Karte T3-05 (Galeriegang) liegt ausserhalb der Probe |
| (c) Tandem für Wortschatzarbeit | teilweise | T9-07 liegt ausserhalb der Probe |

Bewertung: in der Probe nur für (a) prüfbar. Lesetest mit David und einer Lehrperson steht aus.

## 8 Bestätigte Punkte

- T1–T5, T7, T11 erfüllt; R1, R4, R5, R7 erfüllt.
- Alle Ablaufschritte, Zeiten, Gruppengrössen und Effektstärken (0,61; 0,74; 1,20) korrekt.
- Kurzprofile stimmen in Phase, Sozialform, Zeit, Vorbereitung und Selbstständigkeit mit der LK überein.
- Alle 20 Kurzkarten-Einträge der AF sind in die Karten eingearbeitet.
- 5 Absätze geprüft: 3 eigenständig, 2 teils umgestellt.

## 9 Nicht prüfbar

- E5 «≤ 2 Seiten je Karte» und T16 Word-Validierung (keine Word-Probe).
- E6 (Register, Landkarte als Zugang) und E7: nicht Teil der Probe.
- Wortlaut der Folien in T5-05 (nur als Abbildung im Buch).
- Lesetest-Aufgaben (b) und (c): Karten ausserhalb der Probe.

## 10 Empfohlene nächste Schritte

1. Vorlagenänderungen M1, M2, G4 mit David klären und im Plan festhalten (AP0/AP2); erst dann weitere Kapitel.
2. Word-Probe nachliefern (M3); Gender-Stern-Fehler des Gesamthandbuch-Builds vermeiden (gleicher Regex-Typ).
3. Kasten «Forschungszahlen richtig lesen» ins Methodenhandbuch übernehmen, in der korrigierten Fassung (Gesamthandbuch-Bericht K2 und G22) (M4).
4. Einordnungen M5–M9 und G3 korrigieren; M10, M11 zurückholen.
5. Zitate in T5-05 und T5-04 reduzieren (M12, G6); Fundstellenformat vereinheitlichen (G1, G2).
6. Danach `pruefung/werkzeuge/pruefe_erweitert.py mh` erneut laufen lassen.

# Schlussprüfung (AP10): Gesamtwerk, 15. Dezember 2026

**Gegenstand:** `praxisfassung/Methodenhandbuch-Praxisfassung.docx` und `.pdf` (236 Seiten, A4), dazu das zusammengesetzte Markdown. Es entsteht mit `build_praxis.py --md` unter `praxisfassung/Methodenhandbuch-Praxisfassung.md`. Der Lauf hat die Datei neu angelegt (untracked). Die `.docx` gilt in git als geändert (neu gebaut, inhaltsgleich). Die `.pdf` blieb unverändert. Quellteile (ohne `_teil-`, `_register-`) und Plan Abschnitte 1, 6, 8, 8.1, 10, 12 wurden berücksichtigt.
**Prüfende Stelle:** unabhängige Schlussprüfung. Nichts umgeschrieben, nichts committet.
**Bewertungsgrundlage T14:** gleiche Systematik wie `Einschaetzung-Leitfaden-Lesbarkeit.md` (acht Punkte, ungewichtetes Mittel, Kennzahlen aus `messung.py` plus Lektüre).

---

## 1. Kurzurteil

**Freigabefähig mit Korrekturen** (für den eigenen Gebrauch nach E1). Technik, Umfang, Vollständigkeit und Zitierdisziplin sind sauber. Es gibt keine kritischen Befunde. Das Ziel T14 ≥ 80 % wird knapp verfehlt: Ich komme auf **77 %**, kein Punkt liegt unter 60 %. Die Hauptlücken betreffen die Navigation und die Hinweise auf die Arbeitsfassung:

- 106 Kurzkarten stehen nicht im Inhaltsverzeichnis.
- Kartenverweise haben keine Seitenzahl und keinen Link.
- Teil A und Teil B enthalten noch Reste der Arbeitsfassung («T0», «Lektion 7», «die Autoren»).

Der Lesetest (T15) ist in der Simulation 3 von 3 lösbar. Das Zeitziel von 2 Minuten ist aber nur bei zwei Aufgaben sicher erfüllt.

---

## 2. Messwerte Ist gegenüber Ziel

| Test | Prüfpunkt | Ist | Ziel | Urteil |
|---|---|---|---|---|
| T12 | Seiten gesamt | 236 (pdfinfo; docx via LibreOffice ebenfalls 236) | etwa 200 (E5, ohne T0 gerechnet) | – |
| T12 | Seiten ohne Teil B | 211 (Teil B = S. 31–55, 25 Seiten) | etwa 200 | erfüllt (+5,5 %) |
| T12 | Wörter gesamt / ohne Teil B | 102 669 / 90 458 (Build-Ausgabe) | – | Arbeitsfassung 367 Seiten, jetzt 236 (−36 %) |
| T12 | längste ausführliche Karte | höchstens etwa 1,8 Seiten Text (≤ 763 Wörter). Gemessen per pdftotext-bbox und Sichtprüfung an T6-08, T5-09, T5-10, T11-10, T6-06, T4-09, T9-09, T8-10, T11-04. Bei T6-08, T5-09, T11-10 und T6-06 liegt die Karte physisch auf 3 Seiten, der Text umfasst aber ≈ 1,5–1,8 Seiten. | ≤ 2 Seiten | erfüllt |
| T13 | Karten aus Landkarte Teil 1 als Überschrift | 119 / 119 (108 ausführliche H2 und 11 Kurzkarten T2-10 bis T2-20 als H4) | 100 % | erfüllt. Die Zählweise ist uneinheitlich (Befund 11). |
| T13 | Überschriften mit Kartennummer im Gesamtwerk | 214 (108 ausführlich, 106 Kurzkarten), keine Dubletten | – | – |
| T13 | Kartenverweise (alle `Tn-xx` im Gesamttext) auflösbar | 0 unaufgelöst. B0 bis B9 vorhanden. | 100 % | erfüllt |
| T13 | Inhaltsverzeichnis: Links auf die gedruckte Seite | 152 Links, 152 / 152 landen auf der gedruckten Seite. Das Verzeichnis enthält 108 ausführliche Karten und keine Kurzkarten. | – | erfüllt (Lücke bei Kurzkarten: Befund 1) |
| T16 | docx öffnet / validiert | `unzip -t` ohne Fehler, `python-docx` öffnet, LibreOffice-Konvertierung ohne Fehler (236 S.) | erfüllt | erfüllt |
| T16 | Markdown-Reste im PDF-Text / docx | `**` 0, `#` 0, Escape-Reste 0, «SEKTIONHOCH/QUER» nur im Zwischen-Markdown, nicht in docx/pdf | 0 | erfüllt |
| T16 | ß | nur Gropengießer und Straßner (Autor*innen im Literaturverzeichnis und in «Zum Weiterlesen») | nur Eigennamen | erfüllt |
| T16 | Gender-Stern | 94 Treffer, alle `*in/*innen`, kein Escape-Rest | intakt | erfüllt |
| T16 | Guillemets | 0 gerade und 0 „“-Anführungszeichen im PDF-Text | «…» | erfüllt |
| T16 | Inhaltsverzeichnis anklickbar | docx 151 interne Anker. PDF 152 Link-Annotationen plus Lesezeichenbaum (33 Einträge). | anklickbar | erfüllt |
| T16 | Layout (8 Seiten gerendert) | S. 1, 2, 6, 7, 14 (quer), 36 (Kasten), 131 und 145 bis 147 (Karten), 227 | sauber | erfüllt. Kleinere Mängel in Befund 14. |
| T1 (Zusatz) | interne Vermerke (`messung.py`) | 0 in allen 14 Mustern | 0 | erfüllt (inhaltliche Reste: Befund 4) |
| T2 (Zusatz) | Seitenangaben «(S. …)» (K2) | 33 (nur Effektstärken und Studien) | 0 ausser Fundstelle und Forschung | erfüllt |
| T3 (Zusatz) | «das Buch / laut Buch / im Buch» (K4) | 1 (Anhang-Register, S. 230, «Das Buch nennt den Lernzirkel …») | 0 | 1 Rest (Befund 15) |
| T4 (Zusatz) | Wörter in Quellenklammern (K5) | 0 % | ≤ 1 % | erfüllt |
| T5 (Zusatz) | Zitierformate / Fundstelle je Karte | 1 Format. Jede der 224 Karten und Abschnitte hat genau 1 Fundstelle. | 1 Format, 1 Fundstelle | erfüllt |
| T7 (Zusatz) | Satzlänge Ø / Anteil > 25 Wörter (K9) | 14,8 / 5 % (Median 12) | ≤ 16 / ≤ 10 % | erfüllt |
| T8 (Zusatz) | wörtliche Zitate (K8) | 0,1 % (19 Stellen) | ≤ 1 % | erfüllt |
| T6 (Zusatz) | Pflichtabschnitte (Worum / Wann / So geht's / Darauf achten / Fundstelle) | 108 / 108 | 100 % | erfüllt |
| T14 | Gesamtwert | **77 %** (613 / 800) | ≥ 80 % (E3 b) | **knapp verfehlt** |
| T15 | Lesetest-Simulation | 3 / 3 lösbar, Zeitziel 2 Min. bei (a) und (c) erfüllt, bei (b) nicht sicher (≈ 2,5–4 Min.) | 3 / 3 | bedingt erfüllt |

### T14 je Punkt

| Nr. | Kriterium | Ausgangswert | Ist (AP10) | Ziel (Plan 8.1) | Begründung |
|---|---|---|---|---|---|
| 1 | Leitfragen-Filter | 55 % | **80 %** | ≥ 80 % | Verweislisten sind aus dem Hauptteil gelöst (Situationsregister und ein Anhang-Register von 5 Seiten). Interna, Qualitätschecks und Quellenklammern sind weg. Karten, Kurzkarten und Register zahlen auf die Leitfrage ein. Teil B (12 % der Wörter, nach E7 bewusst erhalten) bleibt teils «nice to know» (B5, B9, 12 Prüfsteine). |
| 2 | Synthese | 35 % | **65 %** | ≥ 60 % | Der Zugang erfolgt über Situationen (Register, Landkarte Teil 2 bis 5). Die Karten sprechen mit eigener Stimme. Die Verknüpfung läuft über «Varianten und Kombinationen» und Landkarte Teil 4. Abzüge gibt es, weil die Kapitelordnung weiter dem Buch folgt, Teil A und Teil B noch «die Autoren» referieren (Befund 5) und das Material in 214 Einzelkarten bleibt. |
| 3 | Absatz-Logik | 55 % | **75 %** | ≥ 75 % | Alle 108 Karten haben die Vorlage mit Kernsatz im Abschnitt «Worum geht es?». Die Listen dienen Schritten und Hinweisen. Abzüge gibt es für 66 % Listenpunkte (2 568 gegenüber 1 325 Absätzen, vorher 64 %), für uneinheitliche Kapiteleinleitungen (Befund 10) und für einzelne dünne Karten (T7-05). |
| 4 | Kritische Einordnung | 10 % | **60 %** | ≥ 60 % (E3 b) | Der Hinweiskasten in B2 nennt drei Kritikquellen und deutet sie für den Unterricht. Die Gebrauchsanleitung verweist darauf. Abzüge gibt es, weil der Kasten nur einmal steht und K12 nur 2 von 38 Hattie-Nennungen mit Einordnung zählt. T3-02 behauptet unkommentiert «Lernwirksamkeit nachgewiesen». Die Quellen konnte ich nicht verifizieren (Befund 6). |
| 5 | «So what?» | 40 % | **75 %** | ≥ 70 % | 13 von 18 Forschungsabschnitten schliessen mit «Für den Unterricht heisst das …». Der Kasten deutet die Werte. 5 Abschnitte haben keinen Deutungssatz (Befund 8). Nur 18 von 108 Karten haben einen Forschungsabschnitt. |
| 6 | Zitat-Disziplin | 75 % | **88 %** | ≥ 90 % | Zitate 0,1 %, S.-Angaben 33, 1 Format, 0 «laut Buch» im Kartentext. Abzüge gibt es für 28 «Autoren / Meyer und Junghans»-Sätze in Teil A und Teil B und für 1 Rest im Register. T11 (Abstand zum Buchtext) war nicht prüfbar. |
| 7 | Lesefluss und Stil | 60 % | **85 %** | ≥ 80 % | Satzlänge Ø 14,8 (Median 12), 5 % über 25 Wörter, Passiv 3 %. Fachbegriffe werden in Klammern erklärt. Einzelne Schachtelsätze bleiben (z. B. T1-04 «Wann passt es?», T11-18). |
| 8 | Quellen-Audit | 65 % | **85 %** | ≥ 85 % | Ein Format, 1 Fundstelle je Karte, Literaturverzeichnis mit 61 Einträgen und Glossar. 2 Einträge ohne Vollangabe (Bauer 2003, Grell & Grell 1980). Die Kasten-Quellen sind vollständig mit DOI, aber nicht online verifiziert. |
| | **Gesamt (ungewichtet)** | ≈ 50 % (49,4) | **77 %** (76,6) | ≥ 80 % | Kein Punkt unter 60 %. Die Summe der Teilziele in Plan 8.1 ergibt nur 75 % (Befund 18). |

---

## 3. Lesetest-Simulation (T15)

Ausgangslage: Lehrperson ohne Vorkenntnis, nur Inhaltsverzeichnis (S. 2 bis 5), Situationsregister (S. 7 bis 12) und Landkarte (S. 13 bis 30). Die Gebrauchsanleitung (S. 6, eine Seite) nennt den Weg «Situationsregister zuerst».

| Aufgabe | Weg (Schritte) | Karte | Ablauf danach erklärbar? | Zeit bis Karte / bis Verständnis |
|---|---|---|---|---|
| (a) Einstieg in ein neues Thema, 10 Minuten, ganze Klasse | 1. Inhaltsverzeichnis, Klick auf «Situationsregister». 2. S. 7, Abschnitt «Einstieg», erste Zeile «Ich will ein neues Thema einführen …». 3. Sechs Karten mit Sozialform und Zeit. «PL, 5–10 Min.» passt: **T4-01 Lehrervortrag**. 4. Die Nummer hat keinen Link. Zurück ins Inhaltsverzeichnis, T4-01 anklicken (S. 106). Das Register liefert weder Link noch Seitenzahl. | T4-01 | **Ja.** Kurzprofil, «Worum geht es?» und 8 nummerierte Schritte mit Funktion, Gliederung, Hörauftrag, Vortrag, Auswertung. Die Dauer steht auf der Karte (5 bis 10 Min.). | ≈ 1,5 Min. / ≈ 3,5 Min. |
| (b) Gruppenarbeit, am Ende sind alle Expert*in für einen Teil | 1. Wie (a), Abschnitt «Erarbeitung», Zeile «Ich will in Gruppen arbeiten lassen» (S. 8/9). 2. Sechs Karten ohne Hinweis auf die Expertenrolle. T9-03 («GA arbeitsteilig») liegt nahe, T5-09 «Gruppenpuzzle» sagt dem Neuling nichts. Alternativ S. 10 «Ich will die Lernenden einander erklären lassen» (T5-06, T5-09, T5-10), ebenfalls ohne Stichwort «Expert*in». 3. Erste Karte T9-03: «jede Gruppe bearbeitet einen anderen Teil». Das ist nicht «alle sind Expert*in». Zurück, T5-09 öffnen. | T5-09 Gruppenpuzzle (wahrscheinlich im 2. Anlauf) | **Ja.** Nach «Worum geht es?» ist die Passung klar (Stamm- und Expertengruppe). Die 4 Schritte haben Zeiten (10–15, 10–20, ca. 30 Min.), dazu Material und Stolpersteine. | ≈ 2,5–4 Min. / ≈ 5–6 Min. **Zeitziel nicht sicher erfüllt.** |
| (c) Klasse unruhig, Beteiligung gerecht regeln | 1. Wie (a). Das Stichwort «unruhig» führt zuerst zu «Ich will eine unruhige Klasse aktivieren» (S. 7, Einstieg: T2-02, T2-01, T2-09 …). Das passt halb, denn es geht um Aktivierung, nicht um Beteiligung. 2. Im Inhaltsverzeichnis fällt «Klassenführung und Klassenklima … S. 11» auf, dort steht die Zeile «Ich will die Beteiligung im Gespräch gerecht regeln» mit T2-17, T4-09 und T1-05. 3. T1-05 wählen (S. 63) oder T2-17 (Kurzkarte, nicht im Inhaltsverzeichnis, siehe Befund 1). | T1-05 Sich melden, Zuhören, Drankommen (T2-17 und T4-09 als Alternativen) | **Ja.** T1-05 beschreibt zwei Rituale in Schritten (Namenskarten-Folienfach, Beratungsplatz) und Hinweise zur Fairness. Der Plenumsteil ist knapp. T2-17 als Kurzkarte erklärt die Ritualregel in einem Absatz (der Stein geht reihum, nur wer ihn hält, spricht). | ≈ 2 Min. / ≈ 4 Min. |

**Ergebnis:** 3 von 3 Aufgaben sind lösbar und der Ablauf ist danach erklärbar. Bei (a) und (c) wird das Zeitziel für das Finden der Karte erreicht, bei (b) nicht sicher. Die Lesenden müssen Kartennummern von Hand im Inhaltsverzeichnis suchen (Befunde 2 und 3). Zwei der ersten drei Treffer bei (a), nämlich T2-12 und T2-15, sind Kurzkarten ohne Schrittfolge und ohne Zeitangabe. Wer dort stehen bleibt, kann den Ablauf nicht erklären (Befund 1). Der echte Lesetest mit David und mindestens einer weiteren Lehrperson steht aus (nicht prüfbar).

---

## 4. Befunde

Schwere: kritisch = blockiert die Freigabe; mittel = vor Weitergabe korrigieren; gering = Feinschliff.

| Nr. | Schwere | Stelle | Ist | Soll (konkret) |
|---|---|---|---|---|
| 1 | mittel | Inhaltsverzeichnis S. 2–5, Kapitel T1–T4, T10, T11 («Kurzkarten») | 106 Kurzkarten (z. B. T1-11 bis T1-43, T2-10 bis T2-20, T3-09 bis T3-26, T11-19 bis T11-44) fehlen im Inhaltsverzeichnis und haben weder Seitenzahl noch Link. 17 von 176 Einträgen im Situationsregister zeigen auf Kurzkarten (u. a. T2-12, T2-15 und T2-17 als Erstreffer bei Aufgaben a und c). Dazu kommen 33 Verweise im Anhang-Register. Die ersten Treffer sind teils Kurzkarten ohne Schritte und ohne Zeitangabe. | Kurzkarten im Inhaltsverzeichnis (eine Ebene tiefer) oder wenigstens «Kurzkarten ab S. x» je Kapitel in der Kapiteleinleitung. Im Situationsregister bei Kurzkarten einen Zusatz wie «(Kurzkarte)» setzen. Erstplatzierte Treffer sollten ausführliche Karten sein. |
| 2 | mittel | Situationsregister S. 7–12, Landkarte S. 13–30, Verweise «→ Tn-xx» in allen Karten | Kartenverweise sind reiner Text. Auf S. 6, 7 und 14 gibt es keinen Link. Die docx hat nur 151 Anker, alle im Inhaltsverzeichnis. Es steht keine Seitenzahl daneben. Wer von der Zeile zur Karte will, muss ins Inhaltsverzeichnis zurück (+ ca. 30 Sek. je Karte). | Mindestens im Situationsregister und in der Landkarte Teil 1: Seitenzahl in Klammern oder interner Link (z. B. Pandoc-Anker). Nach Möglichkeit auch in «Varianten und Kombinationen». |
| 3 | mittel | Situationsregister S. 8/9 «Ich will in Gruppen arbeiten lassen» und S. 10 «… einander erklären lassen» | T5-09 ist als Antwort auf «alle werden Expert*in für einen Teil» nicht erkennbar. Die Zeile nennt nur «(EA → GA → PL, 50–65 Min.)». T9-03 («arbeitsteilig») führt in die Irre. Aufgabe (b) braucht zwei Karten und ≈ 2,5–4 Min. | Zeile um das Stichwort ergänzen, z. B. «T5-09 Gruppenpuzzle (jede*r wird Expert*in für einen Teil und lehrt ihn)». Alternativ eigene Zeile «Ich will, dass alle Expert*in für einen Teil werden». |
| 4 | mittel | Teil A: S. 13 («T0 enthält keine Methodenkarten …»), S. 23 und 27 («Rahmenkapitel T0»), S. 21–26 («Register T5/T7/T8»), S. 13–19 (Überschriften «(Lektion 7)» bis «(Lektion 11)»), S. 28 («In Lektion 11»), S. 25 («nach Kapitel 9.7»), S. 24–25 («eigene Gruppierung», «eigene Ergänzung»), S. 27 («Zusammenfassung in eigenen Worten») | Begriffe und Vermerke der Arbeitsfassung (R5) stehen im Fertigtext. «T0» und «Register Tn» gibt es in der Praxisfassung nicht mehr. Die Lektionsangaben meinen Buchkapitel und kollidieren mit der Schweizer «Lektion» (= Unterrichtsstunde). | «T0» ersetzen durch «Teil B». «Register T5» ersetzen durch «Anhang, Register». Lektions- und Kapitelnummern des Buchs streichen (die Fundstelle trägt sie). Redaktionsvermerke in Klammern entfernen. |
| 5 | mittel | Teil B S. 28–29, 34, 44–46 («Die Autoren …», «Meyer und Junghans …», «Kaiser et al. erklären …»); Teil A (7×) | Teil B hat 22× «Autoren» und 6× «Meyer und Junghans» + Verb. Teil A hat 7× «Autoren». R2 erlaubt dies nur in Fundstelle und «Was die Forschung sagt». E7 verlangt eine sprachliche Überarbeitung nach R2–R6. Das schmälert Punkt 2 und 6. | Autorenverweise im Fliesstext durch Sachaussagen ersetzen. Hinweise wie «ein Modell der Autoren» nur dort belassen, wo sie als Herkunft nötig sind (dann «Modell von Meyer/Junghans» als einmalige Nennung im Abschnitt). |
| 6 | mittel | B2, Kasten S. 36; Gebrauchsanleitung S. 6; T3-02 «Was die Forschung sagt» | Die kritische Einordnung (E3 b) steht genau einmal (Kasten). Von 38 Hattie-Nennungen haben nur 2 eine Einordnung (K12). Die Forschungsabschnitte, z. B. T5-09 (d = 1,20), verweisen nicht auf den Kasten. T3-02 schreibt, die Lernwirksamkeit sei «nachgewiesen» (d = 0,61), ohne Vorbehalt. **Die Quellen (Wecker/Vogel/Hetmanek 2017; Kraft 2020; Simpson 2017) habe ich nicht gegen die Originale geprüft, da der Netzzugang gesperrt war. Sie sind laut E3 von David zu bestätigen.** | Einen kurzen Rückverweis in jedem Forschungsabschnitt mit Hattie-Wert, z. B. «(Einordnung der Werte: → B2)». Die Aussage in T3-02 relativieren. Davids Bestätigung der drei Quellen vor der Weitergabe einholen. |
| 7 | mittel | Gesamtwert T14 | 77 % statt ≥ 80 % (E3 b). Rechnerisch fehlen ≈ 3 Prozentpunkte (Summe der Punkte 613 von 800, nötig 640). | Hebel in dieser Reihenfolge: Befund 6 (Punkt 4, +10 bis 15 %), Befund 5 (Punkt 2 und 6, +5 bis 8 %), Befund 8 (Punkt 5, +5 %), Befund 10 (Punkt 3, +3 %). Danach T14 neu bewerten (Schätzung: 79–82 %). |
| 8 | gering | Karten T3-02, T7-01, T10-01, T10-02, T11-02, jeweils «Was die Forschung sagt» | 5 von 18 Forschungsabschnitten haben keinen Satz «Für den Unterricht heisst das …». T3-02 und T7-01 nennen d-Werte ohne Deutung. | Je einen Deutungssatz ergänzen oder bei T10-02 und T11-02 den Abschnitt ohne Zahl ganz weglassen. |
| 9 | gering | Kurzprofil bei 24 von 108 Karten (z. B. T9-05 «Beginn der Gruppenarbeit», T1-07 «laufend», T11-14 «Planungsebene», T4-03 «wie Lehrervortrag (→ T4-01)») | Die Gebrauchsanleitung S. 6 verspricht «Phase, Sozialform, Zeitbedarf, Vorbereitung, Selbstständigkeit». Bei Rahmen- und Werkzeugkarten stehen nur 1–3 Felder. 9 weitere Kurzprofile weichen im Wortlaut von der Landkarte ab (T2-01, T4-04, T4-09, T6-01, T5-09 u. a.). | In der Gebrauchsanleitung ergänzen: «Bei Rahmen- und Werkzeugkarten fehlen Angaben, die dort nicht sinnvoll sind.» Das Kurzprofil von T4-03 neu formulieren. Landkarte und Karte wörtlich angleichen. |
| 10 | gering | Kapiteleinleitungen T1–T11 | Die Form wechselt: T2 hat Theorie mit fetten Zwischentiteln («Verlauf planen.», «Methodischer Gang.»), T3 Fliesstext, T7 eine Auswahlliste, T9 eine Prosa-Aufzählung der Karten, die die Tabelle «Auf einen Blick» doppelt. «Kurzkarten» gibt es nur in T1–T4, T10, T11. Teil B hat eine Überschrift «Einführung», Teil A und die Kapitel T1–T11 nicht. | Eine Form: 3–5 Sätze Kernaussage, dann «Auf einen Blick», dann «Kurzkarten» (falls vorhanden). Theorie aus T2 nach Teil B oder in Karten verschieben. |
| 11 | gering | Landkarte Teil 1 S. 13 («119 Karten aus T1 bis T11») und Zählweise T13 | Die 119 enthalten 108 ausführliche Karten und 11 Kurzkarten (T2-10 bis T2-20). Die übrigen 95 Kurzkarten stehen nicht in Teil 1. Der Test T13 spricht von «119 ausführlichen Karten». | Satz anpassen: «119 Karten (108 ausführlich, 11 kurz); weitere Kurzkarten stehen am Ende der Kapitel.» Test-Formulierung in Plan 8 berichtigen. |
| 12 | gering | durchgehend (Begriffe) | «Lernende» 631×, «Schülerinnen und Schüler» 53×, «Schüler\*innen» 30× (vor allem Teil B und T1), generisches «der Schüler» (z. B. T1-04, T1-08). Titel und Komposita mit «Lehrer-» (Lehrervortrag 42×, Lehrerfrage 15×) stehen neben «Lehrperson» (497×). «Klassenraum» (42×) und «Klassenzimmer» (18×). «Stunde» und «Lektion» wechseln. Die Anrede «Sie» steht nur im Vorspann, die Karten sind unpersönlich. Das ist einheitlich. | Eine Schreibregel im Glossar festhalten, z. B. «Lernende» als Standard, Schüler\*innen nur bei Rollenbezug. Das generische Maskulin in Beispielen ersetzen. «Stunde» im Sinn von Unterricht durch «Lektion» ersetzen. |
| 13 | gering | deutsche Schulbegriffe im Fliesstext (nur Liste) | Abitur (B6 S. 46, T1-02 S. 59, T7-12), Referendar\*in (11×, u. a. B1, B5, B8, T1-06, T9-05), Klassenarbeiten (T8-09 S. 171), Klausur (B4-Tabelle), Oberstufe (12×), Oberstufenschüler (T1-05), Jahrgangsstufe (B5 S. 45, T4-08, T11-15, T11-18), Bundesländer (T1-02, T11-09, T11-18), Kultusministerkonferenz (B3 S. 38), Vorbereitungsdienst (B4 S. 39), Studienseminar (T11-15 S. 219), Lehramt, Zensur / Zensurengebung (T11-03 S. 201), Schulleiter, Erdkunde (T1-10 S. 74), Facharbeit (Kartentitel T10-05), Schulhof (6×), Elternabend, Zeugniskonferenz; «Stunde» für Lektion: Stundenbeginn (13×), Stundeneröffnung (17×), Stundenschluss, Doppelstunde (6×), Einzelstunde (5×), Unterrichtsstunde, Vertretungsstunde, «45-Minuten-Stunde»; «Grundschule» (26×) neben «Primarschule» (nur im Glossar). | Nur Liste, keine Änderung verlangt. Das Glossar S. 234 deckt 10 Begriffe ab. Es liesse sich um Klassenarbeit, Oberstufe, Jahrgangsstufe, Stunde / Lektion, Bundesländer und Zensur erweitern. |
| 14 | gering | Layout S. 35/36, Landkarte S. 13–19, Situationsregister S. 7–12 | Die Tabelle «Effektstärken» in B2 bricht nach der 3. Zeile um, mit 1 Zeile auf S. 36. In der Landkarte ist die Spalte «Art» fast leer. Im Situationsregister stehen doppelte Zeichen «• →». | Tabelle zusammenhalten (Zeilen nicht trennen). «Art» streichen oder erklären. Eines der beiden Zeichen im Register entfernen. |
| 15 | gering | Anhang-Register S. 230 (Parcours), Glossar S. 233 («Nach Ansicht von Meyer und Junghans …», 2×) | «Das Buch nennt den Lernzirkel daneben, definiert ihn aber nicht.» Das ist die einzige Fundstelle von «das Buch» (K4 = 1). Das Glossar nennt Autoren mehrfach. | Satz im Register streichen oder in Sachaussage fassen. Glossar neutral formulieren. |
| 16 | gering | Literatur S. 234 ff.; «Zum Weiterlesen» (T2-12 u. a.) | 2 Einträge ohne Vollangabe: Bauer (2003), Grell & Grell (1980) (nicht im Verzeichnis des Grundlagenwerks, im Build vermerkt). | Vollangaben beschaffen oder Verweis streichen. |
| 17 | gering | T7-05 Karteikartenabfrage, T11-35 | T7-05 hat unter «Varianten und Kombinationen» nur einen allgemeinen Satz, und das Beispiel wiederholt «Darauf achten». T11-35 ist eine Kurzkarte mit zwei Sätzen und verweist nur weiter. | Verdichten oder mit T7-03 / T11-10 zusammenlegen. |
| 18 | gering | Plan 8.1 und Abschnitt 8 (T14) | Die Teilziele von 8.1 (80, 60, 75, 60, 70, 90, 80, 85) ergeben ungewichtet 75 %, das Gesamtziel ≥ 80 % (E3 b) ist damit nicht aus den Teilzielen ableitbar. | Plan klären: entweder Teilziele anheben (z. B. Punkt 2 auf 70 %, Punkt 5 auf 80 %) oder das Gesamtziel auf 75–77 % senken (Entscheid David). |

**Anzahl:** kritisch 0 · mittel 7 · gering 11 (insgesamt 18).

---

## 5. Bestätigte Punkte

- **T1 bis T5:** Interne Vermerke 0, S.-Angaben auf 33 begrenzt (nur Effektstärken und Studien), Quellenklammern 0 %, 1 Zitierformat, genau 1 Fundstelle je Karte (224 / 224).
- **T6 und T8:** alle 108 ausführlichen Karten tragen die vier Pflichtabschnitte plus Fundstelle. Wörtliche Zitate 0,1 %.
- **T7:** Satzlänge Ø 14,8, Anteil über 25 Wörter 5 %.
- **Teil C:** ohne «das Buch», «laut Buch» oder «Meyer/Junghans schreiben» ausserhalb von Forschungsabschnitten und Fundstellen.
- **Kurzprofile:** Landkarte und Kartenkopf stimmen bei 99 von 108 Karten wörtlich überein, die übrigen Abweichungen sind geringfügig.
- **T12:** Umfang 236 Seiten gesamt und 211 ohne Teil B (≈ +5 % über dem Richtwert). Keine ausführliche Karte über etwa 1,8 Seiten Text.
- **T13:** 119 von 119 Karten der Landkarte als Überschrift vorhanden, alle 214 Kartenüberschriften eindeutig. Kein Verweis `Tn-xx` und kein `B0` bis `B9` bleibt ohne Ziel. Das Inhaltsverzeichnis führt auf die richtige Seite (152 / 152).
- **T16:** docx und PDF technisch einwandfrei. Gender-Stern, Schweizer Schreibung (ß nur in Eigennamen) und Guillemets stimmen. Die Layoutprüfung der acht Seiten war ohne gravierenden Mangel. Titelseite ohne Repository, Commit oder Kürzel, mit «Nur für den eigenen Gebrauch» (E1). Die Landkarte ist im Querformat, der Hinweiskasten in B2 ist als Rahmen eingefügt.
- **Anrede:** Das Handbuch spricht Lesende einheitlich mit «Sie» an (Gebrauchsanleitung, Register, Kasten). Die Karten sind unpersönlich («die Lehrperson», «man»). Die 10 «du / Du»-Treffer stehen in Zitaten, Beispielsätzen und der Rede über das Du in T8 sowie T10. Ein Fall von abweichender Gross- und Kleinschreibung steht in einem Folienbeispiel (S. 127 f. «Wie möchtest Du lernen?»).
- **Aufbau:** Alle 11 Kapitel haben «Auf einen Blick» als fetten Zwischentitel plus Tabelle. Das Situationsregister steht vorn (Abweichung von Plan 6.1 Punkt 7, im Sinn von E6 sinnvoll). Teil 6 «Qualitätscheck» der Landkarte ist entfernt. Das Glossar enthält eine Tabelle zu bundesdeutschen Schulbegriffen.

## 6. Nicht prüfbar

- **T9, T10, T11** (Inhaltstreue, Abstand zum Buchtext): Dafür fehlen das Buch (PDF) und der n-Gramm-Abgleich. Ich habe weder das Buch noch die Arbeitsfassung `karten/` abgeglichen. Punkt 6 des T14 beruht deshalb auf den Messwerten K4, K8 und K2 und auf Stichproben der Lektüre.
- **Quellen des Hinweiskastens** (Wecker/Vogel/Hetmanek 2017; Kraft 2020; Simpson 2017): Der Netzzugang war gesperrt (api.crossref.org, HTTP 403). Die Angaben und DOI sind plausibel, aber nicht verifiziert.
- **T15 mit echten Personen** (David und mindestens eine weitere Lehrperson): Es liegt nur die Simulation vor, die Zeiten sind Schätzungen.
- **Word-Darstellung:** geprüft wurde nur mit LibreOffice 24.2 (PDF-Konvertierung, python-docx). Nicht geprüft sind Microsoft Word, Seitenumbrüche dort und das Aktualisieren der Felder.
- **Barrierefreiheit** (Tagged PDF ist gesetzt, Alt-Texte, Lesereihenfolge): nicht geprüft.
- **Vollständiger Quervergleich** der 214 Karten mit der Landkarte (nur Kurzprofile und Nummern automatisch verglichen). Die Lektüre betraf T1-04, T1-05, T3-05, T5-09 (Auszug im PDF), T7-05, T9-03, T9-05, T11-10, die Kurzkarten T1-26, T1-33, T1-40, T2-12, T2-15, T2-17, T3-15, T3-18, T4-12, T4-16, T11-26, T11-35, T11-41 sowie Vorspann, Situationsregister, Teil A (Anfang, Teil 3), B0, B2 mit Kasten und B6.

# Einschätzung: Methodenhandbuch nach dem Acht-Punkte-Leitfaden

**Gegenstand:** Methodenhandbuch, Arbeitsfassung (Methodenlandkarte M2 + Methodenkarten T0 bis T11), erzeugt aus Commit `68cbaa5`; Word-Datei `handbuch/Methodenhandbuch-Arbeitsfassung.docx` (367 Seiten).
**Datum:** 14. Dezember 2026
**Ergebnis:** **rund 50 %**. Für Lesende in dieser Form **nicht einsetzbar**. Überarbeitung gemäss `../Abarbeitungsplan-Praxisfassung.md`.

---

## 1. Kurzurteil

Das Handbuch ist eine sehr gründliche, sauber belegte Nacherzählung *eines* Buchs (Meyer/Junghans, *Unterrichtsmethoden II*). Es ist aber keine Synthese, die Lesenden die Denkarbeit abnimmt. Der Inhalt ist vorhanden: Rund zwei Drittel des Texts sind ausführliche Methodenkarten mit Ablauf, Rollen, Material, Gelingensbedingungen und Stolpersteinen. Er ist jedoch von Belegen, Buchverweisen, Verweislisten und Prüfvermerken überlagert. Die Stärke des Texts ist die Nachprüfbarkeit, und genau sie geht auf Kosten der Lesbarkeit.

## 2. Annahmen

- **Zielgruppe:** Lehrperson, die eine Methode finden, verstehen und im Unterricht umsetzen will.
- **Leitfrage:** *Welche Methode passt zu meiner Situation, und wie setze ich sie um?*
- **Passung des Leitfadens:** Der Leitfaden ist für wissenschaftliche Texte gedacht, die mehrere Quellen verarbeiten (z. B. ein Forschungsüberblick). Das Handbuch beruht fast ausschliesslich auf einer Quelle. Die Punkte 2, 4 und 5 passen deshalb nur teilweise. Sie wurden trotzdem streng angewendet.
- **Prozentwerte:** Die Werte pro Punkt sind eine Einschätzung. Sie stützen sich auf die Kennzahlen in Abschnitt 4, die per Skript gemessen wurden.

## 3. Bewertung nach den acht Punkten

| Nr. | Kriterium | Erfüllt | Begründung (Kennzahlen siehe Abschnitt 4) | Schwere |
|---|---|---|---|---|
| 1 | Leitfragen-Filter (Fokus) | **55 %** | 67 % des Texts sind ausführliche Karten und zahlen auf die Leitfrage ein. Verweislisten (8 %), Lese- und Aufbauhinweise (3 %) und Qualitätschecks (2 %) tun das nicht. 11 % aller Wörter stehen in Quellenklammern. Teile der Theorie in T0 sind eher «nice to know», etwa die 12 Prüfsteine zur Digitalisierung oder die Kompetenzstufenmodelle. | hoch |
| 2 | Synthese-Check (Vernetzung) | **35 %** | Der Aufbau folgt den Kapiteln des Buchs (T1 = Lektion 7 … T11 = Lektion 11), nicht den Fragen der Lesenden. 1 290-mal steht «das Buch», «laut Buch» oder «im Buch». Das ist das Muster «Autor sagt X». Echte Verknüpfung leistet nur die Methodenlandkarte. | hoch |
| 3 | Orientierungs-Test (Absatz-Logik) | **55 %** | Nur 4 % der Absätze beginnen mit Buch oder Quelle. Die festen Feldbezeichnungen («Kurz erklärt», «Ablauf» …) erleichtern das Überfliegen. Der Text besteht aber überwiegend aus Listen (3 454 Listenpunkte gegenüber 1 959 Fliesstextabsätzen). Überleitungen fehlen weitgehend. | mittel |
| 4 | Kritische Einordnung (Mehrwert) | **10 %** | Hattie wird 50-mal genannt, ohne ein Wort zur bekannten Kritik an seinen Meta-Analysen. Methodische Schwächen von Studien werden nirgends besprochen. Eingeordnet werden nur Unstimmigkeiten innerhalb des Buchs, etwa bei der Werkstattarbeit. | hoch |
| 5 | «So what?»-Test (Relevanz) | **40 %** | Effektstärken stehen meist bei der passenden Methode. Was sie für den eigenen Unterricht bedeuten, wird selten ausgesprochen. Die Zahlen werden berichtet, nicht gedeutet. | hoch |
| 6 | Zitat-Disziplin (Eigenständigkeit) | **75 %** | Längere wörtliche Zitate machen 1,0 % des Texts aus, die 90-%-Vorgabe ist damit erfüllt. Ein Flickenteppich entsteht trotzdem, und zwar durch 3 816 Seitenangaben und die vielen «laut Buch». Ob die Karten stellenweise zu nah am Buchtext formuliert sind, ist nicht gemessen. In Teil 5 der Landkarte hatte Gemini elf solche Stellen gefunden; sie sind behoben. | mittel |
| 7 | Lesefluss- und Stil-Check | **60 %** | Ein Satz hat im Schnitt 19,1 Wörter, im Median 15. 14 % der Sätze haben mehr als 25 Wörter, rund 4 % enthalten ein Passivmuster. Fachbegriffe werden in Klammern erklärt. Belegklammern zerreissen aber viele Sätze. | mittel |
| 8 | Quellen-Audit (Sauberkeit) | **65 %** | Jede Aussage ist belegt, eher zu viel als zu wenig, und ein Glossar ist vorhanden (T0, Abschnitt 11). Die Zitierweise ist aber **nicht einheitlich**. Es gibt vier Formate nebeneinander: «(S. x)», «(Meyer/Junghans, Unterrichtsmethoden II, …, S. x)», «(9.5.4, S. x)» und dazu eine «Fundstelle»-Zeile pro Karte. | mittel |
| | **Gesamt (ungewichtet)** | **≈ 50 %** | | |

## 4. Kennzahlen (Messung)

Gemessen mit `handbuch/werkzeuge/messung.py` am Text der Word-Datei und an den Markdown-Quellen in `karten/`. Wiederholbar mit:

```
python3 unterrichtsmethoden-teil-2/handbuch/werkzeuge/messung.py unterrichtsmethoden-teil-2/handbuch/Methodenhandbuch-Arbeitsfassung.docx
```

### 4.1 Kennzahlen am Text

| Kennzahl | Wert |
|---|---|
| K1 Wörter gesamt | 165 851 |
| K2 Seitenangaben «(S. …)» | 3 816 |
| K3 voller Quellenname «Meyer/Junghans, Unterrichtsmethoden II» | 905 |
| K4 «das Buch» / «laut Buch» / «im Buch» | 1 290 |
| K5 Anteil Wörter in Quellenklammern | 11 % (18 220 Wörter) |
| K6 Listenpunkte / Fliesstextabsätze | 3 454 / 1 959 |
| K7 Absätze, die mit Buch/Quelle beginnen | 79 (4 %) |
| K8 Anteil längerer wörtlicher Zitate (≥ 6 Wörter in «») | 1,0 % (201 Stellen) |
| K9 Satzlänge Ø / Median / Anteil > 25 Wörter | 19,1 / 15 / 14 % |
| K10 Sätze mit Passivmuster | 4 % |
| K11 Zitierformate | «(S. x)» 3 816 · «(Meyer/Junghans, UM II, …, S. x)» 662 · «(9.5.4, S. x)» 446 · «Fundstelle:»-Zeilen 189 |
| K12 Hattie-Nennungen / davon mit kritischer Einordnung | 50 / 0 |

### 4.2 Aufteilung der Kartendateien T0–T11 nach Abschnittsart

| Abschnittsart | Wörter | Anteil |
|---|---|---|
| Ausführliche Karten | 109 298 | 67 % |
| Theorie/Einordnung (v. a. T0) | 20 423 | 13 % |
| Verweislisten | 12 336 | 8 % |
| Kurzkarten | 10 936 | 7 % |
| Lese-/Aufbauhinweise, Übersichten | 5 202 | 3 % |
| Qualitätschecks | 4 023 | 2 % |
| **Summe** | **162 218** | |

### 4.3 Interne Vermerke im Text (Ziel in einer Fassung für Lesende: 0)

| Art | Treffer | Beispiele und Orte |
|---|---|---|
| PDF-Hinweise | 9 | «gedruckte Seite = PDF-Seite minus 2», «Textlayer des PDF», «Ausklapptafeln auf PDF-Seite 499 und 501» (T0 Lesehilfe, Quellenzeile T8, Qualitätschecks) |
| Repository / GitHub | 2 | Titelseite «Repository davidbasic1991/Hilbert-Meyer» |
| Commit-Nummern | 3 | Titelseite, Kopf der Landkarte, Teil 6 der Landkarte |
| Branch «main» | 1 | Kopf der Landkarte |
| Dateipfade (.md) | 20 | Legende der Landkarte, Teil 5 der Landkarte, T0 Abschnitt 10.1 |
| Inventardateien | 59 | «Inventar-Blöcke 1 bis 3», `block00c_Landkarte-Nr2.md`, `block05_L8.md` (T0, T3) |
| Kürzel Q3 / N7 | 7 | Titelseite, Kopf und Teil 6 der Landkarte, Qualitätschecks |
| Etappe (Projekt) | 1 | Kopf der Landkarte «Etappe M2» |
| Gemini / Gegenprüfung | 3 | Teil 6 der Landkarte (Überarbeitungsvermerk mit Commit) |
| Qualitätscheck | 15 | Schlussabschnitt jeder Kartendatei, Teil 6 der Landkarte |
| Abgedeckt-Vermerke | 12 | Qualitätschecks |
| Lektorats-/Prüfvermerke | 3 | «Zusätzlich gelesen», «Nicht übernommen», «ein Abgleich mit dem gedruckten Buch hat nicht stattgefunden» |
| Platzhalter-Hinweise | 4 | Lese- und Aufbauhinweise |
| Skript-Hinweise | 1 | Teil 6 der Landkarte |

Unbedenkliche Treffer bei der Suche: «David» (David Ausubel), «Etappe» im Gruppenpuzzle, Namen von Lehrpersonen aus den Buchbeispielen, «ß» nur im Autorennamen Gropengießer.

## 5. Beispiel für das Kernproblem

Karte T9-02, Arbeitsfassung:

> Im Austausch mit gemeinsamen oder abweichenden Positionen lassen sie sich **laut Buch** in der Gruppe besser erarbeiten als im Plenum **(Meyer/Junghans, Unterrichtsmethoden II, 10.2.2, S. 397).**

Für Lesende genügt:

> Im Austausch über gemeinsame und abweichende Positionen gelingt das in der Gruppe besser als im Plenum.

## 6. Ursache

Die Karten wurden als quellentreuer Auszug geschrieben. Die Regel lautete, nichts zu erfinden und jede Aussage dem Buch zuzuordnen, damit die Prüfungen gegen Q3 möglich waren. Die Prüfbarkeit war aber ein Mittel und nicht das Ziel. Im Lauf der Etappen hat sich die Arbeit dennoch immer stärker nach der Prüfbarkeit ausgerichtet als nach den Lesenden. Beim Erstellen der Word-Datei wurden die Arbeitsdateien zudem ungefiltert übernommen, ohne Zielgruppe und Weitergabe zu klären. Dadurch stehen interne Vermerke in einem Dokument, das wie eine Fassung zur Weitergabe aussieht.

## 7. Erwartete Wirkung einer Überarbeitung

| Bereich | Massnahme | Erwartung |
|---|---|---|
| Punkte 1, 3, 6, 7, 8 | Quellenklammern und interne Vermerke entfernen, eine einheitliche Fundstelle pro Karte, Sätze ohne «laut Buch», neue Kartenvorlage für Lesende | Gesamt etwa 65–70 % |
| Punkte 2, 4, 5 | nach Situationen der Lesenden ordnen, Wirkungsangaben deuten, kritische Einordnung (z. B. zu Hattie) | nur mit zusätzlicher Literatur voll erreichbar; Entscheid E3 im Abarbeitungsplan |

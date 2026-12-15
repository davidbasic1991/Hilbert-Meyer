# Einschätzung: Gesamthandbuch mit Praxisleitfaden nach dem Acht-Punkte-Leitfaden

**Gegenstand:** `etappe-4/Gesamthandbuch_Quellen-Meyer.md`. Das ist die Fassung mit ausgeschriebenen Quellen, aus der `Gesamthandbuch.pdf` und `Gesamthandbuch.docx` gebaut sind. Zum Vergleich wurde auch `Gesamthandbuch.md` gemessen (Fassung mit Kürzeln Q1–Q4).
**Datum:** 15. Dezember 2026
**Ergebnis:** **rund 53 %**. Für Lesende in dieser Form **nicht einsetzbar**. Überarbeitung gemäss `Abarbeitungsplan-Praxisfassung.md`.

---

## 1. Kurzurteil

Das Gesamthandbuch ist besser aufgebaut als das Methodenhandbuch. Es ordnet nach Themen (Zehnerkatalog, Planungsschritte) und nicht nach Büchern. Es hat einen eigenen Praxisteil (Teil 5, Unterrichtsleitfaden) und in jedem Teil-2-Kapitel einen Kasten «Was heisst das für meinen Unterricht?». Es leidet aber am gleichen Grundproblem: Der Inhalt ist von Belegen überlagert. 13 % aller Wörter stehen in Quellenklammern. Ausgerechnet der Praxisteil ist mit 22 % am stärksten belastet. Dazu kommen lange Sätze (31 % über 25 Wörter), das Muster «Meyer nennt … / *Unterrichtsmethoden II* argumentiert …», mehr als 200 verschiedene Belegformen und uneingeordnete Hattie-Werte.

## 2. Annahmen

- **Zielgruppe:** Lehrperson, die Unterricht nach Meyer planen, durchführen und auswerten will.
- **Leitfrage:** *Wie plane, gestalte und reflektiere ich guten Unterricht, und was sagt Meyer dazu Entscheidendes?*
- **Passung des Leitfadens:** Das Gesamthandbuch verarbeitet vier Quellen. Der Leitfaden passt hier besser als beim Methodenhandbuch, vor allem Punkt 2 (Synthese).
- **Prozentwerte:** Die Werte pro Punkt sind eine Einschätzung. Sie stützen sich auf die Kennzahlen in Abschnitt 4, die per Skript gemessen wurden.

## 3. Bewertung nach den acht Punkten

| Nr. | Kriterium | Erfüllt | Begründung (Kennzahlen siehe Abschnitt 4) | Schwere |
|---|---|---|---|---|
| 1 | Leitfragen-Filter (Fokus) | **55 %** | Leitfaden (18 %) und Anhang mit Checkliste und Planungsraster sind eng an der Leitfrage. Teil 2 macht fast die Hälfte aus (46 %) und enthält Kapitel, die der eigene Qualitätscheck als Kürzungskandidaten nennt (z. B. 2.9 Professionstheorien). Anhang 6.4 gibt Listen «im Wortlaut» wieder (24 Stellen). 13 % aller Wörter stehen in Quellenklammern. | hoch |
| 2 | Synthese-Check (Vernetzung) | **55 %** | Die Gliederung ist thematisch, das ist eine Stärke. Innerhalb der Absätze reihen sich die Quellen aber oft nebeneinander: «Guter Unterricht sagt X (Beleg). *Unterrichtsmethoden II* argumentiert genauso (Beleg).» Das Muster «Quelle als Erzähler» kommt 125-mal vor. | hoch |
| 3 | Orientierungs-Test (Absatz-Logik) | **55 %** | Der Leitfaden ist klar in Phasen und Schritte gegliedert. Insgesamt überwiegen aber Listen (1 004 Listenpunkte gegenüber 523 Fliesstextabsätzen). Kernsätze werden oft von Belegklammern unterbrochen. | mittel |
| 4 | Kritische Einordnung (Mehrwert) | **30 %** | Ansätze sind vorhanden: Kapitel 2.2 «Empirische Befunde richtig lesen», offen benannte Uneinheitlichkeiten (SCHOLASTIK 51/52 Klassen, Hattie-Werte je nach Auflage). Die 30 Hattie-Nennungen stehen aber ohne Einordnung der bekannten Kritik an den Meta-Analysen. | hoch |
| 5 | «So what?»-Test (Relevanz) | **60 %** | 11 Kästen «Was heisst das für meinen Unterricht?» und der Leitfaden übersetzen in die Praxis. Einzelne Befunde und Effektstärken im Fliesstext bleiben trotzdem ungedeutet. | mittel |
| 6 | Zitat-Disziplin (Eigenständigkeit) | **65 %** | Längere wörtliche Zitate machen 1,5 % des Texts aus (103 Stellen). Dazu kommen 24 Passagen, die Listen und Abfolgepläne «im Wortlaut» wiedergeben, vor allem in Anhang 6.4 (Anhang insgesamt 24 % des Texts). | mittel |
| 7 | Lesefluss- und Stil-Check | **45 %** | Ein Satz hat im Schnitt 23,2 Wörter, im Median 19. **31 % der Sätze haben mehr als 25 Wörter.** Das ist deutlich schlechter als beim Methodenhandbuch. Belegklammern verlängern und zerreissen die Sätze zusätzlich. Mindestens ein Satz bricht ab: «…klafft eine Differenz: (Meyer, Guter Unterricht, Merkmal 8, S. 135).» | hoch |
| 8 | Quellen-Audit (Sauberkeit) | **60 %** | Alles ist belegt, ein Glossar (36 Begriffe) und ein Quellenverzeichnis sind vorhanden. Die Belegform ist aber **nicht einheitlich**: 213 verschiedene Varianten (nach Normalisierung der Zahlen), davon 11 häufige, z. B. «Kap. 3.2», «Merkmal 8», «Lektion 8.6», «Landkarte Nr. 3». Es gibt zwei parallele Fassungen des Buchs mit unterschiedlicher Zitierweise (Kürzel bzw. ausgeschrieben). | mittel |
| | **Gesamt (ungewichtet)** | **≈ 53 %** | | |

## 4. Kennzahlen (Messung)

Gemessen mit `etappe-4/werkzeuge/messung.py`. Wiederholbar mit:

```
python3 etappe-4/werkzeuge/messung.py etappe-4/Gesamthandbuch_Quellen-Meyer.md
```

### 4.1 Kennzahlen am Text

| Kennzahl | Quellen-Meyer.md (massgeblich) | Gesamthandbuch.md (Kürzel) |
|---|---|---|
| K1 Wörter gesamt | 70 592 | 67 939 |
| K2 Quellenklammern | 1 092 | 1 107 |
| K3 Seitenangaben «S. …» | 1 307 | 1 308 |
| K4 Quelle als Erzähler («Meyer nennt», «so Meyer», «*Unterrichtsmethoden II* argumentiert», «laut Q2» …) | 125 | 180 |
| K5 Anteil Wörter in Quellenklammern | 13 % (9 140 Wörter) | 10 % |
| K6 Listenpunkte / Fliesstextabsätze | 1 004 / 523 | 1 004 / 516 |
| K8 Anteil längerer wörtlicher Zitate (≥ 6 Wörter in «») | 1,5 % (103 Stellen) | 1,6 % |
| K9 Satzlänge Ø / Median / Anteil > 25 Wörter | 23,2 / 19 / 31 % | 20,8 / 18 / 25 % |
| K10 Sätze mit Passivmuster | 3 % | 2 % |
| K11 verschiedene Belegformen / davon ≥ 10 Vorkommen | 213 / 11 | 222 / 10 |
| K12 Hattie-Nennungen / davon mit kritischer Einordnung | 30 / 0 | 30 / 1 |
| K13 Kästen «Was heisst das für meinen Unterricht?» | 11 | 11 |
| K14 Passagen «im Wortlaut» | 24 | 24 |

### 4.2 Aufteilung und Belegdichte nach Teilen (Quellen-Meyer.md)

| Teil | Wörter | Anteil am Buch | Quellenklammern | Wörter in Klammern |
|---|---|---|---|---|
| Teil 0: Einstieg | 884 | 1 % | 8 | 8 % |
| Teil 1: Management Summary | 797 | 1 % | 19 | **29 %** |
| Teil 2: Kernaussagen der drei Meyer-Bücher | 32 786 | 46 % | 608 | 14 % |
| Teil 3: Anforderungen aus Meyers Unterrichtsplanung | 4 792 | 7 % | 104 | 14 % |
| Teil 4: Glossar | 1 972 | 3 % | 36 | **32 %** |
| Teil 5: Unterrichtsleitfaden | 12 553 | 18 % | 305 | **22 %** |
| Teil 6: Anhang | 16 831 | 24 % | 12 | 1 % |

### 4.3 Interne Vermerke im Text (Ziel in einer Fassung für Lesende: 0)

| Art | Treffer | Beispiele |
|---|---|---|
| PDF-Hinweise | 4 | «Die Landkarte Nr. 3 ist am Ende der PDF enthalten (PDF-Seite 275)» (Anhang 6.4) |
| Hinweise auf Notizen | 2 | «der Wert ist in der Notiz am Bild abgelesen» (Teil 2), «lässt sich aus den Notizen nicht sagen» |
| Hinweise auf Auszüge | 6 | «Teil I mit den Lektionen 1–4 fehlt im Auszug», «die Achte Lektion bricht … ab» (Quellenverzeichnis, Teil 3 «Grenzen des Auszugs») |
| Bauplan | 1 | «Anders als der Bauplan-Entwurf behauptete, …» (Teil 2) |

Hinzu kommt ein Gestaltungsproblem: Es gibt zwei parallele Fassungen (`Gesamthandbuch.md` mit Kürzeln Q1–Q4, `Gesamthandbuch_Quellen-Meyer.md` ausgeschrieben).

## 5. Beispiel für das Kernproblem

Teil 2, Merkmal 8 «Intelligentes Üben», Arbeitsfassung:

> Üben in der Schule ist etwas anderes als Üben zu Hause: Es wird zu einem sozialen Prozess, in dem Erfolge gesehen und anerkannt und Misserfolge konstruktiv bearbeitet werden **(Meyer, Guter Unterricht, Merkmal 8, S. 136)**. Wird das Üben in die Hausaufgaben «privatisiert», schafft das vor allem für leistungsschwächere Lernende und solche aus schwierigem sozialem Umfeld Probleme **(Meyer, Guter Unterricht, Merkmal 8, S. 137)**. ***Unterrichtsmethoden II* argumentiert genauso:** Besonders mit Rücksicht auf Lernende ohne stützendes Elternhaus soll regelmässig im Unterricht geübt werden **(Meyer/Junghans, Unterrichtsmethoden II, Lektion 8.6, S. 285).**

Für Lesende genügt:

> Im Unterricht wird Üben zu einem gemeinsamen Prozess: Erfolge werden gesehen, Fehler werden besprochen. Wer das Üben in die Hausaufgaben auslagert, benachteiligt vor allem leistungsschwächere Lernende und Kinder ohne Unterstützung zu Hause. Deshalb gehört regelmässiges Üben in den Unterricht.
> *Belege: Meyer, Guter Unterricht, Merkmal 8, S. 136–137; Meyer/Junghans, Unterrichtsmethoden II, Lektion 8.6, S. 285.*

## 6. Ursache

Dieselbe wie beim Methodenhandbuch: Das Gesamthandbuch ist auf Prüfbarkeit gegen die Notizen N1–N4 hin geschrieben. Laut eigenem Qualitätscheck wurden rund 726 Fundstellen, alle Zahlen und 92 Namenszuschreibungen geprüft. Die Belege stehen deshalb direkt im Satz. Die Prüfbarkeit wurde zum Massstab, die Lesenden kamen zu kurz.

## 7. Erwartete Wirkung einer Überarbeitung

| Bereich | Massnahme | Erwartung |
|---|---|---|
| Punkte 1, 3, 6, 7, 8 | Belege aus dem Satz in eine Belegzeile pro Abschnitt verschieben, Sätze kürzen, eine einheitliche Belegform, Interna entfernen, Wortlaut-Listen im Anhang verdichten | Gesamt etwa 70 % |
| Punkte 2, 4, 5 | Quellen im Satz verschmelzen statt aneinanderreihen, Effektstärken deuten, kritische Einordnung (z. B. zu Hattie) | mit zusätzlicher Literatur über 80 %; Entscheid G-E3 im Abarbeitungsplan |

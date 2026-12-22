# Abarbeitungsplan: vom Arbeitsstand zur Praxisfassung des Methodenhandbuchs

**Stand:** 14. Dezember 2026 · **Ausgangsstand:** Commit `68cbaa5` (Methodenlandkarte M2 + Methodenkarten T0 bis T11)
**Status:** offen. Das Handbuch ist in der jetzigen Form für Lesende **nicht einsetzbar**.
**Zugehörige Unterlagen:**
- `pruefung/Einschaetzung-Leitfaden-Lesbarkeit.md`: Bewertung nach dem Acht-Punkte-Leitfaden mit allen Kennzahlen
- `handbuch/Methodenhandbuch-Arbeitsfassung.md` und `.docx`: das heutige Gesamtbuch (Ausgangsmaterial)
- `handbuch/M2-Methodenlandkarte.docx` und `M2-Methodenlandkarte.md`: die Methodenlandkarte
- `handbuch/werkzeuge/`: Build- und Messskripte

---

## 1. Ziel

Ein Methodenhandbuch für **Lehrpersonen**. Es beantwortet eine Leitfrage:

> **Welche Methode passt zu meiner Situation, und wie setze ich sie um?**

Wer eine Methode nachschlägt, soll in etwa zwei Minuten wissen, worum es geht, wann sie passt, wie sie Schritt für Schritt abläuft und worauf zu achten ist. Inhaltlich bleibt das Handbuch an Meyer/Junghans, *Unterrichtsmethoden II*, gebunden. Es spricht aber selbst und erzählt nicht nach, was das Buch sagt.

## 2. Ausgangslage in Kürze

- Die **Arbeitsfassung** (367 Seiten Word, rund 166 000 Wörter) ist eine sehr gründliche, sauber belegte Nacherzählung des Buchs. Inhalt ist vorhanden: 67 % sind ausführliche Karten mit Ablauf, Rollen, Material, Gelingensbedingungen und Stolpersteinen.
- Dieser Inhalt ist überlagert von 3 816 Seitenangaben, 905 vollen Quellennamen, 1 290-mal «das Buch / laut Buch / im Buch», Verweislisten (8 %), Qualitätschecks (2 %) und rund 140 internen Vermerken. 11 % aller Wörter stehen in Quellenklammern.
- **Bewertung nach dem Leitfaden: rund 50 %** (Details: `pruefung/Einschaetzung-Leitfaden-Lesbarkeit.md`).
- **Ursache:** Die Karten wurden als quellentreuer Auszug für die Prüfung gegen Q3 geschrieben. Die Prüfbarkeit war ein Mittel, wurde aber im Lauf der Etappen zum leitenden Massstab. Beim Erstellen der Word-Datei wurden die Arbeitsdateien zudem ungefiltert übernommen, ohne Zielgruppe und Weitergabe zu klären.

## 3. Fragen aus dem Gespräch und bestätigte Befunde

Die Fragen vom 14. Dezember 2026 und die Antworten darauf. Sie bestätigen den Befund **mehrheitlich mit hoher Schwere**.

| Nr. | Frage | Antwort / Befund | Schwere |
|---|---|---|---|
| F1 | Werden die Methoden in der Landkarte beschrieben? | Nein. Die Landkarte ist ein Wegweiser: Hauptziel als Stichwort, Einordnung, Kartennummer. Beschreibungen stehen nur in den Karten T1–T11. | mittel |
| F2 | Wo sind die Karten T1–T11, gibt es sie als Word? | In `karten/` als Markdown. Eine Word-Fassung gab es nicht. `etappe-4/Gesamthandbuch.docx` ist ein älteres, anderes Produkt. | gering |
| F3 | Was ist das Lückenverzeichnis? | Eine interne, veraltete Arbeitsliste («Nur für David, nicht Teil des Buchs», Stand vor der Bereinigung). Sie gehört nicht ins Handbuch. | gering |
| F4 | Stehen im Handbuch Dinge, die nicht nach aussen gehen sollten? | **Ja.** Hinweise auf die PDF-Fassung des Buchs, Qualitätschecks und Prüfvermerke (inkl. Gemini-Gegenprüfung), Repository-Name, Commit-Nummern, Dateipfade, Inventardateien, die Kürzel Q3 und N7 (Befunde B1–B3). | **hoch** |
| F5 | Wieso ist das so? | Die Arbeitsfassung ist auf Prüfbarkeit gebaut, und der Word-Export hat sie ohne Filter für Lesende übernommen. Versäumnis: Zielgruppe und Weitergabe wurden vor dem Bauen nicht geklärt. | **hoch** |
| F6 | Besteht der Text nur aus «das Buch beschreibt es so», aus Verweisen und Internem, ohne echten Inhalt? | **Teilweise ja.** Inhalt ist vorhanden (67 % ausführliche Karten), aber massiv überladen (Kennzahlen siehe Abschnitt 2). Der Text liest sich wie eine Belegsammlung *über* das Buch. | **hoch** |
| F7 | Ist das Ziel nicht ein Buch für menschliche Lesende? Wie liest es sich als Leser? | Ja, das war das Ziel. Als Leser ist das Handbuch mühsam: Die Informationen müssen aus Belegsätzen herausgeschält werden, Verweislisten und Prüfnotizen stören, 367 Seiten ermüden. Die Prüfbarkeit war Mittel, nicht Ziel. | **hoch** |
| F8 | Wie schneidet es nach dem Acht-Punkte-Leitfaden ab? | **Rund 50 %.** Schwach bei Synthese (35 %), kritischer Einordnung (10 %) und Relevanz (40 %), mittel bei Fokus, Absatz-Logik und Stil, gut bei Zitat-Disziplin (75 %). | **hoch** |

## 4. Befundliste

| ID | Befund | Ort | Schwere | Arbeitspaket | Test |
|---|---|---|---|---|---|
| B1 | Hinweise auf die PDF-Fassung des Buchs («PDF-Seite minus 2», «Textlayer des PDF», «Ausklapptafeln auf PDF-Seite 499/501») | T0 Lesehilfe, Quellenzeile T8, Qualitätschecks | hoch | AP1, AP3 | T1 |
| B2 | Projektinterna: Repository-Name, Commit-Nummern, «main», «Etappe M2», «N7», «Q3», Dateipfade, Inventardateien (`block…md`) | Titelseite, Kopf, Legende und Teil 5/6 der Landkarte, T0 Abschnitt 10, T3 | hoch | AP1, AP6 | T1 |
| B3 | Qualitätschecks und Prüfvermerke («Abgedeckt», «Zusätzlich gelesen», «Nicht übernommen», Überarbeitungsvermerk zur Gemini-Gegenprüfung) | Schluss jeder Kartendatei, Teil 6 der Landkarte | hoch | AP1 | T1 |
| B4 | Belegdichte: 3 816 Seitenangaben, 905 volle Quellennamen, 11 % der Wörter in Quellenklammern | alle Karten | hoch | AP3 | T2, T4 |
| B5 | Das Buch als Erzähler: 1 290-mal «das Buch / laut Buch / im Buch». Muster «Autor sagt X» statt eigener Aussage | alle Karten | hoch | AP3 | T3 |
| B6 | Verweislisten (8 %): Methoden, die das Buch nur erwähnt, ohne Erklärung | T1–T11 | mittel | AP4 | T12 |
| B7 | Ordnung nach Buchkapiteln statt nach Situationen der Lesenden; Synthese nur in der Landkarte | Gesamtaufbau | hoch | AP8 | T14, T15 |
| B8 | Keine kritische Einordnung: Hattie wird 50-mal genannt, keine Einordnung der Kritik, keine Diskussion methodischer Schwächen | T0, T5, T11 u. a. | hoch | AP7 (Entscheid E3) | T14 |
| B9 | Wirkungsangaben werden berichtet, nicht gedeutet («So what?» fehlt) | Felder «Wofür geeignet» | mittel | AP3, AP7 | T14 |
| B10 | Vier Zitierformate nebeneinander: «(S. x)», «(Meyer/Junghans, UM II, …, S. x)», «(9.5.4, S. x)», «Fundstelle:» | alle Karten | mittel | AP3 | T5 |
| B11 | Listenlastigkeit (3 454 Listenpunkte gegenüber 1 959 Absätzen), kaum Überleitungen | alle Karten | mittel | AP3 | T6 |
| B12 | Umfang (367 Seiten); T0-Theorie teils «nice to know» (12 Prüfsteine zur Digitalisierung, Kompetenzstufenmodelle, Planungsraster) | T0, gesamt | mittel | AP5 | T12 |
| B13 | Nähe zum Buchtext in den Karten nicht gemessen (in Teil 5 der Landkarte waren elf zu nahe Stellen gefunden und behoben worden) | alle Karten | mittel | AP3 | T11 |
| B14 | Urheberrecht: Das Handbuch gibt ein veröffentlichtes Buch sehr detailliert wieder. Bei Weitergabe oder Veröffentlichung ist zu klären, was zulässig ist (keine Rechtsberatung). | gesamt | hoch | AP0 (Entscheid E1) | – |
| B15 | Der Word-Build hat keinen Filter für Lesende; Arbeitsdateien gehen 1:1 ins Dokument | `handbuch/werkzeuge/build_handbuch.js` | hoch | AP1 | T1 |
| B16 | Längere Satzlänge: Ø 19,1 Wörter, 14 % über 25 Wörter, Belegklammern zerreissen Sätze | alle Karten | mittel | AP3 | T7 |

Erledigt bzw. nur zur Information:
- Das Inhaltsverzeichnis-Feld blieb im Export leer; es wurde durch eine feste, anklickbare Übersicht ersetzt.
- T11 ist im Gesamtbuch enthalten, obwohl die Anfrage «T0 bis T10» lautete, weil die Landkarte auf T11 verweist.
- Das Lückenverzeichnis ist bewusst ausgeschlossen.
- In T2 und T7 heissen einige Karten «Kurzkarte», sind aber als `### Karte` formatiert. Für die Praxisfassung ist das in AP4 zu vereinheitlichen.

## 5. Offene Grundsatzentscheidungen (vor dem Start zu klären)

| ID | Frage | Optionen | Empfehlung |
|---|---|---|---|
| E1 | **Verwendung und Weitergabe** | (a) nur eigener Gebrauch · (b) Kollegium / Schule · (c) breitere Weitergabe oder Veröffentlichung | Vor (b) oder (c) urheberrechtlich klären (B14). Davon hängt ab, wie detailliert die Praxisfassung den Buchinhalt wiedergeben darf. |
| E2 | **Zwei Fassungen** | Arbeitsfassung bleibt als Beleggrundlage unverändert, die Praxisfassung entsteht neu in eigenem Ordner · oder Umbau in den bestehenden Dateien | Zwei Fassungen. Ordner `unterrichtsmethoden-teil-2/praxisfassung/`. |
| E3 | **Kritische Einordnung (Leitfaden Punkt 4)** | (a) keine zusätzliche Literatur, Punkt 4 bleibt bewusst begrenzt · (b) knapper Hinweiskasten zu Grenzen der Effektstärken mit 1–2 zusätzlichen Quellen · (c) systematische Einordnung mit weiterer Literatur | (b). Bleibt im Rahmen und behebt B8 sichtbar. |
| E4 | **Belegform in der Praxisfassung** | eine Fundstelle pro Karte am Ende · Kurzbelege «(S. x)» nur bei Zahlen und Studien · bisherige Belegdichte | Eine Fundstelle pro Karte. Zusätzlich «(S. x)» nur bei Effektstärken und Studienergebnissen. Die Kennzeichnung «(aus dem Textzusammenhang)» entfällt; die Rückverfolgung läuft über die Arbeitsfassung. |
| E5 | **Umfang** | Ziel pro ausführlicher Karte · Umgang mit Kurzkarten und Verweislisten | Ausführliche Karte höchstens 2 Seiten. Kurzkarten 3–5 Sätze. Verweislisten werden als Register im Anhang zusammengefasst oder gestrichen. Gesamtziel etwa 200 Seiten. |
| E6 | **Ordnung** | Buchkapitel (T1–T11) behalten, Zugang über Landkarte · Neuordnung nach Unterrichtssituationen | Kapitelordnung behalten, dazu ein Situationsregister («Ich will …» → Karten) und die Landkarte als Hauptzugang. |
| E7 | **T0-Theorie** | vollständig · gekürzt auf «Grundlagen der Methodenwahl» · ganz in die Landkarte (Teil 5) überführen | Kürzen auf etwa 10–15 Seiten, Doppelungen mit Teil 5 der Landkarte zusammenführen. |
| E8 | **Ausgabeformat** | Word · Word und Markdown · zusätzlich PDF | Markdown als Quelle, Word (und bei Bedarf PDF) als Ausgabe. |

## 6. Zielbild der Praxisfassung

### 6.1 Aufbau des Gesamtwerks

1. Titelseite (ohne Repository, Commit, Kürzel)
2. Anklickbare Inhaltsübersicht
3. Kurze Gebrauchsanleitung (eine Seite): So findest du die passende Methode
4. **Teil A: Methodenlandkarte** (Teile 1–5; Teil 6 «Qualitätscheck» nur in der Arbeitsfassung)
5. **Teil B: Grundlagen der Methodenwahl** (gekürztes T0, siehe E7)
6. **Teil C: Methodenkarten T1–T11** in der neuen Kartenvorlage
7. Anhang: Situationsregister, Glossar, Register der nur erwähnten Methoden (falls E5), Literatur

### 6.2 Kartenvorlage (verbindlich für jede ausführliche Karte)

```
## T5-09 Gruppenpuzzle
Kurzprofil: Erarbeitung · GA (Stamm- und Expertengruppen) · 50–65 Min. · Vorbereitung hoch · Selbstständigkeit hoch

### Worum geht es?            2–4 Sätze, eigene Worte, ohne «das Buch»
### Wann passt es?            Ziele, Situationen, Voraussetzungen der Klasse
### So geht's                 nummerierte Schritte mit Zeitangaben
### Material und Vorbereitung
### Darauf achten             Gelingensbedingungen und Stolpersteine zusammengeführt, als Hinweise
### Varianten und Kombinationen   mit Kartennummern
### Was die Forschung sagt    nur wo vorhanden: Befund + Bedeutung für den Unterricht (+ Einordnung nach E3)
### Beispiel                  kurz
Fundstelle: Meyer/Junghans, Unterrichtsmethoden II, Abschnitt 9.5.5, S. 332–336.
```

Das Kurzprofil wird aus Teil 1 der Methodenlandkarte übernommen, damit beide Teile übereinstimmen.

### 6.3 Regeln für die Überarbeitung

| ID | Regel |
|---|---|
| R1 | **Inhaltstreue:** Keine Aussage ohne Grundlage in der Arbeitsfassung. Zahlen (Zeiten, Gruppengrössen, Klassenstufen, Effektstärken) bleiben unverändert. |
| R2 | **Eigene Stimme:** kein «das Buch», «laut Buch», «im Buch», «Meyer/Junghans schreiben» im Kartentext. Ausnahmen: Fundstelle und Abschnitt «Was die Forschung sagt». |
| R3 | **Eigene Worte:** höchstens ein wörtliches Zitat pro Karte, unter 15 Wörtern, nur für Definitionen. Keine Sätze, die den Buchtext nur umstellen. |
| R4 | **Lesbarkeit:** kurze, aktive Sätze; Fachbegriffe beim ersten Vorkommen erklären oder im Glossar führen; Fliesstext mit Kernsatz am Anfang; Listen nur für Schritte und Aufzählungen. |
| R5 | **Keine Interna:** keine PDF-, Repository-, Commit-, Datei-, Inventar-, Etappen-, Prüf- oder Kürzelhinweise (Q3, N7). |
| R6 | **Schreibweise:** Schweizer Rechtschreibung (ss), Guillemets «…», Gender-Stern wie in der Arbeitsfassung. |
| R7 | **Arbeitsfassung unverändert:** `karten/` und `M2-Methodenlandkarte.md` bleiben die Beleggrundlage. Korrekturen, die beim Umschreiben auffallen, werden dort separat und begründet nachgetragen. |
| R8 | **Einheitlicher Beleg:** genau ein Zitierformat (siehe E4). |

## 7. Arbeitspakete

| AP | Inhalt | Ergebnis | Abnahme (Tests) | Abhängig von |
|---|---|---|---|---|
| AP0 | Entscheidungen E1–E8 einholen und protokollieren | Abschnitt «Entscheidungen» in diesem Plan ausgefüllt | – | – |
| AP1 | **Sofortmassnahme: bereinigte Übergangsfassung.** Build mit Filter für Lesende: Qualitätschecks, Lese- und Aufbauhinweise mit Interna, Teil 6 der Landkarte, interne Zeilen, Repository und Commit auf der Titelseite entfernen; Dateipfade durch Kartennummern ersetzen; «Q3» → «Meyer/Junghans, *Unterrichtsmethoden II*» | `build_handbuch.js` mit Filterliste; Übergangsfassung (Word) ohne Interna, Textinhalt sonst unverändert | T1 = 0, T13, T16 | E1 |
| AP2 | **Probe an T5** (10 Karten) in der neuen Vorlage | `praxisfassung/T5-…md` + Word-Probe; Rückmeldung von David | T2–T11 auf T5; Lesetest T15 (Teil) | AP0 |
| AP3 | Umschreiben der übrigen Kartengruppen nach Freigabe der Probe. Vorschlag zur Reihenfolge: T2, T3, T4, T9, T10, T6, T7, T8, T1, T11 | je Gruppe eine Datei in `praxisfassung/` | T2–T11 je Gruppe | AP2 |
| AP4 | Kurzkarten vereinheitlichen (3–5 Sätze); Verweislisten in ein Register überführen oder streichen | Kurzkarten im Kartenteil, Register im Anhang | T12, T13 | E5 |
| AP5 | T0 kürzen zu «Grundlagen der Methodenwahl» und mit Teil 5 der Landkarte abgleichen | `praxisfassung/Grundlagen.md` | T2–T8, T12 | E7 |
| AP6 | Landkarte für die Praxisfassung: Kopf und Legende ohne Interna, Teil 6 entfernen, Verweise als Kartennummern/Links, Kurzprofile mit den Karten abgleichen | `praxisfassung/Methodenlandkarte.md` | T1, T13 | AP3 |
| AP7 | «So what?» und kritische Einordnung: Wirkungsangaben in jeder Karte deuten; Hinweiskasten zu den Grenzen von Effektstärken und Meta-Analysen nach E3 | Abschnitt «Was die Forschung sagt» in den betroffenen Karten, Kasten in den Grundlagen, Literatur im Anhang | T14 (Punkte 4 und 5) | E3 |
| AP8 | Situationsregister «Ich will …» (z. B. ein neues Thema einführen, Ergebnisse sichern, eine unruhige Klasse aktivieren, in 10 Minuten wiederholen) | Anhang mit Verweisen auf Karten und Landkarte | T15 | AP3, E6 |
| AP9 | Build der Praxisfassung (Markdown → Word, ggf. PDF), Layout, anklickbare Übersicht | `praxisfassung/Methodenhandbuch.docx` | T12, T16 | AP3–AP8 |
| AP10 | Unabhängige Prüfung (z. B. Gemini oder eine Lehrperson) mit dem Prüfauftrag aus Abschnitt 10; Befunde einarbeiten | Prüfbericht in `pruefung/`, Korrekturen eingearbeitet | alle Tests, T14 neu | AP9 |
| AP11 | Freigabe, README-Eintrag, Ablage | Praxisfassung freigegeben | – | AP10 |

## 8. Prüfpunkte und Tests

Die Ist-Werte stammen aus `handbuch/werkzeuge/messung.py` (Arbeitsfassung, Commit `68cbaa5`). Tests ohne Skript-Unterstützung sind als «manuell» gekennzeichnet; die Skripterweiterung ist Teil von AP2.

| Test | Prüfpunkt | Messung | Ist (Arbeitsfassung) | Ziel (Praxisfassung) |
|---|---|---|---|---|
| T1 | Interne Vermerke (PDF, Repository, Commit, main, Dateipfade, Inventar, Q3/N7, Etappe, Gemini, Qualitätscheck, Abgedeckt, Prüfvermerke, Platzhalter, Skript) | `messung.py`, Abschnitt «Interne Vermerke» | ≈ 140 Treffer | **0** |
| T2 | Seitenangaben im Kartentext (ausserhalb Fundstelle und «Was die Forschung sagt») | `messung.py` K2 | 3 816 | **0** |
| T3 | «das Buch / laut Buch / im Buch» im Kartentext | `messung.py` K4 | 1 290 | **0** (Ausnahmen nach R2) |
| T4 | Anteil Wörter in Quellenklammern | `messung.py` K5 | 11 % | **≤ 1 %** |
| T5 | Einheitliches Zitierformat; genau eine Fundstelle pro Karte | `messung.py` K11 | 4 Formate | **1 Format**, 1 Fundstelle pro Karte |
| T6 | Kartenvorlage eingehalten: Pflichtabschnitte «Worum geht es?», «Wann passt es?», «So geht's», «Darauf achten», Fundstelle; Kurzprofil vorhanden | Skripterweiterung (Überschriften je Karte) | – | **100 %** der ausführlichen Karten |
| T7 | Satzlänge | `messung.py` K9 | Ø 19,1 · > 25 Wörter 14 % | **Ø ≤ 16 · ≤ 10 %** |
| T8 | Wörtliche Zitate | `messung.py` K8 | 1,0 % | **≤ 1 %**, höchstens 1 pro Karte, < 15 Wörter |
| T9 | **Inhaltstreue I, nichts verloren:** alle Ablaufschritte, Zeitangaben, Gruppengrössen und Zahlen der Arbeitsfassung kommen in der Praxisfassung vor | Skripterweiterung (Zahlenabgleich pro Karte) + manuelle Stichprobe ≥ 20 % der Karten | – | **0** fehlende Zahlen; Stichprobe ohne Befund |
| T10 | **Inhaltstreue II, nichts erfunden:** jede Aussage ist auf die Arbeitsfassung rückführbar | manuell, Stichprobe ≥ 20 %; T5-Probe vollständig | – | **0** Befunde |
| T11 | **Abstand zum Buchtext:** keine Passagen, die den Buchtext nahezu wörtlich übernehmen | Skripterweiterung (n-Gramm-Abgleich, z. B. 8 Wörter, gegen den Buchtext) + manuell | nicht gemessen | **0** Treffer ≥ 8 Wörter (ausser gekennzeichnete Zitate) |
| T12 | Umfang | Seitenzahl der Word-Ausgabe; Wörter je Karte | 367 Seiten | ausführliche Karte ≤ 2 Seiten; gesamt etwa 200 Seiten (E5) |
| T13 | Vollständigkeit und Verweise: alle vereinbarten Karten vorhanden; jeder Kartenverweis in Landkarte und Register auflösbar | Skript (wie bei M2: Abgleich der Kartennummern) | 119 / 119 | **100 %** |
| T14 | **Neubewertung nach dem Acht-Punkte-Leitfaden** | wie `pruefung/Einschaetzung-Leitfaden-Lesbarkeit.md` | ≈ 50 % | **≥ 70 %** ohne zusätzliche Literatur, **≥ 80 %** mit E3 (b/c); kein Punkt unter 60 % ausser Punkt 4 bei E3 (a) |
| T15 | **Lesetest (manuell):** Drei Aufgaben, z. B. «Einstieg in ein neues Thema, 10 Minuten, ganze Klasse». Die Testperson findet die passende Karte in höchstens 2 Minuten und kann den Ablauf danach erklären. | David und mindestens eine weitere Lehrperson | – | **3 von 3** Aufgaben gelöst |
| T16 | Technik: Word validiert, keine Markdown-Reste (`**`, `#`), Schweizer Rechtschreibung, Gender-Stern intakt, Übersicht anklickbar, Layout geprüft | Validierung + Sichtprüfung | erfüllt | erfüllt |

### 8.1 Zielwerte nach dem Leitfaden

| Nr. | Kriterium | Ist | Ziel | Hebel |
|---|---|---|---|---|
| 1 | Leitfragen-Filter | 55 % | ≥ 80 % | Verweislisten, Interna, Klammern weg; T0 kürzen (AP1, AP3–AP5) |
| 2 | Synthese | 35 % | ≥ 60 % | eigene Stimme statt «das Buch», Situationsregister, Landkarte als Zugang (AP3, AP8) |
| 3 | Absatz-Logik | 55 % | ≥ 75 % | Kartenvorlage, Kernsätze, Listen nur für Schritte (AP3) |
| 4 | Kritische Einordnung | 10 % | 30 % (E3 a) · ≥ 60 % (E3 b/c) | Hinweiskasten, Literatur (AP7) |
| 5 | «So what?» | 40 % | ≥ 70 % | Wirkung deuten (AP7) |
| 6 | Zitat-Disziplin | 75 % | ≥ 90 % | T8, T11 |
| 7 | Lesefluss und Stil | 60 % | ≥ 80 % | T7, Klammern weg |
| 8 | Quellen-Audit | 65 % | ≥ 85 % | ein Format, eine Fundstelle, Glossar (T5) |

## 9. Reihenfolge und Meilensteine

1. **M0:** Entscheidungen E1–E8 (AP0)
2. **M1:** bereinigte Übergangsfassung ohne Interna (AP1). Danach ist eine vorläufige Weitergabe im Rahmen von E1 möglich.
3. **M2:** Probe T5 in der neuen Vorlage, Freigabe der Vorlage durch David (AP2)
4. **M3:** alle Kartengruppen umgeschrieben (AP3, AP4), Grundlagen gekürzt (AP5), Landkarte angepasst (AP6)
5. **M4:** Forschung und Einordnung (AP7), Situationsregister (AP8), Build (AP9)
6. **M5:** unabhängige Prüfung, Einarbeitung, Freigabe (AP10, AP11)

## 10. Vorlage: Prüfauftrag für die unabhängige Prüfung (AP10)

```text
Rolle: Du prüfst die Praxisfassung eines Methodenhandbuchs für Lehrpersonen. Du schreibst nichts neu,
du lieferst einen Prüfbericht.

Unterlagen: (1) Praxisfassung (Markdown + Word), (2) Arbeitsfassung karten/T0–T11 und
M2-Methodenlandkarte.md als Beleggrundlage, (3) dieser Abarbeitungsplan mit den Regeln R1–R8,
der Kartenvorlage 6.2 und den Tests T1–T16, (4) das Buch Meyer/Junghans, Unterrichtsmethoden II.

Prüfe:
1. Tests T1–T13 und T16 mit den Zielwerten aus Abschnitt 8 (Skript messung.py ausführen, Ergebnisse angeben).
2. Inhaltstreue (T9, T10) an mindestens 20 % der Karten, darunter alle Karten von T5, T9 und T11:
   fehlt etwas aus der Arbeitsfassung? Ist etwas hinzugekommen, das dort nicht steht?
3. Abstand zum Buchtext (T11): Stellen, die den Buchtext nahezu wörtlich übernehmen.
4. Neubewertung nach dem Acht-Punkte-Leitfaden (T14), mit Prozentwert und Begründung pro Punkt.
5. Lesetest-Eindruck (T15): Findet man für drei typische Situationen in zwei Minuten die passende Karte?

Ausgabe: Kurzurteil (freigabefähig / mit Korrekturen / nicht freigabefähig); Befundtabelle
(Nr. | Schwere kritisch/mittel/gering | Stelle | Ist | Soll | Beleg); bestätigte Punkte; nicht prüfbar;
Messwerte Ist gegenüber Ziel.
```

## 11. Dateien und Werkzeuge

| Datei | Zweck |
|---|---|
| `M2-Methodenlandkarte.md` | Methodenlandkarte, Arbeitsfassung (Quelle) |
| `karten/T0-Rahmen.md` … `karten/T11-Makromethodik.md` | Methodenkarten, Arbeitsfassung (Quelle, Beleggrundlage) |
| `handbuch/Methodenhandbuch-Arbeitsfassung.md` | Gesamtbuch als eine Markdown-Datei (erzeugte Kopie aus den Quellen) |
| `handbuch/Methodenhandbuch-Arbeitsfassung.docx` | Gesamtbuch als Word (367 Seiten; enthält Interna, **nicht zur Weitergabe**) |
| `handbuch/M2-Methodenlandkarte.docx` | Methodenlandkarte als Word (A4 quer; Teil 6 enthält Interna) |
| `handbuch/werkzeuge/build_markdown.py` | erzeugt die Markdown-Gesamtdatei |
| `handbuch/werkzeuge/build_handbuch.js` | erzeugt die Word-Gesamtdatei (Node, Paket `docx`) |
| `handbuch/werkzeuge/build_landkarte_docx.js` | erzeugt die Word-Datei der Landkarte |
| `handbuch/werkzeuge/messung.py` | Kennzahlen K1–K12, Abschnittsarten, interne Vermerke (Tests T1–T5, T7, T8) |
| `pruefung/Einschaetzung-Leitfaden-Lesbarkeit.md` | Bewertung nach dem Acht-Punkte-Leitfaden |

Befehle (aus dem Repository-Wurzelordner):

```
python3 unterrichtsmethoden-teil-2/handbuch/werkzeuge/build_markdown.py "Stand: …"
node unterrichtsmethoden-teil-2/handbuch/werkzeuge/build_handbuch.js . unterrichtsmethoden-teil-2/handbuch/Methodenhandbuch-Arbeitsfassung.docx "Stand: …"
node unterrichtsmethoden-teil-2/handbuch/werkzeuge/build_landkarte_docx.js unterrichtsmethoden-teil-2/M2-Methodenlandkarte.md unterrichtsmethoden-teil-2/handbuch/M2-Methodenlandkarte.docx
python3 unterrichtsmethoden-teil-2/handbuch/werkzeuge/messung.py unterrichtsmethoden-teil-2/handbuch/Methodenhandbuch-Arbeitsfassung.docx
```

## 12. Entscheidungen (von David, 15. Dezember 2026)

| ID | Entscheid | Datum |
|---|---|---|
| E1 | (a) Nur eigener Gebrauch. Keine Weitergabe; volle Detailtiefe zulässig. Vor einer späteren Weitergabe (b/c) ist das Urheberrecht zu klären (B14). | 15.12.2026 |
| E2 | Zwei Fassungen. Arbeitsfassung (`karten/`, `M2-Methodenlandkarte.md`) bleibt unverändert; Praxisfassung neu in `praxisfassung/`. | 15.12.2026 |
| E3 | (b) Knapper Hinweiskasten zu den Grenzen von Effektstärken und Meta-Analysen mit 1–2 zusätzlichen Quellen; die Quellen legt David vor der Aufnahme fest (AP7). Ziel T14 ≥ 80 %. | 15.12.2026 |
| E4 | Eine Fundstelle pro Karte am Ende; zusätzlich «(S. x)» nur bei Effektstärken und Studienergebnissen. | 15.12.2026 |
| E5 | Ausführliche Karte ≤ 2 Seiten, Kurzkarten 3–5 Sätze, Verweislisten als Register im Anhang. Gesamtziel etwa 200 Seiten (wegen E7 ohne T0 gerechnet). | 15.12.2026 |
| E6 | Kapitelordnung T1–T11 bleibt; dazu Situationsregister «Ich will …» und die Landkarte als Hauptzugang. | 15.12.2026 |
| E7 | T0 bleibt vollständig erhalten (nur sprachlich nach R2–R6 überarbeitet, Interna entfernt). AP5 wird damit zu «T0 überarbeiten», nicht kürzen; das Kriterium B12 wird bewusst nicht verfolgt. | 15.12.2026 |
| E8 | Markdown als Quelle, Word als Ausgabe, PDF bei Bedarf. | 15.12.2026 |

### 12.1 Ablauf (Entscheid David, 15. Dezember 2026)

- Die Zwischenfreigabe der T5-Probe (M2) entfällt. AP2 bis AP9 werden ohne Halt durchgearbeitet. David prüft am Schluss das Gesamtpaket.

Die folgenden drei Punkte sind Vorschläge von Claude, kein Entscheid von David:

- Ersatz für die Zwischenfreigabe: Die T5-Probe wird vor AP3 von einem unabhängigen Prüfdurchgang gegen Vorlage 6.2, R1–R8 und T2–T11 geprüft. Befunde werden vor dem Umschreiben der übrigen Gruppen eingearbeitet.
- E3: Die 1–2 Zusatzquellen werden vorgeschlagen und bibliografisch verifiziert. Sie sind im Schlussbericht zur Bestätigung durch David markiert.
- AP10: Zuerst eine interne Prüfung nach dem Prüfauftrag in Abschnitt 10. Lesetest T15 und externe Prüfung folgen nach Davids Durchsicht.

### 12.2 Nachentscheide (David, 15. Dezember 2026)

| Punkt | Entscheid |
|---|---|
| E3-Quellen | Alle drei Zusatzquellen im Hinweiskasten bleiben: Wecker/Vogel/Hetmanek 2017, Kraft 2020, Simpson 2017. Damit von David festgelegt. |
| Situationsregister | Steht im Anhang, wie in 6.1 vorgesehen. Vorne nur ein Verweis in der Gebrauchsanleitung. |
| Fundstellen Teil B | Ausnahme zu E4: In Teil B sind Fundstellen mit zwei Seitenbereichen zulässig, weil die Grundlagen Inhalte aus mehreren Stellen zusammenführen. |
| Kartentyp T6/T7 | Alle Karten in T6 und T7 bleiben ausführliche Karten. |
| Prüfskript T4 | Reine Seitenangaben «(S. x)» zählen nicht als Klammerzitat (Umsetzung von E4). Die Änderung im Prüfskript ist hiermit bestätigt. |

### 12.3 Entscheide (David, 22. Dezember 2026)

| Punkt | Entscheid |
|---|---|
| T0 (E7) | Bleibt vollständig. Die abweichende Fassung «10–15 Seiten» auf zwei anderen Branches gilt nicht. |
| Ansprache | Sachlich, ohne «du», so wie der Text jetzt steht. |
| Schweizer Begriffe im Glossar | Bleiben. |
| Hattie-Werte | Kurzer Verweis auf den Hinweiskasten (B2) bei jedem Abschnitt mit Hattie-Wert. Umgesetzt; es fehlte nur noch T3-26. |
| Drei Zusatzquellen | Von David geprüft und in Ordnung. |


## 13. Stand der Arbeitspakete (15. Dezember 2026)

| AP | Stand | Ergebnis |
|---|---|---|
| AP0 | erledigt | E1–E8 in Abschnitt 12 |
| AP1 | erledigt | Übergangsfassung, T1 = 0 |
| AP2 | erledigt | T5-Probe, Erstprüfung (50 Befunde) und Zweitprüfung (26 Befunde) eingearbeitet |
| AP3 | erledigt | T1–T11 in `praxisfassung/`, je Gruppe geprüft (`pruefung/Pruefbericht-Praxis-Tn.md`) und korrigiert |
| AP4 | erledigt | Kurzkarten in den Kapiteln; `Anhang-Register.md` |
| AP5 | erledigt | `Grundlagen.md` (B0–B9, vollständig nach E7), zwei Prüfberichte eingearbeitet |
| AP6 | erledigt | `Methodenlandkarte.md` (Teil A, 119 Zeilen) |
| AP7 | erledigt, Quellen offen | So-what-Satz in allen 18 Forschungsabschnitten; Hinweiskasten in B2; Literatur im Anhang. **Kasten-Quellen von David zu bestätigen (E3).** |
| AP8 | erledigt | `Situationsregister.md` (40 Situationen, Seitenzahlen im Build) |
| AP9 | erledigt | `build_praxis.py`; `Methodenhandbuch-Praxisfassung.docx/.pdf/.md`, 241 Seiten |
| AP10 | intern erledigt | `Pruefbericht-AP10-Gesamt.md`, `Pruefbericht-AP10-Stichprobe.md`, Befunde eingearbeitet. Lesetest T15 und externe Prüfung nach Davids Durchsicht. |
| AP11 | offen | Freigabe durch David |

### 13.0 Korrekturrunde (22. Dezember 2026)

Entscheide von David: Das Buch bleibt allgemein. Fertig heisst: keine bekannten sachlichen Fehler und ein kurzer Test, in dem er drei passende Methoden schnell findet; die Prozentzahl (T14) ist nur ein Hinweis. «Lernende» bleibt. Überall neutrale Anrede, kein «Sie». T3-13 und T3-26 behalten ihre Listen (Ausnahme zu E5). Karten fortlaufend, für Bildschirm und Farbdruck. `main` erst nach seinem ausdrücklichen OK. Zusätzlich (gleicher Tag): Design nach seinem Designsystem Basix (Editorial, Gold) mit Grafiken; keine T-Nummern im Buch, nur Methodennamen; je echte Methode ein FaBe-Beispiel, abwechselnd Kind und MmB; das Gesamthandbuch bekommt danach dasselbe Design.

Umgesetzt: Situationsregister im Anhang, Ausgabe heisst `Methodenhandbuch.docx/.pdf/.md`, Kurzkarten auf 3–5 Sätze gekürzt (ausser T3-13, T3-26), Befunde der Inhaltsprüfung eingearbeitet (33 Karten sowie B2/B3: 0 kritisch, 6 mittel, 17 gering), neutrale Anrede, neues Design (`handbuch/werkzeuge/gestaltung.py`).

Basix-Fassung: `namen.py` ersetzt beim Bauen die Nummern durch verlinkte Methodennamen (die Quelldateien behalten die Nummern als Schlüssel). `grafiken.py` zeichnet 16 Kapitelbilder, 23 Skizzen und die Symbole. `_beispiele-fabe.md` enthält 89 FaBe-Beispiele (nicht von Meyer/Junghans; Grundlage: Zusammenfassungen der Lernsituationen); 84 davon unabhängig gegengeprüft, 19 korrigiert. Neu im Anhang: alle Methoden von A bis Z. Abweichungen von Basix: Randspalte 24 statt 44 mm, Methodentitel 18 statt 14 pt.

Gemessen nach dem Neubau: 323 Seiten (292 ohne Teil B) · 0 T-Nummern im Buch · 214 Seitenzahlen der A–Z-Liste geprüft, alle richtig · Word-Datei besteht die Schemaprüfung.

Offen:

- T14: 71 % in einer blinden Bewertung vor den letzten Korrekturen (15.12.: 77 %).
- T15: Der kurze Test mit David steht aus.
- T16: Nur mit LibreOffice geprüft, nicht mit Word.
- Literatur: Bauer (2003) und Grell & Grell (1980) ohne Vollangabe; Helmke (MARKUS) und Kaiser et al. fehlen im Verzeichnis.

### 13.1 Messwerte (Ist gegenüber Ziel, Stand 15. Dezember 2026)

| Test | Ziel | Ist |
|---|---|---|
| T1 | 0 | 0 |
| T2 | 0 | 0 (Seitenangaben nur in Forschung und Fundstelle) |
| T3 | 0 | 0 |
| T4 | ≤ 1 % | 0 % |
| T5 | 1 Format, 1 Fundstelle | Karten: erfüllt; Teil B: Fundstellen mit mehreren Abschnitten (bewusst) |
| T6 | 100 % | 100 % |
| T7 | Ø ≤ 16, > 25 W. ≤ 10 % | Ø 14,8 Wörter (Gesamt); je Gruppe ok |
| T8 | ≤ 1 % | 0,1 % |
| T9 | 0 fehlend | Skriptmeldungen sind gesichtete Fehlmeldungen (Abschnitts-/Seitennummern); Stichprobe AP10: Zahlen vollständig |
| T10 | 0 | Stichprobe AP10: 0 kritisch, 2 mittel (behoben) |
| T11 | 0 ≥ 8 Wörter | 6 bewusst belassene Treffer (Datenlisten, Programmnamen, Beispielfrage) |
| T12 | ≈ 200 S. ohne T0; Karte ≤ 2 S. | 216 S. ohne Teil B (241 gesamt); längste Karte ≈ 1,8 S. Text |
| T13 | 100 % | 119/119; alle Verweise auflösbar und verlinkt |
| T14 | ≥ 80 % | 77 % (vor den letzten Korrekturen gemessen) |
| T15 | 3/3 | Simulation 3/3; Test mit Lehrpersonen offen |
| T16 | erfüllt | erfüllt (in LibreOffice geprüft, Word nicht getestet) |

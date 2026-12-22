# Korrekturrunde Praxisfassung – Arbeitsplan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Die Praxisfassung so korrigieren, dass sie Davids Anweisungen (R1–R8, E1–E8, Plan 12.2) wörtlich erfüllt, und erst nach vollständiger Messung «fertig» melden.

**Architecture:** Claude orchestriert. Haiku-Agenten machen mechanische Arbeit (Inventare, Zählen, Gegenprüfen), Sonnet-Agenten machen Textarbeit (Umschreiben, Bewerten). Jede Änderung wird mit Beleg protokolliert und von einem anderen Agenten gegengeprüft. Davids Entscheide werden vor Beginn eingeholt, nie während der Arbeit erraten.

**Tech Stack:** Markdown in `unterrichtsmethoden-teil-2/praxisfassung/`, `handbuch/werkzeuge/build_praxis.py` (pandoc → docx, soffice → pdf), `handbuch/werkzeuge/messung.py`, `handbuch/werkzeuge/pruefe_praxis.py`, git.

**Spec:** `unterrichtsmethoden-teil-2/Abarbeitungsplan-Praxisfassung.md` (Abschnitte 6, 8, 12, 12.2) und `unterrichtsmethoden-teil-2/pruefung/Korrektur-Gesamtuebersicht.md`.

Alle Pfade unten relativ zu `unterrichtsmethoden-teil-2/`, ausser dieser Plan.

## Global Constraints

- R1 Inhaltstreue: keine Aussage ohne Grundlage in der Arbeitsfassung; Zahlen bleiben unverändert.
- R2 kein «das Buch / laut Buch / im Buch» im Kartentext (Ausnahmen: Fundstelle, «Was die Forschung sagt»).
- R3 höchstens ein wörtliches Zitat pro Karte, unter 15 Wörtern.
- R4 kurze aktive Sätze; Kernsatz am Anfang; Listen nur für Schritte und Aufzählungen.
- R5 keine Interna (PDF, Repository, Commit, Datei, Inventar, Etappe, Prüf- und Kürzelhinweise).
- R6 Schweizer Rechtschreibung (ss), Guillemets «…», Gender-Stern wie in der Arbeitsfassung.
- R7 `karten/` und `M2-Methodenlandkarte.md` werden nicht verändert.
- R8 genau ein Zitierformat; E4: eine Fundstelle pro Karte, «(S. x)» nur bei Effektstärken und Studien, «(S. x)» = Meyer/Junghans-Seite. Ausnahme Teil B: zwei Seitenbereiche erlaubt (12.2).
- E5 ausführliche Karte ≤ 750 Wörter, Kurzkarte 3–5 Sätze. T6/T7: alle ausführlich (12.2).
- 6.1 Reihenfolge: Titelseite, Inhaltsübersicht, Gebrauchsanleitung, Teil A, Teil B, Teil C, Anhang (Situationsregister, Glossar, Register, Literatur).
- AP9 Ausgabe: `praxisfassung/Methodenhandbuch.docx` (+ `.pdf`).
- AP8 Beispiel: «in 10 Minuten wiederholen».
- Ziele 8: T1 0 · T2 0 · T3 0 · T4 ≤ 1 % · T5 1 Format · T7 Ø ≤ 16, > 25 Wörter ≤ 10 % · T8 ≤ 1 % · T9 0 fehlende Zahlen · T11 0 Treffer · T12 ≈ 200 Seiten ohne Teil B · T13 100 % · T14 ≥ 80 % (E3 b), kein Punkt unter 60 % · T16 erfüllt.
- Commits nur auf `claude/optimistic-gates-g4mshb`.

## Leitplanken (gelten für jede Aufgabe)

Diese Regeln verhindern, dass Claude Anweisungen ignoriert, umdeutet oder rät. Sie sind Teil jedes Agentenauftrags.

| ID | Leitplanke | Prüfbar durch |
|---|---|---|
| L1 | **Wörtlich, nicht sinngemäss.** Jeder Agentenauftrag enthält R1–R8, E4, E5, 12.2 und die Aufgabe als wörtliche Kopie aus `pruefung/korrektur/Auftragsregister.md`. Keine Zusammenfassung. | Aufgabe 0, Schritt 2: Vorlage enthält den Block |
| L2 | **Stopp statt Entscheid.** Wenn eine Regel unklar ist, zwei Regeln sich widersprechen, eine Änderung nicht belegbar ist oder der Plan etwas nicht regelt: nichts ändern, Eintrag in `pruefung/korrektur/Rueckfragen.md`, David fragen. Claude entscheidet keine Inhaltsfrage selbst. | Rückfragen-Datei; Prüfagent meldet unbelegte Änderungen |
| L3 | **Kein Raten.** Jede Änderung hat einen Beleg: Zeile in der Arbeitsfassung, Seite in `buch.txt`, Git-Diff oder Davids Entscheid. Ohne Beleg wird nicht geändert, sondern als «offen» gemeldet. | Änderungsprotokoll, Spalte «Beleg» nie leer |
| L4 | **Änderungsprotokoll.** Jeder Schreibagent liefert eine Tabelle: Datei · Zeile · alt · neu · Regel · Beleg. Keine Änderung ausserhalb der Tabelle. | `git diff` gegen Protokoll (Prüfagent) |
| L5 | **Vier-Augen-Prinzip.** Jede Schreibaufgabe wird von einem anderen Agenten gegengeprüft (Haiku für mechanische, Sonnet für inhaltliche Prüfung). Claude prüft zusätzlich selbst eine Stichprobe von mindestens 10 % der Änderungen gegen die Arbeitsfassung. | Prüfvermerk je Aufgabe in `pruefung/korrektur/` |
| L6 | **Massstab bleibt fest.** Prüfskripte und Zielwerte werden nicht verändert. Text wird nicht auf ein Messmuster hin formuliert (z. B. Wörter einbauen, damit K12 sie zählt). Wenn ein Test falsch misst: melden, nicht anpassen. | `git diff handbuch/werkzeuge/messung.py handbuch/werkzeuge/pruefe_praxis.py` leer |
| L7 | **Davids Wort ist Davids Wort.** Im Plan stehen unter «Entscheid David» nur Davids Entscheide. Claude-Vorschläge sind als «Vorschlag Claude» gekennzeichnet. | Aufgabe 2 |
| L8 | **«Fertig» erst nach Messung.** «Fertig» darf nur gesagt werden, wenn Aufgabe 9 vollständig durchgelaufen ist und der Bericht jeden Test mit Ist, Ziel und «erfüllt / nicht erfüllt / offen (braucht David)» zeigt. Nicht erfüllte Ziele stehen zuoberst. | `pruefung/Korrektur-Abschlussmessung.md` |
| L9 | **Modellwahl wie verlangt.** Haiku und Sonnet werden beide eingesetzt, wie in jeder Aufgabe angegeben. | Agentenliste im Abschlussbericht |
| L10 | **Arbeitsfassung tabu.** Vor jedem Commit: `git diff --stat -- karten/ M2-Methodenlandkarte.md` muss leer sein. | Commit-Schritt jeder Aufgabe |
| L11 | **Teildateien nicht neu zusammenführen.** `praxis_zusammenfuehren.py` wird nicht ausgeführt; die Kapiteldateien sind die Quelle. | Kein Aufruf im Protokoll |

## Review Focus

1. Gender-Rückbau ersetzt «Lernende» auch dort, wo schon die Arbeitsfassung «Lernende» schreibt (279 Stellen in `karten/`): nur Stellen ändern, deren Vorlage in der Arbeitsfassung «Schüler*innen» hat (Aufgabe 4, Schritt 4).
2. Kürzen von Kurzkarten oder Umwandeln von Listen verliert Zahlen, Zeiten oder Gruppengrössen (R1, T9): `pruefe_praxis.py` mit `--arbeit` nach jeder Textaufgabe (Aufgaben 5, 7).
3. Umschreiben erzeugt neue 8-Wort-Übernahmen aus dem Buch (T11): `pruefe_praxis.py` immer mit `--buch` (Aufgaben 4, 5, 7, 8).
4. Verschieben des Situationsregisters bricht Seitenzahlen und Links (PAGEREF, Anker): Build meldet Anzahl Links und Seitenverweise; beide dürfen nicht sinken (Aufgabe 3).
5. Gegenverweise nach dem Kürzen zeigen ins Leere (Register, Landkarte, «→ Tn-xx»): T13-Abgleich 119/119 in Aufgabe 9.

---

### Aufgabe 0: Leitplanken einrichten und Ausgangsmessung

**Agenten:** Claude selbst (Dateien), Haiku (Ausgangsmessung ausführen und tabellieren).

**Files:**
- Create: `pruefung/korrektur/Auftragsregister.md` – Davids Anweisungen wörtlich, je mit ID (R1–R8, E1–E8, 12.2, AP2, AP8, AP9, «Haiku und Sonnet», «am Schluss alle Tests messen»).
- Create: `pruefung/korrektur/Briefing-Vorlage.md` – fester Kopf jedes Agentenauftrags: L1–L11, Regelblock aus dem Auftragsregister, Format des Änderungsprotokolls (L4), Verbotsliste (keine Änderung ohne Beleg, keine Prüfskript-Änderung, kein `praxis_zusammenfuehren.py`, nichts in `karten/`).
- Create: `pruefung/korrektur/Rueckfragen.md` – leer, Spalten: Nr · Aufgabe · Frage · Belegstelle · Davids Antwort.
- Create: `pruefung/Korrektur-Ausgangsmessung.md`.

- [ ] **Schritt 1:** Auftragsregister schreiben. Jeder Eintrag ist ein wörtliches Zitat aus Plan 6.1, 6.3, 7, 8, 12, 12.2 oder aus Davids Nachrichten.
- [ ] **Schritt 2:** Briefing-Vorlage schreiben. Kontrolle: `grep -c "^| L" pruefung/korrektur/Briefing-Vorlage.md` ergibt 11.
- [ ] **Schritt 3 (Haiku):** Ausgangsmessung ausführen und Rohausgaben unverändert in `pruefung/Korrektur-Ausgangsmessung.md` übernehmen:
  ```bash
  python3 handbuch/werkzeuge/messung.py praxisfassung/Methodenhandbuch-Praxisfassung.docx
  for f in T1-Mikromethodik T2-Einstiegsmethoden T3-Erarbeitung-Sicherung-Ueben T4-Vortrags-und-Gespraechsformen T5-Arbeitsblaetter-und-Kooperatives-Lernen T6-Spielformen-und-Komplexmethoden T7-Feedback-und-Reflexion T8-Plenumsunterricht T9-Gruppenunterricht-und-hybrider-Mix T10-Tandem-und-Einzelarbeit T11-Makromethodik; do python3 handbuch/werkzeuge/pruefe_praxis.py praxisfassung/$f.md --arbeit karten/$f.md --buch "../9783589168446 (reduced).pdf"; done
  pdfinfo praxisfassung/Methodenhandbuch-Praxisfassung.pdf | grep Pages
  ```
  Erwartet (bekannter Stand): K6 2568 / 1327, K12 39 / 2, 241 Seiten.
- [ ] **Schritt 4:** Commit `Korrektur: Leitplanken und Ausgangsmessung` (vorher L10-Kontrolle).

### Aufgabe 1: Entscheid-Gate (David)

**Agenten:** keine. Claude fragt David mit AskUserQuestion. **Keine weitere Aufgabe beginnt, bevor alle drei beantwortet sind.**

- [ ] **Schritt 1:** David fragen:
  - **D1 Schweizer Begriffe:** Die Tabelle «Hinweise zu bundesdeutschen Schulbegriffen» in `praxisfassung/_glossar-T0.md` (11 Zeilen) und der Zusatz «(Abitur: in der Schweiz Matura)» in T7 haben keinen Beleg. Entfernen, oder behalten als von David bestätigt?
  - **D2 Hattie-Einordnung:** Vorschlag aus dem AP10-Prüfbericht (Befund 6): In jedem Abschnitt «Was die Forschung sagt» mit Hattie-Wert einen Rückverweis «(Einordnung der Werte: → B2)» anhängen und in T3-02 «nachgewiesen» zu «Hattie berichtet einen Effekt von d = 0,61» abschwächen. So umsetzen, anderer Wortlaut, oder nicht?
  - **D3 Kasten-Quellen:** Die drei Quellen sind nur bibliografisch geprüft; die Originale sind aus dieser Umgebung nicht erreichbar. Prüft David die Zusammenfassungen im Kasten selbst am Original, oder soll Claude sie als «nicht am Original geprüft» im Bericht offen führen, bis jemand sie prüft?
- [ ] **Schritt 2:** Antworten wörtlich in Plan 12.2 ergänzen (Tabelle) und in `Rueckfragen.md` eintragen. Commit.

### Aufgabe 2: Plan bereinigen (12.1, AP8-Beispiel)

**Agenten:** Claude selbst; Haiku prüft gegen Gesamtübersicht D-15.

**Files:**
- Modify: `Abarbeitungsplan-Praxisfassung.md` (12.1)
- Modify: `praxisfassung/Situationsregister.md:158`

- [ ] **Schritt 1:** In 12.1 nur Davids Satz als Entscheid stehen lassen («ohne Zwischenfreigabe durcharbeiten, David prüft am Schluss das Gesamtpaket»). Die drei übrigen Punkte mit «Vorschlag Claude, nicht von David entschieden» kennzeichnen; beim E3-Punkt «erledigt durch 12.2» ergänzen.
- [ ] **Schritt 2:** Situationsregister-Überschrift zurück auf «### Ich will in 10 Minuten wiederholen». Die zugeordneten Karten bleiben. Falls eine zugeordnete Karte mehr als 10 Minuten braucht: nicht ändern, Eintrag in `Rueckfragen.md` (L2).
- [ ] **Schritt 3 (Haiku):** Prüfen, dass 12.1 keine Claude-Regel ohne Kennzeichnung mehr enthält und `grep -n "10 Minuten wiederholen" praxisfassung/Situationsregister.md` einen Treffer hat.
- [ ] **Schritt 4:** Commit.

### Aufgabe 3: Aufbau nach 6.1 und Dateiname nach AP9

**Agenten:** Sonnet (Build-Skript), Haiku (Gegenprüfung der Reihenfolge).

**Files:**
- Modify: `handbuch/werkzeuge/build_praxis.py` (Reihenfolge um Zeile 431–441; `AUSGABE` Zeile 70; Docstring Zeilen 9–23)
- Modify: `praxisfassung/_vorspann.md:23` (Gebrauchsanleitung: «gleich nach dieser Seite» → Verweis auf den Anhang)
- Delete: `praxisfassung/Methodenhandbuch-Praxisfassung.{docx,pdf,md}` (durch `git mv` ersetzt)

- [ ] **Schritt 1:** Reihenfolge im Build: Situationsregister als erstes Element des Anhangs, vor Anhang-Register, Glossar, Literatur. Seitenzahlen (PAGEREF) und Anker bleiben.
- [ ] **Schritt 2:** `AUSGABE = os.path.join(PRAXIS, 'Methodenhandbuch')`; `git mv` der drei Ausgabedateien.
- [ ] **Schritt 3:** Gebrauchsanleitung: Punkt 1 beschreibt das Situationsregister «im Anhang» mit Seitenverweis. Nur diesen Satz ändern.
- [ ] **Schritt 4:** Build: `python3 handbuch/werkzeuge/build_praxis.py --pdf --md`. Erwartet: Links ≥ 2248, Seitenverweise im Situationsregister ≥ 178, Datei `praxisfassung/Methodenhandbuch.pdf` existiert.
- [ ] **Schritt 5 (Haiku):** `grep -n "^# " praxisfassung/Methodenhandbuch.md` – Reihenfolge entspricht 6.1; «Situationsregister» steht nach «Teil C» und vor «Glossar».
- [ ] **Schritt 6:** Commit.

### Aufgabe 4: Gender-Schreibweise R6

**Agenten:** Haiku (Inventar), Sonnet (Rückbau pro Kapitel, je ein Agent für T1–T4, T5–T8, T9–T11 + Grundlagen + Landkarte + Register), Haiku (Gegenprüfung).

**Files:** alle `praxisfassung/*.md` ohne `_teil-*`, `_register-*` und Ausgabedateien.

- [ ] **Schritt 1 (Haiku):** Wortdiff aller Branch-Commits auf Ersetzungen «Schüler*innen/Schülerinnen und Schüler/Schüler*in» → «Lernende(n/r)»:
  ```bash
  git log --format=%h 4c7ac2a^..HEAD -- praxisfassung/ | while read c; do git show --word-diff=porcelain $c -- 'praxisfassung/[GMSAT]*.md'; done > /tmp/claude-0/s/549134056696/scratchpad/gender-diff.txt
  ```
  Ausgabe: `pruefung/korrektur/Gender-Inventar.md` mit Datei · Zeile · alt · neu · Commit.
- [ ] **Schritt 2 (Haiku):** Kartenvergleich für Texte, die neu geschrieben statt ersetzt wurden: je Karte (`## Tn-xx`) Anzahl «Schüler*innen» und «Lernende» in Arbeitsfassung und Praxisfassung. Karten markieren, in denen die Arbeitsfassung «Schüler*innen» hat und die Praxisfassung mehr «Lernende» als die Arbeitsfassung. Ergänzen im Inventar.
- [ ] **Schritt 3:** Claude prüft das Inventar stichprobenweise (10 Zeilen) gegen die Arbeitsfassung.
- [ ] **Schritt 4 (Sonnet):** Rückbau nur der inventarisierten Stellen, deren Vorlage in der Arbeitsfassung «Schüler*innen» lautet. «Lernende», das schon in der Arbeitsfassung steht, bleibt. Grammatik anpassen (Artikel, Pronomen). Änderungsprotokoll nach L4.
- [ ] **Schritt 5 (Haiku):** Gegenprüfung: jede Protokollzeile im `git diff`, keine Diff-Zeile ohne Protokoll; Inventarstellen vollständig abgearbeitet oder als «belassen, Arbeitsfassung hat Lernende» begründet.
- [ ] **Schritt 6:** `pruefe_praxis.py` für alle Kapitel mit `--arbeit` und `--buch`: keine neuen Befunde gegenüber der Ausgangsmessung. L10, Commit.

### Aufgabe 5: Kurzkarten auf 3–5 Sätze (E5)

**Agenten:** Haiku (Satzzählung), Sonnet (Kürzen), Haiku (Nachzählung).

**Files:** `praxisfassung/T1-Mikromethodik.md`, `praxisfassung/T3-Erarbeitung-Sicherung-Ueben.md`, `praxisfassung/T11-Makromethodik.md` und jede weitere Datei mit Kurzkarten.

- [ ] **Schritt 1 (Haiku):** Alle Kurzkarten in allen Kapiteln zählen (Sätze bis zur nächsten Überschrift, Satzende `.`/`!`/`?` vor Grossbuchstabe oder Zeilenende; «→ Tn-xx» zählt nicht als Satz). Liste aller Kurzkarten mit < 3 oder > 5 Sätzen in `pruefung/korrektur/Kurzkarten-Inventar.md`. Erwartet mindestens: T1-18, T1-19, T1-28, T1-33, T1-34, T1-41, T3-13, T3-26.
- [ ] **Schritt 2 (Sonnet):** Jede gelistete Kurzkarte auf 3–5 Sätze bringen. Alle Zahlen bleiben (R1). Listen in Kurzkarten werden zu Sätzen. Was beim Kürzen wegfällt, wird im Protokoll genannt. Wenn 5 Sätze den Inhalt nicht tragen: nicht kürzen, Rückfrage (L2) – nicht eigenmächtig zur ausführlichen Karte machen.
- [ ] **Schritt 3 (Haiku):** Nachzählen; Inventar zeigt 0 Abweichungen oder nur Einträge mit Rückfrage.
- [ ] **Schritt 4:** `pruefe_praxis.py` (T9 Zahlen, T11) für betroffene Kapitel ohne neue Befunde. L10, Commit.

### Aufgabe 6: Glossar und Matura-Zusatz nach D1

**Agenten:** Claude selbst; Haiku prüft.

**Files:** `praxisfassung/_glossar-T0.md`, `praxisfassung/T7-Feedback-und-Reflexion.md:540`

- [ ] **Schritt 1:** Umsetzung genau nach Davids Antwort D1. Bei «entfernen»: Tabelle samt Zwischentitel löschen; in T7 «(Abitur: in der Schweiz Matura)» löschen. Bei «behalten»: unverändert, Vermerk in 12.2.
- [ ] **Schritt 2 (Haiku):** Restliche Glossareinträge: Jeder Begriff kommt in `karten/T0-Rahmen.md` oder einer Kapiteldatei der Arbeitsfassung vor (`grep -c`). Einträge ohne Vorkommen gehen in `Rueckfragen.md`, werden nicht gelöscht.
- [ ] **Schritt 3:** Commit.

### Aufgabe 7: Listen nur für Schritte und Aufzählungen (R4, K6)

**Agenten:** Haiku (Inventar), Sonnet (Umwandlung, ein Agent je drei Kapitel), Sonnet (Gegenprüfung, anderer Agent), Claude (Stichprobe).

**Files:** alle Kapiteldateien, `praxisfassung/Grundlagen.md`.

- [ ] **Schritt 1 (Haiku):** Inventar aller Listenblöcke ausserhalb der Abschnitte «So geht's» und «Material und Vorbereitung»: Datei · Zeilen · Abschnitt · Anzahl Punkte · Durchschnittswörter je Punkt. Ablage `pruefung/korrektur/Listen-Inventar.md`.
- [ ] **Schritt 2 (Sonnet):** Je Block entscheiden nach R4 wörtlich: Schrittfolge oder Aufzählung (gleichartige, kurze Elemente) → bleibt; Gedankengang, Begründung, zusammenhängende Hinweise in Satzform → Fliesstext mit Kernsatz am Anfang. Unsichere Fälle bleiben Liste und gehen als Rückfrage an David (L2). Zahlen bleiben. Protokoll nach L4 mit Spalte «Begründung nach R4».
- [ ] **Schritt 3 (Sonnet, anderer Agent):** Gegenprüfung jeder Umwandlung gegen R4 und auf Inhaltsverlust (alt vs. neu).
- [ ] **Schritt 4:** Claude prüft 10 % der Umwandlungen selbst.
- [ ] **Schritt 5:** `pruefe_praxis.py` alle Kapitel mit `--arbeit --buch`, Wortzahl je Karte ≤ 750. L10, Commit. K6 wird in Aufgabe 9 gemessen; es gibt keinen Zielwert im Plan, also wird keiner erfunden – berichtet wird Vorher/Nachher.

### Aufgabe 8: Hattie-Einordnung nach D2

**Agenten:** Haiku (Fundstellen aller Hattie-Werte), Sonnet (Einfügen), Haiku (Gegenprüfung).

**Files:** Kapiteldateien mit «Hattie» (81 Treffer, siehe `grep -n Hattie praxisfassung/[GT]*.md`).

- [ ] **Schritt 1 (Haiku):** Liste aller Abschnitte «Was die Forschung sagt», die einen Hattie-Wert (d = …) nennen.
- [ ] **Schritt 2 (Sonnet):** Genau den von David in D2 bestätigten Wortlaut einfügen, einmal pro Abschnitt; T3-02 nach D2 ändern. Sonst nichts.
- [ ] **Schritt 3 (Haiku):** Jeder gelistete Abschnitt hat den Wortlaut genau einmal; kein anderer Text geändert (Diff).
- [ ] **Schritt 4:** L6: Der Wortlaut wird nicht an das K12-Suchmuster angepasst. Im Bericht steht K12 wie gemessen und zusätzlich die manuelle Zahl der eingeordneten Abschnitte. Commit.

### Aufgabe 9: Neu bauen und vollständig messen

**Agenten:** Haiku (alle Skriptmessungen, T13), Sonnet (T14-Neubewertung, frischer Agent ohne Kenntnis von Claudes Einschätzung), Claude (Bericht).

**Files:**
- Create: `pruefung/Korrektur-Abschlussmessung.md`
- Create: `pruefung/Korrektur-T14-Neubewertung.md`

- [ ] **Schritt 1:** `python3 handbuch/werkzeuge/build_praxis.py --pdf --md` ohne Fehler.
- [ ] **Schritt 2 (Haiku):** `messung.py` auf `praxisfassung/Methodenhandbuch.docx`; `pruefe_praxis.py` alle Kapitel mit `--arbeit --buch`; `pdfinfo` (Seiten gesamt und ohne Teil B); T13-Abgleich Kartennummern Landkarte ↔ Kapitel ↔ Register (119/119); T16: docx öffnet in LibreOffice, keine `**` oder `#` im PDF-Text (`pdftotext … | grep -c '\*\*'` = 0), `grep -c "ß"` ausser Eigennamen = 0. Rohausgaben unverändert in den Bericht.
- [ ] **Schritt 3 (Sonnet, frisch):** T14 nach `pruefung/Einschaetzung-Leitfaden-Lesbarkeit.md`, acht Punkte mit Gewichtung, Belegstellen mit Seitenzahl. Briefing enthält nur Leitfaden, Ziele aus 8.1 und das PDF – keine Vorbewertung.
- [ ] **Schritt 4:** Bericht: Tabelle T1–T16 mit Ist · Ziel · Status (erfüllt / nicht erfüllt / offen – braucht David). Nicht erfüllte Ziele zuoberst. Abschnitt «Offen»: T15 echter Lesetest, externe Prüfung, AP11-Freigabe, Bauer 2003 und Grell & Grell 1980, Kasten-Inhalte nach D3, alle Einträge aus `Rueckfragen.md`. Abschnitt «Eingesetzte Agenten» mit Modell je Aufgabe (L9).
- [ ] **Schritt 5:** Prüfen: `git diff 897e1fb -- handbuch/werkzeuge/messung.py handbuch/werkzeuge/pruefe_praxis.py` leer (L6); `git diff 897e1fb --stat -- karten/ M2-Methodenlandkarte.md` leer (L10).
- [ ] **Schritt 6:** Commit.

### Aufgabe 10: Plan nachführen, übergeben

**Agenten:** Claude selbst.

**Files:** `Abarbeitungsplan-Praxisfassung.md` (13, 13.1), `pruefung/R7-Nachtraege-Arbeitsfassung.md` (falls neue Funde), `pruefung/Abschlussbericht-Praxisfassung.md`.

- [ ] **Schritt 1:** 13.1 mit den Messwerten aus Aufgabe 9 ersetzen, alte Werte nicht stehen lassen.
- [ ] **Schritt 2:** Abschlussbericht: Verweis auf Abschlussmessung und Gesamtübersicht; keine Formulierung «fertig», solange ein Ziel «nicht erfüllt» ist – dann «Korrektur abgeschlossen, Ziele X und Y nicht erreicht».
- [ ] **Schritt 3:** Schlusskontrolle mit der Checkliste unten; jede Zeile mit Beleg abhaken.
- [ ] **Schritt 4:** Commit, `git push -u origin claude/optimistic-gates-g4mshb`, PDF an David senden mit der Statustabelle.

## Schlusscheckliste vor der Meldung an David

- [ ] Haiku und Sonnet eingesetzt (Liste im Bericht).
- [ ] D1–D3 von David beantwortet und umgesetzt.
- [ ] Plan 12.1 enthält keine ungekennzeichneten Claude-Regeln.
- [ ] Situationsregister im Anhang; Gebrauchsanleitung verweist darauf.
- [ ] Ausgabe heisst `praxisfassung/Methodenhandbuch.docx` / `.pdf`.
- [ ] AP8-Beispiel «in 10 Minuten wiederholen».
- [ ] Gender-Inventar vollständig abgearbeitet.
- [ ] Kurzkarten-Inventar: 0 Abweichungen oder Rückfrage.
- [ ] Listen-Inventar abgearbeitet; Vorher/Nachher K6 berichtet.
- [ ] Hattie-Einordnung nach D2; K12 wie gemessen berichtet.
- [ ] Prüfskripte unverändert; Arbeitsfassung unverändert.
- [ ] Jeder Test T1–T16 mit Ist, Ziel, Status im Bericht.
- [ ] Alle Rückfragen David vorgelegt.
- [ ] Erst danach Meldung an David.

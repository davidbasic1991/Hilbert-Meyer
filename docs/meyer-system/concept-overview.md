# Konzept: Unterrichtsplanung nach Meyer im FaBe-Kontext

Stand: 20.12.2026, Entwurf zum Review.

## Drei Bausteine

Das System besteht aus drei Teilen. Jeder Teil hat eine eigene Aufgabe, und keiner ersetzt einen anderen.

**1. Das Gesamthandbuch liefert die Belege.** `etappe-4/Gesamthandbuch.md` ist aus den vier Meyer-Quellen entstanden (Q1 «Was ist guter Unterricht?», Q2 und Q3 «Unterrichtsmethoden I und II», Q4 Auszug aus dem «Leitfaden Unterrichtsvorbereitung»). Die Kette lautet: Quellen, Notizen N1 bis N4, Synthese, Leitfaden, Handbuch. Das Handbuch sagt, *warum* ein Planungsschritt so aussieht. Es legt aber keine verbindliche Reihenfolge fest: Q3 nennt das Standardraster, Q4 das Grundraster, der Leitfaden in Teil 5 fasst wieder anders zusammen, und Meyer betont, dass Planung «spiralförmig» verläuft (GH:1034).

**2. Der Check gibt die Abfolge vor.** Das Dokument «Check Unterrichtsplanung» ist das Rückgrat. Er legt acht Schritte fest (1a, 1b, 2 bis 7) und gibt jedem Schritt Prüfpunkte mit Kriterium, Nachweis und Massnahme. Maschinenlesbar steht diese Abfolge in `specs/planning-state-machine.yaml`. Wo der Check vom Handbuch abweicht oder etwas ergänzt, ist das im Audit `docs/meyer-system/check-audit.md` festgehalten und als [Setzung/Profil] markiert.

**3. Der BFS/FaBe-Kontext setzt den Rahmen.** Die Planungseinheit ist die Lernsituation FaBe, nicht die einzelne Stunde. Woher Thema, Lernziele und Lektionenzahl kommen, bestimmen Ausbildungsprogramm, Bildungsplan FaBe, Schullehrplan FaBe und die BFS-Leistungs- und Lernziele. Diese Referenz ist **noch nicht angelegt**. Sie soll als `specs/fabe-context-schema.md` beschreiben, welche Felder eine Lernsituation hat (Kennung, Unterrichtsthemen, Leistungs- und Lernziele, Lektionenzahl, Verweise auf die Pläne) und woher jedes Feld stammt. Bis dahin verweisen die Schritte 1a, 1b und 6 auf einen Kontext, den das System nicht selbst prüfen kann.

## Wie die Teile zusammenspielen

```
  BFS/FaBe-Kontext  ──────►  1a Skizze ──► 1b Themenstellung
  (fabe-context-schema,                          │
   noch anzulegen)                               ▼
                             2 Bedingungsanalyse  ◄──────────────┐
                                     │                           │ Passung fehlt
                                     ▼                           │
                             3 Didaktische Analyse ──────────────┤
                               (untersuchen)  ◄───────┐          │
                                     │                │          │
                                     ▼                │          │
                             4 Strukturierung ────────┼──────────┘
                               (entscheiden)  ◄────┐  │ Kriterien nicht ableitbar,
                                     │             │  │ Zeitbudget überschritten
                                     ▼             │  │
                             5 Auswertung ─────────┼──┘
                                     │             │ Zeitbudget überschritten
                                     ▼             │
                             6 Verlauf ────────────┘
                                     │
                                     ▼
                             7 Gesamtprüfung ──► Planung abgeschlossen
                                                 (Durchführung und Reflexion
                                                  liegen bei der Lehrperson)

  Gesamthandbuch: Belege zu jedem Prüfpunkt (GH:Zeile), siehe Audit
```

Vereinfacht: Nicht gezeichnet sind der Rücksprung von 1b zu 1a, der Rücksprung von 6 zu 3b und die Rücksprünge von 7 zum betroffenen Schritt 2 bis 6. Alle stehen vollständig in der YAML.

Der Weg geht von aussen nach innen: Zuerst der Rahmen und die Skizze, dann die Klasse, dann die Sache. Die wichtigste Grenze liegt zwischen 3 und 4: Die Analyse untersucht wertfrei, die Strukturierung entscheidet und braucht Begründungen (GH:995). Schritt 5 steht bewusst vor Schritt 6, damit die Feedbackformen feststehen, bevor ihre Zeitpunkte in den Verlauf eingeplant werden. Das ist eine Setzung der Lehrperson; das Handbuch hat die umgekehrte Reihenfolge.

## Rücksprünge

Jeder Schritt endet mit einem Gate: Sind alle Prüfpunkte erfüllt, geht es weiter. Fehlt ein Nachweis, wird zuerst die Massnahme im selben Schritt umgesetzt. Erst wenn das Problem tiefer liegt, springt die Planung zurück, zum Beispiel wenn die Aufgabe nicht zur Lernausgangslage passt (4 zurück zu 2) oder die Zeit nicht reicht (6 zurück zu 4 oder 3b). Nach zwei Rücksprüngen zum selben Ziel hält die Maschine an und die Lehrperson entscheidet (`max_retries: 2`). Das entspricht Meyers Hinweis, dass die Strukturierung erst im Unterricht abgeschlossen ist (GH:1633): Die Maschine erzwingt keine perfekte Planung, sie macht Widersprüche sichtbar.

## Status der Dateien

| Datei | Inhalt | Stand |
|---|---|---|
| `docs/meyer-system/check-audit.md` | Belegprüfung des Checks gegen das Handbuch, Korrekturen K1 bis K5, offene Punkte | Entwurf |
| `specs/planning-state-machine.yaml` | Zustände 1a bis 7, Gates, Rücksprünge mit Grund, `max_retries: 2` | Entwurf |
| `docs/meyer-system/concept-overview.md` | dieses Gesamtbild | Entwurf |
| `specs/fabe-context-schema.md` | Herkunft der Lernziele und Rahmendaten der Lernsituation | noch anzulegen |

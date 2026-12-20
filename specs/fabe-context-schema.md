# Schema: BFS/FaBe-Kontext einer Lernsituation

Stand: 20.12.2026, Entwurf zum Review.

## Zweck

Dieses Schema legt fest, welche Rahmendaten eine Lernsituation FaBe mitbringt, bevor die Planung nach `specs/planning-state-machine.yaml` beginnt. Es beantwortet die Frage, woher Thema, Lernziele und Lektionenzahl kommen. Die Felder sind eine [Setzung/Profil]: Meyer und das Gesamthandbuch kennen diesen Kontext nicht (siehe `docs/meyer-system/check-audit.md`, Schritte 1a und 1b).

## Grenze dieses Entwurfs

Ausbildungsprogramm, Bildungsplan FaBe, Schullehrplan FaBe und die Liste der BFS-Leistungs- und Lernziele liegen nicht im Repo. Struktur, Nummerierung und Wortlaut dieser Pläne sind deshalb unbekannt. Jedes Beispiel und jedes Nummernformat steht konsequent als «offen, Quelle fehlt». Sobald ein Auszug vorliegt, werden die Felder daran ausgerichtet.

## Felder

| Feld | Bedeutung | Quelle | Pflicht s1a | Pflicht s1b | Weitere Nutzung | Format / Beispiel |
|---|---|---|---|---|---|---|
| `ls_id` | Kennung der Lernsituation | Schullehrplan FaBe | ja | ja | alle Schritte (Bezug) | offen, Quelle fehlt |
| `ls_titel` | Titel der Lernsituation | Schullehrplan FaBe | ja | ja | s1b Themenstellung | offen, Quelle fehlt |
| `fachrichtung` | Fachrichtung der Lernenden (Werteliste: offen, Quelle fehlt) | Bildungsplan FaBe | ja | ja | s2 Bedingungsanalyse | offen, Quelle fehlt |
| `lehrjahr_semester` | Ort der Lernsituation in der Ausbildung | Schullehrplan FaBe | ja | nein | s2 Lernausgangslage | offen, Quelle fehlt |
| `unterrichtsthemen` | Liste der Unterrichtsthemen der Lernsituation | Schullehrplan FaBe | ja | ja | s6 Aufteilung (6-1) | offen, Quelle fehlt |
| `handlungskompetenzbereich` | Übergeordneter Bereich im Bildungsplan | Bildungsplan FaBe | nein | ja | s1b Verankerung (1b-1) | offen, Quelle fehlt |
| `handlungskompetenz` | Handlungskompetenz, auf die die Lernsituation zielt | Bildungsplan FaBe | nein | ja | s1b Verankerung, s3 Zielanalyse | offen, Quelle fehlt |
| `bfs_leistungsziele` | BFS-Leistungsziele mit Nummer und Wortlaut | Bildungsplan FaBe | ja | ja | s3 Zielkatalog (3-3), s5 Erfolgskriterien (5-1) | offen, Quelle fehlt |
| `bfs_lernziele` | Lernziele der Schule zu den Leistungszielen | Schullehrplan FaBe | ja | ja | s3 Zielkatalog, s5 Erfolgskriterien | offen, Quelle fehlt |
| `k_stufe` | Taxonomiestufe je Leistungs- oder Lernziel | Bildungsplan FaBe | nein | nein | s2 Kompetenzstufe (2-2), s3 Zielanalyse | offen, Quelle fehlt |
| `lektionenzahl` | Lektionen der Lernsituation à 45 Minuten | Schullehrplan FaBe | ja | ja | s6 Aufteilung und Zeiten (6-1, 6-3) | offen, Quelle fehlt |
| `verweis_ausbildungsprogramm` | Fundstelle im Ausbildungsprogramm | Ausbildungsprogramm | nein | ja | s1b Verankerung (1b-1) | offen, Quelle fehlt |
| `verweis_bildungsplan` | Fundstelle im Bildungsplan FaBe | Bildungsplan FaBe | nein | ja | s1b Verankerung (1b-1) | offen, Quelle fehlt |
| `verweis_schullehrplan` | Fundstelle im Schullehrplan FaBe | Schullehrplan FaBe | nein | ja | s1b Verankerung (1b-1) | offen, Quelle fehlt |
| `vorangehende_ls` | Lernsituationen, auf denen diese aufbaut | Schullehrplan FaBe | nein | nein | s2 Lernausgangslage | offen, Quelle fehlt |

Hinweise zur Pflicht:

- **s1a** braucht, was der Prüfpunkt 1a-1 verlangt: Thema, Unterrichtsthemen, BFS-Leistungs- und Lernziele und Lektionenzahl, jeweils mit Planverweis. Darum sind `ls_id`, `ls_titel`, `unterrichtsthemen`, `bfs_leistungsziele`, `bfs_lernziele` und `lektionenzahl` Pflicht. `fachrichtung` und `lehrjahr_semester` sind Pflicht, weil die Lernausgangslage (1a-2) ohne sie nicht bestimmt werden kann. Das ist eine Setzung, kein Prüfpunkt des Checks.
- **s1b** braucht zusätzlich die Verankerung (1b-1): mindestens ein Verweis auf eine verbindliche Grundlage. Der Check nennt drei mögliche Grundlagen, verlangt aber nur eine Zuordnung. In diesem Entwurf sind alle drei Verweisfelder als Pflicht markiert; ob einer genügt, ist offener Punkt 2.
- `handlungskompetenzbereich` und `handlungskompetenz` sind für s1b als Pflicht gesetzt, weil die Themenstellung an eine Kompetenz anschliessen soll. Ob der Bildungsplan FaBe diese Gliederung so verwendet: offen, Quelle fehlt.

## Prüfregel für den Start

Die Zustandsmaschine startet in s1a nur, wenn alle Pflichtfelder für s1a ausgefüllt sind. Der Übergang von s1b zu s2 setzt zusätzlich die Pflichtfelder für s1b voraus. Fehlt ein Pflichtfeld, gilt die Massnahme des Checks: «Die Pläne nachschlagen und die Angaben ergänzen».

## Vorlage

```yaml
lernsituation:
  ls_id:                       # offen, Quelle fehlt
  ls_titel:
  fachrichtung:                # offen, Quelle fehlt (Werteliste)
  lehrjahr_semester:
  unterrichtsthemen: []
  handlungskompetenzbereich:   # offen, Quelle fehlt
  handlungskompetenz:          # offen, Quelle fehlt
  bfs_leistungsziele:          # Nummernformat: offen, Quelle fehlt
    - nummer:
      wortlaut:
      k_stufe:
  bfs_lernziele:
    - nummer:
      wortlaut:
      bezug_leistungsziel:
  lektionenzahl:
  verweise:
    ausbildungsprogramm:
    bildungsplan:
    schullehrplan:
  vorangehende_ls: []
```

## Offene Punkte

1. Auszüge aus Bildungsplan FaBe, Schullehrplan FaBe und Ausbildungsprogramm hochladen, damit Struktur und Nummerierung festgelegt werden können.
2. Genügt für die Verankerung in s1b ein Verweis, oder braucht es alle drei?
3. Werteliste für `fachrichtung` und das Format von `lehrjahr_semester` festlegen.
4. Gibt es K-Stufen im Bildungsplan selbst oder erst im Schullehrplan?

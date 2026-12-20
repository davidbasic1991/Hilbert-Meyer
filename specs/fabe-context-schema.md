# Schema: BFS/FaBe-Kontext einer Lernsituation

Stand: 20.12.2026, Entwurf zum Review. Ausgerichtet an den hochgeladenen Vault-Notizen (LS 1.01 bis 2.18, Leistungsziele a1.x, `00_Leistungsziele_nach_HK.md`).

## Zweck

Dieses Schema legt fest, welche Rahmendaten eine Lernsituation FaBe mitbringt, bevor die Planung nach `specs/planning-state-machine.yaml` beginnt. Die Daten stehen bereits in der Vault. Darum führt das Schema keine eigenen Feldnamen, es verweist auf die Felder und Abschnitte der Vault-Notizen. Eigene Felder gibt es nur, wo die Planung etwas braucht, das in der Vault nicht steht. Sie sind als [Setzung/Profil] markiert.

## Prüfstand der Grundlage

Die Prüfung der Daten liegt bei der Vault. Alle 26 LS-Notizen (1.01 bis 2.18) tragen `status: geprüft`, `geprueft_am: 2026-09-24`, `geprueft_wie: slp-vergleich`. Die gelesenen LZ-Notizen a1.x tragen `status: geprüft`. Ausnahme: `00_Leistungsziele_nach_HK.md` trägt selbst `status: ungeprüft`.

Getrennt davon, was ich für dieses Schema selbst gelesen habe:

| Material | Von mir gelesen |
|---|---|
| LS 1.01 bis 2.05 | vollständig |
| LS 2.06 bis 2.18 | nur Frontmatter, Haupttext nicht gelesen |
| LZ a1.1.1 und a1.5.2 | vollständig |
| übrige LZ a1.x | nur `k_stufe`, `k_stufe_slp` und `status` |
| `00_Leistungsziele_nach_HK.md` | Anfang (rund 40 Zeilen) |
| SLP vG Kind, SLP vG MmB, Bildungsplan FaBe 2020, drei Ausbildungsprogramme BFS | nicht gelesen |

## Planungsparameter [Setzung/Profil]

Eine LS-Notiz gilt für beide Fachrichtungen (`fachrichtung: [Kind, MmB]`). Geplant wird aber für eine Klasse. Darum braucht die Planung einen Parameter:

| Feld | Bedeutung | Werte | Pflicht s1a | Pflicht s1b |
|---|---|---|---|---|
| `fachrichtung_planung` | Fachrichtung der Klasse, für die geplant wird | `Kind` oder `MmB` (Werte aus `fachrichtung` der LS-Notizen) | ja | ja |

Alle Felder mit `_kind` / `_mmb` und alle Abschnitte unter `## Kind` / `## MmB` werden nach diesem Parameter gelesen. «Generalistisch» kommt in keiner Datei vor und ist kein Wert.

## Felder aus der LS-Notiz (`type: lernsituation`)

| Vault-Feld oder Abschnitt | Bedeutung | Pflicht s1a | Pflicht s1b | Nutzung im Check | Format / Beleg |
|---|---|---|---|---|---|
| `nummer` | Kennung der LS | ja | ja | alle Schritte | Text, z. B. `"1.08"` |
| `titel_kind` / `titel_mmb` | Titel je Fachrichtung | ja | ja | s1b Themenstellung | Titel können abweichen: LS 1.08 Kind «Bewegung ermöglichen und Angebote gestalten», MmB «Aktivitäten bedürfnisgerecht gestalten»; ebenso LS 2.02 |
| `fachrichtung` | Fachrichtungen, für die die LS gilt | ja | ja | Prüfung von `fachrichtung_planung` | Liste, Werte `Kind`, `MmB` |
| `lehrjahr` | Lehrjahr der LS | ja | nein | s2 Lernausgangslage | ganze Zahl, in den Notizen `1` oder `2` |
| `semester` | Semester der LS | ja | nein | s2 Lernausgangslage | **offen, Quelle fehlt**: steht in keiner LS-Notiz; der SLP hat eine Semesterübersicht (von mir nicht gelesen) |
| `hk` | Handlungskompetenz (Code) | nein | ja | s1b Verankerung (1b-1), s3 | z. B. `b7`, `a1`, `c3`, `d4` |
| `hk_titel` | Titel der Handlungskompetenz, Wortlaut nach SLP | nein | ja | s1b Verankerung | z. B. «Bewegungsfördernde Umgebung schaffen» (LS 1.08); Regel siehe «HK-Titel: Regel und Befund-Flag» |
| `hk_zusatz_mmb` | zusätzliche HK nur für MmB | nein | ja, falls vorhanden und `fachrichtung_planung: MmB` | s1b Verankerung | optional, z. B. `f6` (LS 1.08) |
| `lektionen_kind` / `lektionen_mmb` | Lektionen je Fachrichtung | ja | ja | s6 Aufteilung und Zeiten (6-1, 6-3) | ganze Zahl; abweichend z. B. LS 2.15 (8/12), 2.17 (8/4), 2.18 (4/8) |
| `leistungsziele_kind` / `leistungsziele_mmb` | BFS-Leistungsziele je Fachrichtung | ja | ja | s3 Zielkatalog (3-3), s5 Erfolgskriterien (5-1) | Liste von Wikilinks auf LZ-Notizen, z. B. `"[[b7.1.1]]"` |
| Abschnitt «Leistungsziele BFS» | Code, K-Stufe und Wortlaut im SLP | ja | ja | s3, s5 | Tabelle `Code \| K \| Wortlaut im SLP`; die Spalte K ist die SLP-K-Stufe (Beleg: a1.5.2 steht in LS 2.05 mit K3) |
| Abschnitt «Lernziele Unterricht BFS» | Lernziele der Schule | ja | ja | s3 Zielkatalog, s5 Erfolgskriterien | «Ich kann …», nummeriert, gruppiert nach Leistungsziel («Zu [[…]]») |
| Abschnitt «Ausbildungsprogramm BFS» | Inhalte laut Spalte «Ausbildungsprogramm BFS» im SLP; gilt zugleich als `unterrichtsthemen` [Setzung/Profil] | ja | ja | s1a Unterrichtsthemen (1a-1), s1b Verankerung, s3a Sachanalyse, s6 Aufteilung (6-1) | Stichpunkte je Leistungsziel; laut LS 1.08 aus dem SLP-PDF ergänzt |
| `quelle` | Fundstelle im SLP | ja | ja | s1a Planverweis (1a-1), s1b Verankerung | Wikilinks mit Seite, z. B. `SLP vG Kind, S. 17, 18` |
| Abschnitt «Hinweise im SLP» | Hinweise des SLP zur LS | nein | nein | s2, s3 | optional |
| Abschnitt «Literatur laut SLP» | Literatur laut SLP | nein | nein | s4a Sachanalyse | optional |
| Abschnitt «Bildungsplan: Leistungsziele Betrieb `<hk>`» | betriebliche Leistungsziele zur HK | nein | nein | s3 Zielanalyse (Bezug Betrieb) | optional; Nutzung ist [Setzung/Profil] |
| Abschnitte «Unterschiede Kind ↔ MmB», «Befunde» | Abweichungen und Prüfbefunde | nein | nein | s2 | optional |
| `baut_auf` | LS, auf denen diese aufbaut | nein | nein | s2 Lernausgangslage | Liste von Wikilinks |
| `baut_auf_ungeprueft` | LS, auf denen diese vermutlich aufbaut | nein | nein | s2, nur als Hinweis | **ungeprüft**: nicht als gesicherte Vorkenntnis verwenden |
| `material`, `fachtexte` | Zusammenfassung und Fachtexte | nein | nein | s4a Sachanalyse | optional |
| `status`, `geprueft_am`, `geprueft_wie`, `stand` | Prüfvermerk der Notiz | nein | nein | Startregel (Warnung) | z. B. `geprüft`, `2026-09-24`, `slp-vergleich` |

## Felder aus der LZ-Notiz (`type: leistungsziel`)

| Vault-Feld | Bedeutung | Nutzung | Format / Beleg |
|---|---|---|---|
| `code` | Code des Leistungsziels | Verknüpfung mit `leistungsziele_*` | z. B. `a1.5.2` |
| `k_stufe` | K-Stufe **laut Bildungsplan** | Vergleich mit SLP | z. B. `K2`. Achtung: In der Vault meint `k_stufe` den Bildungsplan, nicht den SLP (Beleg: a1.5.2, Befund «im SLP K3, im Bildungsplan K2») |
| `k_stufe_slp` | K-Stufe laut SLP, nur bei Abweichung gesetzt | führende K-Stufe | unter den a1-Notizen nur bei a1.5.2 (`K3`) |
| `hk`, `hk_titel` | Handlungskompetenz | Abgleich mit der LS-Notiz | wie in der LS-Notiz |
| `ls` | LS, in denen das Leistungsziel vorkommt | s2 Lernausgangslage (Vorkommen in früheren LS) | Liste von Wikilinks |
| `quelle`, `status` | Herkunft und Prüfvermerk | Startregel (Warnung) | |

## K-Stufe: Regel und Abweichungs-Flag

Führend für die BFS-Planung ist die K-Stufe des SLP (Entscheid David, 20.12.2026). Die Planung leitet je Leistungsziel zwei Werte ab [Setzung/Profil]:

| Abgeleitetes Feld | Regel |
|---|---|
| `k_stufe_planung` | `k_stufe_slp`, falls in der LZ-Notiz gesetzt; sonst die Spalte K im Abschnitt «Leistungsziele BFS» der LS-Notiz |
| `k_abweichung_bildungsplan` | `true`, wenn `k_stufe_planung` und `k_stufe` (Bildungsplan) verschieden sind; sonst `false` |

Ist das Flag gesetzt, wird die Abweichung in s3 (Zielanalyse) und s5 (Erfolgskriterien) sichtbar vermerkt. In der Zustandsmaschine prüfen das die Gates 3-6 (Ziele), 4-8 (Aufgabenkette) und 5-7 (Erfolgskriterien); fehlt die Passung, springt sie von s4 oder s5 nach s3 (3b) zurück, je höchstens zweimal. Beispiel: a1.5.2 hat `k_stufe_planung: K3`, `k_abweichung_bildungsplan: true`.

Die Regel liest bei fehlendem `k_stufe_slp` die Tabelle der LS-Notiz, nicht `k_stufe`. So bleibt der SLP führend, auch wenn das Feld in einer Notiz fehlt. Ich habe `k_stufe_slp` nur in den a1-Notizen gesehen.

## HK-Titel: Regel und Befund-Flag

Führend ist der Wortlaut des SLP, wie bei der K-Stufe. Die Vault hält das schon so: Der Befund in LS 1.04 sagt, der SLP schreibe «…sozialen und kulturellen Zusammenleben…», Bildungsplan und LZ-Notizen (z. B. c1.1.1) «…Leben…», und «Der Wortlaut hier bleibt nach SLP». Die Planung leitet ab [Setzung/Profil]:

| Abgeleitetes Feld | Regel |
|---|---|
| `hk_titel_abweichung_bildungsplan` | `true`, wenn `hk_titel` der LS-Notiz und `hk_titel` der LZ-Notizen dieser HK verschieden sind oder der Abschnitt «Befunde» der LS-Notiz eine Abweichung nennt; sonst `false` |

Ist das Flag gesetzt, wird die Abweichung in s1b (Verankerung) vermerkt.

## Aufgabenkette

Für die Aufgabenkette (s4b, s5) gilt laut `00_Leistungsziele_nach_HK.md`: Eine Aufgabe darf eine Stufe unter der K-Stufe des Leistungsziels liegen, die Kette muss diese K-Stufe erreichen, K6 ist gesperrt (E-283). Die Übersicht trägt `status: ungeprüft`. Gate 4-8 in der Zustandsmaschine setzt diese Regel um.

## Felder ohne Quelle in der Vault

| Feld | Bedeutung | Pflicht s1a | Pflicht s1b | Stand |
|---|---|---|---|---|
| `semester` | siehe oben | ja | nein | offen, Quelle fehlt |

## Kurzes Mapping zur Zustandsmaschine

- **s1a** braucht: `fachrichtung_planung`, `nummer`, Titel, `lehrjahr`, `semester`, Lektionen, Leistungsziele mit Wortlaut, Lernziele, Unterrichtsthemen (Abschnitt «Ausbildungsprogramm BFS») und `quelle`. Das deckt Prüfpunkt 1a-1 (Thema, Unterrichtsthemen, Leistungs- und Lernziele, Lektionen mit Planverweis) und die Lernausgangslage (1a-2).
- **s1b** braucht zusätzlich die Verankerung (1b-1): `hk`, `hk_titel`, `hk_zusatz_mmb` falls vorhanden, Abschnitt «Ausbildungsprogramm BFS» und `quelle`.
- Für jedes Feld gilt die Fachrichtung aus `fachrichtung_planung`.

## Prüfregel für den Start

Die Zustandsmaschine startet in s1a nur, wenn alle Pflichtfelder für s1a vorhanden sind. Der Übergang von s1b zu s2 setzt zusätzlich die Pflichtfelder für s1b voraus. Fehlt ein Pflichtfeld, gilt die Massnahme des Checks: «Die Pläne nachschlagen und die Angaben ergänzen». Steht `status` einer verwendeten LS- oder LZ-Notiz nicht auf `geprüft`, gibt die Planung eine Warnung aus, hält aber nicht an [Setzung/Profil].

## Vorlage

```yaml
planungskontext:
  ls: "[[LS 1.08]]"              # Verweis auf die LS-Notiz, keine Kopie der Daten
  fachrichtung_planung: Kind     # Kind | MmB
  semester:                      # offen, Quelle fehlt
  hk_titel_abweichung_bildungsplan:   # abgeleitet
  k_stufen:                      # abgeleitet, je Leistungsziel
    - leistungsziel: "[[b7.4.1]]"
      k_stufe_planung: K4        # Spalte K in LS 1.08
      k_abweichung_bildungsplan: # aus LZ-Notiz b7.4.1 (nicht hochgeladen)
```

## Offene Punkte

1. `semester`: Woher kommt die Angabe? Die Semesterübersicht im SLP habe ich nicht gelesen.
2. Verankerung in s1b: Genügt ein Verweis, oder braucht es alle?

Geklärt am 20.12.2026: `unterrichtsthemen` gleich Abschnitt «Ausbildungsprogramm BFS» [Setzung/Profil]; `handlungskompetenzbereich` gestrichen; HK-Titel nach SLP mit Befund-Flag.

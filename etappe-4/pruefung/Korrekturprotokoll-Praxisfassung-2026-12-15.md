# Korrekturprotokoll Praxisfassungen (15.12.2026)

Grundlage sind die beiden Prüfberichte vom 15.12.2026:

- `etappe-4/pruefung/Pruefbericht-Praxisfassung-Gesamthandbuch-Vollfassung-2026-12-15.md` (GH)
- `unterrichtsmethoden-teil-2/pruefung/Pruefbericht-Praxisfassung-Methodenhandbuch-T5-Probe-2026-12-15.md` (MH)

Die Befunde wurden in die Praxisfassung eingearbeitet, in den Teil-Dateien und in der T5-Probe. Die Arbeitsfassungen (AF, Notizen N1–N4, Karten) sind unverändert. Jede inhaltliche Änderung wurde gegen die AF geprüft: Was in Runde 1 verschärft oder neu erfunden war, wurde in Runde 2 und 3 auf die AF zurückgeführt. Das Gesamthandbuch wird jetzt mit `etappe-4/werkzeuge/kompiliere_praxisfassung.py` aus den Teil-Dateien zusammengesetzt.

## Messwerte vorher / nachher

| Test | Gemini-Lieferung | nach Korrektur | Ziel |
|---|---|---|---|
| Umfang Gesamthandbuch (Markdown) | 31 503 W. | 36 019 W. | ≈ 45 000 (G-E5) – **offen, −20 %** |
| G-T6 Leitfaden-Schritte vollständig (Vorlage 5.2) | unvollständig | 11 / 11 | 11 / 11 |
| G-T6 Kernaussagen-Abschnitte (Vorlage 5.3) | unvollständig | 20 / 20 | alle |
| G-T13 Verweise nicht auflösbar | > 0 | 0 von 228 | 0 |
| G-T2 Quellenklammern im Fliesstext | > 0 | 0 | 0 |
| G-T5 Belegzeilen / Formen | 53 / 32, Seiten fehlen | 56 / 28 | ein Schema; die Restvielfalt kommt von der erlaubten Lektionsfolge bei *Unterrichtsplanung* |
| G-T7 Satzlänge Fliesstext | – | Ø 13,2, > 25 W.: 4 % | kurz |
| G-T11 8-Wort-Passagen gegen AF / davon auch in N1–N4 | 184 / 25 | 217 / 34 | **teilweise:** Der Rest sind Zitate in «», Fachformeln, die Daumenregel-Skala, Literaturangaben und Bogen-Items |
| G-T16 «ß» / Markdown-Reste in PDF und DOCX | Reste vorhanden | 0 / 0 | 0 |
| PDF | Titel mit Projektvermerk, Kapitel 2.x | neutraler Titel, Teil 3 = 3.1–3.10, 100 S., 49 Lesezeichen inkl. Schritte | – |
| MH T6 Kartenvorlage 6.2 | nein | 10 / 10 | 10 / 10 |
| MH T8 Zitate ≥ 6 W. | mehrere | 0 | ≤ 1 je Karte |
| MH Word-Probe | fehlte | `T5-Arbeitsblaetter-und-Kooperatives-Lernen.docx` mit Kasten-Anhang | vorhanden |

## Erledigt

**Gesamthandbuch:**
- K2–K5;
- M1, M3–M19, M21–M23;
- M20 nur teilweise: 5 von 115 Werkangaben in Belegzeilen haben noch keine Seiten (Teil 2 Z. 217 und 269, Teil 5 Z. 27);
- G1–G19, G21, G22;
- G20: Teil 3 umnummeriert, Schritte im PDF-Verzeichnis.

Der Build (`build_praxisfassung.py`) hat einen neutralen Titel und intakte Gender-Sterne. Das Inhaltsverzeichnis ist statisch, Chrome wird über `find_chrome()` gefunden, und der gemeinsame Lesefilter ist so eingegrenzt, dass das Wort «Etappe» im Inhalt (Galperin) erhalten bleibt. Die Metadaten sind bereinigt.

**Methodenhandbuch T5:**
- M1–M12;
- G1–G3, G5–G7, G9, G10;
- G11: Docstring von `messung_praxis.py`.

Den Kasten «Forschungszahlen richtig lesen» gibt es jetzt als Anhang (M4/E3).

## Ohne Rückfrage entschieden (sollte David bestätigen)

- **Kürzungen K4, K5, M5–M8:** Der Prüfbericht wollte das David entscheiden lassen. Alles wurde zurückgeholt, als Checklisten in Teil 5 (5.3, 5.5–5.7). Ein Kürzungsprotokoll gibt es nicht.
- **Vorlage 5.2:** Leitfragen ergänzt, Kurz-Check zusätzlich behalten.
- **MH-Vorlage 6.2 (M1, M2):** Kartenvorlage wiederhergestellt statt die Abweichung freizugeben.
- **Formelhafte «Kritische Einordnungen»:** In Teil 3B sind fünf ersatzlos gestrichen, weil die AF sie nicht stützt (10 → 5). Der Kasten «Forschungszahlen richtig lesen» deckt das Thema allgemein ab.

## Entfallen ohne eigenen Befund

Abgleich der Gemini-Fassung (01d9d39) mit der jetzigen Fassung, Satz für Satz:

- **Teil 0:** Zielgruppensatz «Studierende, Referendar*innen, Berufs- und Quereinsteigende …», ersetzt durch den Eigengebrauchssatz (G18).
- **Teil 2, gekürzt in «Worum es geht»:** −190 Wörter, etwa:
  - digitale Infrastruktur (Schritt 0);
  - die fünf Schritte der Aufgabenlösung (Schritt 1);
  - Passung bzw. «Idee beerdigen»;
  - «Wer seine Gedanken aufschreibt, klärt sie» (Schritt 6);
  - der Stolperstein «Ausgedehnte Hausaufgabenkontrolle».
- **Teil 3A:** Einleitungssätze der Kapitel 3.1–3.4, ersetzt durch Kernaussagen.
- **Teil 3B:**
  - Einleitung 3.6 («Ohne Klima … bleibt Förderung Wunschdenken»);
  - Einleitung 3.10 («Gestaltungsspielräume erkennen und nutzen»);
  - Kurzfassung des Ausblicks in 3.7 (der Kasten «Was heisst das…» ist erhalten).
- **T5:**
  - Freiflug-Beispiel ohne die «Öko-Idyllen»;
  - Zitate «Alles ist möglich», «Ach, du je!», «Und jetzt macht ihr das Arbeitsblatt!» (MH G6, sinngemäss erhalten);
  - «Fairer Team-Wettbewerb» (Gruppenrallye; Motivationsbehauptung MH M7).

## Offen (Entscheid von David nötig)

1. **Umfang G-E5:** Das Gesamthandbuch hat ≈ 36 000 statt ≈ 45 000 Wörter. Es wurde nicht künstlich aufgefüllt. Wenn das Ziel gilt, braucht es einen Entscheid, wo erweitert wird. Vorschlag: Teil 2, Kurzbeispiele und Kurz-Checks.
2. **MH G4, du-Anrede:** Die T5-Probe ist weiterhin in der du-Anrede geschrieben, wie das Gesamthandbuch. Der Plan sieht das nicht ausdrücklich vor.
3. **MH G8, Register (E5):** Die Verweisliste der AF ist in die Karten eingearbeitet. Ein eigenes Register im Anhang fehlt noch. Es lohnt sich erst, wenn mehr als die T5-Probe vorliegt.
4. **Satzvorlage «Das besondere Lernpotenzial besteht darin, dass …»:** Sie steht in Teil 2 und im Planungsraster in Teil 5 und ist wortgleich mit der Notiz. Sie wurde als feste Formel belassen.
5. **Prüfraster 5.6:** Es hat sechs Zeilen, weil Ziele und Inhalte getrennt aufgeführt sind. Die AF fasst sie im Beispielsatz zusammen.
6. **Lesetest** mit einer Lehrperson steht noch aus.
7. `Probe-Schritt6-und-Merkmal8.md` bleibt unverändert als historische AP2-Probe.

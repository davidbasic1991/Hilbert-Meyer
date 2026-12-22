# Prüfbericht: Praxisfassung T9, 15. Dezember 2026

Prüfling: `praxisfassung/T9-Gruppenunterricht-und-hybrider-Mix.md` (P-Zeilen).
Beleg: `karten/T9-Gruppenunterricht-und-hybrider-Mix.md` (A-Zeilen), M2 Teil 1, `praxisfassung/_register-T9.md`.
Gelesen: Einführung, «Auf einen Blick», alle 9 ausführlichen Karten, das Register. Die Arbeitsfassung enthält keine eigentlichen Kurzkarten, nur eine Verweisliste. Diese gehört ins Register und steht dort.

## Kurzurteil: freigabefähig mit Korrekturen

- Kritische Befunde: 0. Ablaufschritte, Zeiten, Gruppengrössen und alle Zahlen sind vollständig (6 Min., 45 Sek., 7 Min., drei bis vier Stunden, sieben bis acht Prozent, sechs Bildkarten, Teile 3/4/5, fünf Sätze, 9 Spielregeln, 8 Stärken, 7 Risiken, Elemente 1–7, Kompetenzstufen 1–3, 1 000 m, d = 0,79).
- Alle neun Kurzprofile stimmen mit M2 überein, ohne Seitenangaben. Alle Verweise «→ Tn-xx» sind in M2 auflösbar (T5-02, T5-03, T4-17, T7-11, T9-01 bis T9-09).
- Mittel (12): vor allem die Einführung (falscher Verweis auf Kurzkarten, Grundformen falsch eingeordnet, erfundene Einstiegsempfehlung), zwei verschmolzene Buchbeispiele, eine Verschärfung in T9-07, die in T9-09 nicht abgegrenzte Think-Pair-Share-Aussage und mehrere Verständnisprobleme.
- Gering (27): Modalverben, Mengenwörter, kleine Lücken, Zitate, Titel.
- Keine Treffer für «Buch», `(S. ` ausserhalb von Forschung und Fundstelle, ß, PDF, «Textzusammenhang» oder Interna. «Meyer/Junghans» steht nur in den Fundstellen. Es gibt neun Fundstellen, je eine pro Karte, und alle Pflichtabschnitte in der richtigen Reihenfolge.

## Messwerte (Skript `pruefe_praxis.py`)

| Test | Prüfpunkt | Ziel | Ist | Urteil |
|---|---|---|---|---|
| T1 | Interne Vermerke | 0 | 0 | ok |
| T2 | Seitenangaben im Kartentext | 0 | 0 | ok |
| T3 | «das Buch»/«Meyer/Junghans» im Kartentext | 0 | 0 | ok |
| T4 | Wörter in Quellenklammern | ≤ 1 % | 0,0 % (2 Wörter) | ok |
| T5 | Fundstelle genau eine, einheitlich | 1 Format, 1 je Karte | 9/9 | ok |
| T6 | Kartenvorlage | 100 % | 9/9 | ok |
| T7 | Satzlänge | Ø ≤ 16, > 25 Wörter ≤ 10 % | Ø 11,0; 0,0 % (0 von 406 Sätzen) | ok |
| T8 | Wörtliche Zitate | ≤ 1 je Karte, < 15 Wörter | 9/9 ok, Zitatwörter 0,0 % | ok |
| T9 | Zahlenabgleich | 0 fehlende (manuell sichten) | 10 fehlend von 65 Zahlen | NICHT OK (nur Fehlmeldungen, s. u.) |
| T11 | 8-Gramm-Abstand zum Buchtext | 0 Treffer | 0 | ok |
| W | Umfang je Karte | ≤ 750 | max. 749, Ø 596, 0 Karten über 750 | ok |
| ß | ß-Treffer | 0 | 0 | ok |
| GF | Guillemets-Fehler | 0 | 0 | ok |

Wörter je Karte laut Skript: T9-01 749, T9-02 502, T9-03 747, T9-04 676, T9-05 665, T9-06 302, T9-07 740, T9-08 406, T9-09 582.

**T9-Meldungen gesichtet: alle 10 sind Fehlmeldungen.** Es fehlt keine inhaltliche Zahl. Es sind Abschnitts- und Seitennummern aus den Quellenklammern der Arbeitsfassung: «10,2» (T9-01, 05, 06, 07), «10,5» (T9-09), 411 (T9-03), 399/401/402/405 (T9-04), «402–403» (T9-07). Die inhaltlichen Zahlen wurden von Hand abgeglichen und sind vollständig.

## Befundtabelle

Schwere: M = mittel, G = gering. Kritisch: keine. Zeilen: P = Praxisfassung, A = Arbeitsfassung.

### A) T10 Nichts erfunden / Verfälschung

| Nr. | Schwere | Karte / Abschnitt | Ist (Praxis) | Soll | Beleg (Arbeitsfassung) |
|---|---|---|---|---|---|
| 1 | M | Einführung (P13) | «Wer neu mit Gruppenarbeit beginnt, startet am besten mit T9-01, T9-05 und T9-04.» | Streichen. Die Reihenfolge ist erfunden. Ersatz, der belegt ist: «Wer neu mit Gruppenarbeit beginnt, gibt zuerst geschlossene Aufträge (→ T9-05).» | A77: «Geschlossene Arbeitsaufträge empfiehlt das Buch besonders, wenn eine Klasse neu an Gruppenarbeit herangeführt wird». Kein Satz empfiehlt eine Kartenreihenfolge. |
| 2 | M | Einführung (P7) | «Die erste Gruppe von Karten beschreibt die Grundformen. … T9-02 zeigt die themengleiche Form … T9-03 …» | Ersetzen: «Die ersten drei Karten behandeln den konventionellen Gruppenunterricht und seine zwei Ausgestaltungen nach Thema (themengleich, themendifferenziert).» Das «Grundformen» im Plural ist falsch, denn T9-01 nennt vier Grundformen. | A86–91: vier Grundformen, nur die erste und zweite ausführlich. A91: «Innerhalb der Grundform 1 lassen sich themengleiche und themendifferenzierte Arbeit … kombinieren». |
| 3 | M | Einführung (P11) | «Weitere Einträge, die nur knapp behandelt werden, stehen als Kurzkarten am Ende des Kapitels.» | Streichen oder ersetzen durch: «Weitere Stichworte, etwa Raum, Zeit, Beobachtung, Gruppennamen und die weiteren Grundformen, stehen im Register.» Die Datei hat keine Kurzkarten, die Verweisliste liegt im Register (`_register-T9.md`). | A526: «Verweisliste und Kurzkarten»; der Inhalt ist nur eine Tabelle (A530–556), keine Kurzkarte. |
| 4 | M | T9-01 Beispiel (P66–67) und T9-05 Beispiel (P244) | T9-01: «Eine 4. Klasse … wiederholt in vier … Gruppen … Am Ende einer Gruppenarbeitsphase bekommen Lila, Rosa und Ocka noch sieben Minuten. Panta und Rhei üben …» T9-05: «Als Anschlussaufgabe üben Panta und Rhei … Lila, Rosa und Ocka erhalten noch sieben Minuten.» | Zwei getrennte Buchbeispiele sind zu einer Klasse verschmolzen. Der Text sagt vier Gruppen und nennt dann fünf. Trennen: «Andernorts bekommen am Ende einer Gruppenarbeitsphase die Gruppen Lila, Rosa und Ocka noch sieben Minuten, während die Gruppen Panta und Rhei üben, ihr Ergebnis als Dialog oder simuliertes Streitgespräch zu präsentieren.» «Gruppen» ausschreiben, denn es sind Gruppennamen. In T9-05 «Als Anschlussaufgabe» und die Verknüpfung mit den Tier-Aufträgen streichen. | A94–95: zwei getrennte Beispiele (Fuchs, S. 396; Anschlussaufgabe «Die Gruppen Lila, Rosa und Ocka …», S. 401–402). A318 / T9-05-Beispiel: zwei getrennte Spiegelstriche. |
| 5 | M | T9-07 Darauf achten, «Trittbrettfahren begrenzen» (P310) | «Eine ausdrückliche Gegenmassnahme gibt es nicht. Die Regeln halten aber …» | Verschärfung («gibt es nicht» statt «wird nicht genannt») und Stichwort passt nicht zum Satz. Soll: «**Trittbrettfahren beachten:** Einzelne tun nichts und nutzen die Solidarität der anderen aus. Eine ausdrückliche Gegenmassnahme wird nicht genannt. Die Regeln halten aber fest, dass jede Person zuerst für sich und dann für die Gruppe verantwortlich ist und gemeinsame Arbeiten gerecht verteilt werden.» | A413: «Das Buch nennt keine ausdrückliche Gegenmassnahme; die Spielregeln halten aber fest …» |
| 6 | M | T9-09 Wann passt es? (P381) | «Gruppenunterricht in digitalen Settings kennt dieselben Varianten wie im Präsenzunterricht und bietet sich als zweiter Schritt im Think-Pair-Share an (→ T5-03).» | Das ist eine Aussage über die Grundform 2 des Gruppenunterrichts, nicht über den Sozialformen-Mix. Sie steht in der Arbeitsfassung unter «Varianten» (A516) und als Register-Eintrag. Aus «Wann passt es?» streichen und in «Varianten und Kombinationen» als eigener Punkt setzen: «Davon zu unterscheiden ist der Gruppenunterricht in digitalen Settings (→ T9-01). Er kann als zweiter Schritt eines Think-Pair-Share dienen (→ T5-03).» | A516: «Im Abschnitt über Gruppenunterricht nennt das Buch die Grundform «Gruppenunterricht in digitalen Settings» … Dort bietet sich Gruppenunterricht als zweiter Schritt … an». |
| 7 | M | T9-03 Varianten (P140) | «In einem Deutschbeispiel sind es die verschiedenen Schreibgeheimnisse eines Autors.» | Verweis ins Leere: Das Deutschbeispiel wird nirgends ausgeführt, die Lesenden kennen es nicht. Satz streichen. | A200: «Im Deutschbeispiel sind es die verschiedenen «Schreibgeheimnisse» des Autors»; A211: «wird im Buch nur als Verweis genannt». |
| 8 | G | T9-01 Wann (P37) | «Die Form gehört in die Erarbeitungsphase nach dem Einstieg.» | «Die Form wird besonders in Erarbeitungsphasen eingesetzt, nachdem der Einstieg die Inhalte vorgestellt hat.» | A38: «wird «insbesondere» in Erarbeitungsphasen angesetzt». |
| 9 | G | T9-09 Worum (P378) | «… führen … unterschiedliche Arbeitsschritte aus, jede in ihrem eigenen Tempo.» | «… und können dabei in ihrem eigenen Tempo arbeiten.» | A479: «können dabei in ihrem eigenen Tempo arbeiten». |
| 10 | G | T9-04 Wann (P163) | «… keine spezifischen fachlichen Teilkompetenzen nötig sind …» | «ganz» ergänzen: «keine ganz spezifischen fachlichen Teilkompetenzen». | A226. |
| 11 | G | T9-01 Darauf achten, «Präsentationen variieren» (P60) | «Sonst hört bald niemand mehr zu.» | «Sonst hört nach der dritten Präsentation kaum noch jemand zu.» Verschärfung und verlorene Zahl. | A69: «sonst hört nach der dritten Präsentation kaum noch jemand zu». |
| 12 | G | T9-05 Worum (P208) | «In der Regel besteht er aus fünf Sätzen.» | Empfehlung, kein Befund: «Empfohlen wird, ihn in der Regel aus fünf Sätzen aufzubauen.» | A280: «Das Buch empfiehlt, ihn in der Regel aus fünf Sätzen aufzubauen». |
| 13 | G | T9-07 Wann (P289) und So geht's (P292) | P289: «Rollen und Regeln werden vorab im Plenum besprochen, die Ergebnisse später dort präsentiert.» P292: «Die Schritte fassen zusammen, was sich bewährt hat.» | Beide Aussagen sind in der Quelle abgeleitet. P289: «Rollen und Regeln sollen vorab im Plenum besprochen werden; die Ergebnisse werden später dort gezeigt.» P292: «Die Schritte stellen zusammen, was für Rollen und Regeln empfohlen wird.» «Bewährt» steht nirgends. | A389: «Aus den Angaben des Buchs abgeleitet»; A391: «Handlungen, die das Buch empfiehlt (aus dem Text abgeleitet)». |
| 14 | G | T9-08 So geht's (P354) und Darauf achten (P366) | P354: «Beide lassen sich bei der Planung durchgehen.» P366: «Aus den Risiken lässt sich ablesen, worauf es ankommt: …» | Die Arbeitsfassung hat keinen Ablauf. «Eine feste Schrittfolge gibt es nicht» ist akzeptabel, der Planungsbezug stammt aus M2 (Phase «Planung»). «lassen sich … durchgehen» zu «können bei der Planung als Hilfe dienen» abschwächen. P366 wiederholt nur die sieben Risiken und ist eine Ableitung der Quelle. Streichen (das spart zugleich Umfang). | A454: «(aus dem Text abgeleitet …)»; keine Ablauffelder in A434–475. |
| 15 | G | T9-01 Darauf achten, «Gruppen, Rollen und Auftrag klären» (P54) | «Zu offene Aufträge überfordern Klassen, die neu mit Gruppenarbeit beginnen.» | «… überfordern Klassen, die noch nicht selbstreguliert arbeiten können.» | A78: «Sie überfordern eine Klasse, die noch nicht selbstreguliert arbeiten kann». |

### B) T9 Nichts verloren

Kritisch fehlt nichts. Alle Ablaufschritte, Zeiten, Gruppengrössen und Klassenstufen sind vorhanden.

| Nr. | Schwere | Karte / Abschnitt | Ist (Praxis) | Soll | Beleg (Arbeitsfassung) |
|---|---|---|---|---|---|
| 16 | M | T9-01 Darauf achten, «Interessen ausgleichen» (P58) | «Die Lehrperson will arbeitsfähige Gruppen, die Lernenden oft lieber mit Freunden zusammen sein.» | Der Satz nennt nur den Konflikt, das Stichwort verspricht einen Ausgleich. Ergänzen: «… und sich der direkten Kontrolle entziehen. Die Lehrperson ermutigt deshalb zu selbstständigem, solidarischem Handeln und sorgt zugleich für einen fachlich befriedigenden Ertrag.» Stichwort bleibt. Ausgleich durch Kürzen der Beispielfolge (Nr. 29) kompensieren. | A49: «Die Lehrperson muss zugleich zu selbstständigem, solidarischem Handeln ermutigen und für einen fachlich befriedigenden Ertrag sorgen». |
| 17 | G | T9-01 So geht's 4 (P43) | Beobachtungsfragen fehlen bis auf «Spannungen, Dominanz, nicht akzeptiert». | Ergänzen: «Wo steht die Gruppe im Inhalt, wo braucht sie Hilfe? Wer organisiert, wer kann sich nicht mit der Gruppe identifizieren?» | A49 (Leitfragen). |
| 18 | G | T9-01 So geht's 2 und 5 (P41, P44) | «Meist bestimmt ihn die Lehrperson, seltener erarbeitet ihn die Klasse gemeinsam.» «Die Gruppen berichten mündlich oder lesen vor. Möglich sind auch Poster …» | Häufigkeiten ergänzen: Auftrag «noch seltener in Eigenregie»; Berichte «oft», Poster «seltener», Streitgespräch, Fishbowl, Schreibgespräch «manchmal». | A42, A45. |
| 19 | G | T9-01 Material (P48) | Fehlt: «Da selten eigene Gruppenräume bestehen …», «bei U-Form vermeiden, dass sich Lernende verrenken müssen», «Je mehr Gruppen, desto mehr Zeit braucht die Präsentation im Plenum». | Den dritten Punkt ergänzen, er gehört zur Gruppengrösse und steht in den anderen Karten. Die beiden anderen dürfen entfallen. | A55–56. |
| 20 | G | T9-01 (P34, P50ff.) | Fehlen: Sicht- und Tiefenstruktur (A34), «Lernumwege sind in Grenzen zuzulassen» (A70), Grundschule und Oberstufe ohne aktuelle Zahlen (A38). | Nur A70 in «Fortschritt beobachten» ergänzen («Lernumwege in Grenzen zulassen»). Sicht- und Tiefenstruktur dürfen als Theorie entfallen. | A34, A38, A70. |
| 21 | G | T9-07 Beispiel Spielregeln (P323–331) | Regel 3 ohne «und die Argumente der anderen werden aufgegriffen»; Regel 4 ohne «mit der Lehrperson und den anderen Gruppen»; Regel 8 ohne «Die Zeit wird im Auge behalten»; Regel 9 ohne «nach der Gruppenarbeit». | Regeln vervollständigen: R3 «… Wünsche werden begründet, Argumente der anderen aufgegriffen.» R4 «… Absprachen mit der Lehrperson und den anderen Gruppen, …» R8 «Die Zeit wird im Auge behalten; wer merkt, …» R9 «… nach der Gruppenarbeit …». | A377–385. |
| 22 | G | T9-07 Material, «Raum» (P303) | «In der Laborschule Bielefeld sind die Lerngruppen nur durch Stellwände getrennt.» | Verknüpfung ergänzen: «Als Beispiel dient die Laborschule Bielefeld, in der die Lerngruppen nur durch Stellwände getrennt sind.» Sonst steht der Satz ohne Bezug da. | A407: «Als Beispiel nennt das Buch …». |
| 23 | G | T9-02 Varianten (P102) | Fehlen: «Gruppenbildung: Leistungs- oder Neigungsgruppen», Hinweis, dass das Mathebeispiel nicht themengleich ist. | Ersteres kann entfallen, weil die drei Ausgestaltungen genannt sind. Das Beispiel der Tier-Aufträge passt nicht zu themengleich, es steht zu Recht in T9-03. Kein Handlungsbedarf, nur zur Kenntnis. | A142–145, A147. |
| 24 | G | Register (`_register-T9.md`) | Zeile «Grundform: Gruppenunterricht in digitalen Settings» ohne «nach strengen Vorgaben oder mit sehr weit definierten Aufgaben». «Siehe» leer oder zu knapp bei: Grossgruppenunterricht (→ T4-17), Gruppengrösse (nur T9-07), Didaktische Funktion (→ T9-02), Vorentlastung (nur T9-07), Klassenraum, Beobachten, Präsentation (→ T9-01). | In «Kurz erklärt» ergänzen: «… Gruppenarbeit nach strengen Vorgaben oder mit sehr weit definierten Aufgaben.» «Siehe»-Spalte: Grossgruppenunterricht T4-17; Gruppengrösse T9-04, T9-07; Didaktische Funktion T9-02; Vorentlastung T9-01, T9-02; Klassenraum, Beobachten, Präsentation T9-01. | A532, A530–556. |

### C) Vorlage und Regeln

| Nr. | Schwere | Ort | Ist | Soll | Beleg / Regel |
|---|---|---|---|---|---|
| 25 | G | T9-08 Kartentitel (P335), «Auf einen Blick» (P26) | «Stärken und Stolpersteine des Gruppenunterrichts (SOFT-Analyse)» | Kürzer und ohne Klammer, wie in M2 (Z. 277, 332): «SOFT-Analyse Gruppenunterricht». In P26 und P335 gleich ändern. | M2 Z. 172, 277. |
| 26 | G | T9-01 (P34, P59), T9-09 (P378, P409) | T9-01: zwei Zitate, «Gruppenarbeit» und «neues Futter». T9-09: «fünfte Sozialform» und «Gesprochen». T9-03 (P111) setzt «themendifferenziert» als Synonym in Zitat, T9-04 (P159) «Gruppeneinteilung». | R3 (höchstens ein Zitat). Anführungszeichen entfernen bei «Gruppenarbeit» (auch Gruppenarbeit genannt), bei «Gesprochen» (gesprochen wird auch schriftlich) und bei «themendifferenziert». «neues Futter» (T9-01, T9-05) und «fünfte Sozialform» bleiben als einziges Zitat der Karte. | Schreibauftrag R3. |
| 27 | G | T9-01 Worum (P34) | «Ihr typischer Ablauf heisst Strickmuster einer Gruppenarbeitsstunde.» | Verdeckter Bezug auf eine Abbildung, die die Lesenden nicht haben. Streichen. | Schreibauftrag, Lehre 3. |
| 28 | G | T9-04 Beispiel (P198–199) | «Gruppennamen zeigen sich am Ende einer Gruppenarbeitsphase. … Das Beispiel zeigt, wie benannte Gruppen angesprochen werden, nicht, wie sie gebildet werden.» | Der Eingangssatz ist unverständlich und das Beispiel ist hier nur ein Zitat ohne Nutzen für die Gruppenbildung. Neu: «Mit Namen lassen sich Gruppen einzeln ansprechen, zum Beispiel: Die Gruppen Lila, Rosa und Ocka bekommen noch sieben Minuten, die Gruppen Panta und Rhei üben, ihr Ergebnis als Dialog zu präsentieren.» Oder den Abschnitt streichen und die Namen nur in «Darauf achten» führen. | A218ff., A95. |
| 29 | G | Umfang T9-01 (749), T9-03 (747), T9-07 (740) | Knapp unter 750. | Bei den Ergänzungen (Nr. 16–19, 21) gleichzeitig kürzen: T9-01 Beispiel («Eine 4. Klasse …», doppelt in T9-03/T9-05) und die Doppelung «Weitere Risiken» in P56, P61; T9-03 Beispiel-Tabelle zu je einer Zeile; T9-07 «Varianten» Punkt 3 (doppelt zu T9-04). | Messwert. |

### D) Lesbarkeit für Lehrpersonen ohne Buch

| Nr. | Schwere | Karte / Stelle | Problem | Soll |
|---|---|---|---|---|
| 30 | M | T9-05 Material (P224) und Darauf achten (P232) | «Anfänger*innen formulieren den Auftrag schriftlich vor.» Wirkt, als wären Lernende gemeint. Gemeint sind Berufsanfänger*innen (Studierende, Referendar*innen). Das Stichwort «Anfänger*innen absichern» ist nicht aussagekräftig. | «Berufsanfänger*innen (Studierende, Referendar*innen) formulieren den Auftrag schriftlich vor.» Stichwort: «**Berufsanfänger*innen absichern:**». Beleg A299, A312, A77 («Studierende*r/Referendar*in»). |
| 31 | M | T9-05 Forschung (P241) | «Für den Unterricht heisst das: Ein klar formulierter Auftrag hat sehr hohen Einfluss auf den Lernerfolg.» Wiederholt nur den Befund. Zusätzlich ist die Seitenangabe «(S. 80)» ohne Hinweis auf das Werk von Hattie und Zierer neben der Fundstelle S. 396–405 irritierend. | «Für den Unterricht heisst das: Es lohnt sich, die Aufgabenstellung klar und verständlich zu formulieren.» (A281: «formuliert den Auftrag klar und verständlich, vor allem die Aufgabenstellung»). Beleg-Klammer: «(Hattie und Zierer 2020, S. 80)» statt nur «(S. 80)», oder wie im Rest der Gruppe einheitlich. |
| 32 | M | T9-09 Darauf achten, «Nicht gleichmässig mischen» (P404) | «Das gilt für die Einsatzdauer, für Lerngerüste und für das Arbeitsbündnis.» «Lerngerüste» und «Arbeitsbündnis» sind unerklärt, die Arbeitsfassung erklärt sie nicht. | Ersetzen: «Das betrifft vor allem die Einsatzdauer der Formen.» und «Lerngerüste (unterstützende Hilfen) und das Arbeitsbündnis (die Verabredung über die Zusammenarbeit)» nur mit Halbsatz, falls die Redaktion diese Erklärung zulässt. Sonst Variante 1. Beleg A509. |
| 33 | M | T9-03 Beispiel, Tabelle (P145–150) | Spalte «Stufe» mit 1, 2, 2, 3 ohne Erklärung. Die Quelle sagt selbst, dass die Stufen unerklärt sind. | Spaltenkopf «Kompetenzstufe» und unter der Tabelle ein Satz: «Die Kompetenzstufen 1 bis 3 werden nicht näher erklärt.» Alternativ die Spalte streichen und im Text «den Kompetenzstufen 1 bis 3 zugeordnet» stehen lassen (steht schon in P143). Beleg A211. |
| 34 | G | T9-01 Material und Vorbereitung (P48) | Ein Block mit neun Sätzen zu Zeit, Material, Raum und Gruppengrösse. | Als Liste mit fetten Stichworten gliedern (**Zeit**, **Material**, **Raum**, **Gruppengrösse**), wie in T9-07 und T9-09. Gleiches in T9-04 (P181) und T9-05 (P224). |
| 35 | G | T9-02 Varianten (P102), T9-07 Varianten (P318) | «Handlungsmuster» unerklärt. | «Bei methodischer Differenzierung wird die Arbeitsweise (das Handlungsmuster) vorgegeben oder von den Lernenden gewählt.» Ebenso «Sachanalyse» in T9-03 (P118, P130): «Sachanalyse (Zerlegung des Themas in Teile)». Beleg A144, A205. |
| 36 | G | T9-09 So geht's 5 (P390) | «Lernende und Lehrperson stellen den jeweiligen Gruppen Fragen. Diese beantworten sie im Chat.» «Diese» und «sie» sind mehrdeutig. | «Die Gruppen beantworten die Fragen im Chat.» |
| 37 | G | T9-07 Darauf achten, «Ausgrenzung beachten» (P311) | «Schwächere werden vom Verständnis wichtiger Teilschritte ausgeschlossen oder gehänselt.» Stichwort fordert, der Satz stellt fest. | «Schwächere dürfen vom Verständnis wichtiger Teilschritte nicht ausgeschlossen oder gehänselt werden.» Beleg A416: «Das Buch verlangt, darauf zu achten». |
| 38 | G | T9-09 So geht's 4 und Material (P389, P395) | «kollaboratives Textdokument» und «Endgerät» unerklärt. | «ein gemeinsames Textdokument, an dem alle gleichzeitig schreiben» und «eigenes Gerät». Die Beschreibung von A519 stützt «gleichzeitig zusammengetragen». |
| 39 | G | T9-08 Wann passt es? (P343) | «Die Karte hilft, Gruppenunterricht bewusst einzusetzen.» Verweis auf die Karte selbst. | «Die Liste hilft, Gruppenunterricht bewusst einzusetzen.» |

### «So what?»-Sätze (Was die Forschung sagt)

Nur T9-05 hat einen Forschungsabschnitt. Der Satz folgt nicht aus d = 0,79, sondern wiederholt den Befund (Befund 31). Format «Nach Hattie und Zierer (2020) erreicht … d = 0,79 (S. 80)» und die d-Erklärung sind in Ordnung.

## Zusammenfassung der Anzahl

| Schwere | Anzahl |
|---|---|
| kritisch | 0 |
| mittel | 12 (Nr. 1–7, 16, 30–33) |
| gering | 27 |
| gesamt | 39 |

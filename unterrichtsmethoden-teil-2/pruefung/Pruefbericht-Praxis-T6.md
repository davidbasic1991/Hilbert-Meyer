# Prüfbericht: Praxisfassung T6, 15. Dezember 2026

Prüfling: `praxisfassung/T6-Spielformen-und-Komplexmethoden.md` (P-Zeilen), Register `praxisfassung/_register-T6.md` (R-Zeilen).
Beleg: `karten/T6-Spielformen-und-Komplexmethoden.md` (A-Zeilen) und `M2-Methodenlandkarte.md` Teil 1 (Zeilen 120–127).
Gelesen: Einführung, «Auf einen Blick», alle 8 Karten (T6-01 bis T6-08) und das Register vollständig. Die Arbeitsfassung enthält keine Kurzkarten und keine Forschungsbefunde. Deshalb gibt es in der Praxisfassung keine Kurzkarten und keine Abschnitte «Was die Forschung sagt». Das ist richtig.

## Kurzurteil: freigabefähig mit Korrekturen

- Kritische Befunde gibt es keine. Alle Zeiten, Zahlen, Klassenstufen und Gruppengrössen stehen in der Praxisfassung. Auch alle Ablaufschritte sind vorhanden und in der richtigen Reihenfolge. Das sind die 60–120 Sekunden, 15 und 15–45 Min., 60–90 Min., 60–120 Min., bis zu zwei Sprecher*innen, drei bis fünf Fraktionen und mindestens neun Zeitstunden.
- Es gibt 10 mittlere Befunde (T10-Übertragungen, hinzugefügte Aussagen, Verschärfungen, ein Lesbarkeitsmangel) und 40 geringe Befunde (insgesamt 50 Nummern; Nr. 38 verweist nur auf Nr. 7).
- Die Kurzprofile aller 8 Karten und der Tabelle «Auf einen Blick» stimmen mit M2 Zeilen 120–127 überein, ohne Seitenangaben. Alle Verweise lösen auf: T6-01 bis T6-04, T5-03 (Think-Pair-Share), T11-12 (Werkstattarbeit) und T6-03 (Texttheater als Medium).
- Keine Treffer für «das Buch», `(S. ` ausserhalb der Fundstellen, `ß`, PDF, «Textzusammenhang» oder Interna. Es gibt 8 Fundstellen, je eine pro Karte, und alle Pflichtabschnitte stehen in der richtigen Reihenfolge. «Meyer/Junghans» steht nur in den Fundstellen.
- Fünf Karten liegen mit 741–750 Wörtern genau an der Obergrenze (T6-01, 03, 05, 06, 08). Jede Ergänzung aus diesem Bericht muss dort durch Kürzen ausgeglichen werden.

## Messung (`pruefe_praxis.py`)

Wörter je Karte laut Skript: T6-01 741, T6-02 352, T6-03 748, T6-04 733, T6-05 747, T6-06 750, T6-07 509, T6-08 749 (Ø 666). Ø Satzlänge 11,0, kein Satz über 25 Wörter.

| Test | Prüfpunkt | Ziel | Ist | Urteil |
|---|---|---|---|---|
| T1 | Interne Vermerke | 0 | 0 | ok |
| T2 | Seitenangaben im Kartentext | 0 | 0 | ok |
| T3 | «das Buch» / «Meyer/Junghans» im Kartentext | 0 | 0 | ok |
| T4 | Wörter in Quellenklammern | ≤ 1 % | 0,0 % | ok |
| T5 | Fundstelle genau eine, einheitliches Format | 1 je Karte | 8/8 | ok |
| T6 | Kartenvorlage eingehalten | 100 % | 8/8 | ok |
| T7 | Satzlänge | Ø ≤ 16, > 25 Wörter ≤ 10 % | Ø 11,0, 0,0 % | ok |
| T8 | Wörtliche Zitate | ≤ 1 je Karte, < 15 Wörter | 8/8 ok | ok |
| T9 | Zahlenabgleich | 0 fehlende | 3 fehlend von 45 Zahlen | siehe unten: alle 3 Fehlmeldungen |
| T11 | Abstand zum Buchtext (8-Gramme) | 0 Treffer | 0 | ok |
| W | Umfang je Karte | ≤ 750 | max. 750, Ø 666 | ok (an der Grenze) |
| ß | «ß»-Treffer | 0 | 0 | ok |
| GF | Guillemets-Fehler | 0 | 0 | ok |

T9-Meldungen gesichtet, alle drei sind Fehlmeldungen:
- «339» (T6-01 und T6-04) ist eine Seitenzahl der Überblicksgrafik. Sie wird bewusst nicht übernommen. Die Wörter Soziodrama, Rollengespräch und Psychodrama stehen im Register (R-Zeile «Soziodrama, Rollengespräch, Psychodrama»). Das ist korrekt.
- «5» (T6-01) ist «in fünf Zeichnungen gezeigt», ein Hinweis auf die Abbildung des Buchs. Er gehört nicht in die Praxisfassung. Der Beispielablauf selbst steht im Beispiel.

Manuelle Zahlensichtung zusätzlich zum Skript: Alle Zahlen der Arbeitsfassung ausser Seitenzahlen sind vorhanden. Geprüft wurden 1989, 1876, 1913–1994, 1931–2009, 50-mal, 21/24 Uhr, 9. Klasse, Stufen 0–3, Varianten A–C, fünf/vier-oder-fünf Rollen, nach fünf Minuten, fünf/sechs/elf Stationen, drei Pflicht- und vier Wahlstationen, sechs Schritte der Szenariotechnik, 2050, 2. Ausbildungsjahr, 45-Minuten-Rhythmus und eineinhalb Tage.

## Befundtabelle

Schwere: M = mittel, G = gering. Kritisch: keine.

### A) T10 Nichts erfunden / Verfälschung

| Nr. | Schwere | Karte / Abschnitt | Ist (Praxis) | Soll | Beleg (Arbeitsfassung) |
|---|---|---|---|---|---|
| 1 | M | Einführung (P7) | «Die vier Formen bauen auf zunehmender Spielerfahrung auf.» | Satz streichen. Die Aufbau-Reihenfolge stammt aus M2 Abschnitt 4.3 und ist dort als «eigene Ordnung» gekennzeichnet. Die Arbeitsfassung stellt das nicht fest. | A1–A550 enthalten keine solche Aussage. M2 Z. 362: «Die Reihenfolge ist eine *eigene Ordnung*.» Das Kompetenzstufenmodell (A260–266) betrifft nur das Rollenspiel. |
| 2 | M | T6-04 Darauf achten, «Zweck prüfen» (P207) | «Sie ist hoch komplex, Rollenkarten und Spieltechniken helfen.» | Nach «hoch komplex» streichen, oder «Hürden müssen gemeistert werden, dafür gibt es kleine Hilfen» schreiben. Was die «kleinen Hilfen» sind, nennt die Quelle nicht. Rollenkarten und Spieltechniken werden hier hinzugefügt. | A317: «Rollenspiele sind «hoch komplex». Hürden müssen gemeistert werden, dafür gibt es kleine Hilfen (S. 353).» |
| 3 | M | T6-05 Beispiel, Station 1 (P284) | «Was sagen sie über das Land aus? Wer verdient daran?» | «Wer verdient daran?» ersetzen durch die Quellfragen: «Stammen sie aus der heimischen Wirtschaft oder aus China? In welcher sozialen Situation leben die Menschen, die sie verkaufen?» «ertasten und beurteilen» ergänzen zu «ertasten, erraten und nach Kriterien beurteilen». | A426: «ertasten und erraten und nach Kriterien beurteilen: … Stammen sie aus der heimischen Wirtschaft oder aus China? In welcher sozialen Situation leben die Menschen, die die Souvenirs verkaufen?» |
| 4 | M | T6-05 Darauf achten, «Thema und Voraussetzungen vorab klären» (P268) | «Die didaktische Analyse verhindert ein ungeeignetes Thema oder fehlende Voraussetzungen.» | Als Hinweis formulieren: «Eine didaktische Analyse klärt vorab, ob das Thema für thematisch differenzierendes Arbeiten taugt und die Lernenden die Voraussetzungen mitbringen.» Das «verhindert» ist eine abgeleitete Aussage, die als Wirkung dargestellt wird. | A409: «Die übrigen Punkte sind aus den Hinweisen zur Vorbereitung abgeleitet.» A414 «Abhilfe ist die didaktische Analyse»; A400: «Eine didaktische Analyse vorab: Ist das Thema … geeignet…?» |
| 5 | M | T6-07 Darauf achten, «Begriffe auseinanderhalten» (P397) | «Die Begriffe Positiv- und Negativhochrechnung, Wunschbild, Zerrbild sowie Extrem- und Trendszenario sind nicht eindeutig einander zugeordnet.» | Der Satz verweist verdeckt auf den Buchtext («nicht zugeordnet» von wem?) und hilft in der Praxis nicht. Ersetzen durch einen eigenständigen Hinweis, z. B. «**Hochrechnung hat zwei Bedeutungen:** Das Wort steht für den ganzen Ablauf und für eine der drei Strategien.» Die zweite Hälfte (keine Zuordnung) streichen, ebenso die Aufzählung der Begriffe. | A564: «Der Text verknüpft diese Begriffe nicht ausdrücklich … Ausserdem wird «Hochrechnung» sowohl für den gesamten Ablauf als auch für eine der drei Strategien verwendet.» Das ist ein Hinweis auf eine Unschärfe im Buch. |
| 6 | M | T6-07 Darauf achten, «Gruppenarbeit inhaltlich steuern» (P396) | «Im Beispiel geschieht das über vorgegebene Deskriptoren. Die nötigen Materialien bereitstellen.» | Die Quelle sagt ausdrücklich, das sei keine Bedingung. Entweder streichen oder als Hinweis kennzeichnen: «Im Beispiel steuern vorgegebene Deskriptoren und bereitgestellte Materialien die Gruppenarbeit.» Der Imperativ «bereitstellen» entfällt. Der Abschnitt «Darauf achten» bleibt mit dem Hinweis zu Nr. 5 erhalten. | A555: «Aus dem Beispiel abgeleitet: … Das ist eine Umsetzung im Beispiel, keine ausdrückliche Bedingung.» |
| 7 | M | T6-06 Beispiel (P355–P361) | «Sechs Spielregeln, hier in fünf Punkten:» und Punkt 2 «Sie kann Entscheidungsfristen setzen und die Situation für einige Minuten einfrieren, trifft aber die Entscheidungen der Gruppen nicht selbst.» | Meta-Satz «hier in fünf Punkten» streichen (Quellenbezug). Entweder die sechs Regeln einzeln aufführen oder schreiben «Die Studierenden legten sechs Spielregeln fest, unter anderem:». Das «aber … nicht selbst» bezieht sich in A517 nur auf die Fristen, nicht auf das Einfrieren. Besser die Regeln 2 und 3 getrennt lassen. | A515–A521: sechs nummerierte Regeln, Regel 2 «kann Entscheidungsfristen setzen, trifft aber nicht selbst die Entscheidungen der Gruppen», Regel 3 «kann die Situation für einige Minuten einfrieren». |
| 8 | M | T6-02 Material und Vorbereitung (P96) | «Weiteres Material wird nicht genannt.» | Satz streichen. Er verweist verdeckt auf die Quelle («wird nicht genannt»). Der Abschnitt bleibt mit dem Satz zum Raum. | A148: «Raum: Der Raum wird als Gestaltungsmittel genannt…». Ein Material-Feld gibt es nicht. |
| 9 | M | T6-03 Darauf achten, «Text sorgfältig wählen» (P147) | «Gut eignen sich Texte, die betroffen machen, eigene Interessen ausdrücken oder durch witzige Formulierungen … reizen.» | Die Quelle ist eine Bedingung («muss»). Besser: «Der Text muss betroffen machen, eigene Interessen ausdrücken oder durch witzige oder freche Formulierungen zum Kommentieren und Parodieren einladen.» Dazu der Einstieg «Die Textauswahl ist entscheidend.» als Kernsatz. | A217: «Die Textauswahl ist entscheidend. Der Text muss betroffen machen, eigene Interessen ausdrücken oder durch witzige oder freche Formulierungen … einladen. Hilfreich ist es, wenn schon zwei ganz unterschiedliche Positionen zu Wort kommen.» |
| 10 | G | T6-03 Beispiel (P168) | «Sie stand als Figur erhöht auf einem Tisch zwischen zwei Chören.» | «zwischen» in «neben» ändern. «erhöht» kann bleiben (steht auf dem Tisch). | A239: «die als «Figur» auf einem Tisch neben zwei «Chören» stand.» |
| 11 | G | T6-04 So geht's 1 (P189) | «Die Spielleitung … bespricht … und rückt Tische und Stühle beiseite.» | Akteur streichen: «Tische und Stühle werden beiseitegerückt.» | A275: «Tische und Stühle werden zur Seite gerückt.» Kein Akteur genannt. |
| 12 | G | T6-04 So geht's 2 (P190) | «Die Spielenden entscheiden, ob sie einen Kompromiss suchen oder den Konflikt eskalieren lassen.» | «überlegen» statt «entscheiden». | A276: «Sie überlegen, ob sie einen Kompromiss suchen oder den Konflikt eskalieren lassen.» |
| 13 | G | T6-04 Wann passt es? (P183) | «Sie lohnt sich nur, wenn sie zu Ziel, Inhalt und Methoden passt, etwa um Konfliktlösungen zu erproben oder Erarbeitetes anzuwenden.» | Ergänzen: «… oder eine Fragehaltung zu vertiefen». «etwa» streichen. Die Quelle nennt drei Chancen, nicht eine Beispielreihe. | A270: «Ein Rollenspiel lohnt sich nur, wenn es Chancen bietet, eine Fragehaltung zu vertiefen, eine Konfliktlösung zu erproben oder zuvor erarbeitete Kompetenzen anzuwenden.» |
| 14 | G | T6-01 Darauf achten, «Kein Richtig oder Falsch» (P52) | «Wer es anders sähe, verändert es selbst, statt lange zu diskutieren.» | Modalverb wiederherstellen: «Wer es anders sähe, sollte das Bild selbst verändern, statt lange zu diskutieren.» | A91: «sollte die Person ihr Bild selbst verändern, statt lange zu diskutieren». |
| 15 | G | T6-01 Darauf achten, «Spieltechniken konsequent nutzen» (P54) | «Sie sind unverzichtbar.» | «beherrschen» ergänzen und Begründung nennen: «Spieltechniken beherrschen und konsequent nutzen: Für erfolgreiches Standbildarbeiten sind sie unverzichtbar.» Der Satz allein sagt nicht, was zu tun ist. | A92: «beherrschen und konsequent nutzen: Das ist laut Text für erfolgreiches Standbildarbeiten unverzichtbar.» |
| 16 | G | T6-02 Darauf achten (P100, P101) | «Die Arbeitsaufträge zielen auf Beziehungen, nicht auf Situationen.» / «werden auch so gelesen» | Modalverben: «Die Arbeitsaufträge müssen auf Beziehungen zielen, nicht auf Situationen.» / «Körperhaltungen und Abstände sind Mittel der Interpretation und sollen auch so gelesen werden.» | A151–A152: «müssen auf Beziehungen zielen», «sollen als solche gelesen werden». |
| 17 | G | T6-03 Darauf achten, «Ideen sofort spielen» (P149) | «Redet die Gruppe lange über mögliche Inszenierungen, wird jede Idee gleich ausprobiert.» | Das klingt wie eine Feststellung, gemeint ist eine Anweisung: «Nicht lange über mögliche Inszenierungen reden, sondern jede Idee gleich ausprobieren.» | A196, A224: «nicht lange reden, sondern eine Idee sofort inszenieren»; «Vermeiden: Jede Idee wird sofort ausprobiert.» |
| 18 | G | T6-03 Darauf achten, «Wiederholung als Mittel verstehen» (P148) | «Scheuen sich Anfängerinnen und Anfänger davor, hilft die Arbeit im Chor.» | Die Quelle verbindet den Chor nur als Beispiel mit der Wiederholung: «Hilfreich ist, die Wiederholung als Gestaltungsmittel zu verstehen, etwa im Chor.» | A223. |
| 19 | G | T6-03 Wann passt es? (P125) | «Gefördert werden vertieftes Verstehen, Kreativität und ästhetische Bildung …» | «Es geht um vertieftes Verstehen, aber ebenso um Kreativität und ästhetische Bildung …» Die Quelle sagt nicht, dass die Methode «fördert». | A176, A220: «Es geht um vertieftes Verstehen, aber ebenso um Kreativität und ästhetische Bildung (S. 350).» |
| 20 | G | T6-05 Darauf achten, «Gut vorbereiten» (P269) | «Nur dann entfaltet sich das Lernpotenzial. Der Aufwand bleibt tragbar, wenn …» | «Nur dann» ist eine Verschärfung. Besser: «Das Lernpotenzial entfaltet sich, wenn die Stationen gut vorbereitet sind. Zu grossen Aufwand mindert die Vorbereitung im Team und der Einsatz in mehreren Klassen.» | A401 «wenn es gut vorbereitet ist»; A411 «Abhilfe laut Text ist die Vorbereitung im Team und der Einsatz in mehreren Klassen». |
| 21 | G | T6-06 Wann passt es? (P303, P306) | «Gruppeninteressen vertreten» / «Der Blick auf politische Prozesse darf nüchtern und desillusionierend sein.» | «verteidigen» statt «vertreten». «… darf nüchtern, vielleicht auch desillusionierend sein.» | A442; A445: «nüchternen, vielleicht auch desillusionierenden Entwicklung». |
| 22 | G | T6-06 Material und Vorbereitung (P338) | «Üblich sind drei bis fünf Fraktionen …» | «Üblich» streichen: «Es gibt drei, vier oder fünf Fraktionen, dazu Einzelpersonen und eine Spielleitung.» | A490: «drei, vier oder fünf Fraktionen, dazu Einzelpersonen und eine Spielleitung». |
| 23 | G | T6-08 Worum geht es? (P421) | «Rational-analytisches Denken … wird mit intuitiv-emotionalem Denken … verbunden.» | «soll verbunden werden». | A576: «Dabei soll … verbunden werden». |
| 24 | G | T6-08 So geht's 3 (P436) | «In den Teams darf die Arbeit beginnen. Die Ergebnisse werden danach im Werkstattplenum präsentiert.» | «Die Ergebnisse sollten danach im Werkstattplenum präsentiert werden.» | A587: «sollten dann aber im Werkstattplenum präsentiert werden». |
| 25 | G | T6-08 So geht's 2 (P435) | «Ganzheitliche Lernsituationen spielen durch, wie eine ideale Schule … aussehen könnte.» | Subjekt falsch: «In ganzheitlichen Lernsituationen wird durchgespielt, wie …» | A586. |

### B) T9 Nichts verloren

| Nr. | Schwere | Karte / Abschnitt | Ist (Praxis) | Soll | Beleg (Arbeitsfassung) |
|---|---|---|---|---|---|
| 26 | G | T6-01 Varianten (P60–P64) | Die Variante «Mehrere Perspektiven» fehlt. | Ergänzen: «**Mehrere Perspektiven:** Eine Schlüsselsituation lässt sich aus mehreren Blickwinkeln zeigen, im Beispiel mit ein oder zwei Standbildern.» | A111. |
| 27 | G | T6-01 Darauf achten, «Gelächter einplanen» (P53) | Nur «Beim Formen wird meist etwas gelacht.» | Ergänzen: «Bei Bedarf darf die bauende Person das Schweigen für eine Regieanweisung brechen.» Der Satz steht sonst nur in So geht's 2, daher geringe Schwere. | A102. |
| 28 | G | T6-01 Wann passt es? (P36) | «Haltungen anderer verstehen» fehlt. | Ergänzen: «Eigene und fremde Haltungen lassen sich untersuchen und bearbeiten.» Einfügen nach «mit eigenen Erfahrungen zu verknüpfen». | A36. |
| 29 | G | T6-04 Material und Vorbereitung (P200) | Beobachtungsbogen und Tafel fehlen. Der Beobachtungsauftrag steht nur in «Darauf achten». | Ergänzen: «Der Beobachtungsauftrag steht an der Tafel oder auf einem Beobachtungsbogen.» | A297. |
| 30 | G | T6-04 Wann passt es? (P185) | Stufe 3 wird nur verkürzt erklärt. Reflexionsstrang und Handlungsstrang fehlen. «Moderationskompetenz» bleibt unerklärt. | Ergänzen: «Moderationskompetenz heisst, ein Rollenspiel selbstständig vorzubereiten, durchzuführen und auszuwerten.» Bei den Stufen 1 und 2 kann der Reflexionsstrang (Aufgabe «kapiert», Einsicht in die Spielidee) kurz folgen. «Dann gestalten die Lernenden … selbst» ist zu unscharf. | A260–A266. |
| 31 | G | T6-05 Material und Vorbereitung (P262–P263) | Das Material fehlt: Lösungsangebote zur Selbstkontrolle und die Hinweise der Aufgabentypen. Das Material steht nur verstreut in den Schritten. Die Ausweitung auf Flure steht nur unter Varianten. | Ergänzen: «Material: Aufgaben mit verschiedenen Materialien, Laufzettel und Lösungsangebote zur Selbstkontrolle.» | A394, A395. |
| 32 | G | T6-06 Wann passt es? (P298) | Die Fächer der ersten Schulverwendung fehlen. | Ergänzen: «… in sozialkundlichen und berufsbildenden Fächern». | A438. |
| 33 | G | T6-07 So geht's 6 (P388) | «Massnahmen» fehlt in «Konsequenzen oder Massnahmen». | «Besprechen, welche Konsequenzen oder Massnahmen …». | A544. |
| 34 | G | T6-08 So geht's 1 (P434) | «zu zweit austauschen» | «zu zweit oder in kleiner Gruppe austauschen». T5-03 spricht von zu zweit oder zu dritt. | A580: «zu zweit bzw. in kleiner Gruppe austauschen». |
| 35 | G | T6-08 Rollen (P421–P468) | Der Hinweis, dass auch Lehrpersonen Werkstattmitglieder sind, fehlt. | Im Abschnitt «Worum geht es?» oder «Darauf achten» ergänzen: «Auch Lehrpersonen sind Teilnehmende und haben oft die «Schere im Kopf».» Sonst steht das nur als «Lernende wie Lehrpersonen» im Hinweis zur Schere im Kopf. Daher gering. | A595. |

### C) Vorlage und Regeln

| Nr. | Schwere | Karte / Abschnitt | Ist (Praxis) | Soll | Beleg |
|---|---|---|---|---|---|
| 36 | G | T6-01 So geht's 3 (P42) | «Spieltechniken (siehe Varianten) vertiefen die Deutung.» | Verweis ohne «siehe»: «Spieltechniken (→ Varianten und Kombinationen) …» oder streichen. Im Fliesstext lieber: «Die Spieltechniken unter «Varianten und Kombinationen» vertiefen die Deutung.» | Schreibauftrag, Lehre 4 («nie «siehe»»). |
| 37 | G | T6-02 Beispiel (P110) | Der Beispieltext wiederholt Schritt 1 und das Sachwissen aus Worum. | Das Beispiel kürzen oder streichen. Der Abschnitt ist optional und hat keinen eigenen Inhalt. Der Auftrag steht bereits in P89. | A159 gegen A141. |
| 38 | G | T6-06 Beispiel (P355) | «Sechs Spielregeln, hier in fünf Punkten» | Siehe Nr. 7 (Meta-Satz). | – |
| 39 | G | T6-08 Beispiel (P468) | «Leitfragen der Implementationsphase: wie bei Schritt 4 oben.» | Die Frage steht schon in So geht's 4. Zeile streichen, oder die Fragen einmal aufführen. «oben» ist ein Rückbezug auf Strukturelemente. | A625 gegen A588. |
| 40 | G | Register (R: «Lernzirkel / Parcours») | «Stationen, die in vorgeschriebener Reihenfolge durchlaufen werden.» | Nur «Parcours» ist so definiert. Eintrag auf «Parcours» beschränken oder «Lernzirkel» ohne Definition führen. | A349/A377: «eine Definition des Lernzirkels fehlt». A661 widerspricht dem selbst. |
| 41 | G | Register | Zeilen ohne Erklärung: «Regelspiele», «Gesellschaftsspiele», «Stegreifspiel, Pantomime, Tanz, Clownspiele». | Die Arbeitsfassung hat Beispiele, die als «Kurz erklärt» taugen: Regelspiele (z. B. Räuber und Gendarm, Verstecken), Gesellschaftsspiele (Brett-, Würfel-, Karten-, Geschicklichkeitsspiele). Es fehlen auch Einträge für «Sport- und Mannschaftsspiele», «Online- und Offline-Spiele», «Revue/Kabarett, Musical/Hörspiel», «Zauberei/Gaukelei». | A642–A644. |

### D) Lesbarkeit für Lehrpersonen ohne Buch

| Nr. | Schwere | Karte / Abschnitt | Ist (Praxis) | Soll | Beleg |
|---|---|---|---|---|---|
| 42 | M | T6-04 Wann passt es? (P183) | «Wer eine Rolle ernsthaft ausfüllt, erfährt am eigenen Leib, was auf dem Spiel steht, und versteht eigenes und fremdes Handeln. Sie probieren neue Verhaltensmuster aus, …» | Der Wechsel von «Wer … er» zu «Sie» ist grammatisch falsch, der Absatz hat 150 Wörter ohne Gliederung. Umbauen: «Die Lernenden erfahren am eigenen Leib, …, probieren …, erkennen …, unterscheiden …, verlieren die Scheu …» und als Liste führen. Kompetenzstufen als eigener Absatz ohne «Dann». Das hilft auch beim Wortbudget (733 Wörter). | A254–A258. |
| 43 | G | T6-01 Beispiel (P68) | «Die Regisseurin legt Strapinski einen langen Schal um …» | «Regisseurin» ist in der Karte nirgends eingeführt (sonst «bauende Person»). Ersetzen durch «Die bauende Person (Regie)». | A79, A117. |
| 44 | G | T6-04 Wann passt es? (P183) | «Teilgruppen können einzelne Rollen durchbuchstabieren» | «durchbuchstabieren» ist Jargon. Besser: «Teilgruppen können einzelne Rollen vorbereiten und ausarbeiten, danach wird gemeinsam gespielt.» «Ausarbeiten» reicht, da A268 «durchbuchstabiert» in «» führt. | A268. |
| 45 | G | T6-05 Worum geht es? (P231) | «Näher liegt das Zirkeltraining im Sport.» | «Zirkeltraining» ist nicht erklärt. Ergänzen: «(Training, bei dem man nacheinander an festen Übungsstationen arbeitet)». | A349. |
| 46 | G | T6-05 Darauf achten (P267, P270) | «themendifferenzierte Einzelarbeit», «Sie ergänzt die Methode wichtig und braucht klare Spielregeln.» | Der zweite Satz ist schwer lesbar. Besser: «**Selbstkontrolle anbieten:** Lösungsangebote ergänzen die Methode. Klare Spielregeln erklären, wie die Selbstkontrolle funktioniert.» Der Begriff «themendifferenzierte Einzelarbeit» braucht einen Halbsatz oder einen Verweis. Die Quelle hat nur «vgl. S. 410», daher am besten ohne Erklärung belassen. | A402–A403, A410. |
| 47 | G | T6-06 Worum geht es? (P298) | «Planspiele können tage- oder wochenlang dauern. Es stammt aus militärischen Sandkastenspielen …» | Bezugswort fehlt: «Es» bezieht sich auf «Planspiele». «Das Planspiel stammt …» | A438. |
| 48 | G | T6-03 Beispiel (P168) | «Hilbert Meyer führte … auf.» | Der Name ist ohne Erklärung. Ergänzen: «Hilbert Meyer, einer der Autoren der Vorlage, …» oder neutral: «Ein Universitätsseminar …». Das Beispiel stammt von ihm selbst. Beachte R2: kein Hinweis auf «das Buch». | A239. |
| 49 | G | T6-07 Material (P392), Varianten | «Strukturbild» ist unerklärt. | Ergänzen oder weglassen. Die Quelle erklärt den Begriff nicht. | A566. |
| 50 | G | T6-08 Wann passt es? (P427) und So geht's (P436) | «Werkstattplenum» ist nicht erklärt. | Ergänzen: «Werkstattplenum (die ganze Gruppe der Zukunftswerkstatt)». Das ist eine Umschreibung des Begriffs, die Quelle erklärt ihn nicht. Bei Zweifel nur «Plenum der Werkstatt» schreiben. | A587. |

## Zusammenfassung der Befunde

- Kritisch: 0
- Mittel: 10 (Nr. 1–9 und Nr. 42)
- Gering: 40 (Nr. 10–41 und Nr. 43–50; Nr. 38 ist ein Doppelverweis auf Nr. 7)

Mittlere Befunde im Überblick:
- Nr. 1 ist eine Übertragung aus M2 in die Einführung.
- Nr. 2 und 6 sind hinzugefügte Aussagen. Nr. 4 ist eine Ableitung als Befund.
- Nr. 3 ist eine hinzugefügte Frage im Beispiel.
- Nr. 5 und 8 sind verdeckte Quellenbezüge.
- Nr. 7 ist ein Meta-Satz mit unscharfer Zusammenfassung.
- Nr. 9 ist ein abgeschwächtes «muss».
- Nr. 42 ist ein Lesbarkeitsmangel (Grammatik und Aufbau).

Hinweise zur Umsetzung:
- Vor jeder Ergänzung das Wortbudget prüfen. Fünf Karten liegen bei 741–750 Wörtern. Kürzbar sind: Theorie im Kompetenzstufenmodell (T6-04), Doppelungen zwischen Wann passt, So geht's und Beispiel (T6-02, T6-06), die Aufzählung der Anwendungen in Wann passt (T6-01).
- Kein Befund betrifft Ablauf, Zeiten oder Zahlen. Die Durchführbarkeit aller Karten ist gegeben.
- Einordnung der T6-02 in der Arbeitsfassung: Sie ist dort als Kurzkarte (eine halbe Seite) bezeichnet, aber im Hauptteil als ausführliche Karte geführt. Die Praxisfassung führt sie als ausführliche Karte (352 Wörter). Das ist zulässig, solange Abschnitte nur bei Inhalt stehen (siehe Nr. 8, 37).

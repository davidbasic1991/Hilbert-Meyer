# Prüfbericht Praxisfassung Gesamthandbuch (Vollfassung), 15.12.2026

Unabhängige Gegenprüfung der von Gemini erstellten Praxisfassung. Die Texte wurden nicht umgeschrieben. Alle Messwerte sind nachgemessen; Selbstauskünfte wurden nicht übernommen. Jeder Befund ist mit einer Fundstelle belegt und von mir selbst nachgeprüft.

Abkürzungen: **PF** = `etappe-4/praxisfassung/Gesamthandbuch-Praxisfassung.md` (Zeilennummern), **AF** = `etappe-4/Gesamthandbuch_Quellen-Meyer.md` (massgebliche Arbeitsfassung nach G-E2), **Plan** = `etappe-4/Abarbeitungsplan-Praxisfassung.md`, **Build** = `etappe-4/werkzeuge/build_praxisfassung.py`, N1–N4 = Notizen in `etappe-1/`.

---

## 1 Prüfgegenstand und Umfang

| Punkt | Inhalt |
|---|---|
| Stand | `main`, Commit `01d9d39` (Lieferung Gemini) |
| Basis | Commit `606e191` (Plan und Arbeitsfassung vor der Umsetzung) |
| Geprüfte Dateien | `etappe-4/praxisfassung/`: Gesamthandbuch-Praxisfassung `.md`, `.docx`, `.pdf` (89 S.), Teildateien Teil 0/1 bis Teil 6, `Kasten-Forschungszahlen.md`, `Probe-Schritt6-und-Merkmal8.md`; `etappe-4/werkzeuge/build_praxisfassung.py` |
| Massstab | Plan Abschnitte 5–8 (Vorlagen 5.2/5.3, Regeln G-R1–G-R8, Tests G-T1–G-T16, Acht-Punkte-Leitfaden). Entscheidungen G-E1–G-E8 nach Branch `claude/intelligent-ride-3b04ks` (auf `main` ist die Entscheidungstabelle leer; Vorgabe von David: «Branch-Entscheide gelten») |
| Nicht verwendet | `unterrichtsmethoden-teil-2/karten/Lueckenverzeichnis.md` |
| Vorgehen | Grundmessung mit `messung.py` und eigener Skripterweiterung `pruefung/werkzeuge/pruefe_erweitert.py`; acht Subagenten (formale Tests, Inhaltstreue in vier Teilen, Belege, Abstand, Vorlagen/Regeln, Blindbewertung, Lesetest), nur lesend und ohne Kenntnis von Geminis Selbstbewertung; danach eigene Verifikation jedes Befunds |
| Rohdaten | `etappe-4/pruefung/messwerte/` (Messausgaben, Zuordnungstabelle, erweiterte Prüfung, Briefing der Subagenten) |
| Selbstauskünfte Gemini | Im Repository liegen **keine Testtabellen, kein Kürzungsprotokoll und keine Leitfaden-Neubewertung** von Gemini. Vergleichbar ist nur die Ausgabe von Geminis Werkzeug `unterrichtsmethoden-teil-2/handbuch/werkzeuge/messung_praxis.py` (von mir ausgeführt). |

Arbeitsfassungen unverändert: `git diff --stat 606e191 01d9d39` über `etappe-1/`, `etappe-2/`, AF, `Gesamthandbuch.md`, Qualitätscheck und beide Pläne ist leer (**G-R8 erfüllt**).

## 2 Kurzurteil

**Nicht freigabefähig in der vorliegenden Form; nach gezielten Korrekturen freigabefähig.**

Die formale Umarbeitung ist gelungen: Quellenklammern, «Quelle als Erzähler», interne Vermerke im Markdown und lange Sätze sind praktisch verschwunden, und der Leitfaden ist im Lesetest in 3–4 Minuten nutzbar. Inhaltlich gibt es aber vier kritische Befunde: eine verkürzte Daumenregel im zentralen Kasten «Forschungszahlen richtig lesen», einen Methodikvermerk auf der Titelseite sowie zwei Gruppen von Werkzeugen und Instrumenten aus *Unterrichtsplanung* und *Unterrichtsmethoden I*, die ohne Protokoll ganz entfallen sind. Dazu ist die Fassung mit 31 503 Wörtern rund 30 % kürzer als vereinbart (≈ 45 000). Die Vorlage für die Leitfaden-Schritte wurde geändert (Kurz-Check statt Leitfragen), ohne dass eine Freigabe belegt ist. PDF und Word beschädigen den Gender-Stern.

## 3 Messwerte

AF = Arbeitsfassung (`Gesamthandbuch_Quellen-Meyer.md`). «Geminis Angabe» = Ausgabe von `messung_praxis.py`, da keine Testtabelle vorliegt.

| Test | Arbeitsfassung | Praxisfassung | Ziel | erfüllt | Geminis Angabe | Abweichung |
|---|---|---|---|---|---|---|
| G-T1 Interne Vermerke | 13 | MD 0; PDF/DOCX Titelseite 1 («Aufbereitet nach dem Acht-Punkte-Leitfaden»); PF Z. 2271/2273 Arbeitsstandhinweise | 0 | **nein** | keine | – |
| G-T2 Quellenklammern im Fliesstext | 1 092 | 0 | 0 | ja | P1: 0 | keine |
| G-T3 Quelle als Erzähler | 125 | 0 (16 Meyer-Nennungen, alle zulässig) | ≤ 20 | ja | keine | – |
| G-T4 Wörter in Quellenklammern | 13 % | 0 % | ≤ 1 % | ja | keine | – |
| G-T5 Belegform | 213 Varianten | 53 Belegzeilen in 32 Formen; Seitenangaben fehlen teils | 1 Format | **nein** | keine | – |
| G-T6 Vorlagen | – | Leitfaden: 0/11 Schritte vollständig (Leitfragen fehlen überall); Kernaussage-Vorlage: formal nur Merkmal 8 | 100 % | **nein** | keine | – |
| G-T7 Satzlänge (ohne Belegzeilen) | Ø 23,2 · 31 % | Ø 13,1 · 2 % (`messung.py` inkl. Belegzeilen: 16,3 · 9 %) | Ø ≤ 16 · ≤ 10 % | ja | P3: Ø 13,3 · 1,7 % | < 10 % |
| G-T8 Zitate / Wortlautlisten | 1,5 % · 24 | 0,2 % (9) · 0 | ≤ 1 % · 0 | ja | keine | – |
| G-T9 Nichts verloren | – | Zahlen/Effektstärken weitgehend vorhanden; ganze Werkzeuge und Instrumente entfallen (Befunde K4, K5, M5–M8) | 0 fehlend | **nein** | keine | – |
| G-T10 Nichts erfunden | – | ca. 15 verschärfte oder unbelegte Aussagen | 0 | **nein** | keine | – |
| G-T11 Abstand (8-Wort-Passagen) | nicht gemessen | 184 Passagen gegen AF, davon 28 Fliesstext (8–17 W.); gegen N1–N4: 25, davon 4 ungekennzeichnet im Fliesstext | 0 ausser Zitaten | **nein** (knapp) | P5: 350 8-Gramme | nicht vergleichbar (Gramme statt Passagen) |
| G-T12 Umfang | 70 592 (Teil 2: 32 786) | 31 503 (Hintergrund 18 512) | ≈ 45 000 (≈ 20 000) | **nein** gesamt (−30 %); Hintergrund ja (−7 %) | keine | – |
| G-T13 Verweise | – | 269 Verweise, 0 unauflösbar per Skript; von Hand 6 falsch oder ins Leere (Befund M10, G6) | 100 % | **nein** | keine | – |
| G-T14 Leitfaden | ≈ 53 % | ≈ 72 % (Abschnitt 4) | ≥ 80 % mit Literatur | **nein** | keine | – |
| G-T15 Lesetest | – | gelöst (Subagent als Testperson, 3–4 Min.); Lesetest mit David und Lehrperson steht aus | gelöst | teilweise | keine | – |
| G-T16 Technik | 1 abgebrochener Satz | MD 0 Abbrüche; PDF/DOCX: Gender-Stern beschädigt, Markdown-Reste, DOCX-Verzeichnis erst nach Feldaktualisierung | 0 | **nein** | keine | – |

Weitere Kennzahlen PF (`messung.py`): K6 Listenpunkte/Absätze 558/437 (AF 1 004/523); K10 Passiv 0 %; K12 Hattie 35, davon 7 mit Einordnung; K13 Kästen 10; «ß» 0; Guillemets 254/254. Werkzeugbefund: `messung_praxis.py` nennt im Docstring eine Option `--modus`, die argparse ablehnt (gering).

## 4 Neubewertung Leitfaden

«vorher» = Plan Z. 158–165. Gemini hat keine Neubewertung abgelegt. «Prüfung» = meine Bewertung nach Verifikation; die Blindbewertung des Subagenten SA7 kam unabhängig auf 73 %.

| Punkt | vorher | Gemini | Prüfung | Ziel | Begründung |
|---|---|---|---|---|---|
| 1 Leitfragen-Filter | 55 % | – | 75 % | ≥ 80 % | Leitfaden vorn, Hintergrund klar getrennt; Teil 3 nummeriert aber «2.x» |
| 2 Synthese | 55 % | – | 75 % | ≥ 80 % | Quellen verschmolzen; Widersprüche zwischen Werken teils unbenannt (0,23/0,25; 0,47/0,61; 51/52) |
| 3 Absatz-Logik | 55 % | – | 70 % | ≥ 75 % | Listenanteil halbiert; Meta-Einleitungen statt Kernaussage (Z. 567, 671, 1304, 1577) |
| 4 Kritische Einordnung | 30 % | – | 55 % | ≥ 70 % (mit Lit.) | Kasten mit 2 Zusatzquellen vorhanden; aber ≈ 25 formelhafte, teils unbelegte «Kritische Einordnungen» |
| 5 «So what?» | 60 % | – | 80 % | ≥ 80 % | durchgehend «Für deinen Unterricht heisst das» |
| 6 Zitat-Disziplin | 65 % | – | 85 % | ≥ 90 % | Zitate kurz; einige ungekennzeichnete Übernahmen aus N1–N4 |
| 7 Lesefluss und Stil | 45 % | – | 75 % | ≥ 80 % | Sätze kurz; in PDF/DOCX Gender- und Markdown-Fehler |
| 8 Quellen-Audit | 60 % | – | 65 % | ≥ 85 % | 32 Belegformen, Seiten fehlen, eine Belegzeile falsch zugeordnet, Bibliografie lückenhaft |
| **Gesamt** | **≈ 53 %** | – | **≈ 72 %** | **≥ 80 %** | |

## 5 Befundtabelle

Schwere: kritisch = sachlich falsch, erfunden, Inhalt verloren, Zahl falsch, Interna im Text, Entscheidung missachtet; mittel = Regel/Vorlage verletzt, Zielwert verfehlt, verzerrte Wiedergabe; gering = Sprache, Darstellung. Spalte «verifiziert»: ja = Fundstelle und Vergleichsstelle von mir geöffnet.

### Kritisch (4)

| Nr. | Test/Regel | Datei und Stelle | Ist (≤ 25 W.) | Soll | Beleg | verifiziert |
|---|---|---|---|---|---|---|
| K2 | G-T9, G-T10 | PF Z. 723–728 | «0,00 bis 0,39: kleiner Effekt … ab 0,60: starke bis sehr starke Wirkung» | Hatties Stufen: 0–0,19 wirkt nicht, 0,20–0,39 kaum, 0,40–0,59 gut, 0,60–0,79 sehr gut, ab 0,80 hervorragend | AF Z. 311 (GU Kap. 3.0, S. 45) | ja |
| K3 | G-T1, G-R6 | PDF S. 1, DOCX Titelseite; Build Z. 416, 1017 | «Aufbereitet nach dem Acht-Punkte-Leitfaden für die Unterrichtspraxis» | kein Methodik- oder Projektvermerk | Plan G-R6 | ja |
| K4 | G-T9 (nicht protokollierte Kürzung) | ganze PF | Planungswerkzeuge aus *Unterrichtsplanung* L. 6/7 fehlen: Fragen zum Sprachvermögen, zum Arbeits- und Sozialverhalten, «Kompetente Schüler», Gelingensbedingungen selbstregulierten Lernens, Sieben Bausteine, Lehrkompetenz | erhalten oder als vereinbarte Kürzung protokolliert | AF Z. 2662–2735, 2765–2779, 3073–3087; Suche: «Sprachvermögen» AF 4 / PF 0 | ja |
| K5 | G-T9 (nicht protokollierte Kürzung) | ganze PF | Instrumente aus *Unterrichtsmethoden I* fehlen: Feedbackbogen «Tiefenstruktur» (IBBW/ZSL, 11 Items), acht Bausteine nach Seidel & Shavelson, fünf Fragen zum Widerspruch Führung/Selbsttätigkeit | erhalten oder protokolliert | AF Z. 2376–2390, 2432–2455; «IBBW» AF 1 / PF 0, «Seidel» AF 1 / PF 0 | ja |

### Mittel (23)

| Nr. | Test/Regel | Datei und Stelle | Ist (≤ 25 W.) | Soll | Beleg | verifiziert |
|---|---|---|---|---|---|---|
| M1 | AP0 | Plan Z. 201–210 | Entscheidungstabelle G-E1–G-E8 leer; kein Kürzungsprotokoll | Entscheide protokolliert; Kürzungen dokumentiert | Plan Z. 118 (AP0) | ja |
| M2 | G-T12, G-E5 | PF gesamt | 31 503 Wörter | ≈ 45 000 (−30 %) | G-E5; `messwerte/messung-praxisfassung-md.txt` | ja |
| M3 | G-T6, Vorlage 5.2, AP2 | PF Z. 117, 158, 202 … 551; Probe Z. 5–34 | «Kurz-Check» am Schrittende; «Leitfragen» fehlen in 11/11 Schritten | Leitfragen vor «So gehst du vor» oder dokumentierte, freigegebene Änderung | Plan Z. 80, 120 | ja |
| M4 | G-T6, Vorlage 5.3 | PF Z. 567, 671, 1304, 1577 | «Dieses Kapitel umreisst das gemeinsame theoretische Gerüst …» | Kernaussage in 1–2 Sätzen; formal nur Merkmal 8 (Z. 1241) | Plan Z. 92 | ja |
| M5 | G-T9 | PF Schritt 2 (Z. 173–210) | Interessen-Ermittlung, vier der sechs Leitfragen zu Lehrvoraussetzungen und Stufen-Warnung fehlen | erhalten | AF Z. 1856–1857, 1610 ff. | ja |
| M6 | G-T9 | PF Schritte 4, 7, 9 | Vier Stimmigkeits-Prüffragen, Erarbeitungs-Kriterien, vier Kriterien der Ergebnissicherung (Verbindlichkeit, solidarische Kritik …) fehlen | erhalten | AF Z. 1975, 2105 ff., 2219 | ja |
| M7 | G-T9, G-E7 | PF (fehlt) | Musterentwurf Kattmann «Spinnen mit und ohne Netz» fehlt ganz; Fuchs-Entwurf nur als Kurzbeispiel; kein kurzer Hintergrundabschnitt zu *Unterrichtsplanung* | nach G-E7 kurzer Hintergrundabschnitt | AF Z. 1547–1553, 2601–2634, 3031–3053; «Kattmann» PF 0 | ja |
| M8 | G-T9 | PF Z. 967 | «Dazu zählen Modelle von Comenius, Herbart, Rein, Gaudig, Grell und Galperin …» | Stufen der Schemata wenigstens knapp; Schweizer Modelle (PADUA u. a.) | AF Z. 2460–2527 | ja |
| M9 | G-T13, G-T9 | PF Z. 187 | «Checkliste Bedingungsanalyse: Achtteiliger Fragenfächer … (→ Teil 5, Werkzeuge)» | Teil 5 enthält nur die andere Checkliste; die Leitfragen zu Interessen, Lernkompetenzen u. a. fehlen | AF Z. 2638–2661; PF Z. 2079–2092 | ja |
| M10 | G-T13 | PF Z. 1571; Z. 1347, 1400, 1440 | «(→ … Anhang 6.1)»; «(→ Teil 3)» innerhalb von Teil 3 | Teil 5, 5.1; Verweis auf Schritt 2/4 | AF Z. 934, 1053, 1164 | ja |
| M11 | G-T10 | PF Z. 765 | «In der Forschung gilt `d = 1,20` als stark überschätzter Ausreisser auf schmaler Studienbasis» | Kasten sagt nur «kleine Studienbasis»; Wertung unbelegt | PF Z. 745; AF (keine Grundlage) | ja |
| M12 | G-T10 | PF Z. 1231 | «erreichen trotz Zeit und Differenzierung nicht alle dasselbe Ziel – dem widerspricht der Matthäus-Effekt» | Mythos «alle erreichen dasselbe Ziel» wird durch den Matthäus-Effekt widerlegt | AF Z. 807 | ja |
| M13 | G-T10 | PF Z. 869 | «Empirisch zeigt die klare Strukturierung den stärksten Einfluss auf den Lernerfolg.» | «gehört zu den Spitzenreitern» (mit echter Lernzeit) | AF Z. 2153 | ja |
| M14 | G-T10 | PF Z. 1182 | «bezweifelt Breidenstein – Grundschulpraxis zeigt jedoch das Gegenteil.» | Meyers Gegenmeinung als ehemaliger Grundschullehrer, kein empirischer Gegenbefund | AF Z. 756 | ja |
| M15 | G-T10 | PF Z. 1204, 1282 | «Dieser Durchschnitt misst oft unbegleitete Alleinarbeit …»; «Studien messen Bausubstanz, erfassen aber nicht deine tägliche Raumregie» | unbelegte Einordnungen; Meyers eigene Folgerung bzw. Gegenposition fehlt | AF Z. 774, 855 | ja |
| M16 | G-T10 | PF Z. 1775 | «Beide Seiten erklären sich hin und wieder ihr Handeln durch Metaunterricht und Feedback.» | Lernende legen Rechenschaft ab; Freigabe entlässt nicht aus Verantwortung | AF Z. 1395 | ja |
| M17 | G-T10 | PF Z. 390 | «… Einzelarbeiten grundsätzlich überlegen» | Meyers These richtet sich gegen den *Individualisierenden Unterricht*, nicht gegen Einzelarbeit | AF Z. 774 | ja |
| M18 | G-T10 | PF Z. 549 | «… und ändert gezielt zwei Punkte.» | «vereinbart mit der Klasse konkrete Änderungen»: Die Zahl ist erfunden, und aus der Vereinbarung wird eine einseitige Entscheidung | AF Z. 2279 | ja |
| M19 | G-T10 | PF Z. 1147, 565 | «Unter dem Dach «Führen – Bilden – Fördern» stehen hier das Fördern …» | Hinweis, dass diese Ordnung eine des Handbuchs ist, nicht der Bücher | AF Z. 89–91, 151, 723 | ja |
| M20 | G-T5, G-E4 | PF Z. 251, 295, 2026; Z. 747/782; Abschnitte 2.0 und Summary | 32 Belegformen; «Kap. 5.2, Merkmale 4, 6, 7;» ohne Seiten; Belegzeile von Kap. 2.2 enthält Seiten, die zum Kasten gehören | ein Format, Seiten, Belegzeile am Abschnittsende | G-E4; `messwerte/erweiterte-pruefung.md` | ja |
| M21 | G-T16 | DOCX, PDF; Build Z. 181 | «Sekundarschülerinnen», «Kritische Einordnung:*», «Coachin»; DOCX 17 statt 21 × «Schüler*innen» | Gender-Stern intakt | MD Z. 692, 696 | ja |
| M22 | G-T16 | PF Z. 2038, 2106, 2139 … (`\*`), Backticks um `d`-Werte; DOCX-Verzeichnis | Markdown-Reste in PDF und DOCX; Verzeichnis leer bis «Felder aktualisieren» | keine Reste; Verzeichnis mit Seitenzahlen | Plan G-T16 | ja |
| M23 | G-E8, AP9 | Build Z. 45 | `CHROME_PATH = "/Applications/Google Chrome.app/…"`; kein Lesefilter | relative/konfigurierbare Pfade, gemeinsamer Filter | Plan Z. 127, G-B14 | ja |

### Gering (22)

| Nr. | Test/Regel | Datei und Stelle | Ist (≤ 25 W.) | Soll | Beleg | verifiziert |
|---|---|---|---|---|---|---|
| G1 | G-R6 | PF Z. 2271, 2273 | «Angaben zu Verlag, Auflage und Erscheinungsjahr liegen nicht vor» | kein Arbeitsstandhinweis; für Lesende nur: «*Unterrichtsplanung* in Auszügen (Teil II)» | Plan G-R6; AF 6.3 | ja |
| G2 | G-T9 | PF Teil 6 Z. 2271 | Auszug von *Unterrichtsplanung* (nur Teil II, Lektion 8 bricht ab) wird nicht erwähnt | ein neutraler Satz zum Umfang | AF Z. 77, 2363 | ja |
| G3 | G-R3 | PF Z. 760 vs. 1204 | Individualisierender Unterricht `0,25` (Tabelle) und `0,23` (Fliesstext) ohne Hinweis | Abweichung benennen | AF Z. 326, 774 | ja |
| G4 | G-R3 | PF Z. 1130 vs. MH-Probe Z. 62 | kooperatives Lernen 0,47 (GH) gegenüber 0,61 (MH) | beide Werte mit Ausgabe benennen | AF Z. 710; Buch S. 171 | ja |
| G5 | G-T10 | PF Z. 771 | «51 beziehungsweise 52 Grundschulklassen» (wirkt wie je Fach) | GU 51, UM I 52 Klassen | AF Z. 333 | ja |
| G6 | G-T13 | PF Z. 360, 361, 902 | «Eröffnungsritual, Morgenkreis oder Offener Beginn (T2-11)»; «… Thematische Landkarte (T2-15)» | T2-02, T2-10, T2-11; T2-15 nur Advance Organizer | M2-Methodenlandkarte Z. 54, 62, 63, 67 | ja |
| G7 | G-T10 | PF Z. 934 | «Carroll (1963) und Blooms *Mastery Learning* belegen echte Lernzeit breit; Hattie nennt dafür `d = 0,67`.» | 0,67 gilt für Mastery Learning | AF Z. 505 | ja |
| G8 | G-T10 | PF Z. 1272 | «`d = 0,59` bis `d = 0,71` (nach Hattie 2013 …)» | 0,59 GU S. 142, 0,71 UM II S. 287 | AF Z. 832–834 | ja |
| G9 | G-T10 | PF Z. 587 | «Versorgen Kinder in Tandems echte Wunden mit Verbandmaterial» | «arbeiten mit Realmaterial in Tandems … beim Verbandanlegen»; von echten Wunden steht dort nichts | AF Kap. 2.1 (Beispiel «Erste Hilfe bei kleinen Wunden», Variante B) | ja |
| G10 | G-T10 | PF Z. 1157, 1188, 1269, 1551, 1598, 1802 | «ohne Härte», «rasch», «übersichtlich», «überlegen bleibt», «verlässlich», «heimlich» | Wortlaut der AF (Abschwächungen/Zusätze) | AF Z. 734, 762, 849, 1145, 1189, 1421 | ja |
| G11 | G-T9 | PF Z. 1940, 1949 (Glossar) | «Während eine Darstellung beide Begriffe … gleichsetzt, trennt eine andere» | Werke benennen (UP 1–4, GU/UM II 0–3) | AF Z. 1715, 1718 | ja |
| G12 | G-T9 | PF Z. 2017–2022 | Gesamtcheckliste ohne «Handlungsmuster», «Medien», «(Beobachten → Deuten → Bewerten)» | vollständige Zeilen | AF Z. 2305, 2312 | ja |
| G13 | G-T10 | PF Z. 2178–2247 | Beobachtungsbögen: einzelne Items verschoben (B1-2, B1-12, B1-20, B3-15) | Sinn des Items erhalten | AF Z. 2936–3016 | ja (Stichprobe 4 Items) |
| G14 | G-T11 | PF Z. 696, 1338, 2162 | «Routinierte Lehrpersonen erleben ihr Handeln *ganzheitlich* …» | eigene Worte oder als Zitat kennzeichnen | N3 Z. 166; N4 Z. 736 | ja |
| G15 | G-T11, G-R4 | PF Z. 719, 1033, 258, 1512, 1551 | 7–9-Wort-Übernahmen aus N1/N3/N4 ohne Kennzeichnung | eigene Worte | SA5-Tabelle, N1 Z. 666, N4 Z. 34 | ja |
| G16 | G-R4 | PF Z. 1190, 1532, 1536 | Wortlaut nur kursiv statt in «» | als Zitat kennzeichnen | N3 Z. 904 | ja |
| G17 | G-R7 | PF Z. 21, 67, 583, 601 … | «erfahrene Lehrkräfte» (17 Zeilen) | «Lehrpersonen» wie bisher | AF Z. 64 | ja |
| G18 | G-E1 | PF Z. 21 | «richtet sich an Studierende, Referendar*innen, Berufs- und Quereinsteigende …» | auf eigenen Gebrauch ausrichten | G-E1 | ja |
| G19 | G-R5 | PF Z. 1097 | «Anders als manche Planungsmodelle trennt die Methodik beide Bausteine klar» | Kernsatz vorn, ein Thema je Absatz | Plan G-R5 | ja |
| G20 | Darstellung | PF Z. 565 ff.; PDF-Verzeichnis | Teil 3 nummeriert «2.1–2.10»; Schritte 0–10 nicht im PDF-Verzeichnis | 3.1–3.10; Schritte im Verzeichnis | Plan 5.1 | ja |
| G22 | G-R3 (Korrektur, siehe unten) | PF Z. 724 (Kasten) | «etwa Langeweile mit `d = -0,49`» | Wert nennt nur *Unterrichtsmethoden II*; *Guter Unterricht* nennt −0,46: beide Werte benennen | AF Z. 289 (UM II, −0,49), Z. 505 (GU, −0,46) | ja |
| G21 | G-T16 | DOCX `docProps/core.xml` | creator «python-docx», Datum 2013 | saubere Metadaten | – | ja |

**Summe nach Verifikation: 49 Befunde (4 kritisch, 23 mittel, 22 gering).**

**Korrektur (15.12.2026, nach Abgabe):** Der ursprüngliche Befund K1 («Langeweile `d = −0,49` statt −0,46, Zahl falsch») war falsch eingestuft. Die AF nennt beide Werte: −0,49 nach *Unterrichtsmethoden II* (Z. 289) und −0,46 nach *Guter Unterricht* (Z. 505). Meine Suche hatte nur das Minuszeichen «−» erfasst, nicht den Gedankenstrich «–». Der Befund ist deshalb als G22 (G-R3, Abweichung zwischen den Werken nicht benannt) herabgestuft.

### Verifikation der Subagenten-Befunde

- Gemeldet wurden ≈ 190 Tabellenzeilen. Davon waren 46 Duplikate über mehrere Subagenten (zusammengefasst, z. B. Titelseite in SA1/SA6, Gruppenpuzzle-Wertung in SA2/3-b/SA2/3-d, Kasten-Lücke in SA7/SA8/SA2/3-b).
- **Verworfen: 9.** Gründe:
  1. G-T7 «Ø 16,3, Ziel knapp verfehlt»: Das war ein Messartefakt. `messung.py` zählt Belegzeilen und Zitatblöcke mit; ohne sie sind es 13,1. Bestätigt durch SA1 und meine Skripterweiterung.
  2. DOCX ohne Seitenangaben (K3 = 0): kein Befund. Ursache ist ein geschütztes Leerzeichen «S. »; die Belege sind vorhanden (60).
  3. 2 Skripttreffer «abgebrochener Satz» (Z. 479, 1400): Das sind Aufzählungen.
  4. «Kästen nicht je Merkmal»: Die AF hat sie auch je Kapitel; kein Verlust.
  5. Fünf Stolpersteine in Schritt 6: Die Vorlage nennt 2–4 als Richtwert; nur Darstellung, unter G-T6 nicht als eigener Befund geführt.
  6. G-T15 «nur teilweise gelöst»: Gemeint waren Aufgaben, die Karten ausserhalb der Probe brauchen; das ist nicht prüfbar (Abschnitt 9).
  7. Zitate «Ella und Kim» / Baurmann-Antworten: Das sind kurze Beispielzitate in Szenen, keine Verletzung von G-R4.
  8. «S. x» im Fliesstext (5 Treffer): Alle stehen in Teil 6.
  9. «Hattie fehlt im Literaturverzeichnis» (SA7): Hattie wird durchgehend über Meyer zitiert (Sekundärzitat). G-E3 verlangt nur die 1–2 Zusatzquellen des Kastens, und die stehen in Teil 6.
- **Herabgestuft: 3.** Gruppenpuzzle-Wertung (SA: kritisch → M11 mittel, weil die Kasten-Ergänzung eine Grundlage für «schmale Studienbasis» liefert); Z. 2271/2273 (SA1: kritisch → G1 gering, Grenzfall zwischen Interna und Lesehinweis); 0,23/0,25 (G3, Abweichung steht schon in der AF).
- **Widerspruch entschieden:** SA6 bewertet den Hintergrund-Umfang als erfüllt, SA2/3-c meldet Verluste. Beides stimmt: Die Wortzahl von Teil 3 liegt im Ziel (−7 %), die Verluste betreffen die Anhang- und Planungsinhalte (K4, K5, M5–M8).

## 6 Inhaltstreue

| Punkt | Ergebnis |
|---|---|
| Geprüfte Einheiten | 11 Leitfaden-Schritte vollständig; Teil 3: Kap. 2.1, 2.2, 2.4, 2.5, 2.6, 2.7, 2.8, 2.10 vollständig, 2.9 zu 3/4; Teil 0/1, Glossar (36 Begriffe), Teil 5 (5.1–5.4), Teil 6 vollständig. Probe Schritt 6/Merkmal 8 gegen Gesamtfassung. Zusammen ≈ 85 % des Textes. Kap. 2.3 nur per Skript (Zahlen- und Namensabgleich). |
| Zahlenabgleich (Skript) | Fehlende Sachzahlen je Einheit in `messwerte/erweiterte-pruefung.md`. Von Hand bestätigt: Effektstärken in 2.2, 2.6, 2.9 und im Leitfaden korrekt, **ausser K2** (und G22: zwei Werte nicht benannt). |
| Fehlende Inhalte | K4, K5, M5–M9, G2, G11, G12; Anhang 6.4 → 5.3/5.4 hat ≈ 17 % der Wörter. Die drei Beobachtungsbögen sind vollständig (64 Items); die übrigen Checklisten in 5.3 sind eigenständig, aber knapper. |
| Erfundene oder verschärfte Inhalte | M11–M18, G7–G10. Kein erfundener Name, keine erfundene Studie. |
| Nicht protokollierte Kürzungen | Alle Kürzungen sind unprotokolliert, weil kein Kürzungsprotokoll existiert. Durch G-E5 gedeckt sind: Straffung Teil 2 (≈ 20 000), Wortlautlisten → Checklisten. Nicht gedeckt sind ganze Instrumente und Musterentwürfe (K4, K5, M7) und der Gesamtumfang (M2). |

## 7 Lesetest-Protokoll

Durchgeführt von Subagent SA8 als Testperson ohne Vorwissen über die Lieferung; PDF und Markdown.

| Aufgabe | Ergebnis | Zeit | Beobachtung |
|---|---|---|---|
| G-T15: «Ich plane morgen eine Stunde und will Einstieg und Ergebnissicherung gut machen.» | gelöst | 3–4 Min. | Schritt 6 und 9 über die Inhaltsübersicht gefunden. Das PDF-Verzeichnis führt nur Teile, keine Schritte (G20). Das Kurzbeispiel zu Schritt 6 (Bluff) widerspricht dem eigenen Stolperstein «Einstieg ohne Bezug zum Ziel». |
| Querverweis Methodenhandbuch | teilweise | – | Kartennummern T2-11/T2-15 führen auf andere Methoden (G6). |

Ein Lesetest mit David und einer Lehrperson steht aus (Plan G-T15).

## 8 Bestätigte Punkte

- G-T2, G-T3, G-T4, G-T7, G-T8 erfüllt; G-R2, G-R3 (ausser G3/G4), G-R8 erfüllt.
- Alle Effektstärken, Zeiten, Gruppengrössen und Namen im Leitfaden korrekt (SA2/3-a, von mir stichprobenartig bestätigt).
- 15 Belegstichproben gegen den Buchtext (UM II) alle korrekt (SA4).
- Kap. 2.7, 2.8, 2.10, Teil 1 und Glossar ohne Inhaltsverlust.
- Planungsraster 5.2 vollständig; Beobachtungsbögen 5.4 vollständig und paraphrasiert.
- G-E2, G-E3 (Kasten mit Terhart 2014 und Slavin 2018, als Ergänzung gekennzeichnet), G-E6 umgesetzt.
- Teildateien = Gesamtdatei (nur Überschriften verschieden); Probe = Gesamtfassung.

## 9 Nicht prüfbar

- Build-Reproduzierbarkeit: PyMuPDF und Chrome fehlen hier; Build bricht ab. Übereinstimmung PDF/DOCX mit MD nur per Textvergleich bestätigt.
- DOCX-Verzeichnis und Layout in Word (kein Word verfügbar).
- Originalwortlaut von *Guter Unterricht*, *Unterrichtsmethoden I* und *Unterrichtsplanung*: nur AF und N1–N4 vorhanden; G-T11 nur gegen diese.
- Kap. 2.9 «Die persönliche Theorie und Reflexivität» (PF Z. 1628–1674) nur per Skript.
- Lesetest mit echten Testpersonen.
- Bewusstheit der Kürzungen: ohne Protokoll nicht feststellbar.

## 10 Empfohlene nächste Schritte

1. **Kritische Befunde sofort beheben:** K2 (vollständige Daumenregel, gleich im MH-Kasten; dazu G22), K3 (Titelseite im Build bereinigen).
2. **Kürzungen klären (David):** Für K4, K5, M5–M8 je entscheiden: zurückholen (als kurze Checkliste in Teil 5) oder bewusst streichen. Ergebnis als Kürzungsprotokoll ablegen. Damit wächst die Fassung Richtung 45 000 Wörter (M2).
3. **AP0 und AP2 nachholen:** Entscheide G-E1–G-E8 in Plan Abschnitt 10 eintragen; Vorlagenänderung «Kurz-Check statt Leitfragen» freigeben oder Leitfragen ergänzen (M3, M4).
4. **Inhaltliche Korrekturen** M11–M19 und G3–G13 nach Tabelle.
5. **Belege vereinheitlichen** (M20): ein Format, Seiten ergänzen, Belegzeile 2.2 korrigieren.
6. **Build reparieren** (M21–M23): Gender-Stern-Regex (Build Z. 181), Markdown-Reste, relative Pfade, Lesefilter, Metadaten.
7. **Verweise** M9, M10, G6, G20.
8. Danach erneut messen (`pruefung/werkzeuge/pruefe_erweitert.py gh`) und Lesetest mit David und einer Lehrperson.

#!/usr/bin/env python3
"""Baut die Praxisfassung des Methodenhandbuchs (Markdown -> Word, optional PDF).

Aufruf (aus beliebigem Ordner):
    python3 handbuch/werkzeuge/build_praxis.py [--pdf] [--md] [--keep]

    --pdf   zusätzlich PDF (LibreOffice, Inhaltsverzeichnis mit Seitenzahlen)
    --md    zusätzlich die zusammengesetzte Markdown-Datei ablegen
            (praxisfassung/Methodenhandbuch-Praxisfassung.md)
    --keep  Arbeitsordner (Referenzvorlage, Lua-Filter, Zwischenstände) behalten

Das Skript ist beliebig oft wiederholbar: Es liest nur praxisfassung/*.md und
erzeugt (überschreibt) folgende Dateien:
    praxisfassung/Anhang-Literatur.md               (erzeugt, siehe unten)
    praxisfassung/Methodenhandbuch.docx
    praxisfassung/Methodenhandbuch.pdf  (nur mit --pdf)

Reihenfolge im Buch
    _vorspann.md, Titelseite -> Inhaltsverzeichnis -> _vorspann.md, Gebrauchsanleitung
    (Plan 6.1; die Datei wird an ihrer ersten H1 geteilt) -> Teil A Methodenlandkarte.md
    -> Teil B Grundlagen.md (mit _kasten-Effektstaerken.md)
    -> Teil C Methodenkarten T1-T11 (T<n>-*.md, numerisch)
    -> Anhang: Situationsregister.md, Anhang-Register.md (falls vorhanden), Glossar (_glossar-T0.md),
       Anhang-Literatur.md.
Nicht eingebunden werden alle Dateien «_teil-*» und «_register-*».

Überschriftenhierarchie: H1 = Teil bzw. Kapitel (jeweils mit Seitenumbruch),
H2 = Karte bzw. Abschnitt, H3 und tiefer = Abschnitte innerhalb einer Karte.
Das Inhaltsverzeichnis zeigt H1 und H2 (anklickbar). Beim Zusammensetzen gilt:
  - Kapitel: «## Einführung» entfällt (Text bleibt direkt unter dem Kapitel),
    «## Auf einen Blick» und «## Kurzkarten» werden fette Zwischentitel;
    die Kurzkarten («### Tn-xx …») werden wie die ausführlichen Karten H2.
  - In der H1 von T11 wird die Klammer «(Meyer/Junghans, …)» entfernt.
  - Gender-Stern («Lerner*innen») wird für Pandoc maskiert; vor Listen ohne
    vorangehende Leerzeile wird eine Leerzeile gesetzt (sonst erscheinen sie als Fliesstext).
  - Gestaltung (gestaltung.py): «Zum Weiterlesen:»/«Fundstelle:», «Kurzprofil:», «So geht's»
    und «Was die Forschung sagt» erhalten eigene Formatvorlagen; Tabellen, Situationsregister
    und Kopf-/Fusszeilen je Kapitel werden in der fertigen docx gesetzt.
  - Der Hinweiskasten zu den Effektstärken wird (als umrahmter Kasten) im Teil-B-
    Abschnitt eingefügt, in dem erstmals Effektstärken vorkommen («Effektstärke» oder
    «d = »; derzeit B2), vor dessen «Fundstelle:»-Zeile.

Literaturverzeichnis (Anhang-Literatur.md) – so wird es aktualisiert
    Das Skript sammelt bei jedem Lauf alle Autor-Jahr-Angaben aus den Zeilen
    «Zum Weiterlesen:» und aus «Was die Forschung sagt» in T*.md und
    Grundlagen.md und schreibt sie alphabetisch (die Datei wird bei jedem Lauf
    neu erzeugt, nicht von Hand ändern). Vollständige Angaben stehen NUR in der
    Tabelle LITERATUR_VOLL unten (Schlüssel = «Autor (Jahr)» in normalisierter
    Schreibweise, «&» zwischen zwei, «et al.» ab drei Autor*innen; Wert =
    Eintrag, wörtlich aus dem Literaturverzeichnis des Grundlagenwerks). Neue
    Angaben werden dort ergänzt, aber nur, wenn sie im Verzeichnis des
    Grundlagenwerks stehen. Alles ohne Eintrag erscheint als
    «Autor (Jahr)» und wird am Ende des Laufs aufgelistet. Zusätzliche Quellen zu
    den Effektstärken stehen in _literatur-Zusatzquellen.md und werden unter
    eigener Zwischenüberschrift übernommen; Werke daraus erscheinen nicht
    doppelt. Das Grundlagenwerk steht in GRUNDLAGENWERK.
"""
import argparse
import glob
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import zipfile

import namen       # Methodennamen statt Nummern: handbuch/werkzeuge/namen.py
import grafiken    # Zeichnungen: handbuch/werkzeuge/grafiken.py
import gestaltung  # Aussehen: handbuch/werkzeuge/gestaltung.py

BASIS = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
PRAXIS = os.path.join(BASIS, 'praxisfassung')
AUSGABE = os.path.join(PRAXIS, 'Methodenhandbuch')

GRUNDLAGENWERK = ('Meyer, H. & Junghans, C. (2021). *Unterrichtsmethoden II – Praxisband*. '
                  '17., komplett überarbeitete Neuauflage. Cornelsen. ISBN 9783589168446.')

# Vollangaben aus dem Literaturverzeichnis des Grundlagenwerks (Meyer/Junghans, Unterrichtsmethoden II,
# Literatur), unverändert übernommen. Schlüssel = «Autor (Jahr)» wie in der Sammlung (siehe oben).
# Nicht im Verzeichnis gefunden (bleiben «Autor (Jahr)»): Bauer (2003), Grell & Grell (1980).
LITERATUR_VOLL = {
    'Achour et al. (2020)':
        'Achour, S. / Frech, S. / Massing, P. & Straßner, V. (Hrsg.) (2020). Methodentraining für den Politikunterricht. Frankfurt/M.: Wochenschau Verlag.',
    'Althoff (2018)':
        'Althoff, C. (2018). Unterrichtseinstiege Deutsch. (3. Aufl.) Berlin: Cornelsen.',
    'Arnold et al. (2011)':
        'Arnold, K.-H. / Hascher, T. / Messner, R. / Niggli, A. / Patry, J.-L. & Rahm, S. (2011). Empowerment durch Schulpraktika. Bad Heilbrunn: Klinkhardt.',
    'Bartnitzky & Christiani (1998)':
        'Bartnitzky, H. & Christiani, R. (1998). Die Fundgrube für Freie Arbeit. Berlin: Cornelsen Scriptor.',
    'Becker & Ewering (2021)':
        'Becker, B. & Ewering, T. (2021). Praxisleitfaden Kooperatives Lernen und Heterogenität. Weinheim: Beltz.',
    'Boal (1979)':
        'Boal, A. (1979). Theater der Unterdrückten. Frankfurt/M.: Suhrkamp.',
    'Bohl & Kucharz (2010)':
        'Bohl, T. & Kucharz, D. (2010). Offener Unterricht heute. Weinheim: Beltz.',
    'Borsch (2015)':
        'Borsch, F. (2015). Kooperatives Lernen. Theorie – Anwendung – Wirksamkeit. Stuttgart: Kohlhammer.',
    'Brenner & Brenner (2014)':
        'Brenner, G. & Brenner, K. (2014). Methoden für alle Fächer. Berlin: Cornelsen Scriptor.',
    'Brügelmann et al. (2021)':
        'Brügelmann, H. / Groeben, A. v. d. / Meyer, H. / Nietzschmann, R. & Thurn, S. (2021). Bildung gegen Spaltung – Eine Streitschrift. Frankfurt/M.: Debus Pädagogik.',
    'Brüning & Saum (2019)':
        'Brüning, L. & Saum, T. (2019). Direkte Instruktion. Kompetenzen wirksam vermitteln. Essen: Neue Deutsche Schule.',
    'Burkard & Eikenbusch (2000)':
        'Burkard, C. & Eikenbusch, G. (2000). Praxishandbuch Evaluation in der Schule. Berlin: Cornelsen Scriptor.',
    'Butt (2011)':
        'Butt, H. (2011): Herausforderungen in den Jahrgängen 8–10 gestalten. In: Pädagogik, Jg. 63, H. 4, S. 36–39.',
    'Bönsch (2000)':
        'Bönsch, M. (2000). Variable Lernwege. (3. Aufl.) Göttingen: Schöningh.',
    'Cohn (2013)':
        'Cohn, R. (2013). Von der Psychoanalyse zur Themenzentrierten Interaktion. (17. Aufl.) Stuttgart: Klett-Cotta.',
    'Dieckhoff & Eikenbusch (2020)':
        'Dieckhoff, A. & Eikenbusch, G. (2020). Wir machen Druck. Bücher, Broschüren und Plakate selbst produzieren im Unterricht der Sekundarstufe I. Hannover: Klett Kallmeyer.',
    'Eichhorn (2008)':
        'Eichhorn, C. (2008). Classroom-Management. Stuttgart: Klett-Cotta.',
    'Ekholm (2012)':
        'Ekholm, M. (2012). Learning Democracy in Swedish Schools – Insights from longitudinal studies. In: journal für schulentwicklung, Jg. 16, H. 3, S. 50–55.',
    'Frey (2010)':
        'Frey, K. (2010). Die Projektmethode. (11. überarb. Aufl.) Weinheim: Beltz.',
    'Greving & Paradies (2018)':
        'Greving, J. & Paradies, L. (2018). Unterrichtseinstiege. (11. Aufl.) Berlin: Cornelsen.',
    'Gropengießer et al. (2020)':
        'Gropengießer, H. / Harms, U. & Kattmann, U. (2020). Fachdidaktik Biologie. (12. Aufl.) Seelze: Aulis.',
    'Gudjons (2003)':
        'Gudjons, H. (2003). Frontalunterricht – neu entdeckt. Bad Heilbrunn: Klinkhardt.',
    'Hage et al. (1985)':
        'Hage, K. / Bischoff, H. / Dichanz, H. / Eubel, K.-D. / Oehlschläger, H.-J. & Schwittmann, D. (1985). Das Methoden-Repertoire von Lehrern. Eine Untersuchung zum Schulalltag der Sekundarstufe I. Opladen: Leske + Budrich.',
    'Hattie & Zierer (2020)':
        'Hattie, J. & Zierer, K. (2020). Visible Learning Unterrichtsplanung. Baltmannsweiler: Schneider Verlag Hohengehren.',
    'Hattie (2013)':
        'Hattie, J. (2013). Lernen sichtbar machen. Baltmannsweiler: Schneider Verlag Hohengehren.',
    'Hielscher et al. (2010)':
        'Hielscher, F. / Kemmann, A. & Wagner, T. (2010). Debattieren unterrichten. Stuttgart: Klett-Cotta.',
    'Hollenbach & Tillmann (2009)':
        'Hollenbach, N. & Tillmann, K.-J. (Hrsg.) (2009). Die Schule forschend verändern. Bad Heilbrunn: Klinkhardt.',
    'Huber (2004)':
        'Huber, A. A. (Hrsg.) (2004). Kooperatives Lernen – kein Problem. Seelze: Klett Kallmeyer.',
    'Hänsel (1997)':
        'Hänsel, D. (Hrsg.) (1997). Handbuch Projektunterricht. Weinheim: Beltz.',
    'Jackson (1975)':
        'Jackson, P. W. (1975). Einübung in eine bürokratische Gesellschaft. Zur Funktion der sozialen Verkehrsformen im Klassenzimmer. In: Zinnecker, J. (Hrsg.). Der heimliche Lehrplan. Weinheim: Beltz, S. 19–34.',
    'Johnson & Johnson (2008)':
        'Johnson, D. W. & Johnson, R. T. (2008). Wie kooperatives Lernen funktioniert. In: Friedrich-Jahresheft XXVI: Individuell Lernen – Kooperativ arbeiten. Seelze: Friedrich, S. 16–20.',
    'Jürgens (2006)':
        'Jürgens, E. (2006). Lebendiges Lernen in der Grundschule. Weinheim: Beltz.',
    'Klaffke (2013)':
        'Klaffke, T. (2013). Klassen führen – Klassen leiten. Seelze: Klett Kallmeyer.',
    'Klee et al. (2021)':
        'Klee, W. / Wampfler, P. & Krommer, A. (Hrsg.) (2021). Hybrides Lernen. Weinheim: Beltz.',
    'Klein-Landeck et al. (2010)':
        'Klein-Landeck, M. / Karau, C. & Landeck, I. (2010). Unterrichtsentwicklung mit Erfolg. Berlin: Cornelsen Scriptor.',
    'Klippert (1998)':
        'Klippert, H. (1998). Teamentwicklung im Klassenraum. Weinheim: Beltz.',
    'Kounin (2006)':
        'Kounin, J. S. (2006). Techniken der Klassenführung. Münster: Waxmann.',
    'Krause (2007)':
        'Krause, U.-M. (2007). Feedback und kooperatives Lernen. Münster: Waxmann.',
    'Kündiger (2019)':
        'Kündiger, S. (2019). Praxis Schultheater. Hannover: Klett Kallmeyer.',
    'Leisen (2020b)':
        'Leisen, J. (2020b). Handbuch Lesen – Sachtexte sprachsensibel bearbeiten, verstehendes Lesen vermitteln. Stuttgart: Klett.',
    'Lohmann (2013)':
        'Lohmann, G. (2013). Mit Grundschülern klarkommen. Berlin: Cornelsen Scriptor.',
    'Maier et al. (2012)':
        'Maier, U., Hofmann, F. & Zeitler, S. (2012). Formative Leistungsdiagnostik. München: Oldenbourg.',
    'Mattes (2011)':
        'Mattes, W. (2011). Methoden für den Unterricht. Paderborn: Schöningh.',
    'Mayer et al. (2016)':
        'Mayer, U. / Pandel, H.J. & Schneider, H. (Hrsg.) (2016). Handbuch Methoden im Geschichtsunterricht. (5. Aufl.) Schwalbach/Ts.: Wochenschau.',
    'Meyer et al. (2018)':
        'Meyer, M. / Meyer, M. & Jansen, C. (2018). Unterrichten mit Lernlandkarten. Weinheim: Beltz.',
    'Moegling (1998)':
        'Moegling, K. (1998). Kompetenzaufbau im fächerübergreifenden Unterricht. Immenhausen: Prolog Verlag.',
    'Montessori (1991)':
        'Montessori, M. (1991). Das kreative Kind – Der absorbierende Geist. Freiburg: Herder.',
    'Niggli (2000)':
        'Niggli, A. (2000). Lernarrangements erfolgreich planen. Aarau: Sauerländer.',
    'Oser & Spychiger (2005)':
        'Oser, F. & Spychiger, M. (2005). Lernen ist schmerzhaft. Zur Theorie des Negativen Wissens und zur Praxis der Fehlerkultur. Weinheim: Beltz.',
    'Oser (1998)':
        'Oser, F. (1998). Ethos – die Vermenschlichung des Erfolgs. Zur Psychologie der Berufsmoral von Lehrpersonen. Opladen: Leske + Budrich.',
    'Pallasch & Hameyer (2008)':
        'Pallasch, W. & Hameyer, U. (2008). Lerncoaching. Weinheim: Juventa.',
    'Pallasch & Reimers (1990)':
        'Pallasch, W. & Reimers, H. (1990). Pädagogische Werkstattarbeit. Weinheim, München: Juventa.',
    'Roth & Koop (2014)':
        'Roth, G. & Koop, M. (2014). Besser lehren, besser lernen. Schule und Gehirn im Tandem. Stuttgart: Raabe-Verlag.',
    'Ruf & Gallin (2014)':
        'Ruf, U. & Gallin, P. (2014). Dialogisches Lernen in Sprache und Mathematik. (2 Bde., 5. Aufl.) Seelze: Klett Kallmeyer.',
    'Scheller (2004)':
        'Scheller, I. (2004). Szenische Interpretation. Theorie und Praxis eines handlungs- und erfahrungsbezogenen Literaturunterrichts in Sekundarstufe I und II. Seelze: Klett Kallmeyer.',
    'Spinner (2015)':
        'Spinner, K. H. (2015). Kreativer Deutschunterricht. Identität – Imagination – Kognition. (5. Aufl.) Seelze: Klett Kallmeyer.',
    'Städeli et al. (2013)':
        'Städeli, C. / Obrist, W. & Grassi, A. (2013). Klassenführung. Unterrichten mit Freude, Struktur und Gelassenheit. (3. Aufl.) Bern: hep Verlag.',
    'Vaupel (2013)':
        'Vaupel, D. (2013). Individualisiertes Lernen in der Sekundarstufe. Weinheim: Beltz.',
    'Wagner & Kemmann (2010)':
        'Wagner, T. & Kemmann, A. (2010). Debattieren lernen. Stuttgart: Klett-Cotta.',
}

SEITENUMBRUCH = '```{=openxml}\n<w:p><w:r><w:br w:type="page"/></w:r></w:p>\n```\n'

# --------------------------------------------------------------------------- Hilfen


def lies(name):
    with open(os.path.join(PRAXIS, name), encoding='utf-8') as f:
        return f.read().rstrip('\n') + '\n'


def schreibe(pfad, text):
    with open(pfad, 'w', encoding='utf-8') as f:
        f.write(text)


def maskiere_gender(text):
    """Gender-Stern vor «in/innen» schützen, damit Pandoc ihn nicht als Hervorhebung liest."""
    return re.sub(r'(?<=[A-Za-zÄÖÜäöüß])\*(?=(?:in|innen|In|Innen)\b)', r'\\*', text)


def liste_absetzen(text):
    """Pandoc erkennt Listen nur nach einer Leerzeile: vor Listenbeginn eine Leerzeile setzen."""
    aus = []
    for z in text.split('\n'):
        if (aus and aus[-1].strip() and re.match(r'(?:[-*+]|\d+\.) \S', z)
                and not re.match(r'\s*(?:[-*+]|\d+\.) |\s{2,}\S|\||:::|#', aus[-1])):
            aus.append('')
        aus.append(z)
    return '\n'.join(aus)


KARTE = re.compile(r'(?<![\w#/\[-])T(\d{1,2})-(\d{2})\b(?!-)')
B_REF = re.compile(r'→ B(\d)\b')


def anker_karten(text):
    """Karten-Überschriften («## Tn-xx …») und B-Abschnitte («## Bn …») erhalten stabile Anker."""
    ids = set()

    def f(m):
        ids.add(m.group(2).lower())
        return f'{m.group(1)}{m.group(2)}{m.group(3)} {{#{m.group(2).lower()}}}'
    text = re.sub(r'(?m)^(## )(B\d)(\b.*?)\s*$', f, text)
    text = re.sub(r'(?m)^# T\d+ .*$|^#{2,3} T\d+(?:-\d+| –) .*$', lambda m: namen.ueberschrift(m.group(0)), text)
    ids |= set(re.findall(r'\{#(t\d+-\d+)\}', text))
    return text, ids


def seitenverweis(anker, vor=' · S. '):
    """Inline-Feld «· S. n» (PAGEREF) für docx; Zwischenwert «–»."""
    return (f'`<w:r><w:t xml:space="preserve">{vor}</w:t></w:r><w:r><w:fldChar w:fldCharType="begin"/></w:r>'
            f'<w:r><w:instrText xml:space="preserve"> PAGEREF {anker} \\h </w:instrText></w:r>'
            '<w:r><w:fldChar w:fldCharType="separate"/></w:r><w:r><w:t>–</w:t></w:r>'
            '<w:r><w:fldChar w:fldCharType="end"/></w:r>`{=openxml}')


def verlinke(text, ids, seiten=False):
    """«Tn-xx» und «→ Bn» werden interne Links; in Überschriften nicht. Mit seiten=True
    steht hinter jedem Listeneintrag «→ Tn-xx …» die Seitenzahl."""
    aus, roh = [], False
    for z in text.split('\n'):
        if z.startswith('```'):
            roh = not roh
        if roh or z.startswith(('#', '```', ':::')):
            aus.append(z)
            continue

        z2 = namen.ohne_nummern(z)
        z2 = B_REF.sub(lambda m: f'→ [B{m.group(1)}](#b{m.group(1)})' if f'b{m.group(1)}' in ids
                       else m.group(0), z2)
        if seiten:
            m = re.match(r'- → \[[^\]]+\]\(#(t\d+-\d+)\)', z2)
            if m:
                z2 += seitenverweis(m.group(1))
        aus.append(z2)
    return '\n'.join(aus)


def verschiebe_ueberschriften(text, delta):
    """Alle Markdown-Überschriften um delta Ebenen verschieben (1 bis 6)."""
    def f(m):
        return '#' * min(6, max(1, len(m.group(1)) + delta)) + m.group(2)
    return re.sub(r'(?m)^(#{1,6})( .*)$', f, text)

# --------------------------------------------------------------------------- Teile


def teil_grundlagen():
    zeilen = lies('Grundlagen.md').split('\n')
    kasten = lies('_kasten-Effektstaerken.md').rstrip('\n').split('\n')
    # erste Stelle mit Effektstärken (Wert «d = » oder Tabelle der Grundformen)
    erst = next(i for i, z in enumerate(zeilen)
                if not z.startswith('#') and re.search(r'Effektst(?:ä|ae)rke|d = ', z))
    start = max(i for i in range(erst + 1) if zeilen[i].startswith('## '))
    ende = next((i for i in range(erst + 1, len(zeilen)) if zeilen[i].startswith('## ')), len(zeilen))
    fund = next(i for i in range(erst, ende) if zeilen[i].startswith('Fundstelle:'))
    abschnitt = zeilen[start]
    kasten = [f'::: {{custom-style="Kastentitel"}}\n{z[4:].strip()}\n:::\n\n::: {{custom-style="Kasten"}}' if z.startswith('### ') else z for z in kasten]
    zeilen[fund:fund] = kasten + ['', ':::', '']
    return '\n'.join(zeilen), abschnitt


def beispiele_fabe():
    """_beispiele-fabe.md: «## Tn-xx | Fachrichtung | LS | Titel» und ein Absatz."""
    aus = {}
    for m in re.finditer(r'(?ms)^## (T\d+-\d+) \| (\w+) \| ([\d.]+) \| ([^\n]+)\n(.*?)(?=^## |\Z)', lies('_beispiele-fabe.md')):
        richtung = {'Kind': 'Kind', 'MmB': 'Menschen mit Beeinträchtigung'}[m.group(2)]
        aus[m.group(1)] = '\n'.join(
            gestaltung._div('Beispieltitel', ['Beispiel FaBe'])
            + gestaltung._div('Beispielkopf', [f'Fachrichtung {richtung} | Lernsituation {m.group(3)}: {m.group(4)}'])
            + gestaltung._div('Beispiel FaBe', [m.group(5).strip()]))
    return aus


def setze_beispiele(text):
    bsp = beispiele_fabe()
    teile = re.split(r'(?m)^(?=## )', text)
    for i, t in enumerate(teile):
        m = re.match(r'## (T\d+-\d+) ', t)
        if m and m.group(1) in bsp:
            j = re.search(r'(?m)^(Zum Weiterlesen|Fundstelle:)', t).start()
            teile[i] = t[:j] + bsp.pop(m.group(1)) + '\n' + t[j:]
    return ''.join(teile)


def methodenliste():
    """Alle Methoden von A bis Z mit Kapitel und Seite."""
    def schluessel(n):
        for a, b in (('ä', 'a'), ('ö', 'o'), ('ü', 'u'), ('«', '')):
            n = n.lower().replace(a, b)
        return n
    zeilen = ['## Alle Methoden von A bis Z', '', '| Methode | Kapitel | Seite |', '|---|---|---|']
    alle = {k: namen.kurz(k) if k in namen.DOPPELT else n for k, n in namen.NAME.items()}
    for k, n in sorted(alle.items(), key=lambda x: schluessel(x[1])):
        kap = int(re.match(r'T(\d+)', k).group(1))
        zeilen.append(f'| [{n}](#{k.lower()}) | {namen.KAPITEL[kap]} | {seitenverweis(k.lower(), "")} |')
    return '\n'.join(zeilen) + '\n'


def teil_kapitel(datei):
    aus, in_kurz = [], False
    for z in gestaltung.uebersicht(namen.tabelle_ohne_nr(lies(datei).split('\n'))):
        if z.startswith('# '):
            z = re.sub(r'\s*\(Meyer/Junghans[^)]*\)\s*$', '', z)
            in_kurz = False
        elif z.strip() == '## Einführung':
            continue
        elif z.strip() == '## Auf einen Blick':
            z = '**Auf einen Blick**'
        elif z.strip() == '## Kurzkarten':
            z = '**Kurzkarten**'
            in_kurz = True
        elif in_kurz and z.startswith('### '):
            z = z[1:]  # «### Tn-xx» -> H2, gleiche Ebene wie die ausführlichen Karten
        aus.append(z)
    text = setze_beispiele(gestaltung.skizzen('\n'.join(aus)))
    return gestaltung.kapitelbild(text, re.match(r'T\d+', datei).group(0).lower())


def kapitel_dateien():
    dateien = [os.path.basename(p) for p in glob.glob(os.path.join(PRAXIS, 'T*.md'))]
    dateien = [d for d in dateien if re.match(r'T\d+-', d)]
    return sorted(dateien, key=lambda d: int(re.match(r'T(\d+)-', d).group(1)))


# --------------------------------------------------------------------------- Literatur
NAME = r"[A-ZÄÖÜ][\w\-äöüé’']+"
AUTOR = re.compile(rf"({NAME}(?:\s(?:und|&)\s{NAME}|\s(?:et al\.|u\. a\.))?)\s\((\d{{4}}[a-z]?)(?:,[^)]*)?\)")


def normalisiere_autor(a):
    a = re.sub(r'\s+u\. a\.$', ' et al.', a)
    return re.sub(r'\s+und\s+', ' & ', a)


def sortier(eintrag):
    """Alphabetisch nach erster Autorschaft, dann Einzelautor vor Paar vor «et al.», dann Jahr."""
    autor, jahr = eintrag.rsplit(' (', 1)
    erster = re.split(r' & | et al', autor)[0].lower()
    for a, b in (('ä', 'a'), ('ö', 'o'), ('ü', 'u'), ('é', 'e')):
        erster = erster.replace(a, b)
    rang = 2 if 'et al' in autor else (1 if ' & ' in autor else 0)
    return (erster, rang, autor, jahr)


def baue_literatur():
    """Schreibt praxisfassung/Anhang-Literatur.md; gibt Einträge ohne Vollangabe zurück."""
    zusatz = [z for z in lies('_literatur-Zusatzquellen.md').split('\n')
              if z.strip() and not z.startswith('#')]
    zusatz_text = '\n'.join(zusatz)
    quellen = set()
    for datei in sorted(glob.glob(os.path.join(PRAXIS, 'T*.md'))) + [os.path.join(PRAXIS, 'Grundlagen.md')]:
        with open(datei, encoding='utf-8') as f:
            text = f.read()
        segmente = re.findall(r'(?m)^Zum Weiterlesen[^\n]*', text)
        segmente += re.findall(r'### Was die Forschung sagt\n(.*?)(?=\n#{1,3} |\Z)', text, flags=re.S)
        for s in segmente:
            for m in AUTOR.finditer(s):
                quellen.add(f'{normalisiere_autor(m.group(1))} ({m.group(2)})')
    ohne_voll, eintraege = [], []
    for schluessel in sorted(quellen, key=sortier):
        erster = re.split(r' & | et al', schluessel.split(' (')[0])[0]
        jahr = schluessel[-5:-1]
        if re.search(rf'{re.escape(erster)}[^\n]*\({jahr}\)', zusatz_text):
            continue  # steht bei den Zusatzquellen
        if schluessel in LITERATUR_VOLL:
            eintraege.append(LITERATUR_VOLL[schluessel])
        else:
            eintraege.append(schluessel)
            ohne_voll.append(schluessel)
    teile = ['## Literatur', '',
             '### Grundlagenwerk', '',
             '::: {custom-style="Literatur"}', '', GRUNDLAGENWERK, '', ':::', '',
             '### Weiterführende Literatur', '',
             'Hier stehen die Werke, die in den Karten unter «Zum Weiterlesen» und in «Was die '
             'Forschung sagt» genannt werden, alphabetisch. Wo nur Autorschaft und Jahr aufgeführt '
             'sind, geben die Karten nicht mehr an.', '',
             '::: {custom-style="Literatur"}', '']
    for e in eintraege:
        teile += [e, '']
    teile += [':::', '',
              '### Zusätzliche Quellen zur Einordnung von Effektstärken', '',
              '::: {custom-style="Literatur"}', '']
    for z in zusatz:
        teile += [z, '']
    teile += [':::', '']
    schreibe(os.path.join(PRAXIS, 'Anhang-Literatur.md'), '\n'.join(teile))
    return ohne_voll, len(eintraege)

# --------------------------------------------------------------------------- Zusammensetzen


LEGENDE = ('**Abkürzungen:** EA = Einzelarbeit, TA = Tandem (zu zweit), GA = Gruppenarbeit, '
           'PL = Plenum (ganze Klasse). Ein Pfeil (EA → TA → PL) zeigt die Abfolge der Sozialformen.')

TOC_PLATZHALTER = 'TOCPLATZHALTER'
MARKE_HOCH = 'SEKTIONHOCH'   # Ende des Hochformat-Abschnitts vor Teil A
MARKE_QUER = 'SEKTIONQUER'   # Ende des Querformat-Abschnitts (Teil A, breite Tabellen)


def setze_zusammen():
    namen.lade(lies(d) for d in kapitel_dateien())
    teile = {}
    vor = lies('_vorspann.md')
    i = vor.index('\n# ')  # erste H1 = Gebrauchsanleitung; davor steht die Titelseite
    teile['titel'] = vor[:i]
    teile['gebrauch'] = gestaltung.kapitelbild(vor[i + 1:], 'gebrauch')
    teile['toc'] = (SEITENUMBRUCH + '\n::: {custom-style="TOC Heading"}\nInhaltsverzeichnis\n:::\n\n'
                    + f'{TOC_PLATZHALTER}\n')
    # Situationsregister ist der erste Teil des Anhangs (Plan 6.1 und 12.2): H1 wird H2
    teile['anhang_titel'] = gestaltung.kapitelbild('# Anhang\n', 'anhang')
    teile['register'] = verschiebe_ueberschriften(lies('Situationsregister.md'), 1)
    teile['landkarte'] = (f'{MARKE_HOCH}\n\n' + gestaltung.kapitelbild('\n'.join(
        namen.tabelle_ohne_nr(lies('Methodenlandkarte.md').replace('\n---\n', '\n').split('\n'))), 'landkarte') + f'\n{MARKE_QUER}\n')
    teile['grundlagen'], abschnitt = teil_grundlagen()
    teile['grundlagen'] = gestaltung.kapitelbild(gestaltung.skizzen(teile['grundlagen']), 'grundlagen')
    teile['karten_kopf'] = gestaltung.kapitelbild('# Teil C: Methodenkarten\n\n'
                            'Dieser Teil enthält die Methodenkarten, geordnet nach elf Kapiteln. '
                            'Jede Karte hat ein Kurzprofil und die Abschnitte «Worum geht es?» bis '
                            '«Beispiel». Der Kasten «Beispiel FaBe» zeigt eine Umsetzung in der Ausbildung '
                            'Fachfrau/Fachmann Betreuung.\n', 'karten')
    teile['karten'] = '\n'.join(teil_kapitel(d) for d in kapitel_dateien())
    anhang = [methodenliste(), '']
    if os.path.exists(os.path.join(PRAXIS, 'Anhang-Register.md')):
        reg = lies('Anhang-Register.md')
        ebene = len(re.match(r'(?m)^(#+) ', reg).group(1))
        anhang += [verschiebe_ueberschriften(reg, 2 - ebene), '']  # Register wird H2 unter «Anhang»
    gl = lies('_glossar-T0.md')
    if not re.search(r'EA\s*=\s*Einzelarbeit', gl):
        gl = LEGENDE + '\n\n' + gl
    anhang += ['## Glossar', '', gl, '']
    teile['anhang_kopf'] = '\n'.join(anhang)
    teile['literatur'] = lies('Anhang-Literatur.md')
    for k in ('register', 'landkarte', 'grundlagen', 'karten'):
        teile[k] = gestaltung.absetzen(teile[k])
    for k in teile:
        teile[k] = liste_absetzen(maskiere_gender(teile[k]))
    ids = set()
    for k in ('grundlagen', 'karten', 'landkarte'):
        teile[k], i = anker_karten(teile[k])
        ids |= i
    for k in teile:
        if k not in ('toc',):
            teile[k] = verlinke(teile[k], ids, seiten=(k == 'register'))
    teile['_ids'] = ids
    return teile, abschnitt


REIHENFOLGE = ['titel', 'toc', 'gebrauch', 'landkarte', 'grundlagen', 'karten_kopf', 'karten',
               'anhang_titel', 'register', 'anhang_kopf', 'literatur']

# --------------------------------------------------------------------------- Vorlage + Filter

LUA = r'''
-- Spaltenbreiten nach Inhalt, Tabellenschrift
local function laenge(s) return utf8.len(s) or #s end
function Table(tbl)
  local n = #tbl.colspecs
  local summe, langst, zeilen = {}, {}, 0
  for j = 1, n do summe[j] = 0; langst[j] = 0 end
  local function zeile(r)
    zeilen = zeilen + 1
    for j, c in ipairs(r.cells) do
      local t = pandoc.utils.stringify(c.contents)
      summe[j] = (summe[j] or 0) + laenge(t)
      for w in t:gmatch('%S+') do
        if laenge(w) > (langst[j] or 0) then langst[j] = laenge(w) end
      end
    end
  end
  for _, r in ipairs(tbl.head.rows) do zeile(r) end
  for _, b in ipairs(tbl.bodies) do for _, r in ipairs(b.body) do zeile(r) end end
  local w, tot = {}, 0
  for j = 1, n do
    local avg = (summe[j] or 0) / math.max(zeilen, 1)
    w[j] = math.max(langst[j] * 1.1 + 2, math.min(avg, 45) + 2, 4)
    tot = tot + w[j]
  end
  for j = 1, n do tbl.colspecs[j][2] = w[j] / tot end
  local stil = (n >= 7) and 'Tabellentext klein' or 'Tabellentext'
  local function zelle(r)
    for _, c in ipairs(r.cells) do
      local neu = {}
      for _, b in ipairs(c.contents) do
        if b.t == 'Plain' then b = pandoc.Para(b.content) end
        if b.t == 'Para' then
          b = pandoc.Div({b}, pandoc.Attr('', {}, {{'custom-style', stil}}))
        end
        neu[#neu + 1] = b
      end
      c.contents = neu
    end
  end
  for _, r in ipairs(tbl.head.rows) do zelle(r) end
  for _, b in ipairs(tbl.bodies) do for _, r in ipairs(b.body) do zelle(r) end end
  return tbl
end
'''


def erzeuge_referenz(pfad):
    """Referenz-Dokument: A4, Calibri 11 pt, Tabellen mit Rahmen, Seitenzahl im Fuss."""
    from docx import Document
    from docx.enum.style import WD_STYLE_TYPE
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.oxml import OxmlElement, parse_xml
    from docx.oxml.ns import nsdecls, qn
    from docx.shared import Cm, Pt, RGBColor

    with open(pfad, 'wb') as f:
        subprocess.run(['pandoc', '--print-default-data-file', 'reference.docx'], check=True, stdout=f)
    doc = Document(pfad)

    class Stile:
        """Zugriff auf Formatvorlagen unabhängig von Gross-/Kleinschreibung."""
        def __init__(self, s):
            self.s = s

        def _suche(self, name):
            for x in self.s:
                if x.name.lower() == name.lower() or x.style_id.lower() == name.replace(' ', '').lower():
                    return x
            raise KeyError(name)

        def __getitem__(self, name):
            return self._suche(name)

        def add_style(self, *a):
            return self.s.add_style(*a)
    st = Stile(doc.styles)
    BLAU = RGBColor(0x1F, 0x38, 0x64)
    GRAU = RGBColor(0x40, 0x40, 0x40)

    def schrift(stil, gr=None, fett=None, kursiv=None, farbe=None, name='Calibri'):
        f = stil.font
        f.name = name
        rpr = stil.element.get_or_add_rPr()
        rf = rpr.find(qn('w:rFonts'))
        if rf is None:
            rf = OxmlElement('w:rFonts')
            rpr.insert(0, rf)
        for a in ('w:ascii', 'w:hAnsi', 'w:cs', 'w:eastAsia'):
            rf.set(qn(a), name)
        for a in ('w:asciiTheme', 'w:hAnsiTheme', 'w:cstheme', 'w:eastAsiaTheme'):
            if rf.get(qn(a)) is not None:
                del rf.attrib[qn(a)]
        if gr:
            f.size = Pt(gr)
        if fett is not None:
            f.bold = fett
        if kursiv is not None:
            f.italic = kursiv
        if farbe is not None:
            f.color.rgb = farbe

    def hole(name, basis='Normal'):
        try:
            return st[name]
        except KeyError:
            s = st.add_style(name, WD_STYLE_TYPE.PARAGRAPH)
            s.base_style = st[basis]
            return s

    def abstand(s, vor=None, nach=None, zeile=None):
        pf = s.paragraph_format
        if vor is not None:
            pf.space_before = Pt(vor)
        if nach is not None:
            pf.space_after = Pt(nach)
        if zeile is not None:
            pf.line_spacing = zeile

    schrift(st['Normal'], 10.5)
    abstand(st['Normal'], zeile=1.05)
    for n in ('Body Text', 'First Paragraph', 'Compact'):
        s = hole(n)
        schrift(s, 10.5)
        abstand(s, 0, 1 if n == 'Compact' else 4, 1.05)
    for n, gr, vor, nach in (('Heading 1', 20, 0, 10), ('Heading 2', 14, 10, 3),
                              ('Heading 3', 11.5, 7, 2), ('Heading 4', 10.5, 5, 1)):
        s = st[n]
        schrift(s, gr, fett=True, kursiv=False, farbe=BLAU)
        abstand(s, vor, nach)
        s.paragraph_format.keep_with_next = True
    st['Heading 1'].paragraph_format.page_break_before = True
    s = st['Title']
    schrift(s, 34, fett=True, farbe=BLAU)
    s.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
    abstand(s, 150, 14)
    s = st['Subtitle']
    schrift(s, 16, kursiv=False, farbe=GRAU)
    s.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
    abstand(s, 0, 60)
    s = hole('Titelvermerk')
    schrift(s, 13, farbe=GRAU)
    abstand(s, 0, 4)
    s = hole('TOC Heading')
    schrift(s, 22, fett=True, farbe=BLAU)
    abstand(s, 0, 12)
    s.paragraph_format.keep_with_next = True
    for n, links, fett in (('TOC 1', 0, True), ('TOC 2', 0.6, False)):
        s = hole(n)
        schrift(s, 10.5, fett=fett)
        s.paragraph_format.left_indent = Cm(links)
        abstand(s, 5 if fett else 0, 1, 1.0)
        s.element.get_or_add_pPr().append(parse_xml(
            f'<w:tabs {nsdecls("w")}><w:tab w:val="right" w:leader="dot" w:pos="9630"/></w:tabs>'))
    s = hole('Tabellentext')
    schrift(s, 9)
    abstand(s, 0.5, 0.5, 1.0)
    s = hole('Tabellentext klein')
    schrift(s, 8)
    abstand(s, 0.5, 0.5, 1.0)
    s = hole('Fundstelle', basis='Body Text')
    schrift(s, 9, kursiv=False, farbe=RGBColor(0x55, 0x55, 0x55))
    abstand(s, 1, 4)
    # Kasten: umrahmt und schattiert (zusammenhängende Absätze bilden einen Rahmen)
    rand = ''.join(f'<w:{k} w:val="single" w:sz="8" w:space="6" w:color="1F3864"/>'
                   for k in ('top', 'left', 'bottom', 'right'))
    st.s.element.append(parse_xml(
        f'<w:style {nsdecls("w")} w:type="paragraph" w:customStyle="1" w:styleId="Kasten">'
        '<w:name w:val="Kasten"/><w:basedOn w:val="BodyText"/><w:qFormat/>'
        f'<w:pPr><w:keepLines/><w:pBdr>{rand}</w:pBdr><w:shd w:val="clear" w:color="auto" w:fill="EEF3FA"/>'
        '<w:spacing w:before="60" w:after="60"/><w:ind w:left="227" w:right="227"/></w:pPr>'
        '<w:rPr><w:sz w:val="20"/></w:rPr></w:style>'))
    s = hole('Literatur', basis='Body Text')
    schrift(s, 10)
    s.paragraph_format.left_indent = Cm(0.8)
    s.paragraph_format.first_line_indent = Cm(-0.8)
    abstand(s, 0, 3)
    try:  # Zeichenvorlage «Hyperlink»: dunkelblau ohne Unterstreichung (viele Links in Tabellen)
        hl = st['Hyperlink']
        hl.font.color.rgb = RGBColor(0x1F, 0x4E, 0x9E)
        hl.font.underline = False
    except KeyError:
        pass
    gestaltung.tabellenstil(st['Table'])
    gestaltung.stile(st, hole, schrift, abstand)
    # Seite: A4, Fusszeile mit Seitenzahl, Kopfzeile (beide nicht auf der Titelseite)
    sec = doc.sections[0]
    sec.page_width, sec.page_height = Cm(21), Cm(29.7)
    sec.left_margin = Cm(gestaltung.RAND_LINKS_CM)
    sec.right_margin = Cm(gestaltung.RAND_RECHTS_CM)
    sec.top_margin, sec.bottom_margin = Cm(2.2), Cm(2.4)
    sec.different_first_page_header_footer = True
    p = sec.footer.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run()
    for typ, text in (('begin', None), (None, ' PAGE '), ('end', None)):
        if typ:
            e = OxmlElement('w:fldChar')
            e.set(qn('w:fldCharType'), typ)
        else:
            e = OxmlElement('w:instrText')
            e.set(qn('xml:space'), 'preserve')
            e.text = text
        r._r.append(e)
    r.font.size = Pt(9)
    hp = sec.header.paragraphs[0]
    hp.text = 'Unterrichtsmethoden in der Praxis – Methodenhandbuch'
    hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    for run in hp.runs:
        run.font.size = Pt(8.5)
        run.font.color.rgb = RGBColor(0x70, 0x70, 0x70)
    doc.save(pfad)

# --------------------------------------------------------------------------- Nachbearbeitung


def xml_esc(t):
    return t.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def nachbearbeite_docx(pfad):
    """Füllt das Inhaltsverzeichnis-Feld mit anklickbaren Einträgen (H1, H2) und
    lässt Word beim Öffnen die Seitenzahlen aktualisieren."""
    with zipfile.ZipFile(pfad) as z:
        inhalte = {n: z.read(n) for n in z.namelist()}
    doc = inhalte['word/document.xml'].decode('utf-8')
    eintraege = []
    for m in re.finditer(r'<w:p><w:pPr><w:pStyle w:val="Heading([12])" ?/>.*?</w:p>', doc, flags=re.S):
        absatz = m.group(0)
        davor = doc[max(0, m.start() - 400):m.start()]
        davor = davor[davor.rfind('</w:p>') + 1:]
        b = re.findall(r'<w:bookmarkStart[^>]*w:name="([^"]+)"', davor + absatz)
        text = ''.join(re.findall(r'<w:t[^>]*>([^<]*)</w:t>', absatz))
        if b and text.strip():
            eintraege.append((int(m.group(1)), b[-1], text))
    teile, n = [], len(eintraege)
    for i, (ebene, anker, text) in enumerate(eintraege):
        pre = ''
        if i == 0:
            pre = ('<w:r><w:fldChar w:fldCharType="begin"/></w:r>'
                   '<w:r><w:instrText xml:space="preserve"> TOC \\o "1-2" \\h \\z \\u </w:instrText></w:r>'
                   '<w:r><w:fldChar w:fldCharType="separate"/></w:r>')
        post = '<w:r><w:fldChar w:fldCharType="end"/></w:r>' if i == n - 1 else ''
        teile.append(
            f'<w:p><w:pPr><w:pStyle w:val="TOC{ebene}"/></w:pPr>{pre}'
            f'<w:hyperlink w:anchor="{anker}" w:history="1"><w:r><w:t xml:space="preserve">{xml_esc(text)}</w:t></w:r>'
            f'</w:hyperlink>{post}</w:p>')
    ersatz = ''.join(teile)
    muster = re.compile(rf'<w:p>(?:(?!</w:p>).)*?{TOC_PLATZHALTER}.*?</w:p>', flags=re.S)
    if not muster.search(doc):
        raise SystemExit('Platzhalter für das Inhaltsverzeichnis nicht gefunden.')
    doc = muster.sub(lambda m: ersatz, doc, count=1)
    # Anker direkt hinter einer Tabelle gehen in LibreOffice verloren: kleinen Leerabsatz setzen
    doc = re.sub(r'</w:tbl>(\s*<w:bookmarkStart)',
                 r'</w:tbl><w:p><w:pPr><w:spacing w:before="0" w:after="0" w:line="40" w:lineRule="exact"/></w:pPr></w:p>\1', doc)
    # Teil A (Methodenlandkarte) im Querformat: Abschnittswechsel statt Marker
    m = list(re.finditer(r'<w:sectPr[ >].*?</w:sectPr>', doc, flags=re.S))[-1]
    hoch = m.group(0)
    quer = re.sub(r'<w:titlePg ?/>', '', hoch)
    quer = re.sub(r'<w:pgSz[^>]*/>', '<w:pgSz w:w="16838" w:h="11906" w:orient="landscape"/>', quer)
    quer = re.sub(r'w:right="\d+"', 'w:right="1020"', quer)
    ende = re.sub(r'<w:titlePg ?/>', '', hoch)
    doc = doc[:m.start()] + ende + doc[m.end():]
    for marke, sect in ((MARKE_HOCH, hoch), (MARKE_QUER, quer)):
        muster = re.compile(rf'<w:p>(?:(?!</w:p>).)*?{marke}.*?</w:p>', flags=re.S)
        if not muster.search(doc):
            raise SystemExit(f'Marke {marke} nicht gefunden.')
        doc = muster.sub(lambda mm: f'<w:p><w:pPr>{sect}</w:pPr></w:p>', doc, count=1)
    inhalte['word/document.xml'] = doc.encode('utf-8')
    sett = inhalte['word/settings.xml'].decode('utf-8')
    if 'w:updateFields' not in sett:
        sett = re.sub(r'(<w:settings[^>]*>)', r'\1<w:updateFields w:val="true"/>', sett, count=1)
    inhalte['word/settings.xml'] = sett.encode('utf-8')
    tmp = pfad + '.tmp'
    with zipfile.ZipFile(tmp, 'w', zipfile.ZIP_DEFLATED) as z:
        for name, data in inhalte.items():
            z.writestr(name, data)
    os.replace(tmp, pfad)
    return n


def erzeuge_pdf(docx, pdf, arbeit):
    """PDF über LibreOffice (UNO): Verzeichnis aktualisieren, dann exportieren."""
    profil = os.path.join(arbeit, 'lo-profil')
    port = 2002 + os.getpid() % 500
    lo = subprocess.Popen(
        ['soffice', '--headless', '--invisible', '--norestore', f'-env:UserInstallation=file://{profil}',
         f'--accept=socket,host=localhost,port={port};urp;'],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        import uno
        from com.sun.star.beans import PropertyValue
        lokal = uno.getComponentContext()
        resolver = lokal.ServiceManager.createInstanceWithContext('com.sun.star.bridge.UnoUrlResolver', lokal)
        ctx = None
        for _ in range(90):
            try:
                ctx = resolver.resolve(f'uno:socket,host=localhost,port={port};urp;StarOffice.ComponentContext')
                break
            except Exception:
                time.sleep(1)
        if ctx is None:
            raise RuntimeError('LibreOffice nicht erreichbar')
        desktop = ctx.ServiceManager.createInstanceWithContext('com.sun.star.frame.Desktop', ctx)

        def pv(n, v):
            p = PropertyValue()
            p.Name, p.Value = n, v
            return p
        d = desktop.loadComponentFromURL(uno.systemPathToFileUrl(docx), '_blank', 0, (pv('Hidden', True),))
        for _ in range(3):  # mehrfach: Seitenzahlen verschieben sich durch Verzeichnis und Seitenverweise
            d.getTextFields().refresh()
            indizes = d.getDocumentIndexes()
            for i in range(indizes.getCount()):
                gestaltung.ohne_fuellpunkte(indizes.getByIndex(i))
                indizes.getByIndex(i).update()
        d.getTextFields().refresh()
        seiten = {}
        enum = d.getTextFields().createEnumeration()
        while enum.hasMoreElements():
            f = enum.nextElement()
            if f.supportsService('com.sun.star.text.textfield.GetReference'):
                seiten[f.SourceName.lower()] = f.getPresentation(False)
                if os.environ.get('PRAXIS_DEBUG') and not f.getPresentation(False).isdigit():
                    print('REF?', f.SourceName, repr(f.getPresentation(False)), f.ReferenceFieldPart, f.ReferenceFieldSource)
        d.storeToURL(uno.systemPathToFileUrl(pdf), (pv('FilterName', 'writer_pdf_Export'),))
        d.close(True)
        try:
            desktop.terminate()
        except Exception:
            pass
        return seiten
    finally:
        try:
            lo.wait(timeout=30)
        except Exception:
            lo.kill()


def trage_seiten_ein(pfad, seiten):
    """Schreibt die von LibreOffice berechneten Seitenzahlen als Zwischenwerte in die
    PAGEREF-Felder der docx (Word aktualisiert sie beim Öffnen ohnehin)."""
    with zipfile.ZipFile(pfad) as z:
        inhalte = {n: z.read(n) for n in z.namelist()}
    doc = inhalte['word/document.xml'].decode('utf-8')
    n = 0

    def f(m):
        nonlocal n
        s = seiten.get(m.group(1).lower())
        if not s or not s.isdigit():
            return m.group(0)
        n += 1
        return m.group(0).replace('<w:t>–</w:t>', f'<w:t>{s}</w:t>')
    doc = re.sub(r'PAGEREF ([\w-]+) \\h .*?<w:fldChar w:fldCharType="end" ?/>', f, doc, flags=re.S)
    inhalte['word/document.xml'] = doc.encode('utf-8')
    tmp = pfad + '.tmp'
    with zipfile.ZipFile(tmp, 'w', zipfile.ZIP_DEFLATED) as z:
        for name, data in inhalte.items():
            z.writestr(name, data)
    os.replace(tmp, pfad)
    return n


def pandoc_plain(md_text):
    p = subprocess.run(['pandoc', '-f', 'markdown+hard_line_breaks-implicit_figures', '-t', 'plain', '--wrap=none'],
                       input=md_text, capture_output=True, text=True, check=True)
    return p.stdout


def seiten(pdf):
    out = subprocess.run(['pdfinfo', pdf], capture_output=True, text=True, check=True).stdout
    return int(re.search(r'Pages:\s+(\d+)', out).group(1))


def finde_seite(pdf, anfang):
    """Erste Seite, deren erste Textzeile (ohne Kopfzeile) mit «anfang» beginnt
    und keine Verzeichniszeile ist."""
    for s in range(1, seiten(pdf) + 1):
        t = subprocess.run(['pdftotext', '-f', str(s), '-l', str(s), '-layout', pdf, '-'],
                           capture_output=True, text=True).stdout
        zeilen = [z.strip() for z in t.splitlines()
                  if z.strip() and not z.strip().endswith('Methodenhandbuch')]
        if zeilen and zeilen[0].startswith(anfang) and not re.search(r'\.{4,}|\s\d+$', zeilen[0]):
            return s
    return None

# --------------------------------------------------------------------------- Hauptprogramm


def main():
    ap = argparse.ArgumentParser(description='Baut die Praxisfassung (Word, optional PDF).')
    ap.add_argument('--pdf', action='store_true', help='zusätzlich PDF erzeugen')
    ap.add_argument('--md', action='store_true', help='zusammengesetzte Markdown-Datei ablegen')
    ap.add_argument('--keep', action='store_true', help='Arbeitsordner behalten')
    args = ap.parse_args()

    for tool in ('pandoc',) + (('soffice', 'pdfinfo', 'pdftotext') if args.pdf else ()):
        if not shutil.which(tool):
            sys.exit(f'{tool} nicht gefunden')

    ohne_voll, n_lit = baue_literatur()
    teile, abschnitt_kasten = setze_zusammen()
    md = '\n\n'.join(teile[k].rstrip('\n') for k in REIHENFOLGE) + '\n'
    n_ids = len(teile['_ids'])

    arbeit = tempfile.mkdtemp(prefix='praxis-build-')
    try:
        ref = os.path.join(arbeit, 'referenz.docx')
        erzeuge_referenz(ref)
        lua = os.path.join(arbeit, 'filter.lua')
        schreibe(lua, LUA)
        quelle = os.path.join(arbeit, 'buch.md')
        schreibe(quelle, md)
        if args.md:
            schreibe(AUSGABE + '.md', md)
        docx = AUSGABE + '.docx'
        subprocess.run(['pandoc', quelle, '-f', 'markdown+hard_line_breaks-implicit_figures', '-t', 'docx',
                        '--reference-doc', ref, '--lua-filter', lua, '--wrap=none',
                        '--metadata', 'lang=de-CH', '--resource-path', PRAXIS, '-o', docx], check=True)
        n_toc = nachbearbeite_docx(docx)
        gestaltung.gestalte_docx(docx)
        pdf = None
        if args.pdf:
            pdf = AUSGABE + '.pdf'
            seiten_map = erzeuge_pdf(docx, pdf, arbeit)
            n_ref = trage_seiten_ein(docx, seiten_map)
        plain = subprocess.run(['pandoc', docx, '-t', 'plain', '--wrap=none'],
                               capture_output=True, text=True, check=True).stdout
        w_gesamt = len(plain.split())
        w_b = len(pandoc_plain(teile['grundlagen']).split())
        print(f'Ausgabe: {docx}')
        print(f'Inhaltsverzeichnis: {n_toc} Einträge (Teile, Kapitel, Karten, Abschnitte)')
        print(f'Effektstärken-Kasten eingefügt in: {abschnitt_kasten}')
        print(f'Literatur: {n_lit} Einträge, davon ohne Vollangabe: {len(ohne_voll)}')
        for e in ohne_voll:
            print(f'   ohne Vollangabe: {e}')
        n_links = len(re.findall(r'<w:hyperlink w:anchor', zipfile.ZipFile(docx).read('word/document.xml').decode('utf-8')))
        print(f'Anker für Karten/B-Abschnitte: {n_ids}; interne Links in der docx: {n_links}')
        print(f'Wörter gesamt: {w_gesamt}; ohne Teil B: {w_gesamt - w_b} (Teil B: {w_b})')
        if pdf:
            n = seiten(pdf)
            sb = finde_seite(pdf, 'Teil B: Grundlagen der Methodenwahl')
            sc = finde_seite(pdf, 'Teil C: Methodenkarten')
            print(f'PDF: {pdf}')
            print(f'Seiten gesamt: {n}')
            import pypdf
            r = pypdf.PdfReader(pdf)
            n_pl = sum(1 for pg in r.pages for an in (pg.get('/Annots') or []) if an.get_object().get('/Subtype') == '/Link')
            print(f'Klickbare Links im PDF: {n_pl}; Seitenzahlen im Situationsregister eingetragen: {n_ref}')
            if sb and sc:
                print(f'Teil B: Seiten {sb}–{sc - 1} ({sc - sb} Seiten); Seiten ohne Teil B: {n - (sc - sb)}')
            else:
                print(f'Teil-B-Grenzen nicht erkannt (B: {sb}, C: {sc})')
    finally:
        if args.keep:
            print(f'Arbeitsordner: {arbeit}')
        else:
            shutil.rmtree(arbeit, ignore_errors=True)


if __name__ == '__main__':
    main()

"""Methodennamen statt Nummern: Die Quelldateien verwenden «T5-09» als Schlüssel,
im Buch steht überall der Name der Methode, verlinkt mit ihrer Karte.

    lade(texte)            liest alle Kartenüberschriften ein
    ueberschrift(zeile)    «## T5-09 Gruppenpuzzle» -> «## Gruppenpuzzle {#t5-09}»
    ohne_nummern(zeile)    Fliesstext, Listen und Tabellenzellen
"""
import re

KAPITEL = {
    1: 'Mikromethodik', 2: 'Einstiegsmethoden', 3: 'Erarbeitung, Ergebnissicherung, Üben',
    4: 'Vortrags- und Gesprächsformen', 5: 'Arbeitsblätter und kooperatives Lernen',
    6: 'Spielformen und Komplexmethoden', 7: 'Feedback- und Reflexionsverfahren', 8: 'Plenumsunterricht',
    9: 'Gruppenunterricht und hybrider Sozialformen-Mix', 10: 'Tandemarbeit und Einzelarbeit', 11: 'Makromethodik'}
# kürzere Namen für den Fliesstext
KURZ = {
    'T1-04': 'Lehrerfrage', 'T1-07': 'Kommunikationshygiene', 'T1-08': 'Analyserahmen zu Unterrichtsstörungen',
    'T1-24': 'Zum Staunen bringen', 'T1-25': 'Technikbündel', 'T1-28': 'Sprechsteinrunde (Beteiligungsritual)', 'T1-29': 'Redekette',
    'T1-39': 'Nachsorge', 'T1-40': 'Prävention', 'T1-43': 'Konfliktregulierung verschieben',
    'T2-03': 'Meinungslinie', 'T2-17': 'Sprechsteinrunde (Einstieg)', 'T3-15': 'Kritische Freunde', 'T3-24': 'Übungsziele', 'T3-25': 'Übungstechniken',
    'T3-26': 'Ratschläge zum Üben', 'T7-01': 'Grundverfahren des Schülerfeedbacks', 'T7-12': 'Stärken-Schwächen-Analyse',
    'T8-03': 'Umgangsformen', 'T8-09': 'Lerngerüste für das Plenum', 'T9-03': 'Themendifferenzierter Gruppenunterricht',
    'T10-03': 'Einzelarbeit im Fernunterricht', 'T10-04': 'Lerntheke', 'T10-13': 'Helfersystem (Kurzkarte)', 'T11-01': 'Drei-Säulen-Modell',
    'T11-41': 'Kritische Freunde (Schulebene)', 'T11-42': 'Zukunftswerkstatt (Schulebene)'}
DOPPELT = ('T10-13', 'T11-41', 'T11-42')      # gleicher Name steht schon auf einer anderen Karte
REF = r'T(?:\d{1,2})-\d{2}\b(?!-)'
NAME = {}
GESEHEN = []      # Fälle, die ein Mensch lesen sollte


def lade(texte):
    NAME.clear()
    for t in texte:
        for m in re.finditer(r'(?m)^#{2,3} (T\d+-\d{2}) (.+?)\s*$', t):
            NAME[m.group(1)] = m.group(2)


def kurz(k):
    return KURZ.get(k, NAME[k])


def link(k, text=None):
    return f'[{text or kurz(k)}](#{k.lower()})'


def kap(n, text=None):
    return f'[{text or KAPITEL[n]}](#kap-t{n})'


def ueberschrift(z):
    m = re.match(r'(#+) (T\d+-\d{2}) (.+?)\s*$', z)
    if m:
        return f'{m.group(1)} {KURZ[m.group(2)] if m.group(2) in DOPPELT else m.group(3)} {{#{m.group(2).lower()}}}'
    m = re.match(r'# T(\d+) (.+?)\s*$', z)
    if m:
        return f'# {m.group(2)} {{#kap-t{m.group(1)}}}'
    return re.sub(r'^(#+) T\d+ – ', r'\1 ', z)


def _gleich(a, b):
    a, b = (x.lower().strip('«»*()').replace('ö', 'o').replace('ä', 'a').replace('ü', 'u') for x in (a, b))
    n = min(len(a), len(b), 7)
    return n >= 4 and a[:n] == b[:n]


def _name_folgt(rest, k):
    """Steht hinter der Nummer schon der Name? Rückgabe: Länge des Namens in rest."""
    if not rest.startswith(' '):
        return 0
    m = re.match(r' («?[\wÄÖÜäöü][\w\-.]*)', rest)
    if not m or not m.group(1).strip('«')[0].isupper():
        return 0
    ganz = NAME[k]
    for kand in sorted({ganz, ganz.split(':')[0], re.sub(r' \(.*', '', ganz), re.sub(r' – .*', '', ganz),
                        re.sub(r' oder .*', '', ganz), kurz(k)}, key=len, reverse=True):
        if rest[1:].startswith(kand):
            return 1 + len(kand)
    if any(_gleich(m.group(1), w) for w in re.split(r'[\s/:]+', ganz + ' ' + kurz(k)) if len(w) > 3):
        n = 1 + len(m.group(1).rstrip('.'))
        while True:      # weitere Wörter des Namens mitnehmen
            w = re.match(r' ([\w\-]+)', rest[n:])
            if w and any(w.group(1).lower() == x.lower() for x in re.split(r'[\s/:,()]+', ganz)):
                n += w.end()
            else:
                return n
    GESEHEN.append(('Name folgt nicht', k, rest[:50]))
    return 0


def _name_davor(davor, k):
    """Endet der Text davor mit dem Namen (auch gebeugt oder als Wortteil)? Rückgabe: Startstelle."""
    ganz = NAME[k]
    for kand in sorted({ganz, ganz.split(':')[0], re.sub(r' \(.*', '', ganz), re.sub(r' – .*', '', ganz), kurz(k)},
                       key=len, reverse=True):
        m = re.search(r'(?<![\w-])' + re.escape(kand) + r'[\wäöü]{0,3}$', davor, re.I)
        if m:
            return m.start()
    m = re.search(r'(?<![\w-])[\wÄÖÜäöü][\w\-]+$', davor)
    w = [x for x in re.split(r'[\s/:,()]+', ganz) if len(x) > 5 and x[0].isupper()]
    if m and len(w) == 1 and _gleich(m.group(0), w[0]) and len(m.group(0)) >= len(w[0]) - 3:
        return m.start()
    return None


def ohne_nummern(z):
    z = re.sub(r'\((' + REF + r')\)', r'(→ \1)', z)
    # Kapitelangaben
    z = re.sub(r' \((Kurzkarten? )?T\d+\)', lambda m: ' (Kurzkarten)' if m.group(1) else '', z)
    # Wort (→ T5-09): das Wort selbst wird der Verweis
    aus, i = '', 0
    for m in re.finditer(r'(\*{0,2}) ?\((?:→ |Karte )(' + REF + r')\)', z):
        davor = aus + z[i:m.start()]
        s = _name_davor(davor, m.group(2)) if '](#' not in davor[-6:] else None
        if s is None:
            aus = davor + z[m.start():m.end()]
        else:
            aus = davor[:s] + link(m.group(2), davor[s:]) + m.group(1)
        i = m.end()
    z = aus + z[i:]
    # «Lerntheke: → T10-04» -> Name selbst als Verweis
    m = re.match(r'(.*?):? → (' + REF + r')(?! [A-ZÄÖÜ])(.*)$', z)
    if m and '](#' not in m.group(1)[-3:]:
        s = _name_davor(m.group(1), m.group(2))
        if s is not None:
            z = m.group(1)[:s] + link(m.group(2), m.group(1)[s:]) + m.group(3)
    # Bereiche
    z = re.sub(r'(' + REF + r') bis (?:→ )?(' + REF + r')(?! [A-ZÄÖÜ])',
               lambda m: f'«{link(m.group(1))}» bis «{link(m.group(2))}»', z)
    z = re.sub(REF + r' bis ' + REF + r' (?=[A-ZÄÖÜ])', lambda m: '\x00' + m.group(0).split()[0] + '\x01', z)
    z = re.sub(r'\x00(' + REF + r')\x01([\w\-]+)', lambda m: link(m.group(1), m.group(2)), z)
    # übrige Nummern
    aus, i = '', 0
    for m in re.finditer(r'(?<![#\w-])' + REF, z):
        if m.start() < i:
            continue
        k = m.group(0)
        aus += z[i:m.start()]
        n = _name_folgt(z[m.end():], k)
        if n:
            aus += link(k, z[m.end() + 1:m.end() + n])
        else:
            pfeil = re.search(r'(→|→ [^|()]*,|\| ?|, |\+ |· )\s*$', aus)
            aus += link(k) if pfeil else '«' + link(k) + '»'
            if not pfeil:
                GESEHEN.append(('Prosa', k, aus[-70:] + ' || ' + z[m.end():m.end() + 40]))
        i = m.end() + n
    z = aus + z[i:]
    z = re.sub(r'\bKarten? (?=\[)', '', z) if z.startswith('|') else z
    # Kapitel
    def k2(m):
        n = int(m.group(1))
        rest = z[m.end():]
        return kap(n)
    z = re.sub(r'\bT(\d{1,2}) (?=(?:Mikrom|Einstieg|Erarb|Vortr|Arbeitsb|Spielf|Feedb|Plenum|Gruppenu|Tandem|Makro))', '', z)
    return re.sub(r'(?<![#\w-])T(\d{1,2})\b(?!-\d)', k2, z)


def tabelle_ohne_nr(zeilen):
    """Spalte «Nr.» entfernen; die Methode selbst wird zum Verweis."""
    aus, drin = [], False
    for z in zeilen:
        if z.startswith('| Nr. | Methode'):
            drin = True
            aus.append('| ' + z.split('|', 2)[2].strip())
            continue
        if drin and z.startswith('|'):
            teile = z.split('|', 3)
            nr = teile[1].strip()
            if re.fullmatch(REF, nr):
                name = re.sub(r'\*\*', '', teile[2].strip())
                aus.append(f'| {link(nr, name)} |{teile[3]}')
            else:
                aus.append('|' + z.split('|', 2)[2])
            continue
        drin = False
        aus.append(z)
    return aus

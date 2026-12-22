#!/usr/bin/env python3
"""Prüfskript für die Praxisfassung des Methodenhandbuchs (Tests T1–T11 des Abarbeitungsplans, Abschnitt 8).

Aufruf:
    python3 pruefe_praxis.py <praxis.md> --arbeit <karten/Tn-….md> [--buch <pdf>] [--json out.json]

Weitere Optionen:
    --tests T1,T9,T11     nur diese Tests ausführen (Standard: alle)
    --buchtext <datei>    Cache für den extrahierten Buchtext (Standard: Scratch-Ordner, siehe BUCHTEXT_CACHE)
    --ngramm 8            Länge der Wortfolgen für T11
    --karte T5-09         nur diese Karte(n) prüfen (mehrfach möglich)
    -v                    ausführlich (ausgeschlossene Zahlen bei T9, alle Detailtreffer)

Praxiskarten: «## T5-09 Gruppenpuzzle», Arbeitskarten: «### Karte T5-09: Gruppenpuzzle».
Beide Schreibweisen werden in jeder Datei erkannt. Daher kann die Arbeitsdatei auch als
«Praxisdatei» angegeben werden (Selbsttest für T9: muss 0 fehlende Zahlen ergeben).

Definitionen (Interne Muster, Quellenklammern K5, Satzlänge K9) stammen aus messung.py und werden
von dort importiert bzw. gespiegelt. messung.py selbst wird nicht verändert.
"""
import argparse
import json
import os
import re
import statistics as st
import subprocess
import sys
import unicodedata

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HIER)
try:
    from messung import INTERNE_MUSTER  # T1: gleiche Muster wie «Interne Vermerke» in messung.py
except Exception:  # pragma: no cover - Rückfall, falls Import nicht möglich
    INTERNE_MUSTER = {
        'PDF-Hinweise': r'PDF', 'Repository / GitHub': r'Repository|github|davidbasic',
        'Commit-Nummern': r'\bCommit\b', 'Branch «main»': r'\bmain\b', 'Dateipfade (.md)': r'\.md\b',
        'Inventardateien': r'Inventar|block\d', 'Kürzel Q3 / N7': r'\bQ3\b|\bN7\b',
        'Etappe (Projekt)': r'Etappe M\d|Etappe \d', 'Gemini / Gegenprüfung': r'Gemini|Gegenprüfung|Prüfbericht',
        'Qualitätscheck': r'Qualitätscheck', 'Abgedeckt-Vermerke': r'^Abgedeckt:',
        'Lektorats-/Prüfvermerke': r'Zusätzlich gelesen|Nicht übernommen|Abgleich mit dem gedruckten Buch',
        'Platzhalter-Hinweise': r'Platzhalter', 'Skript-Hinweise': r'per Skript|Prüfung erfolgte per'}

BUCHTEXT_CACHE = '/tmp/claude-0/s/549134056696/scratchpad/buch.txt'

# ---------------------------------------------------------------- Vorlage (Plan 6.2)
VORLAGE = ["Worum geht es?", "Wann passt es?", "So geht's", "Material und Vorbereitung", "Darauf achten",
           "Varianten und Kombinationen", "Was die Forschung sagt", "Beispiel"]
PFLICHT = ["Worum geht es?", "Wann passt es?", "So geht's", "Darauf achten"]
FORSCHUNG = "Was die Forschung sagt"
FUNDSTELLE_RE = re.compile(r'^Fundstelle: Meyer/Junghans, \*Unterrichtsmethoden II\*, Abschnitt \d+(?:\.\d+)+, S\. \d+(?:–\d+)?\.$')

ZIELE = {  # Plan Abschnitt 8
    'T1': '0', 'T2': '0', 'T3': '0', 'T4': '≤ 1 %', 'T5': '1 Format, 1 Fundstelle je Karte',
    'T6': '100 % der Karten', 'T7': 'Ø ≤ 16 · > 25 Wörter ≤ 10 %', 'T8': '≤ 1 je Karte, < 15 Wörter',
    'T9': '0 fehlende (manuell sichten)', 'T11': '0 Treffer ≥ 8 Wörter', 'W': '≤ 750 Wörter je Karte',
    'ß': '0', 'GF': '0'}
NAMEN = {
    'T1': 'Interne Vermerke', 'T2': 'Seitenangaben im Kartentext', 'T3': '«das Buch»/«Meyer/Junghans» im Kartentext',
    'T4': 'Anteil Wörter in Quellenklammern', 'T5': 'Fundstelle: genau eine, einheitliches Format',
    'T6': 'Kartenvorlage eingehalten', 'T7': 'Satzlänge', 'T8': 'Wörtliche Zitate',
    'T9': 'Zahlenabgleich (Inhaltstreue I)', 'T11': 'Abstand zum Buchtext (n-Gramme)',
    'W': 'Umfang je Karte', 'ß': '«ß»-Treffer', 'GF': 'Guillemets-Fehler'}


def norm_h(s):
    return re.sub(r'\s+', ' ', s.replace('’', "'").replace('`', "'")).strip()


# ---------------------------------------------------------------- Zerlegen
KARTE_PRAXIS = re.compile(r'^##\s+(T\d+-\d+)\b[:\s]*(.*)$')
KARTE_ARBEIT = re.compile(r'^###\s+Karte\s+(T\d+-\d+)\b[:\s]*(.*)$')


def zerlege(text):
    """Liefert {nummer: {'titel':…, 'zeilen':[…]}} (Reihenfolge der Datei)."""
    karten, cur = {}, None
    for z in text.split('\n'):
        m = KARTE_PRAXIS.match(z) or KARTE_ARBEIT.match(z)
        if m:
            nr = re.sub(r'-(\d)$', r'-0\1', m.group(1))  # T8-1 → T8-01
            cur = {'nr': nr, 'titel': m.group(2).strip(), 'zeilen': [z]}
            karten[nr] = cur
            continue
        if cur is not None and (re.match(r'^##(?!#)\s', z) or re.match(r'^# ', z) or re.match(r'^---+\s*$', z)):
            cur = None
            continue
        if cur is not None:
            cur['zeilen'].append(z)
    return karten


def annotiere(karte):
    """Ordnet jede nichtleere Zeile einer Art und einem Abschnitt zu."""
    sek, out = None, []
    for z in karte['zeilen']:
        s = z.strip()
        if not s:
            continue
        if KARTE_PRAXIS.match(s):
            art = 'titel'
        elif re.match(r'^###\s+', s):
            art, sek = 'h', norm_h(re.sub(r'^###\s+', '', s))
        elif re.match(r'^\*{0,2}Kurzprofil\b', s):
            art = 'kurz'
        elif re.match(r'^\*{0,2}Fundstelle\b', s):
            art = 'fund'
        elif re.match(r'^\*{0,2}Zum Weiterlesen\b', s):
            art = 'weiter'
        else:
            art = 'tab' if s.startswith('|') else 'body'
        out.append({'art': art, 'sek': sek, 'z': s})
    return out


def entmarkdown(s):
    s = re.sub(r'^\s*(?:[-*]|\d+\.)\s+', '', s)
    s = s.replace('**', '').replace('*', '').replace('`', '')
    return re.sub(r'\s+', ' ', s).strip()


def kartentext(an, auch_forschung=True, arten=('body', 'tab')):
    """Fliesstext einer Karte (ohne Überschriften, Kurzprofil, Fundstelle, Weiterlesen)."""
    return [a for a in an if a['art'] in arten and (auch_forschung or a['sek'] != FORSCHUNG)]


def kontext(s, pos, n=70):
    return re.sub(r'\s+', ' ', s[max(0, pos - n):pos + n]).strip()


# ---------------------------------------------------------------- T1–T5, Zusatz
def t1(an):
    voll = '\n'.join(a['z'] for a in an)
    res = {}
    for k, p in INTERNE_MUSTER.items():
        n = len(re.findall(p, voll, flags=re.M))
        if n:
            res[k] = n
    return {'n': sum(res.values()), 'detail': res}


def t2(an):
    tr = []
    for a in kartentext(an, auch_forschung=False):
        for m in re.finditer(r'\bS\.\s?\d', a['z']):
            tr.append(kontext(a['z'], m.start()))
    return {'n': len(tr), 'treffer': tr}


T3_RE = re.compile(r'\b(?:das|laut|im|des|dem|zum|vom|am|Das|Laut|Im|Des|Dem|Zum|Vom|Am)\s+Buch(?:s|es)?\b|\bBuch-\w+|Meyer/Junghans|\bBuch(?:es|s)\b')


def t3(an):
    tr = []
    for a in kartentext(an, auch_forschung=False):
        for m in T3_RE.finditer(a['z']):
            tr.append(kontext(a['z'], m.start()))
    return {'n': len(tr), 'treffer': tr}


def t4(an):
    voll = '\n'.join(a['z'] for a in an)
    w = len(voll.split())
    kl = re.findall(r'\((?:[^()]*?(?:S\. \d|Meyer/Junghans)[^()]*?)\)', voll)  # wie messung.py K5
    # E4: reine Seitenangabe «(S. x)» bei Effektstärken/Studien ist erlaubt und zählt nicht
    kl = [k for k in kl if not re.fullmatch(r'\(S\. \d+(?:[–-]\d+)?\)', k)]
    kw = sum(len(k.split()) for k in kl)
    return {'klammerwoerter': kw, 'woerter': w, 'anteil': kw / w if w else 0.0, 'klammern': kl}


def t5(an):
    zeilen = [a['z'] for a in an if a['art'] == 'fund']
    voll = '\n'.join(a['z'] for a in an)
    n_alle = len(re.findall(r'Fundstelle:', voll))
    fehler = []
    if len(zeilen) != 1:
        fehler.append(f'{len(zeilen)} Fundstelle-Zeilen statt 1')
    for z in zeilen:
        if not FUNDSTELLE_RE.match(z):
            fehler.append('Format abweichend: ' + z[:110])
    if n_alle != len(zeilen):
        fehler.append(f'«Fundstelle:» kommt {n_alle}× vor, aber nur {len(zeilen)}× als Zeilenanfang')
    if zeilen and an and an[-1]['art'] != 'fund':
        fehler.append('Fundstelle ist nicht die letzte Zeile der Karte')
    return {'anzahl': len(zeilen), 'ok': not fehler, 'fehler': fehler}


# ---------------------------------------------------------------- T6
def t6(an):
    fehler, unbekannt = [], []
    kurz = [a for a in an if a['art'] == 'kurz']
    if not kurz or not re.sub(r'^\*{0,2}Kurzprofil:?\*{0,2}\s*', '', kurz[0]['z']).strip():
        fehler.append('Kurzprofil-Zeile fehlt oder leer')
    else:
        erste = next((a for a in an if a['art'] not in ('titel',)), None)
        if erste is not kurz[0]:
            fehler.append('Kurzprofil steht nicht direkt unter der Überschrift')
        if not kurz[0]['z'].startswith('Kurzprofil: '):
            fehler.append('Kurzprofil-Zeile beginnt nicht mit «Kurzprofil: »')
    heads = [a['sek'] for a in an if a['art'] == 'h']
    low = {v.lower(): v for v in VORLAGE}
    idx = []
    for h in heads:
        if h.lower() in low:
            idx.append(VORLAGE.index(low[h.lower()]))
            if h != low[h.lower()]:
                fehler.append(f'Schreibweise der Überschrift «{h}» (Vorlage: «{low[h.lower()]}»)')
        else:
            unbekannt.append(h)
    for p in PFLICHT:
        if p.lower() not in [h.lower() for h in heads]:
            fehler.append(f'Pflichtüberschrift fehlt: «{p}»')
    if len(set(idx)) != len(idx):
        fehler.append('Überschrift doppelt')
    if idx != sorted(idx):
        fehler.append('Reihenfolge weicht von der Vorlage ab: ' + ' → '.join(heads))
    if not any(a['art'] == 'fund' for a in an):
        fehler.append('Fundstelle fehlt')
    art = [a['art'] for a in an if a['art'] in ('weiter', 'fund')]
    if 'weiter' in art and art != ['weiter', 'fund']:
        fehler.append('«Zum Weiterlesen» muss vor der Fundstelle stehen')
    for u in unbekannt:
        fehler.append(f'unbekannte Überschrift: «{u}»')
    return {'ok': not fehler, 'fehler': fehler, 'unbekannt': unbekannt, 'ueberschriften': heads}


# ---------------------------------------------------------------- T7 (Satzlänge, wie messung.py K9)
ABK = r'\b(z\. ?B|d\. ?h|u\. ?a|bzw|ca|ggf|usw|etc|vgl|Min|Std|Nr|inkl|evtl|bspw|sog|resp|Abs|S)\.'


def saetze_von(zeilen):
    """Sätze nach K9: Klammern entfernen, Trennung an .!? vor Grossbuchstaben/«; Sätze ≤ 3 Wörter fallen weg.
    Jeder Listenpunkt ist eine eigene Einheit."""
    res = []
    for a in zeilen:
        if a['art'] != 'body':
            continue
        z = entmarkdown(a['z'])
        z = re.sub(r'\([^()]*\)', '', z)
        z = re.sub(ABK, lambda m: m.group(0)[:-1] + '․', z)
        for s in re.split(r'(?<=[.!?])\s+(?=[A-ZÄÖÜ«])', z):
            s = s.replace('․', '.')
            if len(s.split()) > 3:
                res.append(s)
    return res


def t7(an):
    ss = saetze_von(an)
    lae = [len(s.split()) for s in ss]
    lang = [(len(s.split()), s) for s in ss if len(s.split()) > 25]
    return {'saetze': len(ss), 'laengen': lae,
            'mittel': st.mean(lae) if lae else 0.0, 'median': st.median(lae) if lae else 0,
            'anteil_lang': (len(lang) / len(lae)) if lae else 0.0, 'lang': lang}


# ---------------------------------------------------------------- T8
def t8(an):
    zit, begriffe = [], 0
    for a in an:
        if a['art'] not in ('body', 'tab'):
            continue
        for m in re.finditer(r'«([^»]*)»', a['z']):
            n = len(m.group(1).split())
            if n >= 4:
                zit.append((n, m.group(1)))
            else:
                begriffe += 1
    fehler = []
    if len(zit) > 1:
        fehler.append(f'{len(zit)} Zitate (höchstens 1)')
    for n, z in zit:
        if n >= 15:
            fehler.append(f'Zitat mit {n} Wörtern (< 15 verlangt): «{z[:60]}…»')
    return {'zitate': zit, 'begriffe': begriffe, 'ok': not fehler, 'fehler': fehler,
            'zitatwoerter': sum(n for n, _ in zit)}


# ---------------------------------------------------------------- Zusatz: ß, Guillemets
def zusatz(an):
    voll = [a['z'] for a in an]
    ss = sum(z.count('ß') for z in voll)
    gf = []
    for z in voll:
        m = re.search(r'["„“”‚‘]', z)
        if m:
            gf.append(f'{len(re.findall(chr(34) + "|[„“”‚‘]", z))}× gerade/typografische Anführungszeichen in: ' + kontext(z, m.start(), 40))
    o, c = sum(z.count('«') for z in voll), sum(z.count('»') for z in voll)
    if o != c:
        gf.append(f'unausgeglichen: {o}× « und {c}× »')
    return {'ss': ss, 'gf': gf}


# ---------------------------------------------------------------- T9 Zahlenabgleich
ZAHLWORT = {'eins': 1, 'zwei': 2, 'drei': 3, 'vier': 4, 'fünf': 5, 'sechs': 6, 'sieben': 7, 'acht': 8, 'neun': 9,
            'zehn': 10, 'elf': 11, 'zwölf': 12, 'zwanzig': 20, 'dreissig': 30, 'dreißig': 30, 'vierzig': 40,
            'fünfzig': 50, 'sechzig': 60, 'siebzig': 70, 'achtzig': 80, 'neunzig': 90, 'hundert': 100,
            'tausend': 1000, 'anderthalb': '1,5', 'eineinhalb': '1,5'}
_zw = '|'.join(sorted((re.escape(k) for k in ZAHLWORT), key=len, reverse=True))
ZW_EXAKT = re.compile(r'\b(' + _zw + r')\b', re.I)
ZW_WURZEL = re.compile(r'\b(zwei|drei|vier|fünf|sechs|sieben|acht|neun|zehn|elf|zwölf)(?=er(?![a-zäöü]*(?:eck|ei\b))|mal\b)', re.I)
RANGE_SEP = r'(?:\s*[–—-]\s*|\s+bis\s+)'
NUM = r'\d+(?:,\d+)?'


def zahl_norm(s):
    return s.replace('.', ',') if re.fullmatch(r'\d+\.\d+', s) else s


def entferne_nichtinhalt(s, belege):
    """Streicht Seitenangaben, Literaturjahre, Fussnoten, Abschnitts-/Lektionsnummern, Kartennummern."""
    def streiche(muster, s, name, flags=0):
        def f(m):
            belege.append((name, m.group(0)))
            return ' '
        return re.sub(muster, f, s, flags=flags)
    # Seitenangaben, auch in Klammern: (S. 332), (S. 332, S. 334), (S. 334, Fussnote 19), S. 227–256
    s = streiche(r'\((?:vgl\. |siehe )?S{1,2}\. ?\d[\d–\-, ]*(?:f{1,2}\.)?(?:,?\s*(?:S\. ?\d[\d–\-, ]*|Fussnote \d+|Fn\. ?\d+|Fußnote \d+))*\)', s, 'Seite')
    s = streiche(r'\bS{1,2}\. ?\d+(?:\s*[–-]\s*\d+)?(?:\s*ff?\.)?', s, 'Seite')
    s = streiche(r'\b(?:Fussnoten?|Fußnoten?|Fn\.)\s*\d+(?:\s*[–-]\s*\d+)?', s, 'Fussnote')
    # Kartennummern T5-10 werden separat als Verweis geführt
    s = re.sub(r'\bT(\d+)-(\d+)\b', lambda m: f' KARTE{m.group(1)}x{m.group(2)} ', s)
    # Lektions-/Abschnittsnummern
    s = streiche(r'\b(?:Lektion|Abschnitt|Kapitel|Abschnitte)\s+\d+(?:\.\d+)*', s, 'Abschnitt/Lektion')
    s = streiche(r'\b\d+\.\d+(?:\.\d+)+\b', s, 'Abschnittsnummer')
    s = streiche(r'\b[A-ZÄÖÜa-zäöü]+e\s+Lektion\b', s, 'Lektion (Wort)')
    # Jahreszahlen in Literaturangaben
    s = streiche(r'(?<=\()\s*(?:19|20)\d\d[a-z]?(?=[,;)])', s, 'Jahr')
    # «Huber 2004», «Hattie & Zierer 2020»: Jahr nach Namenswort
    def jahr(m):
        belege.append(('Jahr', m.group(0)))
        return m.group(1) + ' '
    s = re.sub(r'(\b[A-ZÄÖÜ][\wäöüß-]+,? \(?)(?:19|20)\d\d[a-z]?\b', jahr, s)
    return s


def zahlen_aus(s, arbeit, belege):
    """Gibt Liste von (token, art) zurück. Token: '10–15' (Bereich), '7', '1,20', 'KARTE5x10'."""
    s = entferne_nichtinhalt(s, belege)
    if arbeit:
        s = re.sub(r'^\s*\d+\.\s+', ' ', s)           # Nummerierung der Schritte
        s = re.sub(r'\(\d\)', ' ', s)                  # Aufzählungsziffern (1) (2)
    # Zahlwörter → Ziffern
    s = ZW_WURZEL.sub(lambda m: str(ZAHLWORT[m.group(1).lower()]), s)
    s = ZW_EXAKT.sub(lambda m: str(ZAHLWORT[m.group(1).lower()]), s)
    s = re.sub(r"(?<=\d)[ '’  ](?=\d{3}\b)", '', s)   # 1'000 / 1 000 (nur mit Apostroph/Schmalspace)
    toks = []
    # Bereiche «x bis y», «x–y», «zwischen x und y»
    def bereich(m):
        toks.append((f'{m.group(1)}–{m.group(2)}', 'bereich'))
        return ' '
    s = re.sub(r'zwischen\s+(' + NUM + r')\s+und\s+(' + NUM + r')', bereich, s)
    s = re.sub(r'(?<![\d,])(' + NUM + r')' + RANGE_SEP + r'(' + NUM + r')(?![\d,])', bereich, s)
    for m in re.finditer(r'KARTE(\d+)x(\d+)', s):
        toks.append((f'T{m.group(1)}-{m.group(2)}', 'karte'))
    s = re.sub(r'KARTE\d+x\d+', ' ', s)
    for m in re.finditer(r'(?<![\d,.])(\d+(?:[,.]\d+)?)(?![\d])', s):
        toks.append((zahl_norm(m.group(1)).replace('.', ','), 'zahl'))
    return toks


def hauptteil_arbeit(zeilen):
    """Arbeitskarte ohne Überschrift und ohne Fundstelle-Absatz."""
    res = []
    for z in zeilen[1:]:
        if re.match(r'^\*\*Fundstelle:?\*\*', z.strip()) or re.match(r'^Fundstelle:', z.strip()):
            break
        res.append(z)
    return res


def satzliste(zeilen):
    """Zerlegt Zeilen in (original_satz)-Einheiten für Kontextangabe."""
    out = []
    for z in zeilen:
        z0 = z.strip()
        if not z0 or z0.startswith('|---') or z0.startswith('|-'):
            continue
        for zelle in (z0.split('|') if z0.startswith('|') else [z0]):
            zelle = entmarkdown(zelle) if not z0.startswith('|') else zelle.replace('**', '').strip()
            if not zelle:
                continue
            z2 = re.sub(ABK, lambda m: m.group(0)[:-1] + '․', zelle)
            for s in re.split(r'(?<=[.!?;])\s+(?=[A-ZÄÖÜ«(])', z2):
                out.append(s.replace('․', '.'))
    return out


def t9(an_praxis, arbeit_karte, verbose=False):
    belege = []
    # Praxis: Menge aller Zahlen (Kurzprofil, Text, Tabellen; ohne Fundstelle/Seiten/Jahre)
    prax = set()
    prax_roh = []
    for a in an_praxis:
        if a['art'] in ('titel', 'h', 'fund', 'weiter'):
            continue
        for tok, art in zahlen_aus(a['z'], False, []):
            prax.add(tok)
            prax_roh.append((tok, art))
    prax_zahlen = {t for t, art in prax_roh if art in ('zahl',)}
    # Arbeit
    fehlend, weich, gesamt = {}, {}, {}
    for s in satzliste(hauptteil_arbeit(arbeit_karte['zeilen'])):
        for tok, art in zahlen_aus(s, True, belege):
            gesamt.setdefault(tok, s)
    for tok, s in gesamt.items():
        if tok in prax:
            continue
        if '–' in tok:
            a_, b_ = tok.split('–')
            if a_ in prax_zahlen and b_ in prax_zahlen:
                weich[tok] = s
                continue
        fehlend[tok] = s
    return {'geprueft': len(gesamt), 'fehlend': fehlend, 'weich': weich,
            'ausgeschlossen': belege if verbose else len(belege)}


# ---------------------------------------------------------------- T11
def buchtext_laden(pdf, cache):
    if (not os.path.exists(cache)) or os.path.getmtime(cache) < os.path.getmtime(pdf):
        os.makedirs(os.path.dirname(cache), exist_ok=True)
        subprocess.run(['pdftotext', pdf, cache], check=True)
    return open(cache, encoding='utf-8', errors='replace').read()


def wort_norm(s):
    s = unicodedata.normalize('NFKC', s).replace('­', '').lower().replace('ß', 'ss')
    return re.findall(r'[^\W_]+', s)


def buch_woerter(t):
    """Wörter des Buchs mit Seitenzuordnung (PDF-Seite, gedruckte Seite)."""
    W, P, GP = [], [], []
    for i, seite in enumerate(t.split('\f')):
        m = re.search(r'\n(\d{1,3})\nPersönliche Ausgabe', seite)
        gedr = int(m.group(1)) if m else None
        seite = re.sub(r'^.*(?:Persönliche Ausgabe David Basic|© 2026 Cornelsen Verlag GmbH, Berlin).*$', '', seite, flags=re.M)
        seite = re.sub(r'^\d{1,3}$', '', seite, flags=re.M)
        seite = re.sub(r'(\w)-\n(?=[a-zäöü])', r'\1', seite)       # Silbentrennung am Zeilenende
        for w in wort_norm(seite):
            W.append(w); P.append(i + 1); GP.append(gedr)
    return W, P, GP


def t11_pruefe(karten_an, buch, n):
    W, P, GP = buch
    index = {}
    for i in range(len(W) - n + 1):
        index.setdefault(tuple(W[i:i + n]), i)
    res = {}
    for nr, an in karten_an.items():
        segmente = []
        for a in an:
            if a['art'] not in ('body', 'tab'):
                continue
            z = entmarkdown(a['z'].replace('|', ' '))
            # Zitate «…» herausnehmen und als Trennstelle behandeln
            teile = re.split(r'«[^»]*»', z)
            segmente.extend(teile)
        treffer = []
        for seg in segmente:
            w = wort_norm(seg)
            i, mark = 0, [None] * len(w)
            for i in range(len(w) - n + 1):
                pos = index.get(tuple(w[i:i + n]))
                if pos is not None:
                    for j in range(i, i + n):
                        mark[j] = (pos + (j - i))
            # zusammenhängende Strecken
            j = 0
            while j < len(w):
                if mark[j] is None:
                    j += 1
                    continue
                k = j
                while k + 1 < len(w) and mark[k + 1] is not None and mark[k + 1] == mark[k] + 1:
                    k += 1
                if k - j + 1 >= n:
                    pos = mark[j]
                    treffer.append({'woerter': k - j + 1, 'text': ' '.join(w[j:k + 1]),
                                    'pdfseite': P[pos], 'seite': GP[pos]})
                j = k + 1
        res[nr] = {'n': len(treffer), 'treffer': treffer}
    return res


# ---------------------------------------------------------------- Berichte
def mark(ok):
    return 'ok' if ok else 'NICHT OK'


def tabelle(zeilen, kopf):
    sp = [max(len(str(r[i])) for r in [kopf] + zeilen) for i in range(len(kopf))]
    f = lambda r: '  '.join(str(c).ljust(sp[i]) if i < 2 else str(c).rjust(sp[i]) for i, c in enumerate(r))
    print(f(kopf)); print('  '.join('-' * s for s in sp))
    for r in zeilen:
        print(f(r))


def pct(x, d=1):
    return f'{x * 100:.{d}f} %'.replace('.', ',')


def main():
    ap = argparse.ArgumentParser(description='Prüfskript Praxisfassung (Tests T1–T11)')
    ap.add_argument('praxis')
    ap.add_argument('--arbeit', required=True)
    ap.add_argument('--buch')
    ap.add_argument('--json')
    ap.add_argument('--tests', default='T1,T2,T3,T4,T5,T6,T7,T8,T9,T11')
    ap.add_argument('--buchtext', default=BUCHTEXT_CACHE)
    ap.add_argument('--ngramm', type=int, default=8)
    ap.add_argument('--karte', action='append')
    ap.add_argument('-v', '--verbose', action='store_true')
    args = ap.parse_args()
    tests = {t.strip().upper() for t in args.tests.split(',')}

    prax = zerlege(open(args.praxis, encoding='utf-8').read())
    arb = zerlege(open(args.arbeit, encoding='utf-8').read())
    if args.karte:
        prax = {k: v for k, v in prax.items() if k in args.karte}
    if not prax:
        sys.exit('Keine Karten in der Praxisdatei gefunden (Format «## T5-09 Titel»).')
    an = {nr: annotiere(k) for nr, k in prax.items()}

    R = {}
    for nr in prax:
        a = an[nr]
        r = {'titel': prax[nr]['titel'], 'woerter': len(' '.join(x['z'] for x in a).split())}
        if 'T1' in tests: r['T1'] = t1(a)
        if 'T2' in tests: r['T2'] = t2(a)
        if 'T3' in tests: r['T3'] = t3(a)
        if 'T4' in tests: r['T4'] = t4(a)
        if 'T5' in tests: r['T5'] = t5(a)
        if 'T6' in tests: r['T6'] = t6(a)
        if 'T7' in tests: r['T7'] = t7(a)
        if 'T8' in tests: r['T8'] = t8(a)
        r['zusatz'] = zusatz(a)
        if 'T9' in tests:
            r['T9'] = t9(a, arb[nr], args.verbose) if nr in arb else None
        R[nr] = r
    if 'T11' in tests:
        if args.buch:
            roh = buchtext_laden(args.buch, args.buchtext)
            buch = buch_woerter(roh)
            T11 = t11_pruefe(an, buch, args.ngramm)
            for nr in R:
                R[nr]['T11'] = T11[nr]
        else:
            tests.discard('T11')
            print('Hinweis: T11 übersprungen (kein --buch angegeben).\n')

    # ------------------------------------------------ Tabelle je Karte
    print('PRÜFBERICHT PRAXISFASSUNG')
    print(f'Praxisdatei: {args.praxis}\nArbeitsdatei: {args.arbeit}\n')
    kopf = ['Karte', 'Wörter']
    spalten = []
    def add(col, f):
        spalten.append((col, f))
    if 'T1' in tests: add('T1', lambda r: (r['T1']['n'], r['T1']['n'] == 0))
    if 'T2' in tests: add('T2', lambda r: (r['T2']['n'], r['T2']['n'] == 0))
    if 'T3' in tests: add('T3', lambda r: (r['T3']['n'], r['T3']['n'] == 0))
    if 'T4' in tests: add('T4', lambda r: (pct(r['T4']['anteil']), r['T4']['anteil'] <= 0.01))
    if 'T5' in tests: add('T5', lambda r: (r['T5']['anzahl'], r['T5']['ok']))
    if 'T6' in tests: add('T6', lambda r: ('ja' if r['T6']['ok'] else 'nein', r['T6']['ok']))
    if 'T7' in tests:
        add('T7 Ø', lambda r: (f"{r['T7']['mittel']:.1f}".replace('.', ','), r['T7']['mittel'] <= 16))
        add('>25', lambda r: (pct(r['T7']['anteil_lang'], 0), r['T7']['anteil_lang'] <= 0.10))
    if 'T8' in tests: add('T8', lambda r: (len(r['T8']['zitate']), r['T8']['ok']))
    if 'T9' in tests: add('T9 fehlt', lambda r: ((len(r['T9']['fehlend']), len(r['T9']['fehlend']) == 0) if r['T9'] else ('–', False)))
    if 'T11' in tests: add('T11', lambda r: (r['T11']['n'], r['T11']['n'] == 0))
    add('Wörter', lambda r: (r['woerter'], r['woerter'] <= 750))
    add('ß', lambda r: (r['zusatz']['ss'], r['zusatz']['ss'] == 0))
    add('GF', lambda r: (len(r['zusatz']['gf']), not r['zusatz']['gf']))
    kopf = ['Karte', 'Titel'] + [c for c, _ in spalten]
    rows, bad = [], {}
    for nr, r in R.items():
        row = [nr, r['titel'][:26]]
        for c, f in spalten:
            v, ok = f(r)
            row.append(f'{v}{"" if ok else " !"}')
            if not ok:
                bad.setdefault(c, []).append(nr)
        rows.append(row)
    tabelle(rows, kopf)
    print('\n«!» = Ziel verfehlt.  Ziele: ' + ' · '.join(f'{k} {v}' for k, v in ZIELE.items()))
    nur_arbeit = [k for k in arb if k not in prax]
    if nur_arbeit:
        print(f'\nKarten der Arbeitsdatei ohne Praxiskarte: {len(nur_arbeit)} ({", ".join(nur_arbeit[:12])}{" …" if len(nur_arbeit) > 12 else ""})')
    ohne = [nr for nr in prax if nr not in arb]
    if ohne:
        print(f'Praxiskarten ohne Arbeitskarte (T9 nicht prüfbar): {", ".join(ohne)}')

    # ------------------------------------------------ Gesamt
    G = {}
    N = len(R)
    W = sum(r['woerter'] for r in R.values())
    if 'T1' in tests: G['T1'] = (sum(r['T1']['n'] for r in R.values()), 0)
    if 'T2' in tests: G['T2'] = (sum(r['T2']['n'] for r in R.values()), 0)
    if 'T3' in tests: G['T3'] = (sum(r['T3']['n'] for r in R.values()), 0)
    gesamt = []
    def zeile(t, ist, ok):
        gesamt.append([t, NAMEN[t], ZIELE[t], ist, mark(ok)])
        G[t] = ok
    if 'T1' in tests: zeile('T1', G['T1'][0], G['T1'][0] == 0)
    if 'T2' in tests: zeile('T2', G['T2'][0], G['T2'][0] == 0)
    if 'T3' in tests: zeile('T3', G['T3'][0], G['T3'][0] == 0)
    if 'T4' in tests:
        kw = sum(r['T4']['klammerwoerter'] for r in R.values())
        zeile('T4', f'{pct(kw / W if W else 0)} ({kw} Wörter)', (kw / W if W else 0) <= 0.01 and not bad.get('T4'))
    if 'T5' in tests:
        n = sum(r['T5']['ok'] for r in R.values())
        zeile('T5', f'{n}/{N} Karten', n == N)
    if 'T6' in tests:
        n = sum(r['T6']['ok'] for r in R.values())
        zeile('T6', f'{n}/{N} Karten ({pct(n / N, 0)})', n == N)
    if 'T7' in tests:
        lae = [x for r in R.values() for x in r['T7']['laengen']]
        m = st.mean(lae) if lae else 0
        an_ = sum(x > 25 for x in lae) / len(lae) if lae else 0
        zeile('T7', f'Ø {m:.1f} · > 25 Wörter: {pct(an_)} ({sum(x > 25 for x in lae)} von {len(lae)} Sätzen)'.replace('.', ',', 1), m <= 16 and an_ <= 0.10)
    if 'T8' in tests:
        n = sum(r['T8']['ok'] for r in R.values())
        zw = sum(r['T8']['zitatwoerter'] for r in R.values())
        zeile('T8', f'{n}/{N} Karten ok · Zitatwörter {pct(zw / W if W else 0)}', n == N and (zw / W if W else 0) <= 0.01)
    if 'T9' in tests:
        f = sum(len(r['T9']['fehlend']) for r in R.values() if r['T9'])
        gp = sum(r['T9']['geprueft'] for r in R.values() if r['T9'])
        zeile('T9', f'{f} fehlend von {gp} Zahlen', f == 0 and all(r['T9'] for r in R.values()))
    if 'T11' in tests:
        n = sum(r['T11']['n'] for r in R.values())
        zeile('T11', f'{n} Treffer (n = {args.ngramm})', n == 0)
    n = sum(r['woerter'] > 750 for r in R.values())
    zeile('W', f'max. {max(r["woerter"] for r in R.values())}, Ø {W // N}; {n} Karten über 750', n == 0)
    ss = sum(r['zusatz']['ss'] for r in R.values())
    zeile('ß', ss, ss == 0)
    gf = sum(len(r['zusatz']['gf']) for r in R.values())
    zeile('GF', gf, gf == 0)
    print('\nGESAMTURTEIL\n')
    tabelle(gesamt, ['Test', 'Prüfpunkt', 'Ziel', 'Ist', 'Urteil'])
    if 'T9' in tests:
        print('\nHinweis T9: Liste zur manuellen Sichtung; nicht jede Meldung ist ein Fehler.')

    # ------------------------------------------------ Details
    print('\nDETAILS (nur Auffälligkeiten)\n')
    for nr, r in R.items():
        out = []
        if 'T1' in r and r['T1']['n']:
            out.append('T1 Interne Vermerke: ' + ', '.join(f'{k} ×{v}' for k, v in r['T1']['detail'].items()))
        for t in ('T2', 'T3'):
            if t in r and r[t]['n']:
                out.append(f'{t} ({NAMEN[t]}):')
                out += ['    … ' + x + ' …' for x in r[t]['treffer'][:None if args.verbose else 8]]
        if 'T4' in r and r['T4']['anteil'] > 0.01:
            out.append(f"T4 Quellenklammern {pct(r['T4']['anteil'])}: " + '; '.join(k[:40] for k in r['T4']['klammern'][:6]))
        if 'T5' in r and not r['T5']['ok']:
            out += ['T5 ' + f for f in r['T5']['fehler']]
        if 'T6' in r and not r['T6']['ok']:
            out += ['T6 ' + f for f in r['T6']['fehler']]
        if 'T7' in r and (r['T7']['mittel'] > 16 or r['T7']['anteil_lang'] > 0.10 or r['T7']['lang']):
            out.append(f"T7 Satzlänge Ø {r['T7']['mittel']:.1f}, {len(r['T7']['lang'])} Sätze > 25 Wörter:".replace('.', ',', 1))
            out += [f'    ({n} Wörter) {s}' for n, s in r['T7']['lang']]
        if 'T8' in r and not r['T8']['ok']:
            out += ['T8 ' + f for f in r['T8']['fehler']]
        if 'T9' in r and r['T9']:
            if r['T9']['fehlend']:
                out.append(f"T9 fehlende Zahlen ({len(r['T9']['fehlend'])}), manuell sichten:")
                out += [f'    {t}: {s[:230]}' for t, s in r['T9']['fehlend'].items()]
            if args.verbose and r['T9']['weich']:
                out.append('T9 nur als Einzelwerte vorhanden (Bereich aufgelöst): ' + ', '.join(r['T9']['weich']))
            if args.verbose:
                out.append('T9 ausgeschlossen: ' + '; '.join(f'{a}={b}' for a, b in r['T9']['ausgeschlossen']))
        elif 'T9' in r:
            out.append('T9 keine Arbeitskarte zur Nummer gefunden')
        if 'T11' in r and r['T11']['n']:
            out.append('T11 Treffer im Buchtext:')
            for h in r['T11']['treffer']:
                s = f"S. {h['seite']}" if h['seite'] else f"PDF-Seite {h['pdfseite']}"
                out.append(f"    [{h['woerter']} Wörter, Buch {s}] {h['text']}")
        if r['woerter'] > 750:
            out.append(f"Umfang {r['woerter']} Wörter (> 750)")
        if r['zusatz']['ss']:
            out.append(f"«ß»: {r['zusatz']['ss']} Treffer")
        if r['zusatz']['gf']:
            out.append('Guillemets/Anführungszeichen: ' + ' | '.join(r['zusatz']['gf'][:6]))
        if out:
            print(f'[{nr} {r["titel"]}]')
            print('\n'.join('  ' + o if not o.startswith('    ') else o for o in out))
            print()
    if args.json:
        def clean(o):
            if isinstance(o, dict): return {str(k): clean(v) for k, v in o.items()}
            if isinstance(o, (list, tuple)): return [clean(x) for x in o]
            if isinstance(o, set): return sorted(o)
            return o
        for r in R.values():
            if 'T7' in r:
                r['T7'].pop('laengen', None)
        json.dump({'gesamt': [dict(zip(['test', 'name', 'ziel', 'ist', 'urteil'], g)) for g in gesamt], 'karten': clean(R)},
                  open(args.json, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print(f'JSON geschrieben: {args.json}')
    sys.exit(0 if all(v for v in G.values() if isinstance(v, bool)) else 1)


if __name__ == '__main__':
    main()

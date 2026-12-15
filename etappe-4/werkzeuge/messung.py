#!/usr/bin/env python3
"""Messung der Lesbarkeits- und Bereinigungskennzahlen des Gesamthandbuchs (Etappe 4).

Aufruf aus dem Repository-Wurzelordner:
    python3 etappe-4/werkzeuge/messung.py etappe-4/Gesamthandbuch_Quellen-Meyer.md
    python3 etappe-4/werkzeuge/messung.py etappe-4/Gesamthandbuch.md
    python3 etappe-4/werkzeuge/messung.py etappe-4/Gesamthandbuch.docx      (benötigt pandoc)

Angepasste Fassung von unterrichtsmethoden-teil-2/handbuch/werkzeuge/messung.py:
erkennt die Zitierformen des Gesamthandbuchs (ausgeschriebene Meyer-Quellen und Kürzel Q1–Q4),
die Muster «Meyer nennt / so Meyer …», die Kästen «Was heisst das für meinen Unterricht?»
und misst die Aufteilung nach den Teilen 0–6.
"""
import re
import statistics as st
import subprocess
import sys

QUELLE = r'(?:Meyer|Q[1-4])'
INTERNE_MUSTER = {
    'PDF-Hinweise': r'PDF',
    'Notiz-Kürzel N1–N5': r'\bN[1-5]\b',
    'Hinweise auf Notizen («laut Notiz»)': r'laut Notiz|in der Notiz|den Notizen',
    'Auszug-Hinweise («im Auszug»)': r'im Auszug|Auszug fehlt|bricht .{0,30} ab',
    'Repository / GitHub / Commit': r'Repository|github|davidbasic|\bCommit\b',
    'Dateipfade (.md)': r'\.md\b',
    'Etappe (Projekt)': r'\bEtappe \d',
    'Gemini / Sonnet / Agenten': r'Gemini|Sonnet|Agent',
    'Bauplan / Qualitätscheck / Prüfbericht': r'Bauplan|Qualitätscheck|Prüfbericht',
}


def lese(pfad):
    if pfad.endswith('.docx'):
        return subprocess.run(['pandoc', '-t', 'plain', '--wrap=none', pfad],
                              capture_output=True, text=True, check=True).stdout
    t = open(pfad, encoding='utf-8').read()
    t = re.sub(r'<!--.*?-->', '', t, flags=re.S)
    t = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', t)
    t = re.sub(r'\*\*|__', '', t)
    t = re.sub(r'^\s*\|?[-:| ]{3,}\|?\s*$', '', t, flags=re.M)
    t = re.sub(r'^#{1,6} ', '', t, flags=re.M)
    t = re.sub(r'^(\s*)[*+] ', r'\1- ', t, flags=re.M)
    return t


def teile_md(pfad):
    if not pfad.endswith('.md'):
        return None
    t = open(pfad, encoding='utf-8').read()
    erg, aktuell = {}, 'Vorspann'
    for z in t.split('\n'):
        m = re.match(r'^# (Teil \d+[^\n]*)', z)
        if m:
            aktuell = m.group(1)[:70]
        erg[aktuell] = erg.get(aktuell, 0) + len(z.split())
    return erg


def kennzahlen(t):
    w = len(t.split())
    zeilen = [l.strip() for l in t.split('\n') if l.strip()]
    liste = [l for l in zeilen if re.match(r'^(-|\d+\.)\s', l)]
    absatz = [l for l in zeilen if not re.match(r'^(-|\d+\.)\s|\|', l) and len(l.split()) >= 12]
    klammern = re.findall(r'\((?:[^()]*?\b' + QUELLE + r'\b[^()]*?)\)', t)
    kw = sum(len(k.split()) for k in klammern)
    erzaehler = re.findall(r'\b(Meyer (nennt|unterscheidet|beschreibt|betont|schreibt|zeigt|fordert|empfiehlt|spricht|sieht|warnt)|'
                           r'(so|laut|nach|betont|beschreibt|nennt|unterscheidet) Meyer|Meyer zufolge|'
                           r'(das|laut|im) Buch|die Quelle|(laut|nach|in) Q[1-4]|'
                           r'(Guter Unterricht|Unterrichtsmethoden I{1,2}|Unterrichtsplanung|Q[1-4])\*? (argumentiert|fasst|nennt|beschreibt|betont|unterscheidet|zeigt|ergänzt|spricht|führt|stellt|bietet|liefert|schlägt|geht|definiert|nimmt|verwendet|sagt))\b', t)
    zitate = [x for x in re.findall(r'«([^»]{3,600})»', t) if len(x.split()) >= 6]
    zw = sum(len(x.split()) for x in zitate)
    rumpf = re.sub(r'\([^()]*\)', '', ' '.join(absatz))
    saetze = [s for s in re.split(r'(?<=[.!?])\s+(?=[A-ZÄÖÜ«])', rumpf) if len(s.split()) > 3]
    lae = [len(s.split()) for s in saetze]
    passiv = sum(bool(re.search(r'\b(wird|werden|wurde|wurden)\b[^.]{0,80}\b(ge\w+t|ge\w+en|\w+iert)\b', s)) for s in saetze)
    formate = {}
    for k in klammern:
        f = re.sub(r'\d+', '#', k)
        f = re.sub(r'(Guter Unterricht|Unterrichtsmethoden I{1,2}|Unterrichtsplanung|Q[1-4])', 'QUELLE', f)
        f = re.sub(r'#[–-]#', '#', f)
        formate[f] = formate.get(f, 0) + 1
    hattie = [m.group(0) for m in re.finditer(r'.{0,150}Hattie.{0,150}', t)]
    return {
        'K1 Wörter gesamt': w,
        'K2 Quellenklammern (mit Meyer oder Q1–Q4)': len(klammern),
        'K3 Seitenangaben «S. …»': len(re.findall(r'\bS\. \d', t)),
        'K4 Quelle als Erzähler («Meyer nennt», «so Meyer», «Unterrichtsmethoden II argumentiert», «laut Q2» …)': len(erzaehler),
        'K5 Anteil Wörter in Quellenklammern': f'{kw / w:.0%} ({kw} Wörter)',
        'K6 Listenpunkte / Fliesstextabsätze': f'{len(liste)} / {len(absatz)}',
        'K8 Anteil längerer wörtlicher Zitate (≥ 6 Wörter in «»)': f'{zw / w:.1%} ({len(zitate)} Stellen, {zw} Wörter)',
        'K9 Satzlänge Ø / Median / Anteil > 25 Wörter': f'{st.mean(lae):.1f} / {st.median(lae)} / {sum(x > 25 for x in lae) / len(lae):.0%}',
        'K10 Sätze mit Passivmuster': f'{passiv / len(saetze):.0%}',
        'K11 verschiedene Zitierformate (normalisiert) / davon mit ≥ 10 Vorkommen': f'{len(formate)} / {sum(1 for v in formate.values() if v >= 10)}',
        'K12 Hattie-Nennungen / davon mit kritischer Einordnung': f'{len(re.findall("Hattie", t))} / {sum(bool(re.search(r"kriti|umstritten|Grenzen|Vorsicht|einschränk|Auflage", h, re.I)) for h in hattie)}',
        'K13 Kästen «Was heisst das für meinen Unterricht?»': len(re.findall(r'Was heisst das für meinen Unterricht', t)),
        'K14 Passagen «im Wortlaut»': len(re.findall(r'im Wortlaut', t)),
    }


def interne_vermerke(t):
    return {k: len(re.findall(p, t, flags=re.M)) for k, p in INTERNE_MUSTER.items()}


if __name__ == '__main__':
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    pfad = sys.argv[1]
    t = lese(pfad)
    print(f'## Kennzahlen: {pfad}\n')
    for k, v in kennzahlen(t).items():
        print(f'- {k}: {v}')
    teile = teile_md(pfad)
    if teile:
        print('\n## Aufteilung nach Teilen (Wörter)\n')
        tot = sum(teile.values())
        for k, v in teile.items():
            print(f'- {k}: {v} ({v / tot:.0%})')
    print('\n## Interne Vermerke (Treffer; Ziel in der Praxisfassung: 0)\n')
    for k, v in interne_vermerke(t).items():
        print(f'- {k}: {v}')

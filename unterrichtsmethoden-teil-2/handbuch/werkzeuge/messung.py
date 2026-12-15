#!/usr/bin/env python3
"""Messung der Lesbarkeits- und Bereinigungskennzahlen des Methodenhandbuchs.

Aufruf (aus dem Repository-Wurzelordner):
    python3 unterrichtsmethoden-teil-2/handbuch/werkzeuge/messung.py \
        unterrichtsmethoden-teil-2/handbuch/Methodenhandbuch-Arbeitsfassung.docx

Benötigt pandoc. Misst am Text der Word-Datei (Kennzahlen K1–K12) und an den
Markdown-Quellen in karten/ (Aufteilung nach Abschnittsarten). Die Ergebnisse
sind die Grundlage der Einschätzung und der Zielwerte im Abarbeitungsplan.
"""
import glob
import os
import re
import statistics as st
import subprocess
import sys

HIER = os.path.dirname(os.path.abspath(__file__))
TEIL2 = os.path.abspath(os.path.join(HIER, '..', '..'))
KARTEN = os.path.join(TEIL2, 'karten')

# Begriffe, die in einer Fassung für Lesende nicht vorkommen dürfen (Test T1).
INTERNE_MUSTER = {
    'PDF-Hinweise': r'PDF',
    'Repository / GitHub': r'Repository|github|davidbasic',
    'Commit-Nummern': r'\bCommit\b',
    'Branch «main»': r'\bmain\b',
    'Dateipfade (.md)': r'\.md\b',
    'Inventardateien': r'Inventar|block\d',
    'Kürzel Q3 / N7': r'\bQ3\b|\bN7\b',
    'Etappe (Projekt)': r'Etappe M\d|Etappe \d',
    'Gemini / Gegenprüfung': r'Gemini|Gegenprüfung|Prüfbericht',
    'Qualitätscheck': r'Qualitätscheck',
    'Abgedeckt-Vermerke': r'^Abgedeckt:',
    'Lektorats-/Prüfvermerke': r'Zusätzlich gelesen|Nicht übernommen|Abgleich mit dem gedruckten Buch',
    'Platzhalter-Hinweise': r'Platzhalter',
    'Skript-Hinweise': r'per Skript|Prüfung erfolgte per',
}


def text_aus_docx(pfad):
    return subprocess.run(['pandoc', '-t', 'plain', '--wrap=none', pfad],
                          capture_output=True, text=True, check=True).stdout


def kennzahlen(t):
    w = len(t.split())
    zeilen = [l.strip() for l in t.split('\n') if l.strip()]
    liste = [l for l in zeilen if re.match(r'^(-|\d+\.)\s', l)]
    absatz = [l for l in zeilen if not re.match(r'^(-|\d+\.)\s', l) and len(l.split()) >= 12]
    meta = re.compile(r'^(Das Buch|Laut Buch|Im Buch|Meyer|Die Quelle|Das Kapitel|Der Abschnitt|Abschnitt|Quelle|Nach Meyer|Laut)', re.I)
    klammern = re.findall(r'\((?:[^()]*?(?:S\. \d|Meyer/Junghans)[^()]*?)\)', t)
    kw = sum(len(k.split()) for k in klammern)
    zitate = [x for x in re.findall(r'«([^»]{3,400})»', t) if len(x.split()) >= 6]
    zw = sum(len(x.split()) for x in zitate)
    rumpf = re.sub(r'\([^()]*\)', '', ' '.join(absatz))
    saetze = [s for s in re.split(r'(?<=[.!?])\s+(?=[A-ZÄÖÜ«])', rumpf) if len(s.split()) > 3]
    lae = [len(s.split()) for s in saetze]
    passiv = sum(bool(re.search(r'\b(wird|werden|wurde|wurden)\b[^.]{0,80}\b(ge\w+t|ge\w+en|\w+iert)\b', s)) for s in saetze)
    return {
        'K1 Wörter gesamt': w,
        'K2 Seitenangaben «(S. …)»': len(re.findall(r'\(S\. \d', t)),
        'K3 voller Quellenname «Meyer/Junghans, Unterrichtsmethoden II»': len(re.findall(r'Meyer/Junghans, Unterrichtsmethoden II', t)),
        'K4 «das Buch» / «laut Buch» / «im Buch»': len(re.findall(r'\b(das|laut|im|Das) Buch(es)?\b', t)),
        'K5 Anteil Wörter in Quellenklammern': f'{kw / w:.0%} ({kw} Wörter)',
        'K6 Listenpunkte / Fliesstextabsätze': f'{len(liste)} / {len(absatz)}',
        'K7 Absätze, die mit Buch/Quelle beginnen': f'{sum(bool(meta.match(a)) for a in absatz)} ({sum(bool(meta.match(a)) for a in absatz) / len(absatz):.0%})',
        'K8 Anteil längerer wörtlicher Zitate (≥ 6 Wörter in «»)': f'{zw / w:.1%} ({len(zitate)} Stellen)',
        'K9 Satzlänge Ø / Median / Anteil > 25 Wörter': f'{st.mean(lae):.1f} / {st.median(lae)} / {sum(x > 25 for x in lae) / len(lae):.0%}',
        'K10 Sätze mit Passivmuster': f'{passiv / len(saetze):.0%}',
        'K11 Zitierformate': (f'«(S. x)» {len(re.findall(r"\(S\. \d", t))} · '
                              f'«(Meyer/Junghans, UM II, …, S. x)» {len(re.findall(r"\(Meyer/Junghans, Unterrichtsmethoden II, [^)]*S\. \d", t))} · '
                              f'«(9.5.4, S. x)» {len(re.findall(r"\(\d+\.\d[\d.]*, S\. \d", t))} · '
                              f'«Fundstelle:»-Zeilen {len(re.findall(r"Fundstelle:", t))}'),
        'K12 Hattie-Nennungen / davon mit kritischer Einordnung': (
            f'{len(re.findall(r"Hattie", t))} / '
            f'{len([m for m in re.finditer(r".{0,120}Hattie.{0,120}", t) if re.search(r"kriti|umstritten|Grenze|Vorsicht|einschränk", m.group(0), re.I)])}'),
    }


def abschnittsarten():
    kat = {'Ausführliche Karten': 0, 'Kurzkarten': 0, 'Verweislisten': 0, 'Qualitätschecks': 0,
           'Lese-/Aufbauhinweise, Übersichten': 0, 'Theorie/Einordnung (v. a. T0)': 0}
    for f in glob.glob(os.path.join(KARTEN, 'T*.md')):
        t = open(f, encoding='utf-8').read()
        for sek in re.split(r'^(?=## )', t, flags=re.M):
            h = sek.split('\n')[0]
            teile = re.split(r'^(?=### Karte )', sek, flags=re.M)
            kat['Ausführliche Karten'] += sum(len(c.split()) for c in teile[1:])
            w = len(teile[0].split())
            if 'Qualitätscheck' in h:
                kat['Qualitätschecks'] += w
            elif 'Verweis' in h:
                kat['Verweislisten'] += w
            elif 'Kurzkarte' in h:
                kat['Kurzkarten'] += w
            elif re.search(r'So sind|So ist|Übersicht|Lesehilfe|Hinweise|Vorbemerkung|Verzeichnis|Worum|Überblick', h) or not h.startswith('## '):
                kat['Lese-/Aufbauhinweise, Übersichten'] += w
            else:
                kat['Theorie/Einordnung (v. a. T0)'] += w
    return kat


def interne_vermerke(t):
    return {k: len(re.findall(p, t, flags=re.M)) for k, p in INTERNE_MUSTER.items()}


if __name__ == '__main__':
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    t = text_aus_docx(sys.argv[1])
    print('## Kennzahlen am Text der Word-Datei\n')
    for k, v in kennzahlen(t).items():
        print(f'- {k}: {v}')
    print('\n## Aufteilung der Kartendateien T0–T11 nach Abschnittsart (Wörter)\n')
    kat = abschnittsarten()
    tot = sum(kat.values())
    for k, v in kat.items():
        print(f'- {k}: {v} ({v / tot:.0%})')
    print(f'- Summe: {tot}')
    print('\n## Interne Vermerke (Treffer; Ziel in der Praxisfassung: 0)\n')
    for k, v in interne_vermerke(t).items():
        print(f'- {k}: {v}')

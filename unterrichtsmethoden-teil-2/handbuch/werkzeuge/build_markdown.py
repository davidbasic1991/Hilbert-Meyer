#!/usr/bin/env python3
"""Fügt Methodenlandkarte und Karten T0–T11 zu einer Markdown-Gesamtdatei zusammen.

Aufruf aus dem Repository-Wurzelordner:
    python3 unterrichtsmethoden-teil-2/handbuch/werkzeuge/build_markdown.py "<Stand-Zeile>"

Arbeitsfassung (Standard): liest karten/T*.md und M2-Methodenlandkarte.md und schreibt
handbuch/Methodenhandbuch-Arbeitsfassung.md.

Übergangsfassung für Lesende:
    python3 unterrichtsmethoden-teil-2/handbuch/werkzeuge/build_markdown.py --leser "<Stand-Zeile>"
liest die gefilterten Quellen aus handbuch/uebergangsfassung/quellen/ (erzeugt von
leserfilter.py), lässt Arbeitsvermerke und Quellenkommentare weg und schreibt
handbuch/uebergangsfassung/Methodenhandbuch-Uebergangsfassung.md.
Mit --quellen <Ordner> und --ziel <Datei> lassen sich Quell- und Zielpfad überschreiben.

Die Gesamtdatei ist eine erzeugte Kopie. Massgeblich bleiben karten/T*.md und
M2-Methodenlandkarte.md; Änderungen dort vornehmen und die Datei neu erzeugen.
"""
import argparse, os, re, sys

HIER = os.path.dirname(os.path.abspath(__file__))
TEIL2 = os.path.abspath(os.path.join(HIER, '..', '..'))
ap = argparse.ArgumentParser()
ap.add_argument('stand', nargs='?', default='')
ap.add_argument('--leser', action='store_true', help='Übergangsfassung für Lesende (ohne Arbeitsvermerke)')
ap.add_argument('--quellen', help='Ordner mit M2-Methodenlandkarte.md und karten/ (Standard: Arbeitsquellen bzw. bei --leser die gefilterten Quellen)')
ap.add_argument('--ziel', help='Zieldatei')
args = ap.parse_args()
stand = args.stand
LESER = args.leser
QUELLEN = os.path.abspath(args.quellen) if args.quellen else (
    os.path.join(TEIL2, 'handbuch', 'uebergangsfassung', 'quellen') if LESER else TEIL2)
ZIEL = os.path.abspath(args.ziel) if args.ziel else (
    os.path.join(TEIL2, 'handbuch', 'uebergangsfassung', 'Methodenhandbuch-Uebergangsfassung.md') if LESER
    else os.path.join(TEIL2, 'handbuch', 'Methodenhandbuch-Arbeitsfassung.md'))

karten = sorted((f for f in os.listdir(os.path.join(QUELLEN, 'karten')) if re.match(r'^T\d+-.*\.md$', f)),
                key=lambda f: int(re.match(r'^T(\d+)', f).group(1)))
teile = [('M2-Methodenlandkarte.md', 'Teil A · Methodenlandkarte')] + [(os.path.join('karten', f), None) for f in karten]

if LESER:
    kopf = ['# Methodenhandbuch Unterrichtsmethoden – Übergangsfassung', '', f'{stand}', '', '## Inhalt', '']
else:
    kopf = ['# Methodenhandbuch Unterrichtsmethoden – Arbeitsfassung', '',
            '> **Arbeitsfassung, nicht zur Weitergabe.** Enthält Prüf- und Projektvermerke. '
            'Erzeugte Gesamtdatei aus `M2-Methodenlandkarte.md` und `karten/T0` bis `T11`; '
            'Überarbeitung gemäss `../Abarbeitungsplan-Praxisfassung.md`.', '',
            f'{stand}', '', '## Inhalt', '']
inhalt, rumpf = [], []
for pfad, _ in teile:
    t = open(os.path.join(QUELLEN, pfad), encoding='utf-8').read().rstrip() + '\n'
    titel = next(l[2:].strip() for l in t.split('\n') if l.startswith('# '))
    anker = re.sub(r'[^\w\- ]', '', titel.lower()).strip().replace(' ', '-')
    inhalt.append(f'- [{titel}](#{anker})')
    rumpf += (['', '---', '', t] if LESER else ['', '---', '', f'<!-- Quelle: unterrichtsmethoden-teil-2/{pfad} -->', '', t])
os.makedirs(os.path.dirname(ZIEL), exist_ok=True)
open(ZIEL, 'w', encoding='utf-8').write('\n'.join(kopf + inhalt + rumpf))
print('geschrieben:', ZIEL, '| Teile:', len(teile))

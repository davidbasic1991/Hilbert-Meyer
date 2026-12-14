#!/usr/bin/env python3
"""Fügt Methodenlandkarte und Karten T0–T11 zu einer Markdown-Gesamtdatei zusammen.

Aufruf aus dem Repository-Wurzelordner:
    python3 unterrichtsmethoden-teil-2/handbuch/werkzeuge/build_markdown.py "<Stand-Zeile>"

Die Gesamtdatei ist eine erzeugte Kopie. Massgeblich bleiben karten/T*.md und
M2-Methodenlandkarte.md; Änderungen dort vornehmen und die Datei neu erzeugen.
"""
import os, re, sys

HIER = os.path.dirname(os.path.abspath(__file__))
TEIL2 = os.path.abspath(os.path.join(HIER, '..', '..'))
ZIEL = os.path.join(TEIL2, 'handbuch', 'Methodenhandbuch-Arbeitsfassung.md')
stand = sys.argv[1] if len(sys.argv) > 1 else ''

karten = sorted((f for f in os.listdir(os.path.join(TEIL2, 'karten')) if re.match(r'^T\d+-.*\.md$', f)),
                key=lambda f: int(re.match(r'^T(\d+)', f).group(1)))
teile = [('M2-Methodenlandkarte.md', 'Teil A · Methodenlandkarte')] + [(os.path.join('karten', f), None) for f in karten]

kopf = ['# Methodenhandbuch Unterrichtsmethoden – Arbeitsfassung', '',
        '> **Arbeitsfassung, nicht zur Weitergabe.** Enthält Prüf- und Projektvermerke. '
        'Erzeugte Gesamtdatei aus `M2-Methodenlandkarte.md` und `karten/T0` bis `T11`; '
        'Überarbeitung gemäss `../Abarbeitungsplan-Praxisfassung.md`.', '',
        f'{stand}', '', '## Inhalt', '']
inhalt, rumpf = [], []
for pfad, _ in teile:
    t = open(os.path.join(TEIL2, pfad), encoding='utf-8').read().rstrip() + '\n'
    titel = next(l[2:].strip() for l in t.split('\n') if l.startswith('# '))
    anker = re.sub(r'[^\w\- ]', '', titel.lower()).strip().replace(' ', '-')
    inhalt.append(f'- [{titel}](#{anker})')
    rumpf += ['', '---', '', f'<!-- Quelle: unterrichtsmethoden-teil-2/{pfad} -->', '', t]
open(ZIEL, 'w', encoding='utf-8').write('\n'.join(kopf + inhalt + rumpf))
print('geschrieben:', ZIEL, '| Teile:', len(teile))

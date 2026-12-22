#!/usr/bin/env python3
"""Führt die Teildateien praxisfassung/_teil-Tn-*.md zu einer Kapiteldatei zusammen.

Aufruf (aus unterrichtsmethoden-teil-2/):  python3 handbuch/werkzeuge/praxis_zusammenfuehren.py T2 [T3 ...]

- Kapiteltitel aus der H1 der Arbeitsfassung (karten/Tn-*.md), ohne «Methodenkarten».
- Reihenfolge: Einführung, «Auf einen Blick» (aus den Kurzprofilen), ausführliche Karten, Kurzkarten.
- Kartennummern werden zweistellig vereinheitlicht (T8-1 → T8-01).
- Zielname wie die Arbeitsfassung: praxisfassung/Tn-….md
"""
import glob
import os
import re
import sys

BASIS = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
PRAXIS = os.path.join(BASIS, 'praxisfassung')
KARTEN = os.path.join(BASIS, 'karten')


def zweistellig(text):
    return re.sub(r'\b(T\d{1,2})-(\d)\b(?!\.\d)', r'\1-0\2', text)


def bloecke(text):
    """Zerlegt in (art, inhalt): einfuehrung, karte, kurz."""
    teile = re.split(r'(?m)^(?=## )', text)
    aus = []
    for t in teile:
        if not t.strip():
            continue
        kopf = t.split('\n', 1)[0]
        if kopf.startswith('## Einführung'):
            aus.append(('einfuehrung', t))
        elif kopf.startswith('## Kurzkarten'):
            aus.append(('kurz', t.split('\n', 1)[1] if '\n' in t else ''))
        elif re.match(r'## T\d+-\d+', kopf):
            aus.append(('karte', t))
        else:
            aus.append(('kurz', t))  # z. B. Fortsetzung ohne Überschrift
    return aus


def gruppe(g):
    teile = sorted(glob.glob(os.path.join(PRAXIS, f'_teil-{g}-*.md')))
    if not teile:
        print(f'{g}: keine Teildateien', file=sys.stderr)
        return
    quelle = [f for f in glob.glob(os.path.join(KARTEN, f'{g}-*.md'))][0]
    h1 = open(quelle, encoding='utf-8').readline().strip()
    titel = re.sub(r'^#\s*(Methodenkarten\s*)?', '', h1)
    titel = re.sub(r'^(T\d+)\s*:\s*', r'\1 ', titel)
    if not titel.startswith(g):
        titel = f'{g} {titel}'
    einf, karten, kurz = [], [], []
    for f in teile:
        txt = zweistellig(open(f, encoding='utf-8').read())
        # Kurzkarten-Fortsetzungen ohne «## Kurzkarten»-Kopf, die mit ### beginnen
        if txt.lstrip().startswith('### '):
            kurz.append(txt.strip())
            continue
        for art, inh in bloecke(txt):
            {'einfuehrung': einf, 'karte': karten, 'kurz': kurz}[art].append(inh.strip())
    karten.sort(key=lambda k: int(re.match(r'## T\d+-(\d+)', k).group(1)))
    zeilen = []
    for k in karten:
        m = re.match(r'## (T\d+-\d+) (.+)\n+Kurzprofil: (.+)', k)
        if m:
            zeilen.append(f'| {m.group(1)} | {m.group(2).strip()} | {m.group(3).strip()} |')
    out = [f'# {titel}', '']
    if einf:
        out += ['\n\n'.join(einf), '']
    out += ['## Auf einen Blick', '', '| Nr. | Methode | Kurzprofil |', '|---|---|---|'] + zeilen + ['']
    out += ['\n\n'.join(karten), '']
    if kurz:
        out += ['## Kurzkarten', '', '\n\n'.join(kurz), '']
    ziel = os.path.join(PRAXIS, os.path.basename(quelle))
    text = re.sub(r'\n{3,}', '\n\n', '\n'.join(out)).rstrip() + '\n'
    open(ziel, 'w', encoding='utf-8').write(text)
    print(f'{g}: {len(karten)} Karten, {len(re.findall(r"(?m)^### T", "".join(kurz)))} Kurzkarten → {os.path.relpath(ziel, BASIS)}')


if __name__ == '__main__':
    for g in sys.argv[1:]:
        gruppe(g)

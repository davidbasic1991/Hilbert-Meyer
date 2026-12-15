#!/usr/bin/env python3
"""Leserfilter: erzeugt aus Arbeitsquellen (Markdown) bereinigte Quellen für Lesende.

Die Engine ist buchunabhängig. Alles Buchspezifische steht in einer Regeldatei
(Python-Modul), zum Beispiel ``leserfilter_regeln_methodenhandbuch.py``.

Aufruf (aus dem Repository-Wurzelordner):
    python3 unterrichtsmethoden-teil-2/handbuch/werkzeuge/leserfilter.py \
        --regeln unterrichtsmethoden-teil-2/handbuch/werkzeuge/leserfilter_regeln_methodenhandbuch.py \
        --quellen unterrichtsmethoden-teil-2 \
        --ziel unterrichtsmethoden-teil-2/handbuch/uebergangsfassung/quellen \
        --protokoll unterrichtsmethoden-teil-2/handbuch/uebergangsfassung/Filterprotokoll.md

Die Quellen werden nie verändert. Geschrieben werden nur die gefilterten Kopien
(gleiche relative Dateinamen) und das Protokoll.

Regeldatei: ein Modul mit
    TITEL      Titel des Protokolls (Text)
    DATEIEN    Liste relativer Dateinamen, in Buchreihenfolge
    REGELN     Liste von Regeln (Wörterbücher, siehe unten), werden der Reihe nach angewandt
    VERBOTEN   (optional) Liste von (Name, Regex) für Muster, die im Ergebnis nicht mehr
               vorkommen dürfen; ein Treffer lässt den Lauf scheitern.

Regeltypen (gemeinsame Schlüssel: ``datei`` = relativer Name oder weggelassen für alle
Dateien, ``erwartet`` = erwartete Zahl der Treffer insgesamt, ``grund`` = Begründung):
    drop_section  ``ebene`` (1 bis 6) und ``text`` der Überschrift (genau). Entfernt von der
                  Überschrift bis vor die nächste Überschrift gleicher oder höherer Ebene.
                  Mit ``trenner_davor: True`` entfällt auch eine unmittelbar davorstehende
                  Trennlinie ``---``.
    drop_line     ``zeile`` (ganze Zeile, genau, ohne Rand-Leerzeichen) oder ``regex``
                  (re.search auf die Zeile). Entfernt die Zeile.
    replace       ``alt`` (genauer Textteil) oder ``regex``; ``neu`` = Ersatz. Gezählt werden
                  die einzelnen Ersetzungen. Ersetzt wird zeilenweise.

Stimmt bei einer Regel die tatsächliche Trefferzahl nicht mit ``erwartet`` überein, bricht
der Filter mit Fehlermeldung ab und schreibt nichts. So fallen spätere Änderungen an den
Quellen auf, statt den Filter unbemerkt zu entwerten.
"""
import argparse
import importlib.util
import os
import re
import sys

sys.dont_write_bytecode = True  # keine __pycache__ neben der Regeldatei

KOPF = re.compile(r'^(#{1,6})\s+(.*?)\s*$')
FENCE = re.compile(r'^\s*(```|~~~)')


def lade_regeln(pfad):
    spec = importlib.util.spec_from_file_location('leserfilter_regeln', pfad)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    for n in ('TITEL', 'DATEIEN', 'REGELN'):
        if not hasattr(mod, n):
            sys.exit(f'Regeldatei {pfad}: «{n}» fehlt.')
    return mod


def woerter(zeilen):
    return sum(len(t.split()) for _, t in zeilen)


def kuerzen(s, n=110):
    s = s.replace('|', '\\|').replace('\n', ' ')
    return s if len(s) <= n else s[:n - 1] + '…'


def ueberschriften(zeilen):
    """Liefert (Index, Ebene, Text) aller Überschriften ausserhalb von Codeblöcken."""
    aus, im_code = [], False
    for i, (_, t) in enumerate(zeilen):
        if FENCE.match(t):
            im_code = not im_code
            continue
        if im_code:
            continue
        m = KOPF.match(t)
        if m:
            aus.append((i, len(m.group(1)), m.group(2)))
    return aus


def entferne(zeilen, weg):
    """Entfernt die Zeilen mit den Indizes in ``weg``. Stehen vor und nach einer entfernten
    Stelle Leerzeilen, bleibt nur eine davon (keine doppelten Leerzeilen durch den Schnitt)."""
    weg = set(weg)
    for i in sorted(weg):
        if i - 1 in weg:
            continue
        j = i
        while j in weg:
            j += 1
        if i - 1 >= 0 and j < len(zeilen) and not zeilen[i - 1][1].strip() and not zeilen[j][1].strip():
            weg.add(j)
    return [z for i, z in enumerate(zeilen) if i not in weg]


def wende_an(regel, zeilen):
    """Wendet eine Regel auf die Zeilenliste [(Originalzeile, Text)] an.

    Rückgabe: (neue Zeilenliste, Anzahl Treffer, Einzelheiten als Liste von Texten)
    """
    typ = regel['typ']
    if typ == 'drop_section':
        ebene, text = regel['ebene'], regel['text']
        koepfe = ueberschriften(zeilen)
        weg, einzel = set(), []
        for k, (i, e, t) in enumerate(koepfe):
            if e != ebene or t != text:
                continue
            ende = len(zeilen)
            for (j, e2, _) in koepfe[k + 1:]:
                if e2 <= ebene:
                    ende = j
                    break
            start = i
            if regel.get('trenner_davor'):
                s = i - 1
                while s >= 0 and not zeilen[s][1].strip():
                    s -= 1
                if s >= 0 and re.match(r'^-{3,}\s*$', zeilen[s][1]):
                    start = s
            weg.update(range(start, ende))
            einzel.append(f'Abschnitt «{"#" * ebene} {text}», Zeilen {zeilen[start][0]} bis {zeilen[ende - 1][0]} '
                          f'({woerter(zeilen[start:ende])} Wörter)')
        return entferne(zeilen, weg), len(einzel), einzel
    if typ == 'drop_line':
        if 'zeile' in regel:
            test = lambda t: t.strip() == regel['zeile'].strip()
        else:
            rx = re.compile(regel['regex'])
            test = lambda t: bool(rx.search(t))
        weg, einzel = set(), []
        for i, z in enumerate(zeilen):
            if test(z[1]):
                weg.add(i)
                einzel.append(f'Zeile {z[0]}: «{kuerzen(z[1])}» ({len(z[1].split())} Wörter)')
        return entferne(zeilen, weg), len(einzel), einzel
    if typ == 'replace':
        if 'alt' in regel:
            rx = re.compile(re.escape(regel['alt']))
            ersatz = lambda m: regel['neu']
        else:
            rx = re.compile(regel['regex'])
            ersatz = lambda m: m.expand(regel['neu'])
        neu, n, zl = [], 0, []
        for (nr, t) in zeilen:
            t2, k = rx.subn(ersatz, t)
            if k:
                n += k
                zl.append(str(nr))
            neu.append((nr, t2))
        bez = regel.get('alt', regel.get('regex'))
        leer = ' (entfällt)' if regel['neu'] == '' else ''
        einzel = [f'«{kuerzen(bez, 90)}» → «{kuerzen(regel["neu"], 90)}»{leer}: {n}× in Zeile {", ".join(zl)}'] if n else []
        return neu, n, einzel
    sys.exit(f'Unbekannter Regeltyp: {typ}')


def beschreibe(regel):
    return regel.get('grund', '')


def main():
    ap = argparse.ArgumentParser(description='Leserfilter (generisch, regelgesteuert)')
    ap.add_argument('--regeln', required=True, help='Regeldatei (Python-Modul)')
    ap.add_argument('--quellen', required=True, help='Wurzelordner der Arbeitsquellen')
    ap.add_argument('--ziel', required=True, help='Ordner für die gefilterten Quellen')
    ap.add_argument('--protokoll', required=True, help='Pfad der Protokolldatei (Markdown)')
    a = ap.parse_args()

    R = lade_regeln(a.regeln)
    dateien = list(R.DATEIEN)
    daten = {}
    for f in dateien:
        p = os.path.join(a.quellen, f)
        if not os.path.isfile(p):
            sys.exit(f'Quelldatei fehlt: {p}')
        text = open(p, encoding='utf-8').read()
        daten[f] = [(i + 1, t) for i, t in enumerate(text.split('\n'))]
    vorher = {f: woerter(daten[f]) for f in dateien}

    fehler, log = [], {f: [] for f in dateien}
    for nr, regel in enumerate(R.REGELN, 1):
        ziel = [regel['datei']] if regel.get('datei') else dateien
        for f in ziel:
            if f not in daten:
                fehler.append(f'Regel {nr}: Datei «{f}» ist nicht in DATEIEN.')
        gesamt, details = 0, []
        for f in ziel:
            if f not in daten:
                continue
            w0 = woerter(daten[f])
            daten[f], n, einzel = wende_an(regel, daten[f])
            if n:
                log[f].append({'typ': regel['typ'], 'n': n, 'einzel': einzel, 'grund': beschreibe(regel),
                               'woerter': w0 - woerter(daten[f]), 'regel': nr})
            gesamt += n
            details += einzel
        if gesamt != regel['erwartet']:
            fehler.append(f'Regel {nr} ({regel["typ"]}, {regel.get("datei", "alle Dateien")}): erwartet {regel["erwartet"]} '
                          f'Treffer, gefunden {gesamt}. Regel: {regel.get("text") or regel.get("zeile") or regel.get("alt") or regel.get("regex")!r}')

    # Rückstände prüfen
    for name, rx in getattr(R, 'VERBOTEN', []):
        r = re.compile(rx, re.M)
        for f in dateien:
            for nr_, t in daten[f]:
                m = r.search(t)
                if m:
                    fehler.append(f'Verbotenes Muster «{name}» in {f}, Zeile {nr_}: …{t[max(0, m.start() - 40):m.end() + 40]}…')

    if fehler:
        print('FILTER FEHLGESCHLAGEN (nichts geschrieben):', file=sys.stderr)
        for e in fehler:
            print(' -', e, file=sys.stderr)
        sys.exit(1)

    # Schreiben
    nachher = {}
    for f in dateien:
        zl = [t for _, t in daten[f]]
        while zl and not zl[-1].strip():
            zl.pop()
        out = '\n'.join(zl) + '\n'
        nachher[f] = len(out.split())
        p = os.path.join(a.ziel, f)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        open(p, 'w', encoding='utf-8').write(out)

    # Protokoll
    L = [f'# {R.TITEL}', '',
         'Erzeugt von `werkzeuge/leserfilter.py` mit den Regeln aus '
         f'`werkzeuge/{os.path.basename(a.regeln)}`. Die Arbeitsquellen bleiben unverändert; '
         'die gefilterten Kopien liegen in `quellen/`. Zeilennummern beziehen sich auf die Arbeitsquellen.',
         '',
         f'Regeln: {len(R.REGELN)} (alle mit erwarteter Trefferzahl; jede Abweichung bricht den Lauf ab). '
         f'Treffer insgesamt: {sum(e["n"] for f in dateien for e in log[f])}.', '',
         '## Übersicht je Datei', '',
         '| Datei | Wörter vorher | Wörter nachher | entfernt | Abschnitte | Zeilen | Ersetzungen |', '|---|---|---|---|---|---|---|']
    tot = [0, 0, 0, 0, 0]
    for f in dateien:
        ab = sum(e['n'] for e in log[f] if e['typ'] == 'drop_section')
        zl = sum(e['n'] for e in log[f] if e['typ'] == 'drop_line')
        er = sum(e['n'] for e in log[f] if e['typ'] == 'replace')
        L.append(f'| `{f}` | {vorher[f]} | {nachher[f]} | {vorher[f] - nachher[f]} | {ab} | {zl} | {er} |')
        for k, v in enumerate((vorher[f], nachher[f], ab, zl, er)):
            tot[k] += v
    L.append(f'| **Summe** | {tot[0]} | {tot[1]} | {tot[0] - tot[1]} | {tot[2]} | {tot[3]} | {tot[4]} |')
    L += ['', 'Wörter werden als durch Leerraum getrennte Einheiten gezählt (`split()`); '
          'Ersetzungen können die Zahl leicht verändern.', '', '## Einzelheiten je Datei']
    for f in dateien:
        L += ['', f'### `{f}`', '']
        if not log[f]:
            L.append('Keine Eingriffe.')
            continue
        for e in log[f]:
            bez = {'drop_section': 'Abschnitt entfernt', 'drop_line': 'Zeile entfernt', 'replace': 'Ersetzung'}[e['typ']]
            kopf = f'- **{bez}** (Regel {e["regel"]}, {e["n"]} Treffer, Wörter {-e["woerter"]:+d})'
            if e['grund']:
                kopf += f': {e["grund"]}'
            L.append(kopf)
            for x in e['einzel']:
                L.append(f'  - {x}')
    os.makedirs(os.path.dirname(os.path.abspath(a.protokoll)), exist_ok=True)
    open(a.protokoll, 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    print(f'Filter ok: {len(dateien)} Dateien, {len(R.REGELN)} Regeln, {tot[2]} Abschnitte, {tot[3]} Zeilen, '
          f'{tot[4]} Ersetzungen; Wörter {tot[0]} -> {tot[1]}')


if __name__ == '__main__':
    main()

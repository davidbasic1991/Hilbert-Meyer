#!/usr/bin/env python3
"""Erweiterte Prüftests für die Praxisfassungen (unabhängige Prüfung, 15.12.2026).

Ergänzt die Messskripte messung.py (Methodenhandbuch und Gesamthandbuch) um die Tests,
die in den Abarbeitungsplänen nur geplant waren:

  T6 / G-T6   Vorlage: Pflichtabschnitte je Einheit
  T9 / G-T9   Zahlen- und Namensabgleich je Einheit (Arbeitsfassung -> Praxisfassung)
  T11 / G-T11 8-Wort-Abgleich (normalisiert) gegen Arbeitsfassung und Quelltext
  T13 / G-T13 Verweise auflösbar
  T2/T4, G-T2/G-T4/G-T3  Zählung ohne Belegzeilen und ohne «Was die Forschung sagt»
  T7 / G-T7   Satzlänge je Datei (ohne Belegzeilen)

Aufruf aus dem Repository-Wurzelordner:
  python3 etappe-4/pruefung/werkzeuge/pruefe_erweitert.py gh  > ausgabe.md
  python3 etappe-4/pruefung/werkzeuge/pruefe_erweitert.py mh  > ausgabe.md

Nur lesend. Benötigt pdftotext (für den Buchtext beim Methodenhandbuch).
"""
import glob
import os
import re
import statistics as st
import subprocess
import sys

ROOT = os.getcwd()

# ---------------------------------------------------------------- Hilfen

def lies(p):
    return open(os.path.join(ROOT, p), encoding='utf-8').read()


def ist_belegzeile(z):
    z = z.strip().lstrip('>').strip()
    return bool(re.match(r'^\*?(Belege|Fundstelle|Hintergrund)\s*:', z))


def pk(pf):
    """Kapitelpräfix von Teil 3 in der Praxisfassung (2 alt, 3 neu)."""
    return '3' if re.search(r'^## 3\.1 ', pf, flags=re.M) else '2'


def ohne_belege(t):
    """Text ohne Belegzeilen, ohne Abschnitte «Was die Forschung sagt» und ohne Kasten-Zitatblock."""
    aus, skip, lvl = [], False, 0
    for z in t.split('\n'):
        m = re.match(r'^(#{2,6}) ', z)
        if m:
            if skip and len(m.group(1)) <= lvl:
                skip = False
            if re.search(r'Was die Forschung sagt', z):
                skip, lvl = True, len(m.group(1))
                continue
        if skip or ist_belegzeile(z):
            continue
        aus.append(z)
    return '\n'.join(aus)


def plain(t):
    t = re.sub(r'<!--.*?-->', '', t, flags=re.S)
    t = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', t)
    t = re.sub(r'\*\*|__|`', '', t)
    t = re.sub(r'(?<!\w)\*(?!\s)|(?<!\s)\*(?!\w)', '', t)
    t = re.sub(r'^\s*\|?[-:| ]{3,}\|?\s*$', '', t, flags=re.M)
    t = re.sub(r'^\s*>\s?', '', t, flags=re.M)
    t = re.sub(r'^#{1,6} ', '', t, flags=re.M)
    return t


def saetze(t):
    zeilen = [l.strip() for l in plain(t).split('\n') if l.strip()]
    absatz = [l for l in zeilen if not re.match(r'^(-|\d+\.)\s|\|', l) and len(l.split()) >= 12]
    rumpf = re.sub(r'\([^()]*\)', '', ' '.join(absatz))
    return [s for s in re.split(r'(?<=[.!?])\s+(?=[A-ZÄÖÜ«])', rumpf) if len(s.split()) > 3]


def satzstat(t):
    lae = [len(s.split()) for s in saetze(t)]
    if not lae:
        return '–'
    return f'Ø {st.mean(lae):.1f} · Median {st.median(lae)} · > 25 W. {sum(x > 25 for x in lae) / len(lae):.0%} (n={len(lae)})'


ZAHL = re.compile(r'(?<![\w.,])(\d+(?:[.,]\d+)?)(?![\w])')


def zahlen(t):
    t = t.replace(' ', ' ').replace('−', '-')
    out = set()
    for m in ZAHL.finditer(t):
        z = m.group(1).replace('.', ',') if re.match(r'^\d+\.\d+$', m.group(1)) and not re.match(r'^\d+\.\d$', m.group(1)) else m.group(1)
        out.add(z.replace('.', ','))
    return out


NAME_RE = re.compile(r'\b([A-ZÄÖÜ][a-zäöüß]+(?:-[A-ZÄÖÜ][a-zäöüß]+)?)(?:\s*(?:&|und|/)\s*[A-ZÄÖÜ][a-zäöüß]+)?(?:\s+et al\.)?,?\s*\(?((?:19|20)\d\d)\b')
NICHTNAMEN = set('Auflage Stand Jahr Jahre Jahren Klasse Seit Ab Bis Im In Von Um Nach Studie Studien Ende Anfang Seite Lektion Kapitel Mai Juni April März Januar Februar Juli August September Oktober November Dezember Schuljahr PISA TIMSS IGLU Bericht Kap Merkmal Teil Abschnitt Erstauflage Cornelsen Berlin Ausgabe Druck Vorwort Neuauflage Unterrichtsplanung Unterricht Unterrichtsmethoden Gesamt Hattie-Studie Diskussion Blog Robert'.split())


def namen(t):
    out = set()
    for m in NAME_RE.finditer(t):
        n = m.group(1)
        if n not in NICHTNAMEN:
            out.add(n)
    return out


def norm_woerter(t):
    t = plain(t).lower().replace('ß', 'ss')
    t = re.sub(r'[^a-zäöü0-9\s]', ' ', t)
    return t.split()


def ngramme(woerter, n=8):
    return {' '.join(woerter[i:i + n]): i for i in range(len(woerter) - n + 1)}


def treffer_passagen(praxis_text, ref_sets, n=8):
    """Zusammenhängende Passagen der Praxisfassung, deren 8-Gramme in einer Referenz stehen."""
    w = norm_woerter(praxis_text)
    pos = []
    for i in range(len(w) - n + 1):
        g = ' '.join(w[i:i + n])
        quellen = [name for name, s in ref_sets.items() if g in s]
        if quellen:
            pos.append((i, quellen))
    passagen, akt = [], None
    for i, q in pos:
        if akt and i <= akt[1] + 1:
            akt[1] = i
            akt[2].update(q)
        else:
            if akt:
                passagen.append(akt)
            akt = [i, i, set(q)]
    if akt:
        passagen.append(akt)
    return [(' '.join(w[a:b + n]), sorted(q), b + n - a) for a, b, q in passagen]


def einheiten(t, kopf_re):
    """Teilt einen Text an Überschriften, die kopf_re treffen; Schlüssel = Gruppe 1.
    Eine Einheit endet an der nächsten Überschrift gleicher oder höherer Ebene."""
    erg, key, buf, lvl = {}, None, [], 9
    for z in t.split('\n'):
        m = re.match(kopf_re, z)
        h = re.match(r'^(#{1,6}) ', z)
        if m:
            if key:
                erg[key] = erg.get(key, '') + '\n'.join(buf)
            key, buf, lvl = m.group(1), [z], len(h.group(1)) if h else 9
        elif key and h and len(h.group(1)) <= lvl:
            erg[key] = erg.get(key, '') + '\n'.join(buf)
            key, buf = None, []
        elif key:
            buf.append(z)
    if key:
        erg[key] = erg.get(key, '') + '\n'.join(buf)
    return erg


def abschnitt_bis(t, start_re, ende_re):
    m = re.search(start_re, t, flags=re.M)
    if not m:
        return ''
    rest = t[m.start():]
    nl = rest.find('\n') + 1 or len(rest)
    e = re.search(ende_re, rest[nl:], flags=re.M)
    return rest[:nl + e.start()] if e else rest

# ---------------------------------------------------------------- Gesamthandbuch

GH_AF = 'etappe-4/Gesamthandbuch_Quellen-Meyer.md'
GH_PF = 'etappe-4/praxisfassung/Gesamthandbuch-Praxisfassung.md'
GH_NOTIZEN = ['etappe-1/N1-was-ist-guter-unterricht.md', 'etappe-1/N2-unterrichtsmethoden-1.md',
              'etappe-1/N3-unterrichtsmethoden-2.md', 'etappe-1/N4-unterrichtsplanung.md']


def gh_einheiten():
    af, pf = lies(GH_AF), lies(GH_PF)
    zu = []  # (Name, AF-Text, PF-Text)
    zu.append(('Teil 0 Einstieg', abschnitt_bis(af, r'^# Teil 0', r'^# Teil 1'), abschnitt_bis(pf, r'^# Teil 0', r'^# Teil 1')))
    for i in range(1, 6):
        zu.append((f'Summary {i}', abschnitt_bis(af, rf'^### {i}\. ', r'^#{1,3} '), abschnitt_bis(pf, rf'^## {i}\. ', r'^#{1,2} ')))
    zu.append(('Leitfaden 0 (So nutzt du)', abschnitt_bis(af, r'^## 5\.0', r'^## '), abschnitt_bis(pf, r'^## 2\.0', r'^## ')))
    for s in range(0, 11):
        zu.append((f'Schritt {s}', abschnitt_bis(af, rf'^### Schritt {s}:', r'^#{1,3} '), abschnitt_bis(pf, rf'^### Schritt {s}:', r'^#{1,3} ')))
    for k in range(1, 11):
        zu.append((f'Kap. 2.{k}', abschnitt_bis(af, rf'^## 2\.{k} ', r'^#{1,2} '), abschnitt_bis(pf, rf'^## {pk(pf)}\.{k} ', r'^#{1,2} ')))
    zu.append(('AF Teil 3 Unterrichtsplanung (G-E7 -> Leitfaden)', abschnitt_bis(af, r'^# Teil 3', r'^# Teil 4'), abschnitt_bis(pf, r'^# Teil 2', r'^# Teil 3')))
    zu.append(('Glossar', abschnitt_bis(af, r'^# Teil 4', r'^# Teil 5'), abschnitt_bis(pf, r'^# Teil 4', r'^# Teil 5')))
    zu.append(('Gesamtcheckliste', abschnitt_bis(af, r'^## 6\.1', r'^## '), abschnitt_bis(pf, r'^## 5\.1', r'^## ')))
    zu.append(('Planungsraster', abschnitt_bis(af, r'^## 6\.2', r'^## '), abschnitt_bis(pf, r'^## 5\.2', r'^## ')))
    zu.append(('Anhang 6.4 Wortlautlisten -> Werkzeuge 5.3/5.4', abschnitt_bis(af, r'^## 6\.4', r'^# '), abschnitt_bis(pf, r'^## 5\.3', r'^# ')))
    zu.append(('Quellen', abschnitt_bis(af, r'^## 6\.3', r'^## '), abschnitt_bis(pf, r'^# Teil 6', r'^# ')))
    return af, pf, zu


GH_SCHRITT_PFLICHT = {
    'Worum es geht': r'^#### Worum es geht',
    'Leitfragen': r'^#### Leitfragen',
    'So gehst du vor': r'^#### So gehst du vor',
    'Typische Stolpersteine': r'^#### Typische Stolpersteine',
    'Werkzeug': r'^#### (Passende )?Werkzeug',
    'Hintergrund-Verweis': r'^\*?Hintergrund:',
    'Belegzeile': r'^\*?Belege:',
}
GH_KERN_PFLICHT = {
    'Kernaussage': r'^(#{3,5} Kernaussage|\*\*Kernaussage:\*\*)',
    'Was heisst das für meinen Unterricht?': r'Was heisst das für meinen Unterricht',
    'Belegzeile': r'^\*?Belege:',
}


def gh_tests():
    af, pf, zu = gh_einheiten()
    print('# Erweiterte Prüfung Gesamthandbuch\n')
    print(f'Arbeitsfassung: `{GH_AF}` · Praxisfassung: `{GH_PF}`\n')

    print('## Zuordnungstabelle (Einheit Praxisfassung -> Arbeitsfassung) und Umfang\n')
    print('| Einheit | Wörter AF | Wörter PF | PF/AF |')
    print('|---|---|---|---|')
    for n, a, p in zu:
        wa, wp = len(a.split()), len(p.split())
        print(f'| {n} | {wa} | {wp} | {wp / wa:.0%} |' if wa else f'| {n} | {wa} | {wp} | – |')

    # G-T6
    print('\n## G-T6 Vorlagen\n')
    print('### Leitfaden-Schritte (Vorlage 5.2)\n')
    print('| Schritt | ' + ' | '.join(GH_SCHRITT_PFLICHT) + ' | Teilüberschriften Ist |')
    print('|---|' + '---|' * (len(GH_SCHRITT_PFLICHT) + 1))
    ok_n = 0
    for s in range(11):
        t = abschnitt_bis(pf, rf'^### Schritt {s}:', r'^#{1,3} (?!Schritt {s}:)')
        res = [bool(re.search(p, t, flags=re.M)) for p in GH_SCHRITT_PFLICHT.values()]
        ok_n += all(res)
        ist = ', '.join(re.findall(r'^#### (.+)$', t, flags=re.M))
        print(f'| {s} | ' + ' | '.join('ja' if r else '**nein**' for r in res) + f' | {ist} |')
    print(f'\nSchritte mit allen Pflichtteilen: {ok_n} / 11\n')
    print('### Kernaussagen-Abschnitte (Vorlage 5.3), je Kapitel 2.1–2.10 und je «Merkmal»\n')
    print('| Abschnitt | ' + ' | '.join(GH_KERN_PFLICHT) + ' |')
    print('|---|' + '---|' * len(GH_KERN_PFLICHT))
    teil3 = abschnitt_bis(pf, r'^# Teil 3', r'^# Teil 4')
    eh = []
    for k in range(1, 11):
        eh.append((f'Kap. {pk(pf)}.{k}', abschnitt_bis(teil3, rf'^## {pk(pf)}\.{k} ', r'^## ')))
    for m in re.finditer(r'^### (Merkmal \d+)[^\n]*', teil3, flags=re.M):
        eh.append((m.group(1), abschnitt_bis(teil3[m.start():], r'^### Merkmal', r'^#{2,3} ')))
    okk = 0
    for n, t in eh:
        res = [bool(re.search(p, t, flags=re.M)) for p in GH_KERN_PFLICHT.values()]
        # Kästen «Was heisst das …» stehen (wie in der AF) je Kapitel, nicht je Merkmal
        pflicht = [r for r, name in zip(res, GH_KERN_PFLICHT) if not (n.startswith('Merkmal') and name.startswith('Was heisst'))]
        okk += all(pflicht)
        print(f'| {n} | ' + ' | '.join(('ja' if r else ('(je Kapitel)' if n.startswith('Merkmal') and name.startswith('Was heisst') else '**nein**')) for r, name in zip(res, GH_KERN_PFLICHT)) + ' |')
    print(f'\nAbschnitte mit allen Pflichtteilen: {okk} / {len(eh)}\n')

    # G-T2/T3/T4/T7 ohne Belegzeilen
    print('## G-T2 / G-T3 / G-T4 / G-T7 im Fliesstext (ohne Belegzeilen und «Was die Forschung sagt»)\n')
    fl = ohne_belege(pf)
    w = len(plain(fl).split())
    kl = [k for k in re.findall(r'\((?:[^()]*?(?:\bMeyer\b|Q[1-4]|S\.\s?\d|Kap\.|Lektion)[^()]*?)\)', fl) if not k.startswith('(→')]
    kw = sum(len(k.split()) for k in kl)
    erz = re.findall(r'\b(Meyer (?:nennt|unterscheidet|beschreibt|betont|schreibt|zeigt|fordert|empfiehlt|spricht|sieht|warnt|definiert|fasst|stellt|hält|plädiert|verweist|bezeichnet|versteht|rät)|(?:so|laut|nach|betont|beschreibt|nennt|unterscheidet) Meyer|Meyer zufolge|(?:das|laut|im) Buch|die Quelle|(?:Guter Unterricht|Unterrichtsmethoden I{1,2}|Unterrichtsplanung)\*? (?:argumentiert|fasst|nennt|beschreibt|betont|unterscheidet|zeigt|ergänzt|spricht|führt|stellt|bietet|liefert|schlägt|geht|definiert|nimmt|verwendet|sagt))\b', fl)
    sei = re.findall(r'\bS\.\s?\d', fl)
    print(f'- Wörter Fliesstext: {w}')
    print(f'- G-T2 Quellenklammern im Fliesstext: {len(kl)}; Seitenangaben «S. x» im Fliesstext: {len(sei)}')
    for k in kl[:15]:
        print(f'  - `{k[:120]}`')
    print(f'- G-T4 Anteil Wörter in Quellenklammern im Fliesstext: {kw / w:.2%}')
    print(f'- G-T3 Quelle als Erzähler im Fliesstext: {len(erz)}')
    mey = re.findall(r'[^.\n]{0,60}\bMeyers?\b[^.\n]{0,60}', fl)
    print(f'- Nennungen «Meyer/Meyers» im Fliesstext insgesamt: {len(mey)}')
    print('\n### G-T7 Satzlänge je Teil (Fliesstext)\n')
    for tn in ['Teil 0', 'Teil 1', 'Teil 2', 'Teil 3', 'Teil 4', 'Teil 5']:
        t = abschnitt_bis(pf, rf'^# {tn}', r'^# Teil')
        print(f'- {tn}: {satzstat(ohne_belege(t))}')
    print(f'- Gesamt: {satzstat(fl)}')

    # G-T5 Belegzeilen
    print('\n## G-T5 Belegzeilen\n')
    bel = [z.strip() for z in pf.split('\n') if re.match(r'^\s*>?\s*\*?Belege:', z)]
    print(f'- Belegzeilen: {len(bel)}')
    formate = {}
    for b in bel:
        for teil in re.sub(r'^\s*>?\s*\*?Belege:\s*', '', b).rstrip('*.').split(';'):
            f = re.sub(r'\d+', '#', teil.strip())
            f = re.sub(r'#(?:[–-]#)?(?:, #(?:[–-]#)?)*', '#', f)
            f = re.sub(r'(Kap\.|Merkmale?|Lektion|Abschn\.|Station|Teilmerkmal|Vorwort)[^,;]*', r'\1 …', f)
            formate[f[:80]] = formate.get(f[:80], 0) + 1
    print(f'- normalisierte Belegformen: {len(formate)}')
    for f, n in sorted(formate.items(), key=lambda x: -x[1])[:30]:
        print(f'  - {n} × `{f}`')
    # Abschnitte (## / ###) ohne Belegzeile
    print('\n### Abschnitte der Ebene ## ohne eigene Belegzeile\n')
    for m in re.finditer(r'^(##) (?!#)(.+)$', pf, flags=re.M):
        t = abschnitt_bis(pf[m.start():], r'^## ', r'^#{1,2} ')
        if not re.search(r'^\s*>?\s*\*?Belege:', t, flags=re.M):
            print(f'- {m.group(2)[:90]}')

    # G-T9
    print('\n## G-T9 Zahlen- und Namensabgleich je Einheit\n')
    print('Sachzahlen der Arbeitsfassungseinheit (Belegklammern und Belegzeilen ausgenommen), die in der Praxisfassung **weder in der Einheit noch sonst im Buch** vorkommen, mit Kontext. Seitenzahlen werden in SA4 geprüft.\n')
    pf_alle_z, pf_alle_n = zahlen(pf), namen(pf) | set(re.findall(r'\b[A-ZÄÖÜ][a-zäöüß]+\b', pf))
    for n, a, p in zu:
        a_sach = re.sub(r'\([^()]*(?:S\.\s?\d|Lektion|Kap\.|Merkmal|Abschn)[^()]*\)', ' ', a)
        a_sach = re.sub(r'^\s*>?\s*\*?Belege:.*$', ' ', a_sach, flags=re.M)
        za, zp = zahlen(a_sach), zahlen(p)
        fehl_e = sorted(za - zp, key=lambda x: float(x.replace(',', '.')))
        fehl_g = [x for x in fehl_e if x not in pf_alle_z]
        kontext = []
        for x in fehl_g:
            mm = re.search(r'(?<![\w.,])' + re.escape(x).replace(',', '[.,]') + r'(?![\w])', a_sach)
            if mm:
                kontext.append(f'{x} «…{a_sach[max(0, mm.start()-60):mm.end()+40].replace(chr(10), " ")}…»')
        na = namen(a)
        nf = sorted(x for x in na if x not in pf_alle_n)
        print(f'### {n}\n')
        print(f'- Sachzahlen AF (ohne Belegklammern) {len(za)} · fehlen in Einheit {len(fehl_e)} · fehlen im ganzen Buch {len(fehl_g)}')
        for k in kontext:
            print(f'  - {k}')
        print(f'- Namen mit Jahreszahl in AF: {", ".join(sorted(na)) or "–"}')
        print(f'- davon in PF nirgends genannt: {", ".join(nf) or "–"}\n')

    # G-T11
    print('## G-T11 8-Wort-Übereinstimmungen\n')
    refs = {'Arbeitsfassung': set(ngramme(norm_woerter(af))),
            **{os.path.basename(p)[:2]: set(ngramme(norm_woerter(lies(p)))) for p in GH_NOTIZEN}}
    pas = treffer_passagen(pf, refs)
    nur_n = [x for x in pas if any(q.startswith('N') for q in x[1])]
    print(f'- Passagen mit ≥ 8 gleichen Wörtern in Folge: {len(pas)} (davon auch in N1–N4: {len(nur_n)})')
    print(f'- Längste Passage: {max((x[2] for x in pas), default=0)} Wörter\n')
    print('| Länge | Referenz | Passage (normalisiert) |')
    print('|---|---|---|')
    for txt, q, L in sorted(pas, key=lambda x: -x[2]):
        print(f'| {L} | {", ".join(q)} | {txt[:220]} |')

    # G-T13
    print('\n## G-T13 Verweise\n')
    kap = set(re.findall(r'^## ([23]\.\d+) ', pf, flags=re.M))
    pf_ref = ohne_belege(pf)  # Belegzeilen nennen Buchkapitel, keine internen Verweise
    schritte = set(re.findall(r'^### Schritt (\d+):', pf, flags=re.M))
    werkz = set(re.findall(r'^## (5\.\d)', pf, flags=re.M))
    glossar = {g.strip().lower() for g in re.findall(r'^### \d+\. (.+)$', abschnitt_bis(pf, r'^# Teil 4', r'^# Teil 5'), flags=re.M)}
    karten = set(re.findall(r'\b(T\d{1,2}-\d{1,2})\b', lies('unterrichtsmethoden-teil-2/M2-Methodenlandkarte.md')))
    probleme, n_ref = [], 0
    for m in re.finditer(r'Kap\. ([23]\.\d+)|Kap\. [23]\.\d+ und ([23]\.\d+)', pf_ref):
        n_ref += 1
        k = m.group(1) or m.group(2)
        if k not in kap:
            probleme.append(f'Kap. {k}')
    for m in re.finditer(r'Teil 3,? Kap\.? ([\d., und–-]+)', pf_ref):
        for k in re.findall(r'[23]\.\d+', m.group(1)):
            n_ref += 1
            if k not in kap:
                probleme.append(f'Teil 3 Kap. {k}')
    for m in re.finditer(r'(?:→|Schritt|Schritte) (\d{1,2})\b', pf):
        n_ref += 1
        if m.group(1) not in schritte:
            probleme.append(f'Schritt {m.group(1)}: …{pf[max(0, m.start()-40):m.end()+20]!r}')
    for m in re.finditer(r'\b(T\d{1,2}-\d{1,2})\b', pf):
        n_ref += 1
        if m.group(1) not in karten:
            probleme.append(f'Methodenkarte {m.group(1)} nicht in M2-Methodenlandkarte')
    for m in re.finditer(r'Teil 5,? (?:Abschn\.? )?(5\.\d)', pf):
        n_ref += 1
        if m.group(1) not in werkz:
            probleme.append(f'Teil 5 {m.group(1)}')
    for m in re.finditer(r'Glossar: ([^*\n]+)', pf):
        for g in m.group(1).rstrip('.').split(','):
            n_ref += 1
            g = g.strip().rstrip('.').lower()
            if g and not any(g in x or x in g for x in glossar):
                probleme.append(f'Glossarbegriff «{g}» fehlt im Glossar')
    print(f'- geprüfte Verweise: {n_ref} · nicht auflösbar: {len(probleme)}')
    for p in probleme:
        print(f'  - {p}')
    # Kartenzuordnung prüfen: Titel in M2
    m2 = lies('unterrichtsmethoden-teil-2/M2-Methodenlandkarte.md')
    print('\n### Methodenkarten-Verweise mit Kontext und Kartentitel laut Landkarte\n')
    titel = {}
    for z in m2.split('\n'):
        mm = re.match(r'^\|\s*(?:\[)?(T\d{1,2}-\d{2})(?:\])?[^|]*\|\s*([^|]+)\|', z)
        if mm and mm.group(1) not in titel:
            titel[mm.group(1)] = mm.group(2).strip()
    for m in re.finditer(r'\b(T\d{1,2}-\d{1,2})\b', pf):
        ctx = pf[max(0, m.start() - 90):m.start()].split('\n')[-1]
        print(f'- {m.group(1)} ({titel.get(m.group(1), "?")[:50]}) ← …{ctx[-90:]}')

    # G-T16
    print('\n## G-T16 Technik (Markdown-Quelle)\n')
    print(f'- abgebrochene Sätze «: (»: {len(re.findall(r":\s*\(", fl))}')
    print(f'- «ß»: {pf.count("ß")}')
    print(f'- Guillemets «»: {pf.count("«")}/{pf.count("»")} · deutsche/englische Anführungszeichen: {len(re.findall(r"[„“”]", pf))}')
    print(f'- «Schüler*innen»: {pf.count("Schüler*innen")} · «Schülerinnen und Schüler»: {pf.count("Schülerinnen und Schüler")} · «Lernende»: {len(re.findall(r"Lernende", pf))}')


# ---------------------------------------------------------------- Methodenhandbuch (T5-Probe)

MH_AF = 'unterrichtsmethoden-teil-2/karten/T5-Arbeitsblaetter-und-Kooperatives-Lernen.md'
MH_PF = 'unterrichtsmethoden-teil-2/praxisfassung/T5-Arbeitsblaetter-und-Kooperatives-Lernen.md'
MH_PFLICHT = {
    'Kurzprofil': r'Kurzprofil:',
    'Worum geht es?': r'^### Worum geht es\?\s*$',
    'Wann passt es?': r'^### Wann passt es\?\s*$',
    "So geht's": r"^### So geht['’]s",
    'Material und Vorbereitung': r'^### Material und Vorbereitung',
    'Darauf achten': r'^### Darauf achten',
    'Fundstelle': r'Fundstelle:',
}


def buchtext():
    pdf = os.path.join(ROOT, '9783589168446 (reduced).pdf')
    return subprocess.run(['pdftotext', pdf, '-'], capture_output=True, text=True, check=True).stdout


def mh_tests():
    af, pf = lies(MH_AF), lies(MH_PF)
    ea = einheiten(af, r'^### (?:Karte|Kurzkarte) (T5-\d\d)')
    ep = einheiten(pf, r'^## (T5-\d\d)')
    print('# Erweiterte Prüfung Methodenhandbuch, T5-Probe\n')
    print('## Zuordnungstabelle und Umfang\n')
    print('| Karte | Wörter AF | Wörter PF | PF/AF | Sätze Ø / > 25 |')
    print('|---|---|---|---|---|')
    for k in sorted(set(ea) | set(ep)):
        a, p = ea.get(k, ''), ep.get(k, '')
        print(f'| {k} | {len(a.split())} | {len(p.split())} | {len(p.split()) / max(1, len(a.split())):.0%} | {satzstat(ohne_belege(p))} |')
    print(f'\nAbschnitte der AF ausserhalb der Karten: {", ".join(re.findall(r"^## (.+)$", af, flags=re.M))}')
    print(f'Abschnitte der PF ausserhalb der Karten: {", ".join(x for x in re.findall(r"^## (.+)$", pf, flags=re.M) if not x.startswith("T5-"))}')

    print('\n## T6 Kartenvorlage 6.2\n')
    print('| Karte | ' + ' | '.join(MH_PFLICHT) + ' | Teilüberschriften Ist |')
    print('|---|' + '---|' * (len(MH_PFLICHT) + 1))
    for k, p in sorted(ep.items()):
        res = [bool(re.search(r, p, flags=re.M)) for r in MH_PFLICHT.values()]
        print(f'| {k} | ' + ' | '.join('ja' if r else '**nein**' for r in res) + f' | {", ".join(re.findall(r"^### (.+)$", p, flags=re.M))} |')

    print('\n## T2 / T3 / T4 / T5 / T7 / T8\n')
    fl = ohne_belege(pf)
    w = len(plain(fl).split())
    kl = re.findall(r'\((?:[^()]*?(?:S\.\s?\d|Meyer/Junghans)[^()]*?)\)', fl)
    print(f'- T2 Seitenangaben im Kartentext: {len(re.findall(r"S\.\s?\d", fl))}; Klammerbelege: {len(kl)}')
    print(f'- T3 «das Buch / laut Buch / im Buch»: {len(re.findall(r"\b(?:das|laut|im|Das) Buch(?:es)?\b", fl))}; «Meyer/Junghans» im Kartentext: {fl.count("Meyer/Junghans")}')
    print(f'- T4 Anteil Wörter in Quellenklammern: {sum(len(k.split()) for k in kl) / w:.2%}')
    fs = re.findall(r'^\*?Fundstelle:.*$', pf, flags=re.M)
    print(f'- T5 Fundstellen: {len(fs)} bei {len(ep)} Karten')
    for k, p in sorted(ep.items()):
        f = re.findall(r'^\*?Fundstelle:.*$', p, flags=re.M)
        print(f'  - {k}: {len(f)} × {f[0][:140] if f else "–"}')
    zit = [x for x in re.findall(r'«([^»]{3,400})»', fl) if len(x.split()) >= 6]
    print(f'- T7 Satzlänge: {satzstat(fl)}')
    print(f'- T8 wörtliche Zitate ≥ 6 Wörter: {len(zit)} ({sum(len(x.split()) for x in zit) / w:.1%})')
    for x in zit:
        print(f'  - «{x[:150]}» ({len(x.split())} W.)')

    print('\n## T9 Zahlen- und Namensabgleich je Karte\n')
    for k in sorted(ea):
        za, zp = zahlen(ea[k]), zahlen(ep.get(k, ''))
        fehl = sorted(za - zp, key=lambda x: float(x.replace(',', '.')))
        nf = sorted(namen(ea[k]) - set(re.findall(r'\b[A-ZÄÖÜ][a-zäöüß]+\b', ep.get(k, ''))))
        print(f'- {k}: Zahlen AF {len(za)}, fehlen {len(fehl)}: {", ".join(fehl)} · Namen fehlen: {", ".join(nf) or "–"}')

    print('\n## T11 8-Wort-Übereinstimmungen\n')
    refs = {'Arbeitsfassung': set(ngramme(norm_woerter(af))), 'Buch (PDF)': set(ngramme(norm_woerter(buchtext())))}
    pas = treffer_passagen(pf, refs)
    print(f'- Passagen: {len(pas)} · davon Buch: {sum("Buch (PDF)" in q for _, q, _ in pas)}\n')
    print('| Länge | Referenz | Passage |')
    print('|---|---|---|')
    for txt, q, L in sorted(pas, key=lambda x: -x[2]):
        print(f'| {L} | {", ".join(q)} | {txt[:220]} |')

    print('\n## T13 Verweise\n')
    m2 = lies('unterrichtsmethoden-teil-2/M2-Methodenlandkarte.md')
    karten = set(re.findall(r'\b(T\d{1,2}-\d{2})\b', m2))
    refs = re.findall(r'\b(T\d{1,2}-\d{1,2})\b', pf)
    bad = sorted({r for r in refs if r not in karten})
    print(f'- Kartenverweise: {len(refs)} · nicht in der Landkarte: {", ".join(bad) or "–"}')
    print('\n## Kurzprofile gegen Landkarte Teil 1\n')
    for k, p in sorted(ep.items()):
        kp = re.search(r'Kurzprofil:\**\s*(.+)', p)
        lk = [z for z in m2.split('\n') if re.match(rf'^\|\s*\[?{k}\b', z)]
        print(f'- {k}\n  - PF: {kp.group(1).strip() if kp else "–"}\n  - Landkarte: {lk[0] if lk else "–"}')
    print('\n## T16 Technik\n')
    print(f'- «ß»: {pf.count("ß")} · Guillemets {pf.count("«")}/{pf.count("»")} · „“: {len(re.findall(r"[„“”]", pf))}')
    print(f'- «Schüler*innen»: {pf.count("Schüler*innen")} · «Lernende»: {len(re.findall("Lernende", pf))} (AF: {af.count("Schüler*innen")} / {len(re.findall("Lernende", af))})')
    print(f'- Anrede «du/dein»: {len(re.findall(r"\b(du|dein\w*|dir|dich)\b", pf))} (AF: {len(re.findall(r"\b(du|dein\w*|dir|dich)\b", af))})')


if __name__ == '__main__':
    if len(sys.argv) != 2 or sys.argv[1] not in ('gh', 'mh'):
        sys.exit(__doc__)
    gh_tests() if sys.argv[1] == 'gh' else mh_tests()

#!/usr/bin/env python3
"""Einheitliches Messskript fuer Praxisfassung und Arbeitsfassung (Methodenhandbuch & Gesamthandbuch).

Verwendung:
    python3 messung_praxis.py <ziel.md|.docx> [--quelle <arbeitsfassung.md>] [--modus mh|gh]

Misst die gebuendelten Tests P1-P6 und P8 fuer beide Fassungen nach denselben Regeln:
- P1 Interna
- P2 Stimme & Belege (Fliesstext ohne Belegzeilen)
- P3 Stil & Struktur (Satzlaenge MIT Klammern, Passiv erweitert, Zitate, Wortlaut)
- P4 Zahlenabgleich gegen --quelle (Inhaltstreue-Hilfe)
- P5 8-Gramm-Abstand gegen --quelle
- P6 Umfang (Wortzahl gesamt und je Karte/Abschnitt)
- P8 Technik (abgebrochene Saetze, Eszett-Check)
"""
import argparse
import re
import statistics as st
import subprocess
import sys

INTERNE_MUSTER = {
    'PDF-Hinweise': r'\bPDF\b',
    'Repository / GitHub / Commit': r'Repository|github|davidbasic|\bCommit\b|\bmain\b',
    'Dateipfade (.md)': r'\.md\b',
    'Inventardateien': r'Inventar|block\d',
    'Kuerzel Q1-Q4 / N1-N7': r'\bQ[1-4]\b|\bN[1-7]\b',
    'Notiz-/Auszug-Hinweise': r'laut Notiz|in der Notiz|den Notizen|im Auszug|Auszug fehlt|(?:Lektion|Auszug) bricht .{0,30} ab',
    'Etappe / Bauplan / Pruefung': r'\bEtappe [M\d]|Bauplan|Qualitätscheck|Prüfbericht|Gemini|Gegenprüfung|Sonnet|\bAgent\b',
    'Lektorats-/Platzhaltervermerke': r'^Abgedeckt:|Zusätzlich gelesen|Nicht übernommen|Platzhalter|per Skript|aus dem Textzusammenhang',
}

ABBR = (
    r'(?<!\bS)(?<!\bz)(?<!\bB)(?<!\bd)(?<!\bh)(?<!\bu)(?<!\ba)'
    r'(?<!\bvgl)(?<!\bVgl)(?<!\bca)(?<!\bNr)(?<!\bKap)(?<!\bFn)'
    r'(?<!\bAbs)(?<!\bbzw)(?<!\busw)(?<!\betc)(?<!\bProf)(?<!\bDr)'
    r'(?<!\bAbb)(?<!\bTab)(?<!\bLekt)(?<!\bAbschn)(?<!\bmind)(?<!\bmax)(?<!\bMin)(?<!\bKl)'
)


def lese_roh(pfad):
    if pfad.endswith('.docx'):
        return subprocess.run(
            ['pandoc', '-t', 'plain', '--wrap=none', pfad],
            capture_output=True, text=True, check=True
        ).stdout
    with open(pfad, encoding='utf-8') as f:
        return f.read()


def bereinige_md(t):
    t = re.sub(r'<!--.*?-->', '', t, flags=re.S)
    t = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', t)
    t = re.sub(r'\*\*|__', '', t)
    t = re.sub(r'(?<!\w)\*(?!\s)([^*]+?)(?<!\s)\*(?!\w)', r'\1', t)
    return t


def trenne_belegzeilen(t):
    """Trennt Zeilen, die mit Fundstelle: oder Belege: beginnen, vom Fliesstext."""
    fliesstext, belegzeilen = [], []
    for z in t.splitlines():
        zs = z.strip().lstrip('*_').strip()
        if re.match(r'^(Fundstelle|Belege)\s*:', zs):
            belegzeilen.append(z)
        else:
            fliesstext.append(z)
    return '\n'.join(fliesstext), belegzeilen


def saetze_aus_text(t, mit_klammern=True):
    lines = [l.strip() for l in t.splitlines() if l.strip()]
    paras = []
    for l in lines:
        if re.match(r'^(#|\||---)', l):
            continue
        # Remove leading blockquote or list marker to inspect prose AND bullet sentences
        l_clean = re.sub(r'^>\s*', '', l)
        # Skip short metadata/profile lines without sentence punctuation
        if re.match(r'^(Kurzprofil|Du brauchst|Hintergrund|Vertiefung|Glossar|Fundstelle|Belege)\s*:', l_clean):
            continue
        # Only prose paragraphs (>= 10 words, not bullet lists) for K9 comparability
        if re.match(r'^(-|\*|\d+\.)\s', l_clean):
            continue
        if len(l_clean.split()) >= 10:
            paras.append(l_clean)

    saetze = []
    for p in paras:
        if not mit_klammern:
            p = re.sub(r'\([^()]*\)', '', p)
        p = re.sub(r'\b(\d+)\.\s+(?=[A-ZÄÖÜa-zäöü])', r'\1§ ', p)
        for s in re.split(ABBR + r'(?<=[.!?])\s+(?=[A-ZÄÖÜ«])', p):
            s = s.strip()
            if len(s.split()) > 3:
                saetze.append(s)
    return saetze


def zaehle_passiv(saetze):
    cnt = 0
    for s in saetze:
        if re.search(r'\b(wird|werden|wurde|wurden|worden)\b', s) and re.search(
            r'\b(ge\w+[tn]|\w+iert|(?:be|er|ver|ent|zer|miss)\w+[tn]|worden)\b', s
        ):
            cnt += 1
    return cnt


def ngrams(t, n=8):
    w = re.findall(r'[a-zäöü0-9]+', t.lower())
    return {' '.join(w[i:i + n]) for i in range(len(w) - n + 1)}


def zahlen_menge(t):
    # Exclude page numbers like "S. 320" and section numbers like "9.5.4" or "T5-09"
    t2 = re.sub(r'\bS\.\s*\d+(?:[–-]\d+)?', '', t)
    t2 = re.sub(r'\bT\d+-\d+\b', '', t2)
    t2 = re.sub(r'\b\d+\.\d+\.\d+\b', '', t2)
    t2 = re.sub(r'\b(?:Lektion|Abschnitt|Kap\.|Merkmal|Fussnote|Fn\.)\s*\d+(?:\.\d+)*', '', t2)
    return set(re.findall(r'\b\d+(?:,\d+)?\b', t2))


def messen(pfad, quelle=None):
    roh = lese_roh(pfad)
    t = bereinige_md(roh)
    fliess, belegzeilen = trenne_belegzeilen(t)
    w_gesamt = len(t.split())
    w_fliess = len(fliess.split())

    # P1 Interna
    interna = {k: len(re.findall(p, t, flags=re.M)) for k, p in INTERNE_MUSTER.items()}
    interna_sum = sum(interna.values())

    # P2 Stimme & Belege (im Fliesstext ohne Belegzeilen)
    seiten_fliess = len(re.findall(r'\bS\.\s*\d', fliess))
    klammern_fliess = [
        k for k in re.findall(r'\((?:[^()]*?(?:S\.\s*\d|Meyer|Q[1-4]|Junghans|Lektion|Merkmal|Kap\.)[^()]*?)\)', fliess)
        if not k.startswith('(→')
    ]
    klammer_w = sum(len(k.split()) for k in klammern_fliess)
    erzaehler = re.findall(
        r'\b(?:das|laut|im|des)\s+Buch(?:es)?\b|'
        r'\bMeyer(?:/Junghans)?\s+(?:nenn|beschreib|beton|schreib|zeig|forder|empfehl|sprech|sieh|warn|unterscheid|erwähn|verweis|stell|führ|hält|rat|rät|kritisiert|korrigiert|berichtet)\w*|'
        r'\b(?:so|laut|nach)\s+Meyer\b|'
        r'\b(?:Guter Unterricht|Unterrichtsmethoden I{1,2}|Unterrichtsplanung)\s+(?:argumentiert|fasst|nennt|beschreibt|betont|unterscheidet|zeigt|ergänzt|spricht|führt|stellt|bietet|liefert|schlägt|geht|definiert|nimmt|verwendet|sagt|gibt|empfiehlt|bestätigt|hält)\b',
        fliess, re.I
    )

    # P3 Stil & Struktur
    saetze_mit = saetze_aus_text(fliess, mit_klammern=True)
    saetze_ohne = saetze_aus_text(fliess, mit_klammern=False)
    lae_mit = [len(s.split()) for s in saetze_mit] or [0]
    lae_ohne = [len(s.split()) for s in saetze_ohne] or [0]
    passiv = zaehle_passiv(saetze_mit)
    zitate = [x for x in re.findall(r'«([^»]{3,600})»', fliess) if len(x.split()) >= 6]
    zitat_w = sum(len(x.split()) for x in zitate)
    max_zitat = max((len(x.split()) for x in zitate), default=0)
    wortlaut = len(re.findall(r'im Wortlaut', fliess, re.I))

    # P8 Technik
    broken = len(re.findall(r':\s*\([^)]+\)\.', fliess))
    eszett = [m.group(0) for m in re.finditer(r'\b\w*ß\w*\b', t) if 'Gropengießer' not in m.group(0)]

    print(f'=== Messung: {pfad} ===')
    print(f'Wörter gesamt: {w_gesamt} (Fliesstext ohne Belegzeilen: {w_fliess}, Belegzeilen: {len(belegzeilen)})')
    print(f'P1 Interna: {interna_sum} ' + (str({k: v for k, v in interna.items() if v}) if interna_sum else '(alle 0)'))
    print(f'P2 Seitenangaben im Fliesstext: {seiten_fliess}')
    print(f'P2 Quellenklammern im Fliesstext: {len(klammern_fliess)} ({klammer_w / max(w_fliess, 1):.1%}, {klammer_w} Wörter)')
    print(f'P2 Quelle als Erzähler: {len(erzaehler)}')
    print(f'P3 Satzlänge MIT Klammern (n={len(saetze_mit)}): Ø {st.mean(lae_mit):.1f} / Med {st.median(lae_mit):.0f} / >25 W.: {sum(x > 25 for x in lae_mit) / len(lae_mit):.1%}')
    print(f'P3 Satzlänge OHNE Klammern (n={len(saetze_ohne)}): Ø {st.mean(lae_ohne):.1f} / Med {st.median(lae_ohne):.0f} / >25 W.: {sum(x > 25 for x in lae_ohne) / len(lae_ohne):.1%}')
    print(f'P3 Passiv (erweitert): {passiv / max(len(saetze_mit), 1):.1%} ({passiv}/{len(saetze_mit)})')
    print(f'P3 Längere Zitate (≥6 W.): {zitat_w / max(w_fliess, 1):.1%} ({len(zitate)} Stellen, max. {max_zitat} W.) | Wortlaut-Hinweise: {wortlaut}')
    print(f'P8 Technik: abgebrochene Sätze={broken} | ß-Treffer (ohne Gropengießer)={len(eszett)} {eszett[:5]}')

    # Wortzahl pro H2-Abschnitt
    h2_teile = re.split(r'^(?=## )', roh, flags=re.M)
    if len(h2_teile) > 1:
        print('\nWortzahlen pro Abschnitt (##):')
        for sek in h2_teile[1:]:
            titel = sek.splitlines()[0].strip()
            print(f'  {len(sek.split()):4d} W. | {titel}')

    if quelle:
        q_roh = lese_roh(quelle)
        q_t = bereinige_md(q_roh)
        q_fliess, _ = trenne_belegzeilen(q_t)
        # Exclude quotes, headings, and Hintergrund cross-reference lines from 8-gram comparison
        p_body = '\n'.join(l for l in fliess.splitlines() if not l.lstrip().startswith('#') and not l.lstrip().startswith('Hintergrund:'))
        q_body = '\n'.join(l for l in q_fliess.splitlines() if not l.lstrip().startswith('#') and not l.lstrip().startswith('> Vertiefung'))
        p_noq = re.sub(r'«[^»]*»', '', p_body)
        q_noq = re.sub(r'«[^»]*»', '', q_body)
        ov = ngrams(p_noq, 8) & ngrams(q_noq, 8)
        print(f'\nP5 8-Gramm-Überschneidungen mit Quelle (ohne Zitate): {len(ov)}')
        for g in sorted(ov)[:15]:
            print(f'  8-Gramm: "{g}"')

        z_q = zahlen_menge(q_fliess)
        z_p = zahlen_menge(fliess)
        fehlend = sorted(z_q - z_p)
        print(f'P4 Zahlen in Quelle ({len(z_q)}), fehlend in Probe ({len(fehlend)}): {fehlend}')


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('ziel')
    ap.add_argument('--quelle', default=None)
    args = ap.parse_args()
    messen(args.ziel, args.quelle)

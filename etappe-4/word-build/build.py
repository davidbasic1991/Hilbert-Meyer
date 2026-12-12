# -*- coding: utf-8 -*-
import re, sys, json, zipfile, os, datetime
from xml.sax.saxutils import escape
from mdparse import parse, plain
import ooxml as X
from ooxml import escape as esc, W_NS, XML

SRC = sys.argv[1]
OUT = sys.argv[2]
PAGES = json.load(open(sys.argv[3])) if len(sys.argv) > 3 else {}

NB = ' '
blocks = parse(open(SRC, encoding='utf-8').read())

# ------------------------------------------------------------------ Zustand
bm_id = [100]
heads = []          # fuer TOC: dict(level, label, title, bm)
ref_targets = {}    # Schluessel -> Bookmarkname
extra_nums = []     # (numId, abstract, ilvl, start)
next_num = [20]
warnings = []
ctr = {'h1': -1, 'h2': 0, 'h3': 0, 'schritt': -1, 'sect': 0, 'count': 0}


def new_num(abst, ilvl, start):
    n = next_num[0]
    next_num[0] += 1
    extra_nums.append((n, abst, ilvl, start))
    return n


# ------------------------------------------------------------------ Inline
CIT_RE = re.compile(r'\(Meyer(?:/Junghans)?, [^()]*(?:\([^()]*\)[^()]*)*\)')
ABBR = [(r'\bz\. B\.', 'z. B.'), (r'\bd\. h\.', 'd. h.'), (r'\bu\. a\.', 'u. a.'), (r'\bu\. U\.', 'u. U.'),
        (r'\bz\. T\.', 'z. T.'), (r'\bi\. d\. R\.', 'i. d. R.'), (r'\bu\. Ä\.', 'u. Ä.'), (r'\bbzw\. ', 'bzw. '),
        (r'\b(S\.|Kap\.|Abschn\.|Nr\.|Lektion|Lektionen|Schritt|Schritte|Teil|Merkmal|Merkmale|Anhang|Stufe|Stufen|Bogen|Station|Stationen|These|Etappe|Abschnitt|Seite|Seiten) (?=\d)', r'\1 ')]


def nbsp(s):
    for pat, rep in ABBR:
        s = re.sub(pat, rep, s)
    return s


def rpr_for(fmt, style=None):
    st = style
    if st is None:
        st = {(1, 0): 'Strong', (0, 1): 'Emphasis', (1, 1): 'FettKursiv'}.get(fmt)
    return f'<w:rPr><w:rStyle w:val="{st}"/></w:rPr>' if st else ''


def run(text, fmt=(0, 0), style=None):
    out = []
    parts = re.split(r'(\t)', text)
    for p in parts:
        if p == '\t':
            out.append(f'<w:r>{rpr_for(fmt, style)}<w:tab/></w:r>')
        elif p:
            out.append(f'<w:r>{rpr_for(fmt, style)}<w:t xml:space="preserve">{esc(p)}</w:t></w:r>')
    return ''.join(out)


def field_ref(bm, cached, style):
    rp = f'<w:rPr><w:rStyle w:val="{style}"/></w:rPr>' if style else ''
    return (f'<w:r>{rp}<w:fldChar w:fldCharType="begin"/></w:r><w:r>{rp}<w:instrText xml:space="preserve"> REF {bm} \\n \\h </w:instrText></w:r>'
            f'<w:r>{rp}<w:fldChar w:fldCharType="separate"/></w:r><w:r>{rp}<w:t xml:space="preserve">{esc(cached)}</w:t></w:r>'
            f'<w:r>{rp}<w:fldChar w:fldCharType="end"/></w:r>')


REF_TOKEN = re.compile(r'(Kap\.|Teil|Anhang|Schritt) ?\s?(\d+(?:\.\d+)*)(?!\d*[.,]?\s*S\.)')
EXTRA_NUM = re.compile(r'(?:,\s?| und\s| oder\s)(\d+\.\d+(?:\.\d+)?)')


def find_refs(s, in_arrow_scope_from, allow_loose_teil):
    """Liefert Liste (start, end, prefix_len, key) fuer Querverweise in s (nach Maskierung der Zitate)."""
    masked = list(s)
    for m in CIT_RE.finditer(s):
        for i in range(m.start(), m.end()):
            masked[i] = '\x00'
    ms = ''.join(masked)
    out = []
    pos = 0
    for m in REF_TOKEN.finditer(ms):
        word, num = m.group(1), m.group(2)
        in_scope = in_arrow_scope_from is not None and m.start() > in_arrow_scope_from
        if word in ('Kap.', 'Schritt') and not in_scope:
            continue
        if word in ('Teil', 'Anhang') and not (in_scope or allow_loose_teil):
            continue
        key = ('T', int(num)) if (word == 'Teil' and '.' not in num) else ('S', int(num)) if word == 'Schritt' else num
        if key in ref_targets_final:
            ns = m.start(1) if isinstance(key, tuple) else m.start(2)
            out.append((ns, m.end(), key))
            # Folgezahlen "Kap. 2.7 und 2.9"
            m2 = EXTRA_NUM.match(ms, m.end())
            while m2 and m2.group(1) in ref_targets_final and word in ('Kap.', 'Teil', 'Anhang'):
                out.append((m2.start(1), m2.end(1), m2.group(1)))
                m2 = EXTRA_NUM.match(ms, m2.end())
    # Glossar-Link (nur nach Pfeil)
    return out, ms


def inline_xml(segs, nb=True, loose_teil=False, allow_refs=True, cell_zeit=False):
    # Zeichenkette + Format pro Zeichen
    chars = []
    fmts = []
    br_pos = []
    for sg in segs:
        if len(sg) == 1:
            br_pos.append(len(chars))
            continue
        txt, b, e = sg
        for ch in txt:
            chars.append(ch)
            fmts.append((1 if b else 0, 1 if e else 0))
    s = ''.join(chars)
    if nb:
        s = nbsp(s)
    # Zitate
    spans = []   # (start, end, kind, extra)
    for m in CIT_RE.finditer(s):
        spans.append((m.start(), m.end(), 'cit', None))
    refs = []
    if allow_refs:
        arrow = s.find('→')
        refs, ms = find_refs(s, arrow if arrow >= 0 else None, loose_teil)
        for (a, b, key) in refs:
            spans.append((a, b, 'ref', key))
        # Querverweis-Zeichenformat fuer Pfeil-Segmente: Pfeil + Wort
        for m in re.finditer(r'→ ?(?:Kap\.|Teil|Anhang|Schritt|Glossar)', ms):
            pass
    # Pfeil-Verweis-Bereiche (Formatvorlage Querverweis) nur fuer Pfeil + folgendes Verweiswort
    for m in re.finditer(r'→[  ]?(?:Kap\.|Teil|Anhang|Schritt|Glossar)(?:[  ]\d+(?:\.\d+)*)?', s):
        spans.append((m.start(), m.end(), 'arrow', None))
    # Schnittpunkte
    cuts = {0, len(s)}
    for a, b, k, x in spans:
        cuts.add(a); cuts.add(b)
    for i in range(1, len(s)):
        if fmts[i] != fmts[i - 1]:
            cuts.add(i)
    for p in br_pos:
        cuts.add(p)
    cuts = sorted(cuts)
    out = []
    brs = set(br_pos)
    for a, b in zip(cuts, cuts[1:]):
        if a in brs:
            out.append('<w:r><w:br/></w:r>')
            brs.discard(a)
        if a == b:
            continue
        seg = s[a:b]
        fmt = fmts[a]
        refspan = next((sp for sp in spans if sp[2] == 'ref' and sp[0] <= a and b <= sp[1]), None)
        cit = any(sp[2] == 'cit' and sp[0] <= a and b <= sp[1] for sp in spans)
        arrow = any(sp[2] == 'arrow' and sp[0] <= a and b <= sp[1] for sp in spans)
        style = 'Quellenverweis' if cit else ('Querverweis' if (arrow or refspan) else None)
        if refspan:
            key = refspan[3]
            out.append(field_ref(ref_targets_final[key][0], seg, style))
        else:
            out.append(run(seg, fmt, style))
    if len(s) in brs:
        out.append('<w:r><w:br/></w:r>')
    return ''.join(out)


# ------------------------------------------------------------------ Absaetze
NT = {'Normal': 'NachTabelle', 'Listeneinleitung': 'ListeneinleitungNT', 'ListNumber': 'ListNumberNT', 'ListBullet': 'ListBulletNT',
      'ListNumberParen': 'ListNumberParenNT', 'Hinweiszeile': 'HinweiszeileNT', 'Absatzmarke': 'AbsatzmarkeNT'}
after_table = [False]


def para(style, inner, numpr=None, extra_ppr=''):
    if after_table[0]:
        after_table[0] = False
        style = NT.get(style, style)
    ppr = f'<w:pStyle w:val="{style}"/>'
    if numpr:
        ppr += f'<w:numPr><w:ilvl w:val="{numpr[1]}"/><w:numId w:val="{numpr[0]}"/></w:numPr>'
    ppr += extra_ppr
    return f'<w:p><w:pPr>{ppr}</w:pPr>{inner}</w:p>'


def seg_plain(segs):
    return plain(segs)


# ------------------------------------------------------------------ Phase 1: Struktur / Nummern vorab
def prescan(blocks):
    """Ermittelt Ueberschrift-Nummern und Bookmarks vor dem Schreiben (fuer Querverweise)."""
    h1 = -1; h2 = 0; h3 = 0; st = -1
    out = {}
    for b in blocks:
        if b['t'] != 'h':
            continue
        txt = plain(b['segs'])
        lvl = b['lvl']
        if lvl == 1:
            m = re.match(r'Teil (\d+): ', txt)
            if m:
                h1 += 1; h2 = 0; h3 = 0
                assert int(m.group(1)) == h1, txt
                out[('T', h1)] = f'Teil {h1}'
        elif lvl == 2:
            m = re.match(r'(\d+)\.(\d+) ', txt)
            if m and not txt.startswith('5.0 '):
                h2 += 1; h3 = 0
                assert (int(m.group(1)), int(m.group(2))) == (h1, h2), txt
                out[f'{h1}.{h2}'] = f'{h1}.{h2}'
        elif lvl == 3:
            m = re.match(r'(\d+)\.(\d+)\.(\d+) ', txt)
            if m:
                h3 += 1
                assert (int(m.group(1)), int(m.group(2)), int(m.group(3))) == (h1, h2, h3), txt
                out[f'{h1}.{h2}.{h3}'] = f'{h1}.{h2}.{h3}'
            m = re.match(r'Schritt (\d+): ', txt)
            if m:
                st += 1
                assert int(m.group(1)) == st, txt
                out[('S', st)] = f'Schritt {st}'
    return out


labels = prescan(blocks)
ref_targets_final = {}
for i, (k, lab) in enumerate(labels.items()):
    ref_targets_final[k] = (f'_Ref9{i:08d}', lab)

# ------------------------------------------------------------------ Phase 2: Dokument
body = []
sections = []     # abgeschlossene Abschnitte: (sectPr-xml) nachtraeglich eingesetzt
state = {'h1_title': '', 'h2_title': '', 'in_schritt': False, 'schritt_label': None, 'glossar': False,
         'bibl': False, 'last_text': '', 'section_idx': 0, 'last_was_para_index': None}


def heading(b):
    txt = plain(b['segs'])
    lvl = b['lvl']
    bm = None
    style = None
    title = txt
    label = ''
    key = None
    if lvl == 1:
        m = re.match(r'Teil (\d+): (.*)', txt)
        ctr['h1'] += 1; ctr['h2'] = 0; ctr['h3'] = 0
        title = m.group(2); style = 'Heading1'; label = f'Teil {ctr["h1"]}'; key = ('T', ctr['h1'])
        state['h1_title'] = title
        state['glossar'] = title.startswith('Glossar')
        state['in_schritt'] = False
    elif lvl == 2:
        m = re.match(r'(\d+)\.(\d+) (.*)', txt)
        state['in_schritt'] = False
        if txt.startswith('5.0 '):
            style = 'Heading2Un'; title = txt[4:]
        else:
            ctr['h2'] += 1; ctr['h3'] = 0
            style = 'Heading2'; title = m.group(3); label = f'{ctr["h1"]}.{ctr["h2"]}'; key = label
        state['h2_title'] = title
        state['bibl'] = title.startswith('Quellenverzeichnis')
    elif lvl == 3:
        m = re.match(r'(\d+)\.(\d+)\.(\d+) (.*)', txt)
        m2 = re.match(r'Schritt (\d+): (.*)', txt)
        m3 = re.match(r'(\d+)\. (.*)', txt)
        if m:
            ctr['h3'] += 1
            style = 'Heading3Num'; title = m.group(4); label = f'{ctr["h1"]}.{ctr["h2"]}.{ctr["h3"]}'; key = label
        elif m2:
            ctr['schritt'] += 1
            style = 'Schritt'; title = m2.group(2); label = f'Schritt {ctr["schritt"]}'; key = ('S', ctr['schritt'])
            state['in_schritt'] = True; state['schritt_label'] = None; state['sect_n'] = 0
        elif m3:
            style = 'Heading3Count'; title = m3.group(2); label = m3.group(1) + '.'
        else:
            style = 'Heading3'
    elif lvl == 4:
        style = 'Heading4'
    elif lvl == 5:
        style = 'Heading5'
    else:
        raise ValueError(lvl)
    # Inline: Nummerpraefix aus erstem Segment entfernen
    segs = [list(s) for s in b['segs']]
    strip = len(txt) - len(title)
    if strip:
        first = segs[0]
        assert first[0].startswith(txt[:strip]), (first, txt[:strip])
        first[0] = first[0][strip:]
    segs = [tuple(s) for s in segs]
    inner = inline_xml(segs, allow_refs=False)
    numpr = None
    if style == 'Heading3Count':
        m3 = re.match(r'(\d+)\. ', txt)
        n = int(m3.group(1))
        if n == 1:
            numid = new_num(2, 0, 1)
            state['count_num'] = numid
            numpr = (numid, 0)
        else:
            numpr = (state['count_num'], 0)
    bms = ''
    if lvl <= 3:
        bm_id[0] += 1
        tocbm = f'_Toc9{bm_id[0]:08d}'
        names = [tocbm]
        if key is not None and key in ref_targets_final:
            names.append(ref_targets_final[key][0])
        pre = ''; post = ''
        for nm in names:
            bm_id[0] += 1
            pre += f'<w:bookmarkStart w:id="{bm_id[0]}" w:name="{nm}"/>'
            post = f'<w:bookmarkEnd w:id="{bm_id[0]}"/>' + post
        inner = pre + inner + post
        heads.append({'level': lvl, 'label': label, 'title': title, 'bm': tocbm, 'style': style})
    body.append(para(style, inner, numpr=numpr))


def list_style_for(kind, depth, checklist, formline):
    if formline:
        return 'Formularzeile'
    if checklist:
        return 'Checkliste'
    d = min(depth, 2)
    if kind == 'ul':
        return ['ListBullet', 'ListBullet2', 'ListBullet3'][d]
    return ['ListNumber', 'ListNumber2', 'ListNumber2'][d]


def numbered_bullets(b):
    """Aufzaehlung, deren Eintraege alle mit fettem 'N. ' beginnen (N lueckenlos) -> (start, bereinigte Items) oder None."""
    nums = []
    for it in b['items']:
        if not it or it[0]['t'] != 'p' or not it[0]['segs'] or len(it[0]['segs'][0]) != 3:
            return None
        m = NUMLEAD.match(it[0]['segs'][0][0])
        if not m:
            return None
        nums.append(int(m.group(1)))
    if len(nums) < 2 or nums != list(range(nums[0], nums[0] + len(nums))):
        return None
    new_items = []
    for it in b['items']:
        # Nummer entfernen, Formatierung der Restsegmente bleibt erhalten
        segs = [list(x) for x in it[0]['segs']]
        segs[0][0] = NUMLEAD.sub('', segs[0][0], count=1)
        new_items.append([{'t': 'p', 'segs': [tuple(x) for x in segs]}] + it[1:])
    return nums[0], new_items


PAREN = re.compile(r'^\((\d+)\) ')


def paren_bullets(b):
    """Findet ab Index k eine lueckenlos (n)-nummerierte Endstrecke (>=2). Gibt (k, start, items) zurueck."""
    nums = []
    for it in b['items']:
        m = None
        if it and it[0]['t'] == 'p' and it[0]['segs'] and len(it[0]['segs'][0]) == 3:
            m = PAREN.match(it[0]['segs'][0][0])
        nums.append(int(m.group(1)) if m else None)
    k = len(nums)
    while k > 0 and nums[k - 1] is not None and (k == len(nums) or nums[k] == nums[k - 1] + 1):
        k -= 1
    if len(nums) - k < 2:
        return None
    new_items = []
    for it in b['items'][k:]:
        segs = [list(x) for x in it[0]['segs']]
        segs[0][0] = PAREN.sub('', segs[0][0], count=1)
        new_items.append([{'t': 'p', 'segs': [tuple(x) for x in segs]}] + it[1:])
    return k, nums[k], new_items


def emit_list(b, depth=0, ctx='body', checklist=False):
    paren = False
    if b['t'] == 'ul':
        nb = numbered_bullets(b)
        if nb:
            b = {'t': 'ol', 'start': nb[0], 'items': nb[1]}
        elif depth == 0 and ctx == 'body':
            pb = paren_bullets(b)
            if pb:
                k, st, its = pb
                if k > 0:
                    emit_list({'t': 'ul', 'start': 1, 'items': b['items'][:k]}, depth, ctx, checklist)
                b = {'t': 'ol', 'start': st, 'items': its}
                paren = True
    kind = b['t']
    start = b['start']
    numid = None
    if kind == 'ol':
        numid = new_num(7 if paren else 4, 0 if paren else min(depth, 1), start)
    for idx, item in enumerate(b['items']):
        first = True
        for blk in item:
            if blk['t'] == 'p':
                segs = blk['segs']
                formline = False
                txt = plain(segs)
                if ctx == 'bq':
                    style = 'MerkkastenListeEnde' if (idx == len(b['items']) - 1 and blk is item[-1]) else 'MerkkastenListe'
                    npr = None
                elif state['bibl'] and depth == 0 and kind == 'ul':
                    style = 'Literaturangabe'
                    npr = None
                else:
                    formline = '…………' in txt
                    style = list_style_for(kind, depth, checklist, formline)
                    if paren:
                        style = 'ListNumberParen'
                    npr = (numid, 0 if paren else min(depth, 1)) if kind == 'ol' else None
                if kind == 'ol' and first:
                    # getippte Dopplung "(1) " entfernen
                    segs = [list(s) for s in segs]
                    mm = re.match(rf'\({start + idx}\) ', segs[0][0]) if segs and len(segs[0]) == 3 else None
                    if mm:
                        segs[0][0] = segs[0][0][mm.end():]
                    segs = [tuple(s) for s in segs]
                if not first:
                    style = 'Normal'
                    npr = None
                # Punkte-Fuellung in Formularzeilen -> Tabulator
                if formline:
                    segs2 = []
                    for sg in segs:
                        if len(sg) == 3:
                            sg = (re.sub(r' ?…{4,}', '\t', sg[0]), sg[1], sg[2])
                        segs2.append(sg)
                    segs = segs2
                inner = inline_xml(segs, loose_teil=False)
                body.append(para(style, inner, numpr=npr if (kind == 'ol' and first) else None))
                first = False
            elif blk['t'] in ('ul', 'ol'):
                emit_list(blk, depth + 1, ctx, checklist)
            else:
                raise ValueError('list item block ' + blk['t'])


NUMLEAD = re.compile(r'^(\d+)\. ')


def split_numlead(segs):
    """Absatz beginnt mit fettem Nummernanfang -> (nummer, rest segs) oder None."""
    if segs and len(segs[0]) == 3 and segs[0][1]:
        m = NUMLEAD.match(segs[0][0])
        if m:
            rest = [list(s) for s in segs]
            rest[0][0] = rest[0][0][m.end():]
            if rest[0][0] == '':
                rest = rest[1:]
            return int(m.group(1)), [tuple(s) for s in rest]
    return None


def emit_blocks(blks, top=True):
    i = 0
    prev_kind = None
    prev_text = ''
    group = {'num': None, 'next': None}
    while i < len(blks):
        b = blks[i]
        t = b['t']
        if t == 'hr':
            i += 1
            continue
        if t == 'h':
            heading(b)
            group = {'num': None, 'next': None}
            prev_kind = 'h'; prev_text = plain(b['segs'])
        elif t == 'p':
            segs = b['segs']
            txt = plain(segs)
            nl = split_numlead(segs)
            whole_strong = all(len(s) == 3 and s[1] for s in segs) and len(segs) >= 1
            whole_em = all(len(s) == 3 and s[2] for s in segs) and len(segs) >= 1
            if state['in_schritt'] and nl and segs[0][1] and nl[0] == (state.get('sect_n', 0) + 1) and (len(nl[1]) == 1 or (not nl[1][1][1] and len(segs) >= 2)) and len(nl[1][0][0]) < 70:
                state['sect_n'] = nl[0]
                state['schritt_label'] = nl[1][0][0]
                body.append(para('Schrittabschnitt', inline_xml(nl[1][:1], allow_refs=False)))
                if len(nl[1]) > 1:
                    rest = [list(x) for x in nl[1][1:]]
                    rest[0][0] = rest[0][0].lstrip()
                    rest = [tuple(x) for x in rest]
                    stl = 'Beispiel' if state['schritt_label'] == 'Beispiel' else 'Normal'
                    body.append(para(stl, inline_xml(rest, loose_teil=True)))
            elif nl and not state['in_schritt']:
                n, rest = nl
                if group['next'] == n and group['num']:
                    numid = group['num']
                else:
                    numid = new_num(4, 0, n)
                    group['num'] = numid
                group['next'] = n + 1
                body.append(para('ListNumber', inline_xml(rest), numpr=(numid, 0)))
            elif whole_strong:
                body.append(para('Absatzmarke', inline_xml([(s[0], 0, s[2]) for s in segs])))
            elif whole_em and len(txt) < 400:
                body.append(para('Hinweiszeile', inline_xml([(s[0], s[1], 0) for s in segs], loose_teil=state['h1_title'].startswith('Einstieg'))))
            else:
                style = 'Normal'
                if state['in_schritt'] and state['schritt_label'] == 'Beispiel':
                    style = 'Beispiel'
                elif txt.rstrip().endswith(':') and i + 1 < len(blks) and blks[i + 1]['t'] in ('ul', 'ol', 'table'):
                    style = 'Listeneinleitung'
                loose = state['h1_title'].startswith(('Einstieg', 'Management', 'Die Kernaussagen', 'Die Anforderungen', 'Unterrichtsleitfaden', 'Anhang')) and not state['bibl']
                body.append(para(style, inline_xml(segs, loose_teil=loose)))
            if t == 'p' and not (nl and not state['in_schritt']):
                pass
            prev_kind = 'p'; prev_text = txt
        elif t in ('ul', 'ol'):
            checklist = (state['in_schritt'] and state['schritt_label'] == 'Mini-Checkliste') or ('checkliste' in prev_text.lower() and prev_kind in ('p', 'h') and len(prev_text) < 200)
            emit_list(b, 0, 'body', checklist)
            prev_kind = t
        elif t == 'bq':
            emit_bq(b)
            prev_kind = 'bq'
        elif t == 'table':
            emit_table(b)
            prev_kind = 'table'
        i += 1


def emit_bq(b):
    first = b['blocks'][0]
    is_merk = first['t'] == 'p' and plain(first['segs']).startswith('Was heisst das')
    for bi, blk in enumerate(b['blocks']):
        if blk['t'] == 'p':
            if is_merk:
                body.append(para('MerkkastenTitel', inline_xml([(s[0], 0, s[2]) if len(s) == 3 else s for s in blk['segs']], allow_refs=False)))
            else:
                body.append(para('HinweisEnde' if bi == len(b['blocks']) - 1 else 'Hinweis', inline_xml(blk['segs'], loose_teil=True)))
        elif blk['t'] in ('ul', 'ol'):
            emit_list(blk, 0, 'bq')
        else:
            raise ValueError('bq ' + blk['t'])


# ------------------------------------------------------------------ Tabellen
def cell_len(c):
    return len(plain(c['segs']))


def emit_table(b):
    head = b['head']
    rows = b['rows']
    ncol = len(head)
    # Glossar-Sonderfall unnoetig (Liste); Tabellenbreiten
    allrows = [head] + rows
    w = []
    for j in range(ncol):
        lens = [cell_len(r[j]) for r in allrows if j < len(r)]
        avg = sum(lens) / max(1, len(lens))
        mx = min(max(lens), 60)
        w.append(max(5.0, 0.55 * avg + 0.45 * mx))
    # Kontrollkaestchen-Spalte schmal
    chk = [j for j in range(ncol) if all(plain(r[j]['segs']).strip() == '☐' for r in rows)]
    for j in chk:
        w[j] = 7
    tw = X.TEXT_W
    minw = []
    for j in range(ncol):
        mw = 0
        for r in allrows:
            if j < len(r):
                for wd in re.split(r'[\s/]+', plain(r[j]['segs'])):
                    mw = max(mw, len(wd))
        minw.append(min(int(mw * 100 + 190), int(tw * 0.38)))
    for j in chk:
        minw[j] = 900
    for j in range(ncol):
        if any(plain(r[j]['segs']).startswith('\u2026\u2026') and plain(r[j]['segs']).endswith('Min.') for r in rows if j < len(r)):
            minw[j] = max(minw[j], 1250)
    cols = [0] * ncol
    free = list(range(ncol))
    remaining = tw
    if sum(minw) > tw:
        free = []
        cols = [int(tw * m / sum(minw)) for m in minw]
    while free:
        tot = sum(w[j] for j in free)
        changed = False
        for j in list(free):
            share = remaining * w[j] / tot
            if share < minw[j]:
                cols[j] = minw[j]; remaining -= minw[j]; free.remove(j); changed = True
                break
        if not changed:
            for j in free:
                cols[j] = int(remaining * w[j] / tot)
            break
    cols[cols.index(max(cols))] += tw - sum(cols)
    out = ['<w:tbl><w:tblPr><w:tblStyle w:val="Handbuchtabelle"/>'
           f'<w:tblW w:w="{tw}" w:type="dxa"/><w:tblLayout w:type="fixed"/>'
           '<w:tblLook w:val="04A0" w:firstRow="1" w:lastRow="0" w:firstColumn="0" w:lastColumn="0" w:noHBand="0" w:noVBand="1"/></w:tblPr>']
    out.append('<w:tblGrid>' + ''.join(f'<w:gridCol w:w="{c}"/>' for c in cols) + '</w:tblGrid>')

    def cell(c, j, is_head):
        txt = plain(c['segs'])
        if txt.strip() == '☐':
            sdt = ('<w:sdt><w:sdtPr><w:alias w:val="Erledigt"/><w:id w:val="%d"/><w14:checkbox><w14:checked w14:val="0"/>'
                   '<w14:checkedState w14:val="2612" w14:font="MS Gothic"/><w14:uncheckedState w14:val="2610" w14:font="MS Gothic"/></w14:checkbox></w:sdtPr>'
                   '<w:sdtContent><w:r><w:rPr><w:rFonts w:ascii="MS Gothic" w:eastAsia="MS Gothic" w:hAnsi="MS Gothic" w:hint="eastAsia"/></w:rPr><w:t>☐</w:t></w:r></w:sdtContent></w:sdt>'
                   ) % (700000 + j * 1000 + len(out))
            inner = sdt
            style = 'TabellentextZentriert'
        else:
            segs = c['segs']
            zeit = (not is_head) and txt.startswith('……') and txt.rstrip().endswith('Min.')
            if zeit:
                segs = [('\t' + re.sub(r'^…+ ?', '', txt), 0, 0)]
                style = 'TabellentextZeit'
            else:
                style = 'Tabellenkopf' if is_head else ('TabellentextZentriert' if c['align'] == 'center' else 'Tabellentext')
            inner = inline_xml(segs, loose_teil=True)
        return (f'<w:tc><w:tcPr><w:tcW w:w="{cols[j]}" w:type="dxa"/></w:tcPr>' + para(style, inner) + '</w:tc>')

    out.append('<w:tr><w:trPr><w:cantSplit/><w:tblHeader/></w:trPr>' + ''.join(cell(c, j, True) for j, c in enumerate(head)) + '</w:tr>')
    for r in rows:
        r = list(r) + [{'segs': [], 'align': 'left'}] * (ncol - len(r))
        total = sum(cell_len(c) for c in r)
        trpr = '<w:cantSplit/>' if total < 700 else ''
        if ncol >= 4 and all(cell_len(c) == 0 for c in r[2:]):
            trpr += '<w:trHeight w:val="1250" w:hRule="atLeast"/>'
        out.append(f'<w:tr><w:trPr>{trpr}</w:trPr>' + ''.join(cell(c, j, False) for j, c in enumerate(r)) + '</w:tr>')
    out.append('</w:tbl>')
    body.append(''.join(out))
    after_table[0] = True
    # nach Tabelle muss ein Absatz folgen (Word-Anforderung) -> nur am Dokument-/Abschnittsende noetig, hier folgt immer Inhalt


# ------------------------------------------------------------------ Glossar: Liste -> Tabelle
def glossar_to_table(b):
    rows = []
    for idx, item in enumerate(b['items']):
        segs = item[0]['segs']
        # **Begriff** — Erklaerung
        assert segs[0][1], segs[0]
        term = segs[0][0]
        rest = [list(s) for s in segs[1:]]
        assert rest[0][0].startswith(' — '), rest[0][0][:20]
        rest[0][0] = rest[0][0][3:]
        rows.append([{'segs': [(term, 1, 0)], 'align': 'left'}, {'segs': [tuple(s) for s in rest], 'align': 'left'}])
    return {'t': 'table', 'head': [{'segs': [('Begriff', 0, 0)], 'align': 'left'}, {'segs': [('Erklärung und Fundstellen', 0, 0)], 'align': 'left'}], 'rows': rows}


# ------------------------------------------------------------------ Hauptlauf
# Vorspann (Titel, Untertitel) aus den ersten Bloecken; Inhaltsverzeichnis im Markdown wird durch TOC-Feld ersetzt
first_h1 = next(i for i, b in enumerate(blocks) if b['t'] == 'h' and b['lvl'] == 1 and plain(b['segs']).startswith('Teil 0'))
title_h = blocks[0]
sub = next(b for b in blocks[1:first_h1] if b['t'] == 'p')
TITLE = plain(title_h['segs'])
SUBTITLE = plain(sub['segs'])
main = blocks[first_h1:]

# Glossar-Liste ersetzen
newmain = []
in_gl = False
for b in main:
    if b['t'] == 'h' and b['lvl'] == 1:
        in_gl = plain(b['segs']).startswith('Teil 4')
    if in_gl and b['t'] == 'ol':
        b = glossar_to_table(b)
    newmain.append(b)
main = newmain

# Teile in Abschnitte aufteilen (je Teil ein Abschnitt)
teile = []
cur = None
for b in main:
    if b['t'] == 'h' and b['lvl'] == 1:
        cur = []
        teile.append(cur)
    cur.append(b)

PARTS = X.header_parts()
RID = {  # name -> (rId, filename)
}
rels = []


def rid(name):
    if name not in RID:
        n = len(RID) + 10
        RID[name] = (f'rId{n}', f'{name}.xml')
    return RID[name][0]


def sect(kind, teil_idx=None, last=False):
    """sectPr-XML. kind: title, toc, body"""
    ps = (f'<w:pgSz w:w="{X.PAGE_W}" w:h="{X.PAGE_H}"/><w:pgMar w:top="{X.M_TOP}" w:right="{X.M_OUT}" w:bottom="{X.M_BOTTOM}" '
          f'w:left="{X.M_IN}" w:header="709" w:footer="709" w:gutter="0"/>')
    if kind == 'title':
        return f'<w:sectPr><w:type w:val="nextPage"/>{ps}<w:cols w:space="708"/></w:sectPr>'
    refs = ''
    if kind == 'toc':
        H = {'default': 'hdr_toc', 'even': 'hdr_toc', 'first': 'hdr_empty'}
        pn = '<w:pgNumType w:fmt="lowerRoman" w:start="2"/>'
    else:
        odd = 'hdr_odd_teil' if teil_idx in (1, 4) else 'hdr_odd'
        H = {'default': odd, 'even': 'hdr_even', 'first': 'hdr_empty'}
        pn = '<w:pgNumType w:fmt="decimal" w:start="1"/>' if teil_idx == 0 else ''
    F = {'default': 'ftr_odd', 'even': 'ftr_even', 'first': 'ftr_first'}
    for ty in ('default', 'even', 'first'):
        refs += f'<w:headerReference w:type="{ty}" r:id="{rid(H[ty])}"/>'
    for ty in ('default', 'even', 'first'):
        refs += f'<w:footerReference w:type="{ty}" r:id="{rid(F[ty])}"/>'
    return f'<w:sectPr>{refs}<w:type w:val="nextPage"/>{ps}{pn}<w:cols w:space="708"/><w:titlePg/></w:sectPr>'


def attach_sectpr(last_xml, sect_xml):
    """Fuegt sectPr in die pPr des letzten Absatzes ein."""
    assert last_xml.startswith('<w:p>'), last_xml[:60]
    return last_xml.replace('</w:pPr>', sect_xml + '</w:pPr>', 1)


# --- Titelseite
body_front = []
body_front.append(para('Title', f'<w:r><w:t xml:space="preserve">{esc(TITLE)}</w:t></w:r>'))
sub_p = para('Subtitle', inline_xml([(s[0], 0, 0) if len(s) == 3 else s for s in sub['segs']], allow_refs=False))
body_front.append(attach_sectpr(sub_p, sect('title')))

# --- Inhaltsverzeichnis (nach Phase 2 gefuellt)
toc_placeholder = '@@TOC@@'

# --- Hauptteil
for ti, teil in enumerate(teile):
    start = len(body)
    state['sect_n'] = 0
    emit_blocks(teil)
    # sect_n pro Schritt zuruecksetzen erfolgt in heading()
    seg = body[start:]
    sx = sect('body', ti)
    # letzter Block muss Absatz sein
    lastp = len(body) - 1
    if not body[lastp].startswith('<w:p>'):
        warnings.append(f'Teil {ti}: Abschnittsende nach Tabelle -> Absatz Abschnittsende')
        body.append(para('Abschnittsende', ''))
        lastp = len(body) - 1
    if ti < len(teile) - 1:
        body[lastp] = attach_sectpr(body[lastp], sx)
    else:
        final_sect = sx.replace('<w:type w:val="nextPage"/>', '<w:type w:val="nextPage"/>')
    teile[ti] = None

# ------------------------------------------------------------------ TOC
def toc_xml():
    out = []
    n = len(heads)
    for i, h in enumerate(heads):
        lvl = h['level']
        pg = PAGES.get(h['bm'], '0')
        if h['style'] == 'Heading3Count':
            lvl = 3
        inner = ''
        if i == 0:
            inner += ('<w:r><w:fldChar w:fldCharType="begin"/></w:r><w:r><w:instrText xml:space="preserve"> TOC \\o "1-3" \\h \\z \\u </w:instrText></w:r>'
                      '<w:r><w:fldChar w:fldCharType="separate"/></w:r>')
        link = ''
        if h['label']:
            link += f'<w:r><w:t xml:space="preserve">{esc(h["label"])}</w:t></w:r><w:r><w:tab/></w:r>'
        elif h['style'] == 'Heading3Count':
            pass
        link += f'<w:r><w:t xml:space="preserve">{esc(h["title"])}</w:t></w:r><w:r><w:tab/></w:r>'
        link += (f'<w:r><w:fldChar w:fldCharType="begin"/></w:r><w:r><w:instrText xml:space="preserve"> PAGEREF {h["bm"]} \\h </w:instrText></w:r>'
                 f'<w:r><w:fldChar w:fldCharType="separate"/></w:r><w:r><w:t>{pg}</w:t></w:r><w:r><w:fldChar w:fldCharType="end"/></w:r>')
        inner += f'<w:hyperlink w:anchor="{h["bm"]}" w:history="1">{link}</w:hyperlink>'
        if i == n - 1:
            inner += '<w:r><w:fldChar w:fldCharType="end"/></w:r>'
        out.append(f'<w:p><w:pPr><w:pStyle w:val="TOC{lvl}"/></w:pPr>{inner}</w:p>')
    return out


toc_paras = []
toc_paras.append(para('TOCHeading', '<w:r><w:t>Inhaltsverzeichnis</w:t></w:r>'))
tp = toc_xml()
tp[-1] = attach_sectpr(tp[-1], sect('toc'))
toc_paras += tp

document = (XML + f'<w:document {W_NS}><w:body>' + ''.join(body_front) + ''.join(toc_paras) + ''.join(body) + final_sect + '</w:body></w:document>')

# ------------------------------------------------------------------ Paket schreiben
ct = (XML + '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
      '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
      '<Default Extension="xml" ContentType="application/xml"/>'
      '<Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>'
      '<Override PartName="/word/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/>'
      '<Override PartName="/word/numbering.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.numbering+xml"/>'
      '<Override PartName="/word/settings.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.settings+xml"/>'
      + ''.join(f'<Override PartName="/word/{fn}" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.{"header" if nm.startswith("hdr") else "footer"}+xml"/>'
                for nm, (r_, fn) in RID.items())
      + '<Override PartName="/docProps/core.xml" ContentType="application/vnd.openxmlformats-package.core-properties+xml"/>'
      '<Override PartName="/docProps/app.xml" ContentType="application/vnd.openxmlformats-officedocument.extended-properties+xml"/>'
      '</Types>')
rels_root = (XML + '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
             '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>'
             '<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/package/2006/relationships/metadata/core-properties" Target="docProps/core.xml"/>'
             '<Relationship Id="rId3" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/extended-properties" Target="docProps/app.xml"/>'
             '</Relationships>')
rels_doc = (XML + '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
            '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/>'
            '<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/numbering" Target="numbering.xml"/>'
            '<Relationship Id="rId3" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/settings" Target="settings.xml"/>'
            + ''.join(f'<Relationship Id="{r_}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/{"header" if nm.startswith("hdr") else "footer"}" Target="{fn}"/>'
                      for nm, (r_, fn) in RID.items())
            + '</Relationships>')
now = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
core = (XML + '<cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties" '
        'xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:dcterms="http://purl.org/dc/terms/" xmlns:dcmitype="http://purl.org/dc/dcmitype/" '
        'xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">'
        f'<dc:title>{esc(TITLE)}</dc:title><dc:subject>{esc(SUBTITLE)}</dc:subject><dc:creator></dc:creator><cp:keywords>Unterricht; Unterrichtsplanung; Methodik; Praxisleitfaden</cp:keywords>'
        f'<dc:language>de-CH</dc:language><cp:lastModifiedBy></cp:lastModifiedBy>'
        f'<dcterms:created xsi:type="dcterms:W3CDTF">{now}</dcterms:created><dcterms:modified xsi:type="dcterms:W3CDTF">{now}</dcterms:modified></cp:coreProperties>')
app = (XML + '<Properties xmlns="http://schemas.openxmlformats.org/officeDocument/2006/extended-properties"><Application>Microsoft Office Word</Application></Properties>')

if os.path.exists(OUT):
    os.remove(OUT)
with zipfile.ZipFile(OUT, 'w', zipfile.ZIP_DEFLATED) as z:
    z.writestr('[Content_Types].xml', ct)
    z.writestr('_rels/.rels', rels_root)
    z.writestr('word/document.xml', document)
    z.writestr('word/_rels/document.xml.rels', rels_doc)
    z.writestr('word/styles.xml', X.styles_xml())
    z.writestr('word/numbering.xml', X.numbering_xml(extra_nums))
    z.writestr('word/settings.xml', X.settings_xml())
    for nm, (r_, fn) in RID.items():
        z.writestr('word/' + fn, PARTS[nm])
    z.writestr('docProps/core.xml', core)
    z.writestr('docProps/app.xml', app)

json.dump([{'bm': h['bm'], 'level': h['level'], 'label': h['label'], 'title': h['title']} for h in heads], open(OUT + '.heads.json', 'w'), ensure_ascii=False, indent=0)
print('OK', OUT, 'heads', len(heads), 'nums', len(extra_nums), 'warnings', warnings)

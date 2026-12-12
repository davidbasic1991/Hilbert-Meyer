# -*- coding: utf-8 -*-
"""Gesamthandbuch: Markdown -> gestaltetes HTML (Buchlayout, benannte Seiten) -> PDF (Chromium)."""
import re, sys, json, html, os
sys.path.insert(0, '/home/claude/work')
from mdparse import parse, plain

SRC, OUT_HTML = sys.argv[1], sys.argv[2]
PAGES = json.load(open(sys.argv[3])) if len(sys.argv) > 3 else {}
SVGDIR = '/home/claude/pdf/svg'

NBSP = '\u00a0'
CIT_RE = re.compile(r'\(Meyer(?:/Junghans)?, [^()]*(?:\([^()]*\)[^()]*)*\)')
ABBR = [(r'\bz\. B\.', 'z.\u00a0B.'), (r'\bd\. h\.', 'd.\u00a0h.'), (r'\bu\. a\.', 'u.\u00a0a.'), (r'\bu\. U\.', 'u.\u00a0U.'),
        (r'\bz\. T\.', 'z.\u00a0T.'), (r'\bi\. d\. R\.', 'i.\u00a0d.\u00a0R.'), (r'\bu\. Ä\.', 'u.\u00a0Ä.'), (r'\bbzw\. ', 'bzw.\u00a0'),
        (r'\b(S\.|Kap\.|Abschn\.|Nr\.|Lektion|Lektionen|Schritt|Schritte|Teil|Merkmal|Merkmale|Anhang|Stufe|Stufen|Bogen|Station|Stationen|These|Etappe|Abschnitt|Seite|Seiten) (?=\d)', '\\1\u00a0')]
e = html.escape


def nbsp(s):
    for p, r in ABBR:
        s = re.sub(p, r, s)
    return s


blocks = parse(open(SRC, encoding='utf-8').read())

# ------------------------------------------------------------------ Vorabscan: Nummern, IDs
heads = []     # alle Ueberschriften in Dokumentreihenfolge: dict(id, level, label, title, kind, teil)
refmap = {}    # Schluessel -> id
def prescan():
    h1 = -1; h2 = 0; h3 = 0; st = -1; n = 0; cnt = 0
    started = False
    for b in blocks:
        if b['t'] != 'h':
            continue
        if not started:
            started = b['lvl'] == 1 and plain(b['segs']).startswith('Teil 0')
            if not started:
                continue
        txt = plain(b['segs']); lvl = b['lvl']; n += 1
        d = {'id': f'h{n}', 'level': lvl, 'label': '', 'title': txt, 'kind': 'plain', 'teil': h1}
        if lvl == 1:
            m = re.match(r'Teil (\d+): (.*)', txt)
            if m:
                h1 += 1; h2 = 0; h3 = 0
                d.update(label=f'Teil {h1}', title=m.group(2), kind='teil', teil=h1); refmap[('T', h1)] = d['id']
        elif lvl == 2:
            m = re.match(r'(\d+)\.(\d+) (.*)', txt)
            if txt.startswith('5.0 '):
                d.update(title=txt[4:], kind='kap0')
            elif m:
                h2 += 1; h3 = 0
                d.update(label=f'{h1}.{h2}', title=m.group(3), kind='kap'); refmap[d['label']] = d['id']
        elif lvl == 3:
            m = re.match(r'(\d+)\.(\d+)\.(\d+) (.*)', txt); m2 = re.match(r'Schritt (\d+): (.*)', txt); m3 = re.match(r'(\d+)\. (.*)', txt)
            if m:
                h3 += 1; d.update(label=f'{h1}.{h2}.{h3}', title=m.group(4), kind='num3'); refmap[d['label']] = d['id']
            elif m2:
                st += 1; d.update(label=f'Schritt {st}', title=m2.group(2), kind='schritt', step=st); refmap[('S', st)] = d['id']
            elif m3:
                d.update(label=m3.group(1) + '.', title=m3.group(2), kind='count')
        d['teil'] = h1
        heads.append(d)
prescan()
HEADS_BY_ORDER = iter(heads)
phase_of_step = {}

# ------------------------------------------------------------------ Inline
REF_TOKEN = re.compile(r'(Kap\.|Teil|Anhang|Schritt)\u00a0?\s?(\d+(?:\.\d+)*)(?!\d*[.,]?\s*S\.)')
EXTRA_NUM = re.compile(r'(?:,\s?| und\s| oder\s)(\d+\.\d+(?:\.\d+)?)')


def find_refs(s, arrow_from, loose_teil):
    ms = list(s)
    for m in CIT_RE.finditer(s):
        for i in range(m.start(), m.end()):
            ms[i] = '\x00'
    ms = ''.join(ms)
    out = []
    for m in REF_TOKEN.finditer(ms):
        word, num = m.group(1), m.group(2)
        scope = arrow_from is not None and m.start() > arrow_from
        if word in ('Kap.', 'Schritt') and not scope:
            continue
        if word in ('Teil', 'Anhang') and not (scope or loose_teil):
            continue
        key = ('T', int(num)) if (word == 'Teil' and '.' not in num) else (('S', int(num)) if word == 'Schritt' else num)
        if key in refmap:
            a = m.start(1) if isinstance(key, tuple) else m.start(2)
            out.append((a, m.end(), refmap[key]))
            m2 = EXTRA_NUM.match(ms, m.end())
            while m2 and m2.group(1) in refmap and word in ('Kap.', 'Teil', 'Anhang'):
                out.append((m2.start(1), m2.end(1), refmap[m2.group(1)]))
                m2 = EXTRA_NUM.match(ms, m2.end())
    return out


def inline(segs, refs=True, loose_teil=False, fill=False):
    chars, fm, brs = [], [], []
    for sg in segs:
        if len(sg) == 1:
            brs.append(len(chars)); continue
        t, b, i = sg
        for ch in t:
            chars.append(ch); fm.append((1 if b else 0, 1 if i else 0))
    s = nbsp(''.join(chars))
    spans = [(m.start(), m.end(), 'cit', None) for m in CIT_RE.finditer(s)]
    if refs:
        arrow = s.find('\u2192')
        for a, b, rid in find_refs(s, arrow if arrow >= 0 else None, loose_teil):
            spans.append((a, b, 'ref', rid))
    for m in re.finditer(r'\u2192', s):
        spans.append((m.start(), m.end(), 'arr', None))
    cuts = {0, len(s)} | set(brs)
    for a, b, k, x in spans:
        cuts.add(a); cuts.add(b)
    for i in range(1, len(s)):
        if fm[i] != fm[i - 1]:
            cuts.add(i)
    cuts = sorted(cuts)
    out = []
    brs = set(brs)
    for a, b in zip(cuts, cuts[1:]):
        if a in brs:
            out.append('<br>'); brs.discard(a)
        seg = e(s[a:b])
        if fill:
            seg = re.sub(r' ?\u2026{4,}', '<span class="fill"></span>', seg)
        if not seg:
            continue
        bold, ital = fm[a]
        if bold: seg = f'<strong>{seg}</strong>'
        if ital: seg = f'<em>{seg}</em>'
        ref = next((sp for sp in spans if sp[2] == 'ref' and sp[0] <= a and b <= sp[1]), None)
        if any(sp[2] == 'cit' and sp[0] <= a and b <= sp[1] for sp in spans):
            seg = f'<span class="cit">{seg}</span>'
        if ref:
            seg = f'<a class="xref" href="#{ref[3]}">{seg}</a>'
        elif any(sp[2] == 'arr' and sp[0] <= a and b <= sp[1] for sp in spans):
            seg = f'<span class="arr">{seg}</span>'
        out.append(seg)
    if len(s) in brs:
        out.append('<br>')
    return ''.join(out)


# ------------------------------------------------------------------ Zustand, Seiten, Abschnitte
out = []
page_rules = {}   # name -> (teil, left_text, right_text)
cur = {'sec': None, 'secn': 0, 'teil': -1, 'teil_title': '', 'in_schritt': False, 'label': None, 'sect_n': 0, 'bibl': False, 'h1': '', 'pending_phase': None, 'phase_title': ''}


def close_section():
    if cur['sec']:
        out.append('</section>')
        cur['sec'] = None


TEIL_SHORT = {0: 'Einstieg', 1: 'Management Summary', 2: 'Kernaussagen der Meyer-Bücher', 3: 'Anforderungen der Unterrichtsplanung', 4: 'Glossar', 5: 'Unterrichtsleitfaden', 6: 'Anhang'}


def short(t, n=50):
    t = re.sub(r'\s*\([^)]*\)?\s*$', '', t)
    t = re.split(r'(?<=\S): ', t)[0] if len(t) > n or ': ' in t[:n] else t
    if len(t) <= n:
        return t
    cut = t[:n].rsplit(' ', 1)[0].rstrip(' ,:;–-(')
    return cut + '\u2026'


def open_section(kind, header_right, cls=''):
    close_section()
    cur['secn'] += 1
    name = f'pg{cur["secn"]}'
    page_rules[name] = (cur['teil'], f'Teil {cur["teil"]} · {TEIL_SHORT.get(cur["teil"], cur["teil_title"])}', short(header_right, 50))
    out.append(f'<section class="sec {cls}" style="page:{name}">')
    cur['sec'] = name
    return name


def ensure_section():
    if not cur['sec']:
        open_section('body', cur['teil_title'])


def pg(hid):
    return str(PAGES.get(hid, '0'))


TEIL_BG = ['#6E2A1D', '#A8442B', '#5A3A28', '#6E2A1D', '#8C3A24', '#5A3A28', '#6E2A1D']
SQ = '<span class="sq a"></span><span class="sq b"></span><span class="sq c"></span>'


def hexa_svg(cls='hexbg'):
    # Wabenmuster als Zierelement
    def hexpts(cx, cy, r):
        import math
        return ' '.join(f'{cx + r * math.cos(math.radians(60 * k + 30)):.1f},{cy + r * math.sin(math.radians(60 * k + 30)):.1f}' for k in range(6))
    r = 60; w = r * 1.732; cells = []
    for row in range(5):
        for col in range(4):
            cx = col * w + (w / 2 if row % 2 else 0); cy = row * r * 1.5
            fill = ['#7E3626', '#8A3E2C', '#6E2A1D'][(row + col) % 3]
            cells.append(f'<polygon points="{hexpts(cx, cy, r - 3)}" fill="{fill}" opacity="{0.55 + 0.1 * ((row * col) % 3)}"/>')
    return f'<svg class="{cls}" viewBox="-60 -70 460 520" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">{"".join(cells)}</svg>'


def svg_inline(name, cap):
    p = f'{SVGDIR}/{name}.svg'
    if not os.path.exists(p):
        return ''
    s = open(p, encoding='utf-8').read()
    s = re.sub(r'<\?xml[^>]*\?>', '', s).strip()
    return f'<figure class="diagram {name}">{s}<figcaption>{e(cap)}</figcaption></figure>'


# ------------------------------------------------------------------ Ueberschriften
def kap_list(teil):
    items = []
    for h in heads:
        if h['teil'] == teil and h['kind'] in ('kap', 'kap0'):
            items.append(h)
    return items


def emit_heading(b):
    h = next(HEADS_BY_ORDER)
    lvl = b['lvl']; kind = h['kind']; title = h['title']; hid = h['id']
    segs = [list(s) for s in b['segs']]
    strip = len(plain(b['segs'])) - len(title)
    if strip:
        segs[0][0] = segs[0][0][strip:]
    t_html = inline([tuple(s) for s in segs], refs=False)
    if kind == 'teil':
        close_section()
        n = h['teil']; cur['teil'] = n; cur['teil_title'] = title; cur['h1'] = title
        cur['in_schritt'] = False
        name = f'open{n}'
        page_rules[name] = ('open', n)
        ks = ''
        items = kap_list(n)
        if n == 5:
            items = [x for x in heads if x['teil'] == 5 and x['kind'] in ('kap0', 'kap')]
        if items:
            ks = '<ol class="o-toc">' + ''.join(
                f'<li><a href="#{x["id"]}"><span class="l">{e(x["label"])}</span><span class="t">{e(x["title"])}</span><span class="d"></span><span class="p">{pg(x["id"])}</span></a></li>'
                for x in items) + '</ol>'
        reset = ""
        out.append(f'<section class="opener" id="{hid}" style="page:{name};--bg:{TEIL_BG[n % 7]};{reset}">'
                   f'<div class="o-sq">{SQ}</div><div class="o-label">Teil</div><div class="o-num">{n}</div>'
                   f'<h1>{t_html}</h1>{ks}{hexa_svg()}</section>')
        return
    if kind in ('kap', 'kap0'):
        if cur['teil'] == 5 and kind == 'kap':
            # Phase: Banner fuer den folgenden Schritt
            close_section()
            cur['pending_phase'] = (h['label'], title, hid)
            return
        label = h['label']
        open_section('kap', (label + '  ' if label else '') + title)
        num = f'<span class="num">{e(label)}</span>' if label else '<span class="num sqs">' + SQ + '</span>'
        out.append(f'<header class="kap-head" id="{hid}">{num}<h2>{t_html}</h2></header>')
        cur['bibl'] = title.startswith('Quellenverzeichnis'); cur['in_schritt'] = False
        return
    if kind == 'schritt':
        n = h['step']
        open_section('schritt', f'Schritt {n} · {title}', 'schritt')
        ph = ''
        if cur['pending_phase']:
            pl, pt, pid = cur['pending_phase']; cur['pending_phase'] = None
            ph = f'<h2 class="phase" id="{pid}"><span class="pl">{e(pl)}</span> {e(pt)}</h2>'
        out.append(f'{ph}<header class="step-head" id="{hid}"><span class="sn"><small>Schritt</small>{n}</span><h3>{t_html}</h3></header>')
        cur['in_schritt'] = True; cur['label'] = None; cur['sect_n'] = 0
        return
    ensure_section()
    if kind == 'num3':
        out.append(f'<h3 class="n3" id="{hid}"><span class="lab">{e(h["label"])}</span>{t_html}</h3>')
    elif kind == 'count':
        out.append(f'<h3 class="cnt" id="{hid}"><span class="lab">{e(h["label"][:-1])}</span>{t_html}</h3>')
    elif lvl == 3:
        out.append(f'<h3 id="{hid}">{t_html}</h3>')
    elif lvl == 4:
        out.append(f'<h4 id="{hid}">{t_html}</h4>')
    else:
        out.append(f'<h5 id="{hid}">{t_html}</h5>')


# ------------------------------------------------------------------ Listen
NUMLEAD = re.compile(r'^(\d+)\. ')
PAREN = re.compile(r'^\((\d+)\) ')


def split_numlead(segs):
    if segs and len(segs[0]) == 3 and segs[0][1]:
        m = NUMLEAD.match(segs[0][0])
        if m:
            rest = [list(s) for s in segs]
            rest[0][0] = rest[0][0][m.end():]
            if rest[0][0] == '':
                rest = rest[1:]
            return int(m.group(1)), [tuple(s) for s in rest]
    return None


def first_text(it):
    return it[0]['segs'][0][0] if it and it[0]['t'] == 'p' and it[0]['segs'] and len(it[0]['segs'][0]) == 3 else None


def numbered_bullets(b):
    nums = []
    for it in b['items']:
        t = first_text(it)
        m = NUMLEAD.match(t) if t else None
        if not m:
            return None
        nums.append(int(m.group(1)))
    if len(nums) < 2 or nums != list(range(nums[0], nums[0] + len(nums))):
        return None
    items = []
    for it in b['items']:
        segs = [list(x) for x in it[0]['segs']]
        segs[0][0] = NUMLEAD.sub('', segs[0][0], count=1)
        items.append([{'t': 'p', 'segs': [tuple(x) for x in segs]}] + it[1:])
    return nums[0], items


def paren_bullets(b):
    nums = []
    for it in b['items']:
        t = first_text(it)
        m = PAREN.match(t) if t else None
        nums.append(int(m.group(1)) if m else None)
    k = len(nums)
    while k > 0 and nums[k - 1] is not None and (k == len(nums) or nums[k] == nums[k - 1] + 1):
        k -= 1
    if len(nums) - k < 2:
        return None
    items = []
    for it in b['items'][k:]:
        segs = [list(x) for x in it[0]['segs']]
        segs[0][0] = PAREN.sub('', segs[0][0], count=1)
        items.append([{'t': 'p', 'segs': [tuple(x) for x in segs]}] + it[1:])
    return k, nums[k], items


def list_html(b, depth=0, ctx='body', checklist=False):
    paren = False
    pre = ''
    if b['t'] == 'ul':
        nb = numbered_bullets(b)
        if nb:
            b = {'t': 'ol', 'start': nb[0], 'items': nb[1]}
        elif depth == 0 and ctx == 'body':
            pb = paren_bullets(b)
            if pb:
                k, st, its = pb
                if k > 0:
                    pre = list_html({'t': 'ul', 'start': 1, 'items': b['items'][:k]}, depth, ctx, checklist)
                b = {'t': 'ol', 'start': st, 'items': its}; paren = True
    kind = b['t']
    tag = 'ol' if kind == 'ol' else 'ul'
    cls = []
    if checklist: cls.append('check')
    if paren: cls.append('paren')
    if cur['bibl'] and depth == 0 and kind == 'ul': cls.append('bib')
    start = f' start="{b["start"]}"' if kind == 'ol' and b['start'] != 1 else ''
    items = []
    for idx, item in enumerate(b['items']):
        parts = []
        formline = False
        for bi, blk in enumerate(item):
            if blk['t'] == 'p':
                segs = blk['segs']
                if kind == 'ol' and bi == 0:
                    m = PAREN.match(segs[0][0]) if segs and len(segs[0]) == 3 else None
                    if m and int(m.group(1)) == b['start'] + idx:
                        segs = [list(s) for s in segs]; segs[0][0] = segs[0][0][m.end():]; segs = [tuple(s) for s in segs]
                txt = plain(segs)
                form = '\u2026\u2026\u2026\u2026' in txt
                formline = formline or form
                parts.append(inline(segs, loose_teil=False, fill=form))
            else:
                parts.append(list_html(blk, depth + 1, ctx, checklist))
        li_cls = ' class="form"' if formline else ''
        items.append(f'<li{li_cls}>' + ''.join(parts) + '</li>')
    c = f' class="{" ".join(cls)}"' if cls else ''
    return pre + f'<{tag}{c}{start}>' + ''.join(items) + f'</{tag}>'


# ------------------------------------------------------------------ Tabellen
def table_html(b, gloss=False):
    head, rows = b['head'], b['rows']
    ncol = len(head)
    chk = [j for j in range(ncol) if rows and all(plain(r[j]['segs']).strip() == '\u2610' for r in rows)]
    cls = 'glossar' if gloss else ('wide' if ncol >= 5 else ('compact' if chk else ''))
    h = ''.join(f'<th>{inline(c["segs"], loose_teil=True)}</th>' for c in head)
    body = []
    for r in rows:
        tds = []
        for j in range(ncol):
            c = r[j] if j < len(r) else {'segs': [], 'align': 'left'}
            txt = plain(c['segs'])
            al = ' class="c"' if c['align'] == 'center' else ''
            if txt.strip() == '\u2610':
                tds.append('<td class="c"><span class="cb"></span></td>')
            elif txt.startswith('\u2026\u2026') and txt.rstrip().endswith('Min.'):
                tds.append('<td class="zeit"><span class="fill"></span>Min.</td>')
            else:
                tds.append(f'<td{al}>{inline(c["segs"], loose_teil=True)}</td>')
        empty = ncol >= 4 and all(plain(r[j]['segs']) == '' for j in range(2, ncol) if j < len(r))
        body.append(f'<tr{" class=blank" if empty else ""}>' + ''.join(tds) + '</tr>')
    if sum(1 for r in rows if ncol >= 4 and all(plain(r[j]['segs']) == '' for j in range(2, ncol) if j < len(r))) >= 3:
        cls = (cls + ' raster').strip()
    return f'<table class="{cls}"><thead><tr>{h}</tr></thead><tbody>{"".join(body)}</tbody></table>'


def gloss_table(b):
    rows = []
    for item in b['items']:
        segs = item[0]['segs']
        term = segs[0][0]
        rest = [list(s) for s in segs[1:]]
        assert rest[0][0].startswith(' \u2014 ')
        rest[0][0] = rest[0][0][3:]
        rows.append([{'segs': [(term, 1, 0)], 'align': 'left'}, {'segs': [tuple(s) for s in rest], 'align': 'left'}])
    return {'t': 'table', 'head': [{'segs': [('Begriff', 0, 0)], 'align': 'left'}, {'segs': [('Erklärung und Fundstellen', 0, 0)], 'align': 'left'}], 'rows': rows}


# ------------------------------------------------------------------ Bloecke
FIG = {
    'Das didaktische Sechseck': ('sechseck', 'Das Didaktische Sechseck: sechs Dimensionen, die sich gegenseitig beeinflussen (Wechselwirkungsgesetz).'),
    'Das Dach: Führen – Bilden – Fördern auf dem Fundament Vorbereitete Umgebung': ('dach', 'Das Dach «Führen – Bilden – Fördern» auf dem Fundament «Vorbereitete Umgebung».'),
    'Phasenschemata und der Grundrhythmus EEE': ('rhythmus', 'Der Grundrhythmus Einstieg – Erarbeitung – Ergebnissicherung.'),
}
pending_fig = [None]
TIGHT = ['Du musst nicht überall stark sein', 'Halte dich beim Einführen von Kompetenzstufenmodellen']
TIGHT2 = ['Halte dich beim Einführen von Kompetenzstufenmodellen']


def emit_blocks(blks):
    i = 0
    prev_kind = None; prev_text = ''
    group = {'next': None}
    while i < len(blks):
        b = blks[i]; t = b['t']
        if t == 'hr':
            i += 1; continue
        if t == 'h':
            htxt = plain(b['segs'])
            emit_heading(b)
            pending_fig[0] = FIG.get(re.sub(r'^\d+\.\d+(\.\d+)? ', '', htxt))
            group = {'next': None}
            prev_kind = 'h'; prev_text = htxt
        elif t == 'p':
            ensure_section()
            segs = b['segs']; txt = plain(segs)
            nl = split_numlead(segs)
            whole_strong = all(len(s) == 3 and s[1] for s in segs)
            whole_em = all(len(s) == 3 and s[2] for s in segs)
            loose = cur['h1'].startswith(('Einstieg', 'Management', 'Die Kernaussagen', 'Die Anforderungen', 'Unterrichtsleitfaden', 'Anhang')) and not cur['bibl']
            if cur['in_schritt'] and nl and segs[0][1] and nl[0] == cur['sect_n'] + 1 and (len(nl[1]) == 1 or (not nl[1][1][1] and len(segs) >= 2)) and len(nl[1][0][0]) < 70:
                cur['sect_n'] = nl[0]; cur['label'] = nl[1][0][0]
                out.append(f'<h4 class="sec"><span class="n">{nl[0]}</span>{inline(nl[1][:1], refs=False)}</h4>')
                if len(nl[1]) > 1:
                    rest = [list(x) for x in nl[1][1:]]; rest[0][0] = rest[0][0].lstrip(); rest = [tuple(x) for x in rest]
                    cl = ' class="beispiel"' if cur['label'] == 'Beispiel' else ''
                    out.append(f'<p{cl}>{inline(rest, loose_teil=True)}</p>')
            elif nl and not cur['in_schritt']:
                n, rest = nl
                if group['next'] == n:
                    pass
                else:
                    pass
                out.append(f'<ol class="lead" start="{n}"><li>{inline(rest)}</li></ol>')
                group['next'] = n + 1
            elif whole_strong:
                out.append(f'<p class="mark">{inline([(s[0], 0, s[2]) for s in segs])}</p>')
            elif whole_em and len(txt) < 400:
                out.append(f'<p class="note">{inline([(s[0], s[1], 0) for s in segs], loose_teil=cur["h1"].startswith("Einstieg"))}</p>')
            else:
                cl = ''
                if cur['in_schritt'] and cur['label'] == 'Beispiel':
                    cl = ' class="beispiel"'
                elif txt.rstrip().endswith(':') and not pending_fig[0] and i + 1 < len(blks) and blks[i + 1]['t'] in ('ul', 'ol', 'table'):
                    cl = ' class="intro"'
                out.append(f'<p{cl}>{inline(segs, loose_teil=loose)}</p>')
            if pending_fig[0]:
                nm, cap = pending_fig[0]; pending_fig[0] = None
                out.append(svg_inline(nm, cap))
            prev_kind = 'p'; prev_text = txt
        elif t in ('ul', 'ol'):
            ensure_section()
            checklist = (cur['in_schritt'] and cur['label'] == 'Mini-Checkliste') or ('checkliste' in prev_text.lower() and prev_kind in ('p', 'h') and len(prev_text) < 200)
            out.append(list_html(b, 0, 'body', checklist))
            prev_kind = t
        elif t == 'bq':
            ensure_section()
            first = b['blocks'][0]
            merk = first['t'] == 'p' and plain(first['segs']).startswith('Was heisst das')
            parts = []
            for blk in b['blocks']:
                if blk['t'] == 'p':
                    if merk:
                        parts.append(f'<div class="merk-t">{inline([(s[0], 0, s[2]) if len(s) == 3 else s for s in blk["segs"]], refs=False)}</div>')
                    else:
                        parts.append(f'<p>{inline(blk["segs"], loose_teil=True)}</p>')
                else:
                    parts.append(list_html(blk, 0, 'bq'))
            boxtxt = ' '.join(plain(x['segs']) for x in b['blocks'] if x['t'] == 'p') + ' '.join(plain(y['segs']) for x in b['blocks'] if x['t'] != 'p' for it in x['items'] for y in it if y['t'] == 'p')
            tight = merk and any(m in boxtxt for m in TIGHT)
            out.append(f'<aside class="{"merk" if merk else "hinweis"}{" tight" if tight else ""}{" tight2" if any(m in boxtxt for m in TIGHT2) else ""}">' + ''.join(parts) + '</aside>')
            prev_kind = 'bq'
        elif t == 'table':
            ensure_section()
            out.append(table_html(b, gloss=cur['h1'].startswith('Glossar')))
            if cur['h1'].startswith('Die Anforderungen') and re.search(r'Baustein', plain(b['head'][-1]['segs']) if b['head'] else ''):
                out.append(svg_inline('stationen', 'Das Standardraster der Planung: Stationen 0 bis 5.'))
            prev_kind = 'table'
        i += 1


# ------------------------------------------------------------------ Hauptlauf
first = next(i for i, b in enumerate(blocks) if b['t'] == 'h' and b['lvl'] == 1 and plain(b['segs']).startswith('Teil 0'))
TITLE = plain(blocks[0]['segs'])
SUB = plain(next(b for b in blocks[1:first] if b['t'] == 'p')['segs'])
main = blocks[first:]
# Glossar -> Tabelle
res = []; in_gl = False
for b in main:
    if b['t'] == 'h' and b['lvl'] == 1:
        in_gl = plain(b['segs']).startswith('Teil 4')
    if in_gl and b['t'] == 'ol':
        b = gloss_table(b)
    res.append(b)
main = res

# Phasenweg am Ende von 5.0 einfuegen: nach dem letzten Absatz der Sektion 5.0
body_start = len(out)
emit_blocks(main)
close_section()
body_html = ''.join(out)
# Phasenweg-Figur: am Ende der Sektion "So nutzt du diesen Leitfaden"
fig_pw = svg_inline('phasenweg', 'Der Weg durch den Leitfaden: vier Phasen, elf Schritte.')
m = re.search(r'(<header class="kap-head" id="h\d+"><span class="num sqs">.*?</header>.*?)(</section>)', body_html, flags=re.S)
if m and fig_pw:
    body_html = body_html[:m.end(1)] + fig_pw + body_html[m.end(1):]

# ------------------------------------------------------------------ TOC
def toc_html():
    rows = []
    for h in heads:
        k = h['kind']
        if k == 'teil':
            rows.append(f'<div class="toc1"><a href="#{h["id"]}"><span class="l">{e(h["label"])}</span><span class="t">{e(h["title"])}</span><span class="d"></span><span class="p">{pg(h["id"])}</span></a></div>')
        elif k in ('kap', 'kap0'):
            rows.append(f'<div class="toc2"><a href="#{h["id"]}"><span class="l">{e(h["label"])}</span><span class="t">{e(h["title"])}</span><span class="d"></span><span class="p">{pg(h["id"])}</span></a></div>')
        elif k in ('schritt', 'num3'):
            rows.append(f'<div class="toc3"><a href="#{h["id"]}"><span class="l">{e(h["label"])}</span><span class="t">{e(h["title"])}</span><span class="d"></span><span class="p">{pg(h["id"])}</span></a></div>')
    return ''.join(rows)


# ------------------------------------------------------------------ CSS
def css_str(s):
    return '"' + s.replace('\\', '\\\\').replace('"', '\\"').replace('\n', ' ') + '"'


page_css = []
def tab_css(name, col, left, right):
    def side(sd):
        b = f'border-{sd}:5mm solid {col}'
        return ''.join(f'@{k}{{content:" ";{b}}}' for k in (f'top-{sd}-corner', f'{sd}-top', f'{sd}-middle', f'{sd}-bottom', f'bottom-{sd}-corner'))
    return (f'@page {name}:right {{ {side("right")} @top-right {{ content:{css_str(right)}; }} @top-left {{ content:none; }} @bottom-right {{ content:counter(page); }} @bottom-left {{ content:none; }} }}\n'
            f'@page {name}:left {{ {side("left")} @top-left {{ content:{css_str(left)}; }} @top-right {{ content:none; }} @bottom-left {{ content:counter(page); }} @bottom-right {{ content:none; }} }}')
TAB_COL = ['#F0C96A', '#B5543A', '#D9BC96', '#F0C96A', '#B5543A', '#D9BC96', '#F0C96A']
for name, rule in page_rules.items():
    if rule[0] == 'open':
        n = rule[1]
        page_css.append(f'@page {name} {{ margin:0; background:{TEIL_BG[n % 7]}; @top-left{{content:none}} @top-right{{content:none}} @bottom-left{{content:none}} @bottom-right{{content:none}} }}')
        continue
    teil, left, right = rule
    col = TAB_COL[teil % 7]
    page_css.append(tab_css(name, col, left, right))

STYLE = open('/home/claude/pdf/book.css', encoding='utf-8').read()
HTML = f'''<!doctype html><html lang="de-CH"><head><meta charset="utf-8"><title>{e(TITLE)}</title>
<style>{STYLE}
{chr(10).join(page_css)}
</style></head><body>
<section class="cover" style="page:cover"><div class="c-sq">{SQ}</div>{hexa_svg('c-hex')}<div class="c-text"><div class="c-kicker">Handbuch für Lehrpersonen</div><div class="c-title">{e(TITLE)}</div><div class="c-sub">{e(SUB)}</div></div></section>
<section class="toc" style="page:toc"><div class="toc-t">Inhaltsverzeichnis</div>{toc_html()}</section>
{body_html}
</body></html>'''
open(OUT_HTML, 'w', encoding='utf-8').write(HTML)
json.dump([{'id': h['id'], 'title': h['title'], 'level': h['level'], 'label': h['label']} for h in heads], open(OUT_HTML + '.heads.json', 'w'), ensure_ascii=False)
print('ok', len(heads), 'heads', len(page_rules), 'page rules')

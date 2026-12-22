"""Gestaltung der Praxisfassung nach dem Designsystem Basix (Stil Editorial, Akzent Gold).
Nur Aussehen, nie Text. Wird von build_praxis.py benutzt.

    absetzen(text)        Markdown: Muster in eigene Formatvorlagen, Skizzen einsetzen
    stile(...)            Referenzdokument: Formatvorlagen
    gestalte_docx(pfad)   fertige docx: Kurzprofile, Infofelder, Tabellen, Kopf- und Fusszeilen, Titelseite

Abweichungen von Basix: Einzug der Textspalte 24 statt 44 mm; Methodentitel (Überschrift 2) 18 statt 14 pt.
"""
import copy
import os
import re
import zipfile

import grafiken

GOLD, SAND, HELL, BRAUN, MITTEL, DUNKEL = 'C49A6C', 'DCD0C2', 'F4EEE7', '5B3A29', '976B3F', '241812'
SCHRIFT = 'Century Gothic'      # Ersatz: TeX Gyre Adventor
EINZUG_MM = 24                  # Textspalte gegenüber dem Satzspiegel
RAND_LINKS_CM, RAND_RECHTS_CM = 4.2, 1.8
EIN = round(EINZUG_MM * 56.693)               # in Twips
BREIT_HOCH, BREIT_QUER = round(174 * 56.693), round(261 * 56.693)
QUELLENZEILEN = ('Zum Weiterlesen', 'Fundstelle:')
FUSSTEXT = 'Methodenhandbuch | Unterrichtsmethoden in der Praxis'
BILDER = '../handbuch/grafiken'

# --------------------------------------------------------------------------- Markdown


def _div(stil, zeilen):
    return ['', '::: {custom-style="%s"}' % stil, ''] + zeilen + ['', ':::', '']


def bild(name, alt):
    return _div('Abbildung', [f'![{alt}]({BILDER}/{name}.png){{width=17.4cm}}'])


def kapitelbild(text, schluessel):
    """Bild unter die erste Überschrift 1."""
    return re.sub(r'(?m)^(# .*)$', lambda m: m.group(1) + '\n' + '\n'.join(bild(f'kap-{schluessel}', '')), text, count=1)


def skizzen(text):
    """Methodenskizzen in die Karten bzw. Abschnitte von Teil B setzen."""
    teile = re.split(r'(?m)^(?=## )', text)
    for i, t in enumerate(teile):
        m = re.match(r'## (T\d+-\d{2}|B\d)\b', t)
        k = m and m.group(1).lower()
        if k not in grafiken.SKIZZEN:
            continue
        titel = grafiken.SKIZZEN[k][1]
        block = '\n'.join(bild(f'skizze-{k}', titel) + _div('Beschriftung', ['Abbildung: ' + titel]))
        if '### Wann passt es?' in t:
            t = t.replace('### Wann passt es?', block + '\n### Wann passt es?', 1)
        elif k.startswith('t'):
            t = t.replace('\nFundstelle:', '\n' + block + '\nFundstelle:', 1)
        else:
            j = t.index('\n\n', re.search(r'(?m)^### .*\n+', t).end())
            t = t[:j] + '\n' + block + t[j:]
        teile[i] = t
    return ''.join(teile)


def _profil(text):
    """Kurzprofil zerlegen: [(Symbole, Bezeichnung, Wert)]."""
    felder = [f.strip() for f in text.split(' · ') if f.strip()]
    aus, rest = [], []
    ende = []
    for f in felder:
        for wort in ('Vorbereitung', 'Selbstständigkeit'):
            if f.startswith(wort + ' '):
                wert = f[len(wort) + 1:]
                stufe = max((n for w, n in (('gering', 1), ('mittel', 2), ('hoch', 3)) if w in wert), default=0)
                ende.append(([f'stufe{stufe}'], wort, wert))
                break
        else:
            rest.append(f)
    sozial = r'\b(EA|TA|GA|PL|Mix)\b|^Lehrperson|^alle$|^Plenum'
    if rest and not re.match(r'(EA|TA|GA|PL)\b', rest[0]):
        f = rest.pop(0)
        zeit = f == 'laufend'
        aus.append((['zeit' if zeit else 'phase'], 'Zeit' if zeit else 'Phase', f))
    if rest and re.search(sozial, rest[0]):
        f = rest.pop(0)
        arten = []
        for a in re.findall(r'\b(EA|TA|GA|PL)\b', f.split(';')[0]):
            if a.lower() not in arten:
                arten.append(a.lower())
        aus.append((arten[:3] or (['person'] if f.startswith('Lehrperson') else ['mix']), 'Sozialform', f))
    if rest:
        aus.append((['zeit'], 'Zeit', ' · '.join(rest)))
    return aus + ende


def uebersicht(zeilen):
    """«Auf einen Blick»: Kurzprofil in Spalten aufteilen."""
    aus = []
    for z in zeilen:
        if z.startswith('| Methode | Kurzprofil |'):
            aus.append('| Methode | Sozialform | Zeit | Vorbereitung | Selbstständigkeit |')
        elif aus and aus[-1].startswith('| Methode | Sozialform | Zeit') and z.startswith('|---'):
            aus.append('|---|---|---|---|---|')
        elif aus and z.startswith('| [') and z.count('|') == 3 and any(a.startswith('| Methode | Sozialform | Zeit') for a in aus):
            _, name, profil, _ = z.split('|')
            w = {b: t for _, b, t in _profil(profil.strip())}
            aus.append(f'|{name}| ' + ' | '.join(w.get(b, '–') for b in ('Sozialform', 'Zeit', 'Vorbereitung', 'Selbstständigkeit')) + ' |')
        else:
            aus.append(z)
    return aus


def absetzen(text):
    """Quellenzeilen, Kurzprofil und Zwischentitel in eigene Formatvorlagen."""
    aus, quellen = [], []

    def leere_quellen():
        if quellen:
            aus.extend(_div('Fundstelle', list(quellen)))
            quellen.clear()

    for zeile in text.split('\n'):
        if zeile.startswith(QUELLENZEILEN):
            quellen.append(zeile)
            continue
        leere_quellen()
        if zeile.startswith('Kurzprofil:'):
            aus.extend(_div('Kurzprofil', [zeile[len('Kurzprofil:'):].strip()]))
        elif zeile in ('**Auf einen Blick**', '**Kurzkarten**'):
            aus.extend(_div('Zwischentitel', [zeile.strip('*')]))
        else:
            aus.append(zeile)
    leere_quellen()
    return '\n'.join(aus)

# --------------------------------------------------------------------------- Rahmen und Flächen


def _linie(seite, farbe, sz, abstand):
    return f'<w:{seite} w:val="single" w:sz="{sz}" w:space="{abstand}" w:color="{farbe}"/>'


def _setze_rahmen(ppr, raender=(), fuellung=None):
    """pBdr und shd an schematreuer Stelle in ein w:pPr setzen."""
    from docx.oxml import parse_xml
    from docx.oxml.ns import nsdecls, qn
    for tag in ('w:pBdr', 'w:shd'):
        for alt in ppr.findall(qn(tag)):
            ppr.remove(alt)
    neu = []
    if raender:
        folge = ('top', 'left', 'bottom', 'right', 'between')
        xml = ''.join(_linie(*r) for r in sorted(raender, key=lambda r: folge.index(r[0])))
        neu.append(parse_xml(f'<w:pBdr {nsdecls("w")}>{xml}</w:pBdr>'))
    if fuellung:
        neu.append(parse_xml(f'<w:shd {nsdecls("w")} w:val="clear" w:color="auto" w:fill="{fuellung}"/>'))
    danach = ('tabs', 'suppressAutoHyphens', 'spacing', 'ind', 'contextualSpacing', 'jc', 'outlineLvl',
              'rPr', 'sectPr')
    stelle = next((i for i, e in enumerate(ppr) if e.tag.split('}')[1] in danach), len(ppr))
    for i, e in enumerate(neu):
        ppr.insert(stelle + i, e)


# --------------------------------------------------------------------------- Formatvorlagen


def stile(st, hole, schrift, abstand):
    """Wird am Ende von erzeuge_referenz aufgerufen und überschreibt die Grundstile (A4-Stufen von Basix)."""
    from docx.oxml import parse_xml
    from docx.oxml.ns import nsdecls, qn
    from docx.shared import Mm, Pt, RGBColor
    rgb = RGBColor.from_string
    ein = Mm(-EINZUG_MM)
    z = 1.25                    # ergibt mit dieser Schrift rund 1.5 (Basix)

    def s_(name, gr, farbe=DUNKEL, vor=0, nach=6, zeile=z, fett=False, basis=None, links=None, ohne_trennung=False):
        s = hole(name, basis=basis) if basis else st[name]
        schrift(s, gr, fett=fett, kursiv=False, farbe=rgb(farbe), name=SCHRIFT)
        abstand(s, vor, nach, zeile)
        if links is not None:
            s.paragraph_format.left_indent = links
        if ohne_trennung:
            ppr = s.element.get_or_add_pPr()
            if ppr.find(qn('w:suppressAutoHyphens')) is None:
                e = parse_xml(f'<w:suppressAutoHyphens {nsdecls("w")}/>')
                stelle = next((i for i, x in enumerate(ppr) if x.tag.split('}')[1] in
                               ('spacing', 'ind', 'contextualSpacing', 'jc', 'outlineLvl')), len(ppr))
                ppr.insert(stelle, e)
        return s

    for n, nach in (('Normal', 0), ('Body Text', 6), ('First Paragraph', 6), ('Compact', 3)):
        s_(n, 10.5, nach=nach)
    for n in ('Heading 1', 'TOC Heading'):
        s = s_(n, 24, vor=0, nach=9, zeile=1.0, links=ein, ohne_trennung=True)
        s.paragraph_format.keep_with_next = True
    s_('Heading 2', 18, BRAUN, 30, 8, 1.0, True, links=ein, ohne_trennung=True).paragraph_format.keep_with_next = True
    s_('Heading 3', 12, DUNKEL, 12, 3, 1.05, True, ohne_trennung=True)
    s_('Heading 4', 10.5, BRAUN, 9, 2, 1.05, True, ohne_trennung=True)
    s_('Zwischentitel', 16, BRAUN, 20, 6, 1.05, True, 'Body Text', ein, True).paragraph_format.keep_with_next = True

    # Titelseite
    s_('Title', 40, vor=36, nach=12, zeile=1.0, links=ein, ohne_trennung=True)
    s_('Subtitle', 16, BRAUN, 0, 6, 1.05, links=ein, ohne_trennung=True)
    s_('Titelvermerk', 10.5, BRAUN, 0, 0, z, links=ein)
    k = s_('Kicker', 9, BRAUN, 110, 6, 1.05, basis='Normal', links=ein)
    k.font.all_caps = True
    k.element.get_or_add_rPr().append(parse_xml(f'<w:spacing {nsdecls("w")} w:val="14"/>'))
    s = s_('Akzentstrich', 2, vor=0, nach=12, zeile=1.0, basis='Normal', links=ein)
    s.paragraph_format.right_indent = Mm(150 - 8.5 + EINZUG_MM)
    s.paragraph_format.keep_with_next = True
    _setze_rahmen(s.element.get_or_add_pPr(), [('top', GOLD, 24, 0)])

    # Abbildungen, Quellen, Balken
    s = s_('Abbildung', 10.5, vor=6, nach=9, zeile=1.0, basis='Normal', links=ein)
    s = s_('Beschriftung', 8, BRAUN, 0, 9, 1.1, basis='Normal', links=ein)
    s = s_('Fundstelle', 8, BRAUN, 12, 6, 1.1, basis='Body Text', links=ein)
    _setze_rahmen(s.element.get_or_add_pPr(), [('top', SAND, 4, 4)])
    s_('Kurzprofil', 9, basis='Normal')
    s_('Profilwort', 8, BRAUN, 2, 1, 1.05, basis='Normal', ohne_trennung=True)
    s_('Profilwert', 9, DUNKEL, 0, 0, 1.05, True, 'Normal', ohne_trennung=True)
    s_('Kasten', 10.5, basis=None)
    alt = st['Kasten'].element.get_or_add_pPr()
    for tag in ('w:pBdr', 'w:shd', 'w:ind', 'w:keepLines'):
        for e in alt.findall(qn(tag)):
            alt.remove(e)
    s_('Seitenzahl', 8, 'FFFFFF', 0, 0, 1.0, True, 'Normal')
    s_('Kastentitel', 12, DUNKEL, 0, 3, 1.05, True, 'Normal', ohne_trennung=True).paragraph_format.keep_with_next = True
    s_('Beispiel FaBe', 10.5, basis='Body Text')
    s_('Beispieltitel', 12, DUNKEL, 0, 3, 1.05, True, 'Normal', ohne_trennung=True).paragraph_format.keep_with_next = True
    s_('Beispielkopf', 9, BRAUN, 0, 3, 1.1, True, 'Normal', ohne_trennung=True).paragraph_format.keep_with_next = True

    # Verzeichnis: keine Führungspunkte
    for name, links, farbe, vor in (('TOC 1', 0, DUNKEL, 8), ('TOC 2', 6, BRAUN, 0)):
        s = s_(name, 10.5 if links == 0 else 9.5, farbe, vor, 1, 1.0, ohne_trennung=True)
        s.paragraph_format.left_indent = Mm(links - EINZUG_MM)
        for e in s.element.pPr.findall(qn('w:tabs')):
            s.element.pPr.remove(e)
        s.element.pPr.insert(_stelle(s.element.pPr), parse_xml(
            f'<w:tabs {nsdecls("w")}><w:tab w:val="right" w:pos="{BREIT_HOCH - EIN}"/></w:tabs>'))

    for name, gr in (('Tabellentext', 9), ('Tabellentext klein', 8)):
        s_(name, gr, DUNKEL, 0, 0, 1.1)
    for name, basis, gr in (('Tabellenkopf', 'Tabellentext', 9), ('Tabellenkopf klein', 'Tabellentext klein', 8)):
        s_(name, gr, 'FFFFFF', 0, 0, 1.1, True, basis, ohne_trennung=False).paragraph_format.keep_with_next = True
    s = s_('Literatur', 9, vor=0, nach=3, zeile=1.15, basis='Body Text')
    s.paragraph_format.left_indent, s.paragraph_format.first_line_indent = Mm(6), Mm(-6)
    s_('Registereintrag', 10, vor=0, nach=1, zeile=1.15, basis='Body Text').paragraph_format.keep_together = True
    try:
        hl = st['Hyperlink']
        hl.font.color.rgb = rgb(BRAUN)
        for e in hl.element.rPr.findall(qn('w:u')):
            hl.element.rPr.remove(e)
        hl.element.rPr.append(parse_xml(f'<w:u {nsdecls("w")} w:val="single" w:color="{GOLD}"/>'))
    except KeyError:
        pass


def _stelle(ppr):
    danach = ('suppressAutoHyphens', 'spacing', 'ind', 'contextualSpacing', 'jc', 'outlineLvl', 'rPr', 'sectPr')
    return next((i for i, e in enumerate(ppr) if e.tag.split('}')[1] in danach), len(ppr))


def tabellenstil(tab):
    from docx.oxml import parse_xml
    from docx.oxml.ns import nsdecls, qn
    for alt in tab.element.findall(qn('w:tblPr')) + tab.element.findall(qn('w:tblStylePr')):
        tab.element.remove(alt)
    tab.element.append(parse_xml(
        f'<w:tblPr {nsdecls("w")}><w:tblCellMar><w:top w:w="55" w:type="dxa"/><w:left w:w="100" w:type="dxa"/>'
        '<w:bottom w:w="55" w:type="dxa"/><w:right w:w="100" w:type="dxa"/></w:tblCellMar></w:tblPr>'))


def ohne_fuellpunkte(verzeichnis):
    """LibreOffice (UNO): Inhaltsverzeichnis ohne Punktlinie (vor dem Aktualisieren aufrufen)."""
    import uno
    try:
        ebenen = verzeichnis.LevelFormat
    except Exception:
        return
    for i in range(1, ebenen.getCount()):
        zeichen = []
        for zeichenfolge in ebenen.getByIndex(i):
            werte = list(zeichenfolge)
            if any(w.Name == 'TokenType' and w.Value == 'TokenTabStop' for w in werte):
                for w in werte:
                    if w.Name == 'TabStopFillCharacter':
                        w.Value = ' '
            zeichen.append(tuple(werte))
        wert = uno.Any('[][]com.sun.star.beans.PropertyValue', tuple(zeichen))
        uno.invoke(ebenen, 'replaceByIndex', (i, wert))


# --------------------------------------------------------------------------- fertige docx

def _text(p):
    from docx.oxml.ns import qn
    return ''.join(t.text or '' for t in p.iter(qn('w:t')))


def _stil(p):
    from docx.oxml.ns import qn
    s = p.find(f'{qn("w:pPr")}/{qn("w:pStyle")}')
    return s.get(qn('w:val')) if s is not None else ''


def _davor(p):
    from docx.oxml.ns import qn
    e = p.getprevious()
    while e is not None and e.tag in (qn('w:bookmarkStart'), qn('w:bookmarkEnd')):
        e = e.getprevious()
    return e


def _im_querformat(body):
    """Menge der Elemente, die im Querformat stehen."""
    from docx.oxml.ns import qn
    quer, puffer = set(), []
    for e in body:
        puffer.append(e)
        sp = e if e.tag == qn('w:sectPr') else e.find(f'{qn("w:pPr")}/{qn("w:sectPr")}') if e.tag == qn('w:p') else None
        if sp is not None:
            g = sp.find(qn('w:pgSz'))
            if g is not None and g.get(qn('w:orient')) == 'landscape':
                quer.update(puffer)       # Elemente selbst, nicht id(): lxml vergibt ids neu
            puffer = []
    return quer


def _mit(tag, **attr):
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    e = OxmlElement(tag)
    for k, v in attr.items():
        e.set(qn('w:' + k), str(v))
    return e


def _zelle(zelle, tag, element):
    from docx.oxml.ns import qn
    tcpr = zelle.get_or_add_tcPr()
    for alt in tcpr.findall(qn(tag)):
        tcpr.remove(alt)
    folge = ('tcW', 'gridSpan', 'vMerge', 'tcBorders', 'shd', 'noWrap', 'tcMar', 'vAlign')
    rang = folge.index(tag[2:])
    stelle = next((i for i, e in enumerate(tcpr)
                   if e.tag.split('}')[1] in folge and folge.index(e.tag.split('}')[1]) > rang), len(tcpr))
    tcpr.insert(stelle, element)


def _tabellen(body):
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    quer = _im_querformat(body)
    for tbl in body.findall(qn('w:tbl')):
        breite = BREIT_QUER if tbl in quer else BREIT_HOCH
        grid = tbl.find(qn('w:tblGrid')).findall(qn('w:gridCol'))
        alt = [int(g.get(qn('w:w')) or 1) for g in grid]
        neu = [round(a * breite / sum(alt)) for a in alt]
        for g, n in zip(grid, neu):
            g.set(qn('w:w'), str(n))
        pr = tbl.find(qn('w:tblPr'))
        for tag in ('w:tblW', 'w:tblInd', 'w:tblLayout', 'w:jc'):
            for e in pr.findall(qn(tag)):
                pr.remove(e)
        stelle = next((i for i, e in enumerate(pr) if e.tag.split('}')[1] in
                       ('tblBorders', 'shd', 'tblCellMar', 'tblLook', 'tblCaption', 'tblDescription')), len(pr))
        for e in reversed((_mit('w:tblW', w=breite, type='dxa'), _mit('w:tblInd', w=-EIN, type='dxa'), _mit('w:tblLayout', type='fixed'))):
            pr.insert(stelle, e)
        for i, zeile in enumerate(tbl.findall(qn('w:tr'))):
            trpr = zeile.find(qn('w:trPr'))
            if trpr is None:
                trpr = OxmlElement('w:trPr')
                zeile.insert(1 if zeile[0].tag == qn('w:tblPrEx') else 0, trpr)
            for tag in ('w:cantSplit',) + (('w:tblHeader',) if i == 0 else ()):
                if trpr.find(qn(tag)) is None:
                    trpr.append(OxmlElement(tag))
            for j, zelle in enumerate(zeile.findall(qn('w:tc'))):
                _zelle(zelle, 'w:tcW', _mit('w:tcW', w=neu[min(j, len(neu) - 1)], type='dxa'))
                if i == 0:
                    _zelle(zelle, 'w:tcBorders', OxmlElement('w:tcBorders'))
                    _zelle(zelle, 'w:shd', _mit('w:shd', val='clear', color='auto', fill=BRAUN))
                    for p in zelle.findall(qn('w:p')):
                        stil = p.find(f'{qn("w:pPr")}/{qn("w:pStyle")}')
                        if stil is not None:
                            stil.set(qn('w:val'), 'Tabellenkopfklein' if 'klein' in stil.get(qn('w:val')) else 'Tabellenkopf')
                elif i % 2 == 0:
                    _zelle(zelle, 'w:shd', _mit('w:shd', val='clear', color='auto', fill=HELL))


def _feld(breiten, oben=GOLD, rand=(110, 170), fuellung=HELL):
    """Leere einzeilige Tabelle über die volle Breite (Infofeld, Kurzprofil)."""
    from docx.oxml import parse_xml
    from docx.oxml.ns import nsdecls
    zellen = ''.join(
        f'<w:tc><w:tcPr><w:tcW w:w="{b}" w:type="dxa"/><w:shd w:val="clear" w:color="auto" w:fill="{fuellung}"/></w:tcPr></w:tc>'
        for b in breiten)
    return parse_xml(
        f'<w:tbl {nsdecls("w")}><w:tblPr><w:tblW w:w="{sum(breiten)}" w:type="dxa"/><w:tblInd w:w="{-EIN}" w:type="dxa"/>'
        f'<w:tblBorders>{_linie("top", oben, 12, 0)}</w:tblBorders><w:tblLayout w:type="fixed"/>'
        f'<w:tblCellMar><w:top w:w="{rand[0]}" w:type="dxa"/><w:left w:w="{rand[1]}" w:type="dxa"/>'
        f'<w:bottom w:w="{rand[0]}" w:type="dxa"/><w:right w:w="{rand[1]}" w:type="dxa"/></w:tblCellMar></w:tblPr>'
        '<w:tblGrid>' + ''.join(f'<w:gridCol w:w="{b}"/>' for b in breiten) + f'</w:tblGrid><w:tr>{zellen}</w:tr></w:tbl>')


def _abstand(pt, halten=False):
    from docx.oxml import parse_xml
    from docx.oxml.ns import nsdecls
    return parse_xml(f'<w:p {nsdecls("w")}><w:pPr>{"<w:keepNext/>" if halten else ""}<w:spacing w:before="0" w:after="0" w:line="{pt * 20}" w:lineRule="exact"/>'
                     '</w:pPr></w:p>')


def _kurzprofile(doc):
    from docx.oxml.ns import qn
    from docx.shared import Mm
    from docx.table import _Cell
    from docx.text.paragraph import Paragraph
    body = doc.element.body
    for p in [p for p in body.findall(qn('w:p')) if _stil(p) == 'Kurzprofil']:
        felder = _profil(_text(p))
        gewicht = {'Phase': 1.15, 'Sozialform': 1.15, 'Zeit': 1.2, 'Vorbereitung': .9, 'Selbstständigkeit': 1.12}
        g = [gewicht[b] for _, b, _ in felder]
        if len(felder) < 5:
            g = [x * BREIT_HOCH / 5.52 for x in g]
            g[-1] += BREIT_HOCH - sum(g)
        else:
            g = [x * BREIT_HOCH / sum(g) for x in g]
        tbl = _feld([round(x) for x in g], rand=(90, 130))
        p.addprevious(tbl)
        for tc, (symbole, wort, wert) in zip(tbl.iter(qn('w:tc')), felder):
            zelle = _Cell(tc, doc)
            q = zelle.add_paragraph(style='Profilwort')
            q.paragraph_format.keep_with_next = True
            for i, s in enumerate(symbole):
                if i:
                    q.add_run(' ')
                hoehe = {1: 8, 2: 6.4, 3: 5}[len(symbole)] * (.85 if s == 'ga' and len(symbole) > 1 else 1)
                bild = q.add_run().add_picture(os.path.join(grafiken.ZIEL, f'sym-{s}.png'), height=Mm(hoehe))
                bild._inline.docPr.set('descr', f'{wort}: {wert}' if i == 0 else '')
            q = zelle.add_paragraph(wort, style='Profilwort')
            q.paragraph_format.keep_with_next = True
            q = zelle.add_paragraph(wert, style='Profilwert')
            q.paragraph_format.keep_with_next = True
        p.addnext(_abstand(3, True))
        body.remove(p)


def _infofelder(doc):
    """Forschung, Hinweiskasten und FaBe-Beispiel als Infofeld (gleiche Fläche, der Titel sagt, was es ist)."""
    from docx.oxml.ns import qn
    from docx.text.paragraph import Paragraph
    body = doc.element.body
    gruppen, akt, art = [], None, None
    for e in list(body):
        stil = _stil(e) if e.tag == qn('w:p') else ''
        if stil.startswith('Heading') and _text(e) == 'Was die Forschung sagt':
            akt, art = [e], 'forschung'
            gruppen.append(akt)
        elif stil in ('Kasten', 'Kastentitel'):
            if art != 'kasten':
                akt, art = [], 'kasten'
                gruppen.append(akt)
            akt.append(e)
        elif stil in ('BeispielFaBe', 'Beispielkopf', 'Beispieltitel'):
            if art != 'fabe':
                akt, art = [], 'fabe'
                gruppen.append(akt)
            akt.append(e)
        elif art == 'forschung' and (e.tag in (qn('w:bookmarkStart'), qn('w:bookmarkEnd')) or
                                     e.tag == qn('w:p') and stil in ('BodyText', 'FirstParagraph', 'Compact')):
            akt.append(e)
        elif e.tag in (qn('w:bookmarkStart'), qn('w:bookmarkEnd')):
            continue
        else:
            akt, art = None, None
    for g in gruppen:
        while g[-1].tag != qn('w:p'):
            g.pop()
        tbl = _feld([BREIT_HOCH], rand=(150, 200))
        g[0].addprevious(_abstand(10))
        g[0].addprevious(tbl)
        g[-1].addnext(_abstand(8))
        tc = next(tbl.iter(qn('w:tc')))
        for e in g:
            tc.append(e)
        if _stil(g[0]).startswith('Heading'):
            Paragraph(g[0], doc).paragraph_format.space_before = 0
        letzter = Paragraph(g[-1], doc)
        letzter.paragraph_format.space_after = 0
        for e in g[:-1]:                       # Feld nicht über zwei Seiten teilen
            if e.tag == qn('w:p') and len(g) <= 5:
                Paragraph(e, doc).paragraph_format.keep_with_next = True
        if len(g) <= 5:
            tbl.find(qn('w:tr')).insert(0, _mit('w:trPr'))
            tbl.find(f'{qn("w:tr")}/{qn("w:trPr")}').append(_mit('w:cantSplit'))


def _bilder(body):
    """Abbildungen über den vollen Satzspiegel (Pandoc begrenzt sie auf die Textspalte)."""
    from docx.oxml.ns import qn
    for inline in body.iter(qn('wp:inline')):
        for s in ('distT', 'distB', 'distL', 'distR'):
            inline.set(s, '0')
    for p in body.findall(qn('w:p')):
        if _stil(p) != 'Abbildung':
            continue
        for ext in list(p.iter(qn('wp:extent'))) + list(p.iter(qn('a:ext'))):
            if ext.get('cx'):
                cx, cy = int(ext.get('cx')), int(ext.get('cy'))
                ext.set('cx', str(174 * 36000))
                ext.set('cy', str(round(cy * 174 * 36000 / cx)))


def _balken(body):
    """«So geht's»: Abschnittsbalken weiss fett auf braun; bleibt Überschrift."""
    from docx.shared import Mm, Pt, RGBColor
    from docx.oxml.ns import qn
    from docx.text.paragraph import Paragraph
    for p in body.findall(qn('w:p')):
        if not (_stil(p).startswith('Heading') and _text(p).startswith('So geht')):
            continue
        a = Paragraph(p, None)
        pf = a.paragraph_format
        pf.left_indent, pf.right_indent = Mm(-EINZUG_MM + 2), Mm(2)
        pf.space_before, pf.space_after, pf.keep_with_next = Pt(16), Pt(10), True
        _setze_rahmen(p.get_or_add_pPr(), [(s, BRAUN, 4, d) for s, d in (('top', 4), ('left', 5), ('bottom', 4), ('right', 5))], BRAUN)
        for r in a.runs:
            r.font.color.rgb = RGBColor(255, 255, 255)
            r.font.size = Pt(10.5)


def _listen(doc):
    """Aufzählung mit goldenem Quadrat, Ziffern fett braun, Einzüge nach Basix."""
    from docx.oxml import parse_xml
    from docx.oxml.ns import nsdecls, qn
    num = doc.part.numbering_part.element
    for lvl in num.iter(qn('w:lvl')):
        i = int(lvl.get(qn('w:ilvl')))
        for tag in ('w:pPr', 'w:rPr'):
            for e in lvl.findall(qn(tag)):
                lvl.remove(e)
        links = 340 + i * 300
        lvl.append(parse_xml(f'<w:pPr {nsdecls("w")}><w:tabs><w:tab w:val="num" w:pos="{links}"/></w:tabs><w:ind w:left="{links}" w:hanging="{340 if i == 0 else 260}"/></w:pPr>'))
        punkt = lvl.find(qn('w:numFmt')).get(qn('w:val')) == 'bullet'
        if punkt:
            lvl.find(qn('w:lvlText')).set(qn('w:val'), '■' if i == 0 else '–')
        schrift = f'<w:rFonts w:ascii="{SCHRIFT}" w:hAnsi="{SCHRIFT}" w:cs="{SCHRIFT}" w:hint="default"/>'
        lvl.append(parse_xml(f'<w:rPr {nsdecls("w")}>{schrift}' + (
            f'<w:color w:val="{GOLD if i == 0 else BRAUN}"/><w:position w:val="{1 if i == 0 else 0}"/><w:sz w:val="{20 if i == 0 else 21}"/>' if punkt else
            f'<w:b/><w:color w:val="{BRAUN}"/>') + '</w:rPr>'))


def _feinschliff(doc):
    """Akzentstrich unter Überschrift 1, Trennlinien, erste Schritte zusammenhalten, Kurzkarten kleiner."""
    from docx.oxml import parse_xml
    from docx.oxml.ns import nsdecls, qn
    from docx.shared import Pt
    from docx.text.paragraph import Paragraph
    body = doc.element.body
    quer = _im_querformat(body)
    kurz = False
    for p in body.findall(qn('w:p')):
        stil = _stil(p)
        if stil in ('Heading1', 'TOCHeading'):
            kurz = False
            strich = parse_xml(f'<w:p {nsdecls("w")}><w:pPr><w:pStyle w:val="Akzentstrich"/></w:pPr></w:p>')
            if p in quer:
                strich.pPr.append(_mit('w:ind', left=-EIN, right=BREIT_QUER - EIN - 482))
            p.addnext(strich)
        elif stil == 'Zwischentitel' and _text(p) == 'Kurzkarten':
            kurz = True
        elif stil == 'Heading2' and kurz:
            a = Paragraph(p, doc)
            a.paragraph_format.space_before, a.paragraph_format.space_after = Pt(18), Pt(4)
            for r in a.runs:
                r.font.size = Pt(13)
        for rect in p.iter('{urn:schemas-microsoft-com:vml}rect'):   # «---» entfällt
            rect.set('fillcolor', '#' + SAND)
            rect.set('stroked', 'f')
            rect.set('style', 'width:0;height:0.5pt')
        davor = _davor(p)
        num = f'{qn("w:pPr")}/{qn("w:numPr")}'
        if davor is not None and davor.tag == qn('w:p') and davor.find(num) is not None and p.find(num) is None \
                and stil in ('BodyText', 'FirstParagraph', 'Compact'):
            Paragraph(p, None).paragraph_format.space_before = Pt(4)
        if davor is not None and davor.tag == qn('w:tbl') and stil in ('BodyText', 'FirstParagraph', 'Compact'):
            Paragraph(p, None).paragraph_format.space_before = Pt(8)


def _register(doc):
    """Situationsregister: Listen bleiben Listen, aber ohne Aufzählungszeichen vor dem Pfeil."""
    from docx.oxml import parse_xml
    from docx.oxml.ns import nsdecls, qn
    eintraege = [p for p in doc.element.body.findall(qn('w:p'))
                 if _text(p).startswith('→') and p.find(f'{qn("w:pPr")}/{qn("w:numPr")}') is not None
                 and any('PAGEREF' in (i.text or '') for i in p.iter(qn('w:instrText')))]
    if not eintraege:
        return
    num = doc.part.numbering_part.element

    def frei(tag, attr):
        return max([int(e.get(qn(attr))) for e in num.findall(qn(tag))] + [0]) + 1
    aid, nid = frei('w:abstractNum', 'w:abstractNumId'), frei('w:num', 'w:numId')
    abstrakt = parse_xml(
        f'<w:abstractNum {nsdecls("w")} w:abstractNumId="{aid}"><w:lvl w:ilvl="0"><w:start w:val="1"/>'
        '<w:numFmt w:val="bullet"/><w:suff w:val="nothing"/><w:lvlText w:val="&#8203;"/><w:lvlJc w:val="left"/>'
        '<w:pPr><w:ind w:left="0" w:hanging="0"/></w:pPr></w:lvl></w:abstractNum>')
    erstes = num.find(qn('w:num'))
    if erstes is not None:
        erstes.addprevious(abstrakt)
    else:
        num.append(abstrakt)
    num.append(parse_xml(f'<w:num {nsdecls("w")} w:numId="{nid}"><w:abstractNumId w:val="{aid}"/></w:num>'))
    for p in eintraege:
        ppr = p.find(qn('w:pPr'))
        ppr.find(qn('w:pStyle')).set(qn('w:val'), 'Registereintrag')
        ppr.find(f'{qn("w:numPr")}/{qn("w:numId")}').set(qn('w:val'), str(nid))


def _vor_quellen(body):
    """«Fundstelle» nicht allein auf die neue Seite: Absatz davor mit ihr zusammenhalten."""
    from docx.oxml.ns import qn
    from docx.text.paragraph import Paragraph
    for p in body.findall(qn('w:p')):
        if _stil(p) == 'Fundstelle':
            davor = _davor(p)
            if davor is not None and davor.tag == qn('w:p'):
                Paragraph(davor, None).paragraph_format.keep_with_next = True


def _abschnitte(doc):
    """Jedes Kapitel (H1) wird ein eigener Abschnitt mit seinem Namen in der Kopfzeile."""
    from docx.enum.text import WD_TAB_ALIGNMENT
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    from docx.shared import Cm, Pt, RGBColor
    body = doc.element.body
    for p in [p for p in body.findall(qn('w:p')) if _stil(p) == 'Heading1']:
        davor = _davor(p)
        if davor is None or davor.find(f'{qn("w:pPr")}/{qn("w:sectPr")}') is not None:
            continue
        gilt, e = None, p          # geltende Seiteneinrichtung: nächster Abschnittswechsel ab hier
        while e is not None and gilt is None:
            gilt = e if e.tag == qn('w:sectPr') else e.find(f'{qn("w:pPr")}/{qn("w:sectPr")}')
            e = e.getnext()
        neu = copy.deepcopy(gilt)
        for ref in neu.findall(qn('w:headerReference')) + neu.findall(qn('w:footerReference')):
            neu.remove(ref)
        if davor.tag != qn('w:p'):
            leer = OxmlElement('w:p')
            davor.addnext(leer)
            davor = leer
        davor.get_or_add_pPr()._insert_sectPr(neu)

    for sektpr in body.iter(qn('w:sectPr')):   # sonst teilen sich Abschnitte dieselbe Kopfzeile
        for ref in sektpr.findall(qn('w:headerReference')) + sektpr.findall(qn('w:footerReference')):
            sektpr.remove(ref)

    titel, je_abschnitt = None, []
    for e in body:
        if e.tag == qn('w:p') and _stil(e) == 'Heading1' and titel is None:
            titel = _text(e)
        if e.tag == qn('w:sectPr') or e.find(f'{qn("w:pPr")}/{qn("w:sectPr")}') is not None:
            je_abschnitt.append(titel)
            titel = None

    def formatiere(run, gr, farbe, fett=False):
        run.font.name = SCHRIFT
        run.font.size = Pt(gr)
        run.font.color.rgb = RGBColor.from_string(farbe)
        run.font.bold = fett

    def leeren(absatz, sec):
        absatz.text = ''
        absatz.alignment = 0
        pf = absatz.paragraph_format
        pf.left_indent = -Cm(EINZUG_MM / 10)
        pf.tab_stops.clear_all()
        for t in absatz.style.paragraph_format.tab_stops:   # Tabs der Vorlage aufheben
            pf.tab_stops.add_tab_stop(t.position, WD_TAB_ALIGNMENT.CLEAR)
        pf.tab_stops.add_tab_stop(sec.page_width - sec.left_margin - sec.right_margin, WD_TAB_ALIGNMENT.RIGHT)

    def fusszeile(fuss, sec):
        """Tabelle: Titel links, Seitenzahl weiss auf mittelbraunem Feld rechts, goldene Oberlinie."""
        from docx.oxml import parse_xml
        from docx.oxml.ns import nsdecls
        breite = round((sec.page_width - sec.left_margin - sec.right_margin) / 635) + EIN
        feld = 700
        lauf = lambda t, f, fett='': (f'<w:r><w:rPr><w:rFonts w:ascii="{SCHRIFT}" w:hAnsi="{SCHRIFT}" w:cs="{SCHRIFT}"/>{fett}'
                                      f'<w:color w:val="{f}"/><w:sz w:val="16"/></w:rPr>{t}</w:r>')
        w = lambda t: lauf(t, 'FFFFFF', '<w:b/>')
        abs_ = lambda jc, inhalt: (f'<w:p><w:pPr><w:pStyle w:val="{"Seitenzahl" if jc == "center" else "Footer"}"/><w:spacing w:before="0" w:after="0" w:line="240" w:lineRule="auto"/><w:jc w:val="{jc}"/></w:pPr>{inhalt}</w:p>')
        zelle = lambda b_, fuell, inhalt: (f'<w:tc><w:tcPr><w:tcW w:w="{b_}" w:type="dxa"/>'
                                           + (f'<w:shd w:val="clear" w:color="auto" w:fill="{fuell}"/>' if fuell else '')
                                           + f'<w:vAlign w:val="center"/></w:tcPr>{inhalt}</w:tc>')
        tbl = parse_xml(
            f'<w:tbl {nsdecls("w")}><w:tblPr><w:tblW w:w="{breite}" w:type="dxa"/><w:tblInd w:w="{-EIN}" w:type="dxa"/>'
            f'<w:tblBorders>{_linie("top", GOLD, 12, 0)}</w:tblBorders><w:tblLayout w:type="fixed"/>'
            '<w:tblCellMar><w:left w:w="0" w:type="dxa"/><w:right w:w="0" w:type="dxa"/></w:tblCellMar></w:tblPr>'
            f'<w:tblGrid><w:gridCol w:w="{breite - feld}"/><w:gridCol w:w="{feld}"/></w:tblGrid>'
            '<w:tr><w:trPr><w:trHeight w:val="380" w:hRule="exact"/></w:trPr>'
            + zelle(breite - feld, '', abs_('left', lauf(f'<w:t>{FUSSTEXT}</w:t>', BRAUN)))
            + zelle(feld, MITTEL, abs_('center', w('<w:fldChar w:fldCharType="begin"/>') + w('<w:instrText xml:space="preserve"> PAGE </w:instrText>')
                                       + w('<w:fldChar w:fldCharType="separate"/>') + w('<w:t>1</w:t>') + w('<w:fldChar w:fldCharType="end"/>')))
            + '</w:tr></w:tbl>')
        p = fuss.paragraphs[0]
        p.text = ''
        p.paragraph_format.space_after = 0
        p.paragraph_format.line_spacing = Pt(1)
        p._p.addprevious(tbl)

    for i, (sec, name) in enumerate(zip(doc.sections, je_abschnitt)):
        sec.header_distance = sec.footer_distance = Cm(1.0)
        sec.different_first_page_header_footer = i == 0    # nur die Titelseite bleibt frei
        teile = [sec.header, sec.footer]
        if i == 0:
            teile += [sec.first_page_header, sec.first_page_footer]
        for t in teile:
            t.is_linked_to_previous = False
        fusszeile(sec.footer, sec)
        hp = sec.header.paragraphs[0]
        leeren(hp, sec)
        formatiere(hp.add_run('\t' + (name or 'Inhaltsverzeichnis')), 8, BRAUN)


def _titelseite(doc):
    """Schichtband (Erkennungszeichen Editorial) als Formen mit Designfarben, am unteren Blattrand."""
    from docx.oxml import parse_xml
    from docx.oxml.ns import qn
    p = next(p for p in doc.element.body.findall(qn('w:p')) if _stil(p) == 'Title')
    mm = 36000
    y, nr = 297 - 104, 9000
    for hoehe, farbe, text in ((26, 'accent1', ''), (17, 'accent6', ''), (17, 'dk2', ''), (14, 'accent5', ''), (30, 'dk1', 'ja')):
        inhalt = ''
        if text:
            zeile = lambda t: ('<w:p><w:pPr><w:pStyle w:val="Normal"/><w:spacing w:before="0" w:after="0" w:line="270" w:lineRule="auto"/></w:pPr><w:r><w:rPr>'
                               f'<w:color w:val="FFFFFF"/><w:sz w:val="16"/></w:rPr><w:t>{t}</w:t></w:r></w:p>')
            inhalt = f'<wps:txbx><w:txbxContent>{zeile("Nur für den eigenen Gebrauch")}{zeile("Stand: Dezember 2026")}</w:txbxContent></wps:txbx>'
        nr += 1
        r = parse_xml(
            '<w:r xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" '
            'xmlns:mc="http://schemas.openxmlformats.org/markup-compatibility/2006" '
            'xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing" '
            'xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" '
            'xmlns:wps="http://schemas.microsoft.com/office/word/2010/wordprocessingShape">'
            '<mc:AlternateContent><mc:Choice Requires="wps"><w:drawing>'
            f'<wp:anchor distT="0" distB="0" distL="0" distR="0" simplePos="0" relativeHeight="{nr}" behindDoc="1" locked="0" layoutInCell="1" allowOverlap="1">'
            '<wp:simplePos x="0" y="0"/><wp:positionH relativeFrom="page"><wp:posOffset>0</wp:posOffset></wp:positionH>'
            f'<wp:positionV relativeFrom="page"><wp:posOffset>{y * mm}</wp:posOffset></wp:positionV>'
            f'<wp:extent cx="{210 * mm}" cy="{hoehe * mm}"/><wp:effectExtent l="0" t="0" r="0" b="0"/><wp:wrapNone/>'
            f'<wp:docPr id="{nr}" name="Schichtband {nr - 9000}"/><wp:cNvGraphicFramePr/>'
            '<a:graphic><a:graphicData uri="http://schemas.microsoft.com/office/word/2010/wordprocessingShape"><wps:wsp><wps:cNvSpPr/>'
            f'<wps:spPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="{210 * mm}" cy="{hoehe * mm}"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom>'
            f'<a:solidFill><a:schemeClr val="{farbe.replace("dk1", "tx1").replace("dk2", "tx2")}"/></a:solidFill><a:ln><a:noFill/></a:ln></wps:spPr>{inhalt}'
            f'<wps:bodyPr lIns="{18 * mm}" tIns="{9 * mm}" rIns="{18 * mm}" bIns="0" anchor="t"/></wps:wsp></a:graphicData></a:graphic>'
            '</wp:anchor></w:drawing></mc:Choice></mc:AlternateContent></w:r>')
        p.append(r)
        y += hoehe


def _thema(pfad):
    """Designfarben, Designschrift und Silbentrennung in der docx setzen."""
    with zipfile.ZipFile(pfad) as z:
        inhalte = {n: z.read(n) for n in z.namelist()}
    farben = dict(dk1=DUNKEL, lt1='FFFFFF', dk2=BRAUN, lt2=HELL, accent1=GOLD, accent2=BRAUN, accent3=HELL,
                  accent4=GOLD, accent5=MITTEL, accent6=SAND, hlink=BRAUN, folHlink=BRAUN)
    for n in [n for n in inhalte if re.match(r'word/theme/theme\d*\.xml', n)]:
        t = inhalte[n].decode('utf-8')
        for k, f in farben.items():
            t = re.sub(rf'<a:{k}>.*?</a:{k}>', f'<a:{k}><a:srgbClr val="{f}"/></a:{k}>', t, flags=re.S)
        t = re.sub(r'(<a:(?:major|minor)Font>\s*<a:latin typeface=")[^"]*"', rf'\1{SCHRIFT}"', t)
        inhalte[n] = t.encode('utf-8')
    s = inhalte['word/settings.xml'].decode('utf-8')
    if 'autoHyphenation' not in s:
        neu = '<w:autoHyphenation w:val="true"/><w:consecutiveHyphenLimit w:val="3"/><w:hyphenationZone w:val="284"/>'
        m = re.search(r'<w:(?:defaultTabStop|doNotHyphenateCaps|characterSpacingControl|footnotePr|compat|rsids|mathPr|themeFontLang|clrSchemeMapping|decimalSymbol)\b|<m:mathPr|</w:settings>', s)
        s = s[:m.start()] + neu + s[m.start():]
        inhalte['word/settings.xml'] = s.encode('utf-8')
    tmp = pfad + '.tmp'
    with zipfile.ZipFile(tmp, 'w', zipfile.ZIP_DEFLATED) as z:
        for n, d in inhalte.items():
            z.writestr(n, d)
    os.replace(tmp, pfad)


FOLGE = {
    'pPr': 'pStyle keepNext keepLines pageBreakBefore framePr widowControl numPr suppressLineNumbers pBdr shd tabs '
           'suppressAutoHyphens kinsoku wordWrap overflowPunct topLinePunct autoSpaceDE autoSpaceDN bidi adjustRightInd '
           'snapToGrid spacing ind contextualSpacing mirrorIndents suppressOverlap jc textDirection textAlignment '
           'textboxTightWrap outlineLvl divId cnfStyle rPr sectPr pPrChange',
    'rPr': 'rStyle rFonts b bCs i iCs caps smallCaps strike dstrike outline shadow emboss imprint noProof snapToGrid '
           'vanish webHidden color spacing w kern position sz szCs highlight u effect bdr shd fitText vertAlign rtl cs em '
           'lang eastAsianLayout specVanish oMath',
    'style': 'name aliases basedOn next link autoRedefine hidden uiPriority semiHidden unhideWhenUsed qFormat locked '
             'personal personalCompose personalReply rsid pPr rPr tblPr trPr tcPr tblStylePr',
}


def _schemafolge(pfad):
    """Kindelemente in die von Word verlangte Reihenfolge bringen; kleine Mängel der Pandoc-Vorlage beheben."""
    from lxml import etree
    ns = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
    with zipfile.ZipFile(pfad) as z:
        inhalte = {n: z.read(n) for n in z.namelist()}
    for n in list(inhalte):
        if not re.match(r'word/(document|styles|numbering|settings|header\d*|footer\d*)\.xml$', n):
            continue
        baum = etree.fromstring(inhalte[n])
        for name, folge in FOLGE.items():
            rang = {ns + t: i for i, t in enumerate(folge.split())}
            for e in baum.iter(ns + name):
                kinder = list(e)
                e.text = None
                gesehen, neu = {}, []
                for k in sorted(kinder, key=lambda k: rang.get(k.tag, 99)):
                    k.tail = None
                    if k.tag in gesehen and name != 'style':
                        neu[gesehen[k.tag]] = k       # der spätere Eintrag gilt
                    else:
                        gesehen[k.tag] = len(neu)
                        neu.append(k)
                for k in kinder:
                    e.remove(k)
                e.extend(neu)
        for e in baum.iter(ns + 'nsid'):
            e.set(ns + 'val', e.get(ns + 'val')[-8:].rjust(8, '0'))
        for e in baum.iter(ns + 'pgMar'):
            if e.get(ns + 'gutter') is None:
                e.set(ns + 'gutter', '0')
        inhalte[n] = etree.tostring(baum, xml_declaration=True, encoding='UTF-8', standalone=True)
    s = inhalte['word/settings.xml'].decode('utf-8')
    wurzel = re.search(r'<w:settings[^>]*>', s).group(0)
    fuss = re.search(r'<w:footnotePr>.*?</w:footnotePr>', s, re.S)
    mathe = re.search(r'<m:mathPr>.*?</m:mathPr>', s, re.S)
    farb = re.search(r'<w:clrSchemeMapping[^>]*/>', s)
    s = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>' + wurzel + '<w:zoom w:percent="100"/><w:defaultTabStop w:val="720"/>'
         '<w:autoHyphenation w:val="true"/><w:consecutiveHyphenLimit w:val="3"/><w:hyphenationZone w:val="284"/>'
         '<w:characterSpacingControl w:val="doNotCompress"/><w:updateFields w:val="true"/>' + (fuss.group(0) if fuss else '')
         + '<w:compat><w:compatSetting w:name="compatibilityMode" w:uri="http://schemas.microsoft.com/office/word" w:val="15"/></w:compat>'
         + (mathe.group(0) if mathe else '') + '<w:themeFontLang w:val="de-CH"/>' + (farb.group(0) if farb else '')
         + '<w:decimalSymbol w:val="."/><w:listSeparator w:val=";"/></w:settings>')
    inhalte['word/settings.xml'] = s.encode('utf-8')
    tmp = pfad + '.tmp'
    with zipfile.ZipFile(tmp, 'w', zipfile.ZIP_DEFLATED) as z:
        for n, d in inhalte.items():
            z.writestr(n, d)
    os.replace(tmp, pfad)


def gestalte_docx(pfad):
    from docx import Document
    doc = Document(pfad)
    body = doc.element.body
    _tabellen(body)
    _kurzprofile(doc)
    _infofelder(doc)
    _bilder(body)
    _balken(body)
    _listen(doc)
    _register(doc)
    _feinschliff(doc)
    _vor_quellen(body)
    _titelseite(doc)
    _abschnitte(doc)
    doc.save(pfad)
    _thema(pfad)
    _schemafolge(pfad)

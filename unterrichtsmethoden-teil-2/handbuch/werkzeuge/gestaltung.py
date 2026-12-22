"""Gestaltung der Praxisfassung (nur Aussehen, nie Text). Wird von build_praxis.py benutzt.

    absetzen(text)        Markdown: Muster (Zeilenanfänge, Zwischentitel) in eigene Formatvorlagen
    tabellenstil(stil)    Referenzdokument: Tabellenvorlage
    stile(...)            Referenzdokument: Formatvorlagen
    gestalte_docx(pfad)   fertige docx: Tabellen, Situationsregister, «So geht's», Kopf- und Fusszeilen
"""
import copy
import re

MAGENTA, ROT, GRAUFL, GELB = 'C81A52', 'E0503F', 'ECEDF1', 'FEEFAF'
TEXT, GRAU, LINIE = '1F1F1F', '6B6B6B', 'C9CAD0'
KOPF_RECHTS = 'Methodenhandbuch'
RAND_LINKS_CM, RAND_RECHTS_CM = 2.0, 3.0   # Hochformat; Kopf/Fuss laufen bis 2 cm an den rechten Rand
QUELLENZEILEN = ('Zum Weiterlesen', 'Fundstelle:')

# --------------------------------------------------------------------------- Markdown


def _div(stil, zeilen):
    return ['', '::: {custom-style="%s"}' % stil, ''] + zeilen + ['', ':::', '']


def absetzen(text):
    aus, quellen = [], []
    block, stil = [], None      # Abschnitt unter «So geht's» bzw. «Was die Forschung sagt»

    def leere_block():
        nonlocal stil
        inhalt = '\n'.join(block).strip('\n')
        if inhalt:
            aus.extend(_div(stil, inhalt.split('\n')))
        block.clear()
        stil = None

    def leere_quellen():
        if quellen:
            aus.extend(_div('Fundstelle', list(quellen)))
            quellen.clear()

    for zeile in text.split('\n'):
        if zeile.startswith(QUELLENZEILEN):
            if stil:
                leere_block()
            quellen.append(zeile)
            continue
        leere_quellen()
        if stil:
            if not zeile.startswith(('#', ':::', '```', '|')):
                block.append(zeile)
                continue
            leere_block()
        if zeile.startswith('Kurzprofil:'):
            aus.extend(_div('Kurzprofil', ['**Kurzprofil:**' + zeile[len('Kurzprofil:'):]]))
        elif zeile in ('**Auf einen Blick**', '**Kurzkarten**'):
            aus.extend(_div('Zwischentitel', [zeile]))
        else:
            aus.append(zeile)
            if re.match(r'#{2,6} Was die Forschung sagt', zeile):
                stil = 'Forschung'
            elif re.match(r'#{2,6} So geht', zeile):
                stil = 'Schritte'
    if stil:
        leere_block()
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


def _flaeche(farbe, oben, unten, seite):
    """Gleichfarbiger Rahmen = Innenabstand der Fläche."""
    return [('top', farbe, 4, oben), ('left', farbe, 4, seite), ('bottom', farbe, 4, unten),
            ('right', farbe, 4, seite)]


def _kasten(stil, raender=(), fuellung=None, links=None, rechts=None, zusammen=False, mit_naechstem=False):
    pf = stil.paragraph_format
    if links is not None:
        pf.left_indent = links
    if rechts is not None:
        pf.right_indent = rechts
    if zusammen:
        pf.keep_together = True
    if mit_naechstem:
        pf.keep_with_next = True
    _setze_rahmen(stil.element.get_or_add_pPr(), raender, fuellung)


# --------------------------------------------------------------------------- Formatvorlagen


def stile(st, hole, schrift, abstand):
    """Wird am Ende von erzeuge_referenz aufgerufen und überschreibt die Grundstile."""
    from docx.oxml import parse_xml
    from docx.oxml.ns import nsdecls, qn
    from docx.shared import Pt, RGBColor
    magenta, text = RGBColor.from_string(MAGENTA), RGBColor.from_string(TEXT)
    grau, weiss = RGBColor.from_string(GRAU), RGBColor(255, 255, 255)

    for n in ('Normal', 'Body Text', 'First Paragraph', 'Compact'):
        s = st[n]
        schrift(s, 10.5, farbe=text)
        abstand(s, 0 if n != 'Normal' else None, {'Compact': 1.5, 'Normal': None}.get(n, 5), 1.18)

    # Titelseite: ein grosses Magentafeld
    for name, gr, vor, nach in (('Title', 34, 90, 24), ('Subtitle', 15, 0, 60)):
        s = st[name]
        schrift(s, gr, fett=name == 'Title', kursiv=False, farbe=weiss)
        abstand(s, vor, nach, 1.05)
        _kasten(s, _flaeche(MAGENTA, 31, 31, 16), MAGENTA, links=Pt(16), rechts=Pt(16))
    schrift(st['Titelvermerk'], 12, farbe=grau)

    # Teile und Kapitel: Magenta mit Linie darunter
    for name in ('Heading 1', 'TOC Heading'):
        s = st[name]
        schrift(s, 22, fett=True, kursiv=False, farbe=magenta)
        abstand(s, 24, 18, 1.0)
        _kasten(s, [('bottom', MAGENTA, 12, 6)], links=Pt(0))
    # Kartenkopf bzw. Abschnitt
    s = st['Heading 2']
    schrift(s, 15, fett=True, kursiv=False, farbe=magenta)
    abstand(s, 22, 7, 1.0)
    _kasten(s, [('bottom', MAGENTA, 6, 3)], mit_naechstem=True)

    for name, gr, vor, nach in (('Heading 3', 11.5, 11, 3), ('Heading 4', 10.5, 10, 2)):
        s = st[name]
        schrift(s, gr, fett=True, kursiv=False, farbe=text)
        abstand(s, vor, nach)
    s = hole('Zwischentitel', basis='Body Text')
    schrift(s, 12, fett=True, farbe=text)
    abstand(s, 14, 3)
    s.paragraph_format.keep_with_next = True

    s = hole('Kurzprofil', basis='Body Text')
    schrift(s, 10.5)
    abstand(s, 4, 6)
    _kasten(s, _flaeche(GRAUFL, 5, 5, 6), GRAUFL, links=Pt(6), rechts=Pt(6), zusammen=True,
            mit_naechstem=True)

    s = hole('Schritte', basis='Body Text')
    schrift(s, 10.5)
    abstand(s, 0, 2)
    _kasten(s, _flaeche(GRAUFL, 3, 3, 6), GRAUFL, links=Pt(6), rechts=Pt(6))

    s = hole('Forschung', basis='Body Text')
    schrift(s, 10.5)
    abstand(s, 0, 3)
    _kasten(s, _flaeche(GELB, 4, 4, 6), GELB, links=Pt(6), rechts=Pt(6), zusammen=True)

    s = st['Kasten']
    schrift(s, 10.5)
    abstand(s, 0, 4, 1.15)
    _kasten(s, _flaeche(GELB, 5, 5, 8), GELB, links=Pt(8), rechts=Pt(8), zusammen=True, mit_naechstem=True)

    s = st['Fundstelle']
    schrift(s, 8.5, kursiv=False, farbe=grau)
    abstand(s, 7, 4, 1.05)
    _kasten(s, [('top', LINIE, 4, 3)])

    # Inhaltsverzeichnis: Kapitel Magenta fett, Einträge mit Haarlinie, keine Punkte
    for name, links, gr, vor in (('TOC 1', 0, 11, 9), ('TOC 2', 17, 10, 0)):
        s = st[name]
        schrift(s, gr, fett=name == 'TOC 1', farbe=magenta if name == 'TOC 1' else text)
        abstand(s, vor, 1, 1.0)
        s.paragraph_format.left_indent = Pt(links)
        for alt in s.element.pPr.findall(qn('w:tabs')):
            s.element.pPr.remove(alt)
        _kasten(s, [('bottom', MAGENTA, 2, 2), ('between', MAGENTA, 2, 2)])
        breite = int((21 - RAND_LINKS_CM - RAND_RECHTS_CM) * 567)
        tabs = parse_xml(f'<w:tabs {nsdecls("w")}><w:tab w:val="right" w:pos="{breite}"/></w:tabs>')
        s.element.pPr.find(qn('w:pBdr')).addnext(tabs)

    for name, basis, gr in (('Tabellenkopf', 'Tabellentext', 9), ('Tabellenkopf klein', 'Tabellentext klein', 8)):
        s = hole(name, basis=basis)
        schrift(s, gr, fett=True, farbe=text)
        s.paragraph_format.keep_with_next = True

    s = hole('Registereintrag', basis='Body Text')
    schrift(s, 10.5)
    abstand(s, 0, 0.5, 1.05)
    s.paragraph_format.keep_together = True

    try:
        hl = st['Hyperlink']
        hl.font.color.rgb = magenta
        hl.font.underline = False
    except KeyError:
        pass


def tabellenstil(tab):
    from docx.oxml import parse_xml
    from docx.oxml.ns import nsdecls, qn
    for alt in tab.element.findall(qn('w:tblPr')) + tab.element.findall(qn('w:tblStylePr')):
        tab.element.remove(alt)
    ram = (_linie('top', MAGENTA, 6, 0) + '<w:left w:val="nil"/>' + _linie('bottom', MAGENTA, 6, 0)
           + '<w:right w:val="nil"/>' + _linie('insideH', LINIE, 4, 0) + '<w:insideV w:val="nil"/>')
    tab.element.append(parse_xml(
        f'<w:tblPr {nsdecls("w")}><w:tblBorders>{ram}</w:tblBorders>'
        '<w:tblCellMar><w:top w:w="40" w:type="dxa"/><w:left w:w="80" w:type="dxa"/>'
        '<w:bottom w:w="40" w:type="dxa"/><w:right w:w="80" w:type="dxa"/></w:tblCellMar></w:tblPr>'))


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


def _tabellen(body):
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn

    def zellen_eigenschaft(zelle, tag, element):
        tcpr = zelle.get_or_add_tcPr()
        for alt in tcpr.findall(qn(tag)):
            tcpr.remove(alt)
        folge = ('tcW', 'gridSpan', 'vMerge', 'tcBorders', 'shd', 'noWrap', 'tcMar', 'vAlign')
        rang = folge.index(tag[2:])
        stelle = next((i for i, e in enumerate(tcpr)
                       if e.tag.split('}')[1] in folge and folge.index(e.tag.split('}')[1]) > rang), len(tcpr))
        tcpr.insert(stelle, element)

    def mit(tag, **attr):
        e = OxmlElement(tag)
        for k, v in attr.items():
            e.set(qn('w:' + k), v)
        return e

    for tbl in body.iter(qn('w:tbl')):
        for i, zeile in enumerate(tbl.findall(qn('w:tr'))):
            trpr = zeile.find(qn('w:trPr'))
            if trpr is None:
                trpr = OxmlElement('w:trPr')
                zeile.insert(1 if zeile[0].tag == qn('w:tblPrEx') else 0, trpr)
            for tag in ('w:cantSplit',) + (('w:tblHeader',) if i == 0 else ()):
                if trpr.find(qn(tag)) is None:
                    trpr.append(OxmlElement(tag))
            if i:
                continue
            for zelle in zeile.findall(qn('w:tc')):
                zellen_eigenschaft(zelle, 'w:shd', mit('w:shd', val='clear', color='auto', fill=GRAUFL))
                rahmen = OxmlElement('w:tcBorders')
                rahmen.append(mit('w:bottom', val='single', sz='10', space='0', color=MAGENTA))
                zellen_eigenschaft(zelle, 'w:tcBorders', rahmen)
                for p in zelle.findall(qn('w:p')):
                    stil = p.find(f'{qn("w:pPr")}/{qn("w:pStyle")}')
                    if stil is not None:
                        klein = 'klein' in stil.get(qn('w:val'))
                        stil.set(qn('w:val'), 'Tabellenkopfklein' if klein else 'Tabellenkopf')


def _balken(body):
    """«So geht's»: roter Balken mit weisser Schrift; bleibt Überschrift 3 bzw. 4."""
    from docx.shared import Pt, RGBColor
    from docx.oxml.ns import qn
    from docx.text.paragraph import Paragraph
    for p in body.findall(qn('w:p')):
        if not (_stil(p).startswith('Heading') and _text(p).startswith('So geht')):
            continue
        a = Paragraph(p, None)
        a.paragraph_format.left_indent = a.paragraph_format.right_indent = Pt(6)
        a.paragraph_format.space_after = Pt(0)
        a.paragraph_format.keep_with_next = True
        _setze_rahmen(p.get_or_add_pPr(), _flaeche(ROT, 3, 3, 6), ROT)
        for r in a.runs:
            r.font.color.rgb = RGBColor(255, 255, 255)
            r.font.size = Pt(12)


def _listenflaechen(body):
    """Listen innerhalb von «So geht's» und «Was die Forschung sagt» erhalten dieselbe Fläche
    (Pandoc gibt ihnen die Formatvorlage des Abschnitts nicht mit)."""
    from docx.oxml.ns import qn
    from docx.shared import Pt
    from docx.text.paragraph import Paragraph
    farbe = None
    for e in body:
        if e.tag in (qn('w:bookmarkStart'), qn('w:bookmarkEnd')):
            continue
        if e.tag != qn('w:p'):
            farbe = None
            continue
        stil = _stil(e)
        if stil.startswith('Heading'):
            t = _text(e)
            farbe = GRAUFL if t.startswith('So geht') else GELB if t == 'Was die Forschung sagt' else None
        elif stil in ('Fundstelle', 'Zwischentitel', 'Kurzprofil'):
            farbe = None
        elif farbe and e.find(f'{qn("w:pPr")}/{qn("w:numPr")}') is not None:
            pf = Paragraph(e, None).paragraph_format
            pf.left_indent, pf.first_line_indent, pf.right_indent = Pt(24), Pt(-18), Pt(6)
            _setze_rahmen(e.pPr, [('top', farbe, 4, 1), ('left', farbe, 4, 6), ('bottom', farbe, 4, 1),
                                  ('right', farbe, 4, 6)], farbe)


def _feinschliff(body):
    """Waagrechte Trennlinien leise; etwas Luft nach Tabellen."""
    from docx.oxml.ns import qn
    from docx.shared import Pt
    from docx.text.paragraph import Paragraph
    for p in body.findall(qn('w:p')):
        for rect in p.iter('{urn:schemas-microsoft-com:vml}rect'):
            rect.set('fillcolor', '#' + LINIE)
            rect.set('stroked', 'f')
            rect.set('style', 'width:0;height:0.5pt')
        davor = _davor(p)
        if davor is not None and davor.tag == qn('w:tbl') and _stil(p) in ('BodyText', 'FirstParagraph', 'Compact'):
            Paragraph(p, None).paragraph_format.space_before = Pt(7)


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
        '<w:pPr><w:ind w:left="567" w:hanging="283"/></w:pPr></w:lvl></w:abstractNum>')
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
        run.font.size = Pt(gr)
        run.font.color.rgb = RGBColor.from_string(farbe)
        run.font.bold = fett

    def leeren(absatz, sec, seite):
        absatz.text = ''
        absatz.alignment = 0
        pf = absatz.paragraph_format
        rechts = sec.right_margin - Cm(2.0) if sec.right_margin > Cm(2.0) else 0
        pf.right_indent = -rechts
        pf.tab_stops.clear_all()
        for t in absatz.style.paragraph_format.tab_stops:   # Tabs der Vorlage aufheben
            pf.tab_stops.add_tab_stop(t.position, WD_TAB_ALIGNMENT.CLEAR)
        pf.tab_stops.add_tab_stop(sec.page_width - sec.left_margin - sec.right_margin + rechts,
                                  WD_TAB_ALIGNMENT.RIGHT)
        _setze_rahmen(absatz._p.get_or_add_pPr(), [(seite, MAGENTA, 6, 4)])

    def seitenzahl(absatz, sec):
        leeren(absatz, sec, 'top')
        formatiere(absatz.add_run('\t'), 10, MAGENTA, True)
        for typ, wert in (('begin', None), (None, ' PAGE '), ('separate', None), ('t', '1'), ('end', None)):
            r = absatz.add_run()
            formatiere(r, 10, MAGENTA, True)
            e = OxmlElement('w:t' if typ == 't' else 'w:fldChar' if typ else 'w:instrText')
            if typ == 't':
                e.text = wert
            elif typ:
                e.set(qn('w:fldCharType'), typ)
            else:
                e.set(qn('xml:space'), 'preserve')
                e.text = wert
            r._r.append(e)

    for i, (sec, name) in enumerate(zip(doc.sections, je_abschnitt)):
        sec.different_first_page_header_footer = i == 0    # nur die Titelseite bleibt frei
        teile = [sec.header, sec.footer]
        if i == 0:
            teile += [sec.first_page_header, sec.first_page_footer]
        for t in teile:
            t.is_linked_to_previous = False
        seitenzahl(sec.footer.paragraphs[0], sec)
        hp = sec.header.paragraphs[0]
        leeren(hp, sec, 'bottom')
        formatiere(hp.add_run(name or 'Inhaltsverzeichnis'), 9.5, MAGENTA, True)
        formatiere(hp.add_run('\t' + KOPF_RECHTS), 8, GRAU)


def gestalte_docx(pfad):
    from docx import Document
    doc = Document(pfad)
    _tabellen(doc.element.body)
    _balken(doc.element.body)
    _listenflaechen(doc.element.body)
    _register(doc)
    _feinschliff(doc.element.body)
    _vor_quellen(doc.element.body)
    _abschnitte(doc)
    doc.save(pfad)

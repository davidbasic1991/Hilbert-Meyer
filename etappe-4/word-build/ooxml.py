# -*- coding: utf-8 -*-
"""Statische OOXML-Teile: Formatvorlagen, Nummerierung, Einstellungen, Kopf-/Fusszeilen."""
from xml.sax.saxutils import escape

W_NS = ('xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" '
        'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" '
        'xmlns:mc="http://schemas.openxmlformats.org/markup-compatibility/2006" '
        'xmlns:w14="http://schemas.microsoft.com/office/word/2010/wordml" '
        'mc:Ignorable="w14"')
XML = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'

# ---- Seitenmasse (twips) -------------------------------------------------
PAGE_W, PAGE_H = 11906, 16838
M_TOP, M_BOTTOM = 1531, 1531      # 2.7 cm
M_IN, M_OUT = 1588, 1361          # 2.8 / 2.4 cm
TEXT_W = PAGE_W - M_IN - M_OUT    # 8957

ACC = '1F3A5F'      # Akzent (dunkles Blau)
ACC2 = '3E6A8A'
GREY = '5A6270'
BOX = 'EEF2F7'
BOX_EX = 'F7F3E8'
BOX_EX_BAR = 'B08A3E'
SERIF = 'Cambria'
SANS = 'Calibri'


def rfonts(f):
    return f'<w:rFonts w:ascii="{f}" w:hAnsi="{f}" w:eastAsia="{f}" w:cs="{f}"/>'


def pstyle(sid, name, based='Normal', nxt=None, ppr='', rpr='', q=True, link=None, ui=None, extra=''):
    s = f'<w:style w:type="paragraph" w:styleId="{sid}"><w:name w:val="{name}"/>'
    if based:
        s += f'<w:basedOn w:val="{based}"/>'
    if nxt:
        s += f'<w:next w:val="{nxt}"/>'
    if ui is not None:
        s += f'<w:uiPriority w:val="{ui}"/>'
    if q:
        s += '<w:qFormat/>'
    if ppr:
        s += f'<w:pPr>{ppr}</w:pPr>'
    if rpr:
        s += f'<w:rPr>{rpr}</w:rPr>'
    return s + '</w:style>'


def cstyle(sid, name, rpr, based='DefaultParagraphFont', ui=None):
    s = f'<w:style w:type="character" w:styleId="{sid}"><w:name w:val="{name}"/><w:basedOn w:val="{based}"/>'
    if ui is not None:
        s += f'<w:uiPriority w:val="{ui}"/>'
    return s + f'<w:qFormat/><w:rPr>{rpr}</w:rPr></w:style>'


def styles_xml():
    S = []
    S.append(XML + f'<w:styles {W_NS}>')
    S.append('<w:docDefaults><w:rPrDefault><w:rPr>' + rfonts(SERIF) +
             '<w:color w:val="1E1E1E"/><w:sz w:val="21"/><w:szCs w:val="21"/>'
             '<w:lang w:val="de-CH" w:eastAsia="de-CH" w:bidi="ar-SA"/></w:rPr></w:rPrDefault>'
             '<w:pPrDefault><w:pPr><w:widowControl/><w:spacing w:after="120" w:line="288" w:lineRule="auto"/></w:pPr></w:pPrDefault>'
             '</w:docDefaults>')
    # Grundvorlagen
    S.append('<w:style w:type="paragraph" w:default="1" w:styleId="Normal"><w:name w:val="Normal"/><w:qFormat/>'
             '<w:pPr><w:jc w:val="both"/></w:pPr></w:style>')
    S.append('<w:style w:type="character" w:default="1" w:styleId="DefaultParagraphFont"><w:name w:val="Default Paragraph Font"/>'
             '<w:uiPriority w:val="1"/><w:semiHidden/><w:unhideWhenUsed/></w:style>')
    S.append('<w:style w:type="table" w:default="1" w:styleId="TableNormal"><w:name w:val="Normal Table"/><w:uiPriority w:val="99"/>'
             '<w:semiHidden/><w:unhideWhenUsed/><w:tblPr><w:tblInd w:w="0" w:type="dxa"/><w:tblCellMar>'
             '<w:top w:w="0" w:type="dxa"/><w:left w:w="108" w:type="dxa"/><w:bottom w:w="0" w:type="dxa"/><w:right w:w="108" w:type="dxa"/>'
             '</w:tblCellMar></w:tblPr></w:style>')
    S.append('<w:style w:type="numbering" w:default="1" w:styleId="NoList"><w:name w:val="No List"/><w:uiPriority w:val="99"/>'
             '<w:semiHidden/><w:unhideWhenUsed/></w:style>')

    # ---- Ueberschriften ----------------------------------------------------
    hd = rfonts(SANS) + '<w:b/><w:bCs/>'
    nohy = '<w:suppressAutoHyphens/>'
    S.append(pstyle('Heading1', 'heading 1', nxt='Normal', ui=9,
        ppr='<w:keepNext/><w:keepLines/><w:pageBreakBefore/><w:numPr><w:ilvl w:val="0"/><w:numId w:val="1"/></w:numPr>'
            '<w:pBdr><w:bottom w:val="single" w:sz="12" w:space="8" w:color="' + ACC + '"/></w:pBdr>'
            + nohy + '<w:spacing w:before="1700" w:after="480" w:line="240" w:lineRule="auto"/><w:jc w:val="left"/><w:outlineLvl w:val="0"/>',
        rpr=hd + f'<w:color w:val="{ACC}"/><w:sz w:val="48"/><w:szCs w:val="48"/>'))
    S.append(pstyle('Heading2', 'heading 2', nxt='Normal', ui=9,
        ppr='<w:keepNext/><w:keepLines/><w:numPr><w:ilvl w:val="1"/><w:numId w:val="1"/></w:numPr>'
            + nohy + '<w:spacing w:before="560" w:after="180" w:line="240" w:lineRule="auto"/><w:jc w:val="left"/><w:outlineLvl w:val="1"/>',
        rpr=hd + f'<w:color w:val="{ACC}"/><w:sz w:val="34"/><w:szCs w:val="34"/>'))
    S.append(pstyle('Heading2Un', 'Überschrift 2 ohne Nummer', based='Heading2', nxt='Normal',
        ppr='<w:numPr><w:ilvl w:val="0"/><w:numId w:val="0"/></w:numPr><w:ind w:left="0" w:firstLine="0"/>'))
    S.append(pstyle('Heading3', 'heading 3', nxt='Normal', ui=9,
        ppr='<w:keepNext/><w:keepLines/>' + nohy + '<w:spacing w:before="360" w:after="100" w:line="240" w:lineRule="auto"/><w:jc w:val="left"/><w:outlineLvl w:val="2"/>',
        rpr=hd + f'<w:color w:val="{ACC2}"/><w:sz w:val="26"/><w:szCs w:val="26"/>'))
    S.append(pstyle('Heading3Num', 'Überschrift 3 nummeriert', based='Heading3', nxt='Normal',
        ppr='<w:numPr><w:ilvl w:val="2"/><w:numId w:val="1"/></w:numPr>'))
    S.append(pstyle('Heading3Count', 'Überschrift 3 gezählt', based='Heading3', nxt='Normal',
        ppr='<w:numPr><w:ilvl w:val="0"/><w:numId w:val="3"/></w:numPr>'))
    S.append(pstyle('Schritt', 'Überschrift Schritt', based='Heading3', nxt='Normal',
        ppr='<w:numPr><w:ilvl w:val="0"/><w:numId w:val="2"/></w:numPr>'
            f'<w:pBdr><w:top w:val="single" w:sz="8" w:space="8" w:color="{ACC2}"/></w:pBdr>'
            '<w:spacing w:before="560" w:after="160" w:line="240" w:lineRule="auto"/>',
        rpr=f'<w:color w:val="{ACC}"/><w:sz w:val="30"/><w:szCs w:val="30"/>'))
    S.append(pstyle('Schrittabschnitt', 'Schrittabschnitt', nxt='Normal',
        ppr='<w:keepNext/><w:keepLines/><w:numPr><w:ilvl w:val="1"/><w:numId w:val="2"/></w:numPr>' + nohy +
            '<w:spacing w:before="240" w:after="60" w:line="240" w:lineRule="auto"/><w:jc w:val="left"/><w:outlineLvl w:val="3"/>',
        rpr=rfonts(SANS) + f'<w:b/><w:bCs/><w:color w:val="{ACC2}"/><w:sz w:val="23"/><w:szCs w:val="23"/>'))
    S.append(pstyle('Heading4', 'heading 4', nxt='Normal', ui=9,
        ppr='<w:keepNext/><w:keepLines/>' + nohy + '<w:spacing w:before="260" w:after="80" w:line="240" w:lineRule="auto"/><w:jc w:val="left"/><w:outlineLvl w:val="3"/>',
        rpr=hd + f'<w:color w:val="{GREY}"/><w:sz w:val="23"/><w:szCs w:val="23"/>'))
    S.append(pstyle('Heading5', 'heading 5', nxt='Normal', ui=9,
        ppr='<w:keepNext/><w:keepLines/>' + nohy + '<w:spacing w:before="220" w:after="60" w:line="240" w:lineRule="auto"/><w:jc w:val="left"/><w:outlineLvl w:val="4"/>',
        rpr=hd + '<w:i/><w:iCs/>' + f'<w:color w:val="{GREY}"/><w:sz w:val="21"/><w:szCs w:val="21"/>'))

    # ---- Titelei -----------------------------------------------------------
    S.append(pstyle('Title', 'Title', nxt='Subtitle', ui=10,
        ppr=nohy + '<w:spacing w:before="3400" w:after="360" w:line="240" w:lineRule="auto"/><w:jc w:val="left"/>',
        rpr=hd + f'<w:color w:val="{ACC}"/><w:sz w:val="76"/><w:szCs w:val="76"/>'))
    S.append(pstyle('Subtitle', 'Subtitle', nxt='Normal', ui=11,
        ppr=f'<w:pBdr><w:top w:val="single" w:sz="12" w:space="14" w:color="{ACC}"/></w:pBdr>' + nohy +
            '<w:spacing w:before="240" w:after="0" w:line="300" w:lineRule="auto"/><w:jc w:val="left"/>',
        rpr=f'<w:i/><w:iCs/><w:color w:val="{GREY}"/><w:sz w:val="30"/><w:szCs w:val="30"/>'))
    S.append(pstyle('TOCHeading', 'TOC Heading', based='Normal', nxt='Normal', ui=39,
        ppr='<w:keepNext/>' + nohy + '<w:spacing w:before="0" w:after="360" w:line="240" w:lineRule="auto"/><w:jc w:val="left"/>',
        rpr=hd + f'<w:color w:val="{ACC}"/><w:sz w:val="48"/><w:szCs w:val="48"/>'))
    tocr = f'<w:right w:val="dotted" w:leader="dot" w:pos="{TEXT_W}"/>'
    S.append(pstyle('TOC1', 'toc 1', nxt='Normal', ui=39, q=False,
        ppr=f'<w:tabs><w:tab w:val="left" w:pos="1021"/><w:tab w:val="right" w:leader="dot" w:pos="{TEXT_W}"/></w:tabs>'
            '<w:spacing w:before="200" w:after="40" w:line="240" w:lineRule="auto"/><w:ind w:left="1021" w:right="567" w:hanging="1021"/><w:jc w:val="left"/>',
        rpr=rfonts(SANS) + f'<w:b/><w:bCs/><w:color w:val="{ACC}"/><w:sz w:val="22"/><w:szCs w:val="22"/>'))
    S.append(pstyle('TOC2', 'toc 2', nxt='Normal', ui=39, q=False,
        ppr=f'<w:tabs><w:tab w:val="left" w:pos="1021"/><w:tab w:val="right" w:leader="dot" w:pos="{TEXT_W}"/></w:tabs>'
            '<w:spacing w:before="60" w:after="0" w:line="240" w:lineRule="auto"/><w:ind w:left="1021" w:right="567" w:hanging="624"/><w:jc w:val="left"/>',
        rpr=rfonts(SANS) + '<w:sz w:val="20"/><w:szCs w:val="20"/>'))
    S.append(pstyle('TOC3', 'toc 3', nxt='Normal', ui=39, q=False,
        ppr=f'<w:tabs><w:tab w:val="left" w:pos="1850"/><w:tab w:val="right" w:leader="dot" w:pos="{TEXT_W}"/></w:tabs>'
            '<w:spacing w:before="0" w:after="0" w:line="240" w:lineRule="auto"/><w:ind w:left="1850" w:right="567" w:hanging="829"/><w:jc w:val="left"/>',
        rpr=rfonts(SANS) + f'<w:color w:val="{GREY}"/><w:sz w:val="18"/><w:szCs w:val="18"/>'))

    # ---- Absatzformate -----------------------------------------------------
    S.append(pstyle('Hinweiszeile', 'Hinweiszeile', nxt='Normal',
        ppr='<w:keepLines/><w:jc w:val="left"/>', rpr=f'<w:i/><w:iCs/><w:color w:val="{GREY}"/>'))
    S.append(pstyle('Absatzmarke', 'Absatzmarke', nxt='Normal',
        ppr='<w:keepNext/><w:keepLines/><w:spacing w:before="200" w:after="60"/><w:jc w:val="left"/>',
        rpr=rfonts(SANS) + f'<w:b/><w:bCs/><w:color w:val="{ACC}"/>'))
    S.append(pstyle('Listeneinleitung', 'Listeneinleitung', nxt='Normal', ppr='<w:keepNext/><w:keepLines/>'))
    S.append(pstyle('Beispiel', 'Beispiel', nxt='Beispiel',
        ppr=f'<w:keepLines/><w:pBdr><w:top w:val="single" w:sz="4" w:space="5" w:color="{BOX_EX}"/><w:left w:val="single" w:sz="24" w:space="8" w:color="{BOX_EX_BAR}"/><w:bottom w:val="single" w:sz="4" w:space="5" w:color="{BOX_EX}"/><w:right w:val="single" w:sz="4" w:space="6" w:color="{BOX_EX}"/></w:pBdr>'
            f'<w:shd w:val="clear" w:color="auto" w:fill="{BOX_EX}"/><w:spacing w:before="40" w:after="120"/><w:ind w:left="284" w:right="142"/>'))
    S.append(pstyle('HinweisEnde', 'Hinweis Ende', based='Hinweis', nxt='Normal', ppr='<w:keepNext w:val="0"/>'))
    S.append(pstyle('Hinweis', 'Hinweis', nxt='Hinweis',
        ppr=f'<w:keepNext/><w:keepLines/><w:pBdr><w:top w:val="single" w:sz="4" w:space="5" w:color="{BOX}"/><w:left w:val="single" w:sz="24" w:space="8" w:color="{ACC2}"/><w:bottom w:val="single" w:sz="4" w:space="5" w:color="{BOX}"/><w:right w:val="single" w:sz="4" w:space="6" w:color="{BOX}"/></w:pBdr>'
            f'<w:shd w:val="clear" w:color="auto" w:fill="{BOX}"/><w:spacing w:before="120" w:after="120" w:line="264" w:lineRule="auto"/><w:ind w:left="284" w:right="142"/><w:jc w:val="left"/>',
        rpr='<w:sz w:val="20"/><w:szCs w:val="20"/>'))
    S.append(pstyle('MerkkastenTitel', 'Merkkasten Titel', nxt='MerkkastenListe',
        ppr=f'<w:keepNext/><w:keepLines/><w:pBdr><w:top w:val="single" w:sz="4" w:space="5" w:color="{BOX}"/><w:left w:val="single" w:sz="24" w:space="8" w:color="{ACC}"/><w:bottom w:val="single" w:sz="4" w:space="5" w:color="{BOX}"/><w:right w:val="single" w:sz="4" w:space="6" w:color="{BOX}"/></w:pBdr>'
            f'<w:shd w:val="clear" w:color="auto" w:fill="{BOX}"/><w:spacing w:before="360" w:after="0" w:line="264" w:lineRule="auto"/>'
            '<w:ind w:left="284" w:right="142"/><w:jc w:val="left"/>',
        rpr=rfonts(SANS) + f'<w:b/><w:bCs/><w:color w:val="{ACC}"/><w:sz w:val="24"/><w:szCs w:val="24"/>'))
    S.append(pstyle('MerkkastenListeEnde', 'Merkkasten Aufzählung Ende', based='MerkkastenListe', nxt='Normal', ppr='<w:keepNext w:val="0"/>'))
    S.append(pstyle('MerkkastenListe', 'Merkkasten Aufzählung', nxt='MerkkastenListe',
        ppr=f'<w:keepNext/><w:keepLines/><w:numPr><w:ilvl w:val="0"/><w:numId w:val="6"/></w:numPr><w:pBdr><w:top w:val="single" w:sz="4" w:space="5" w:color="{BOX}"/><w:left w:val="single" w:sz="24" w:space="8" w:color="{ACC}"/><w:bottom w:val="single" w:sz="4" w:space="5" w:color="{BOX}"/><w:right w:val="single" w:sz="4" w:space="6" w:color="{BOX}"/></w:pBdr>'
            f'<w:shd w:val="clear" w:color="auto" w:fill="{BOX}"/><w:spacing w:before="0" w:after="60" w:line="264" w:lineRule="auto"/>'
            '<w:ind w:left="624" w:right="142" w:hanging="340"/><w:jc w:val="left"/>',
        rpr='<w:sz w:val="20"/><w:szCs w:val="20"/>'))
    S.append(pstyle('Abschnittsende', 'Abschnittsende', q=False,
        ppr='<w:spacing w:before="0" w:after="0" w:line="20" w:lineRule="exact"/>', rpr='<w:sz w:val="2"/><w:szCs w:val="2"/>'))
    S.append(pstyle('Literaturangabe', 'Literaturangabe', nxt='Literaturangabe',
        ppr='<w:keepLines/><w:spacing w:after="100"/><w:ind w:left="454" w:hanging="454"/><w:jc w:val="left"/>'))
    S.append(pstyle('NachTabelle', 'Standardtext nach Tabelle', based='Normal', ppr='<w:spacing w:before="240"/>'))
    for sid, nm, base in [('ListeneinleitungNT', 'Listeneinleitung nach Tabelle', 'Listeneinleitung'), ('ListNumberNT', 'Nummerierung nach Tabelle', 'ListNumber'),
                          ('ListBulletNT', 'Aufzählung nach Tabelle', 'ListBullet'), ('ListNumberParenNT', 'Nummerierung Klammer nach Tabelle', 'ListNumberParen'),
                          ('HinweiszeileNT', 'Hinweiszeile nach Tabelle', 'Hinweiszeile'), ('AbsatzmarkeNT', 'Absatzmarke nach Tabelle', 'Absatzmarke')]:
        S.append(pstyle(sid, nm, based=base, q=False, ppr='<w:spacing w:before="240"/>'))
    S.append(pstyle('ListNumberParen', 'Nummerierung Klammer', based='ListNumber',
        ppr='<w:numPr><w:ilvl w:val="0"/><w:numId w:val="8"/></w:numPr><w:ind w:left="567" w:hanging="454"/><w:jc w:val="left"/>'))
    # Listen
    S.append(pstyle('ListBullet', 'List Bullet', ui=36,
        ppr='<w:numPr><w:ilvl w:val="0"/><w:numId w:val="4"/></w:numPr><w:spacing w:after="60"/><w:ind w:left="454" w:hanging="283"/>'))
    S.append(pstyle('ListBullet2', 'List Bullet 2', ui=36,
        ppr='<w:numPr><w:ilvl w:val="1"/><w:numId w:val="4"/></w:numPr><w:spacing w:after="40"/><w:ind w:left="851" w:hanging="283"/>'))
    S.append(pstyle('ListBullet3', 'List Bullet 3', ui=36,
        ppr='<w:numPr><w:ilvl w:val="2"/><w:numId w:val="4"/></w:numPr><w:spacing w:after="40"/><w:ind w:left="1247" w:hanging="283"/>'))
    S.append(pstyle('ListNumber', 'List Number', ui=36,
        ppr='<w:numPr><w:ilvl w:val="0"/><w:numId w:val="5"/></w:numPr><w:spacing w:after="60"/><w:ind w:left="454" w:hanging="397"/>'))
    S.append(pstyle('ListNumber2', 'List Number 2', ui=36,
        ppr='<w:numPr><w:ilvl w:val="1"/><w:numId w:val="5"/></w:numPr><w:spacing w:after="40"/><w:ind w:left="851" w:hanging="397"/>'))
    S.append(pstyle('Checkliste', 'Checkliste', based='ListBullet',
        ppr='<w:numPr><w:ilvl w:val="0"/><w:numId w:val="7"/></w:numPr><w:ind w:left="510" w:hanging="397"/><w:jc w:val="left"/>'))
    S.append(pstyle('Formularzeile', 'Formularzeile', based='ListBullet',
        ppr=f'<w:tabs><w:tab w:val="right" w:leader="dot" w:pos="{TEXT_W}"/></w:tabs><w:spacing w:after="100"/><w:jc w:val="left"/>'))
    # Tabellen
    S.append(pstyle('Tabellentext', 'Tabellentext', ui=40,
        ppr='<w:spacing w:before="40" w:after="40" w:line="252" w:lineRule="auto"/><w:jc w:val="left"/>',
        rpr=rfonts(SANS) + '<w:sz w:val="18"/><w:szCs w:val="18"/>'))
    S.append(pstyle('TabellentextZentriert', 'Tabellentext zentriert', based='Tabellentext', ppr='<w:jc w:val="center"/>'))
    S.append(pstyle('TabellentextZeit', 'Tabellentext Zeit', based='Tabellentext',
        ppr='<w:tabs><w:tab w:val="left" w:leader="dot" w:pos="454"/></w:tabs>'))
    S.append(pstyle('Tabellenkopf', 'Tabellenkopf', based='Tabellentext', nxt='Tabellentext',
        ppr='<w:keepNext/><w:spacing w:before="60" w:after="60"/>', rpr='<w:b/><w:bCs/><w:color w:val="FFFFFF"/>'))
    # Kopf-/Fusszeile
    S.append(pstyle('Header', 'header', ui=99, q=False,
        ppr=f'<w:pBdr><w:bottom w:val="single" w:sz="4" w:space="4" w:color="{ACC2}"/></w:pBdr><w:spacing w:after="0" w:line="240" w:lineRule="auto"/><w:jc w:val="left"/>',
        rpr=rfonts(SANS) + f'<w:color w:val="{GREY}"/><w:sz w:val="17"/><w:szCs w:val="17"/>'))
    S.append(pstyle('Footer', 'footer', ui=99, q=False,
        ppr='<w:spacing w:after="0" w:line="240" w:lineRule="auto"/><w:jc w:val="left"/>',
        rpr=rfonts(SANS) + f'<w:color w:val="{GREY}"/><w:sz w:val="18"/><w:szCs w:val="18"/>'))
    S.append(pstyle('Quote', 'Quote', nxt='Normal', ui=29,
        ppr=f'<w:pBdr><w:left w:val="single" w:sz="12" w:space="10" w:color="{GREY}"/></w:pBdr><w:ind w:left="567" w:right="567"/>',
        rpr='<w:i/><w:iCs/>'))

    # ---- Zeichenformate ----------------------------------------------------
    S.append(cstyle('Strong', 'Strong', '<w:b/><w:bCs/>', ui=22))
    S.append(cstyle('Emphasis', 'Emphasis', '<w:i/><w:iCs/>', ui=20))
    S.append(cstyle('FettKursiv', 'Fett kursiv', '<w:b/><w:bCs/><w:i/><w:iCs/>'))
    S.append(cstyle('Quellenverweis', 'Quellenverweis', f'<w:color w:val="{GREY}"/><w:sz w:val="19"/><w:szCs w:val="19"/>'))
    S.append(cstyle('Querverweis', 'Querverweis', rfonts(SANS) + f'<w:color w:val="{ACC2}"/><w:sz w:val="20"/><w:szCs w:val="20"/>'))

    # ---- Tabellenformat ----------------------------------------------------
    bd = lambda tag, sz, col: f'<w:{tag} w:val="single" w:sz="{sz}" w:space="0" w:color="{col}"/>'
    S.append('<w:style w:type="table" w:styleId="Handbuchtabelle"><w:name w:val="Handbuchtabelle"/><w:basedOn w:val="TableNormal"/><w:uiPriority w:val="59"/><w:qFormat/>'
             '<w:pPr><w:spacing w:after="0" w:line="240" w:lineRule="auto"/></w:pPr>'
             '<w:tblPr><w:tblStyleRowBandSize w:val="1"/><w:tblBorders>' + bd('top', 8, ACC) + bd('bottom', 8, ACC) +
             bd('insideH', 4, 'C5CEDA') + '</w:tblBorders><w:tblCellMar><w:top w:w="40" w:type="dxa"/><w:left w:w="85" w:type="dxa"/>'
             '<w:bottom w:w="40" w:type="dxa"/><w:right w:w="85" w:type="dxa"/></w:tblCellMar></w:tblPr>'
             f'<w:tblStylePr w:type="firstRow"><w:rPr><w:b/><w:bCs/><w:color w:val="FFFFFF"/></w:rPr><w:tcPr><w:shd w:val="clear" w:color="auto" w:fill="{ACC}"/></w:tcPr></w:tblStylePr>'
             f'<w:tblStylePr w:type="band2Horz"><w:tcPr><w:shd w:val="clear" w:color="auto" w:fill="F4F6F9"/></w:tcPr></w:tblStylePr>'
             '</w:style>')
    S.append('</w:styles>')
    return ''.join(S)


# ---- Nummerierung -----------------------------------------------------------
def lvl(i, fmt, text, start=1, left=0, hang=0, pstyle=None, rpr='', suff='tab', jc='left', tab=None):
    s = f'<w:lvl w:ilvl="{i}"><w:start w:val="{start}"/><w:numFmt w:val="{fmt}"/>'
    if pstyle:
        s += f'<w:pStyle w:val="{pstyle}"/>'
    s += f'<w:suff w:val="{suff}"/><w:lvlText w:val="{text}"/><w:lvlJc w:val="{jc}"/>'
    ppr = ''
    if tab:
        ppr += f'<w:tabs><w:tab w:val="num" w:pos="{tab}"/></w:tabs>'
    ppr += f'<w:ind w:left="{left}" w:hanging="{hang}"/>'
    s += f'<w:pPr>{ppr}</w:pPr>'
    if rpr:
        s += f'<w:rPr>{rpr}</w:rPr>'
    return s + '</w:lvl>'


def numbering_xml(extra_nums):
    """extra_nums: Liste (numId, abstractId, ilvl, start) fuer Neustart-Instanzen."""
    N = [XML + f'<w:numbering {W_NS}>']
    sans = rfonts(SANS)
    # 0: Ueberschriften Teil / Kapitel / Unterkapitel
    N.append('<w:abstractNum w:abstractNumId="0"><w:multiLevelType w:val="multilevel"/>'
             + lvl(0, 'decimal', 'Teil %1', start=0, left=1928, hang=1928, pstyle='Heading1', rpr='<w:b/><w:bCs/>')
             + lvl(1, 'decimal', '%1.%2', left=907, hang=907, pstyle='Heading2')
             + lvl(2, 'decimal', '%1.%2.%3', left=907, hang=907, pstyle='Heading3Num')
             + ''.join(lvl(i, 'decimal', '.'.join('%%%d' % (k + 1) for k in range(i + 1)), left=1134, hang=1134) for i in range(3, 9))
             + '</w:abstractNum>')
    # 1: Schritte
    N.append('<w:abstractNum w:abstractNumId="1"><w:multiLevelType w:val="multilevel"/>'
             + lvl(0, 'decimal', 'Schritt %1', start=0, left=1531, hang=1531, pstyle='Schritt')
             + lvl(1, 'decimal', '%2.', left=397, hang=397, pstyle='Schrittabschnitt')
             + ''.join(lvl(i, 'decimal', '%%%d.' % (i + 1), left=1134, hang=567) for i in range(2, 9))
             + '</w:abstractNum>')
    # 2: gezaehlte Ueberschriften
    N.append('<w:abstractNum w:abstractNumId="2"><w:multiLevelType w:val="multilevel"/>'
             + lvl(0, 'decimal', '%1.', left=454, hang=454, pstyle='Heading3Count')
             + ''.join(lvl(i, 'decimal', '%%%d.' % (i + 1), left=1134, hang=567) for i in range(1, 9))
             + '</w:abstractNum>')
    # 3: Aufzaehlung
    bul = lambda ch, font: f'<w:rFonts w:ascii="{font}" w:hAnsi="{font}" w:cs="{font}" w:hint="default"/>'
    N.append('<w:abstractNum w:abstractNumId="3"><w:multiLevelType w:val="hybridMultilevel"/>'
             + lvl(0, 'bullet', '•', left=454, hang=283, pstyle='ListBullet', rpr=bul('•', SERIF) + f'<w:color w:val="{ACC2}"/>')
             + lvl(1, 'bullet', '–', left=851, hang=283, pstyle='ListBullet2', rpr=bul('–', SERIF) + f'<w:color w:val="{ACC2}"/>')
             + lvl(2, 'bullet', '•', left=1247, hang=283, pstyle='ListBullet3', rpr=bul('•', SERIF) + f'<w:color w:val="{GREY}"/>')
             + ''.join(lvl(i, 'bullet', '–', left=1247 + 396 * (i - 2), hang=283) for i in range(3, 9))
             + '</w:abstractNum>')
    # 4: Nummerierung
    N.append('<w:abstractNum w:abstractNumId="4"><w:multiLevelType w:val="hybridMultilevel"/>'
             + lvl(0, 'decimal', '%1.', left=454, hang=397, pstyle='ListNumber', rpr=f'<w:b/><w:bCs/><w:color w:val="{ACC2}"/>')
             + lvl(1, 'lowerLetter', '%2)', left=851, hang=397, pstyle='ListNumber2', rpr=f'<w:color w:val="{ACC2}"/>')
             + ''.join(lvl(i, 'decimal', '%%%d.' % (i + 1), left=851 + 397 * (i - 1), hang=397) for i in range(2, 9))
             + '</w:abstractNum>')
    # 5: Checkliste
    ck = '<w:rFonts w:ascii="Segoe UI Symbol" w:hAnsi="Segoe UI Symbol" w:eastAsia="MS Gothic" w:cs="Segoe UI Symbol" w:hint="default"/>' + f'<w:color w:val="{ACC}"/>'
    N.append('<w:abstractNum w:abstractNumId="5"><w:multiLevelType w:val="hybridMultilevel"/>'
             + lvl(0, 'bullet', '☐', left=510, hang=397, pstyle='Checkliste', rpr=ck)
             + ''.join(lvl(i, 'bullet', '☐', left=510 + 397 * i, hang=397, rpr=ck) for i in range(1, 9))
             + '</w:abstractNum>')
    # 6: Aufzaehlung im Merkkasten
    N.append('<w:abstractNum w:abstractNumId="6"><w:multiLevelType w:val="hybridMultilevel"/>'
             + lvl(0, 'bullet', '•', left=624, hang=340, pstyle='MerkkastenListe', rpr=bul('•', SERIF) + f'<w:color w:val="{ACC}"/>')
             + ''.join(lvl(i, 'bullet', '–', left=624 + 340 * i, hang=340) for i in range(1, 9))
             + '</w:abstractNum>')
    N.append('<w:abstractNum w:abstractNumId="7"><w:multiLevelType w:val="hybridMultilevel"/>'
             + lvl(0, 'decimal', '(%1)', left=567, hang=454, pstyle='ListNumberParen', rpr=f'<w:b/><w:bCs/><w:color w:val="{ACC2}"/>')
             + ''.join(lvl(i, 'decimal', '(%%%d)' % (i + 1), left=567 + 397 * i, hang=454) for i in range(1, 9))
             + '</w:abstractNum>')
    # Instanzen: 1 Kapitel, 2 Schritte, 3 gezaehlt, 4 Aufz., 5 Nummer., 6 Merkkasten, 7 Checkliste
    for numid, abst in [(1, 0), (2, 1), (3, 2), (4, 3), (5, 4), (6, 6), (7, 5), (8, 7)]:
        N.append(f'<w:num w:numId="{numid}"><w:abstractNumId w:val="{abst}"/></w:num>')
    for numid, abst, ilvl, start in extra_nums:
        N.append(f'<w:num w:numId="{numid}"><w:abstractNumId w:val="{abst}"/>'
                 f'<w:lvlOverride w:ilvl="{ilvl}"><w:startOverride w:val="{start}"/></w:lvlOverride></w:num>')
    N.append('</w:numbering>')
    return ''.join(N)


def settings_xml():
    return (XML + f'<w:settings {W_NS}><w:zoom w:percent="100"/><w:mirrorMargins/>'
            '<w:defaultTabStop w:val="454"/><w:autoHyphenation/><w:consecutiveHyphenLimit w:val="2"/>'
            '<w:hyphenationZone w:val="425"/><w:doNotHyphenateCaps/><w:evenAndOddHeaders/>'
            '<w:characterSpacingControl w:val="doNotCompress"/>'
            '<w:compat><w:compatSetting w:name="compatibilityMode" w:uri="http://schemas.microsoft.com/office/word" w:val="15"/></w:compat>'
            '<w:themeFontLang w:val="de-CH"/><w:decimalSymbol w:val=","/><w:listSeparator w:val=";"/>'
            '</w:settings>')


# ---- Kopf- und Fusszeilen ------------------------------------------------------
def fld(instr, cached, rpr=''):
    r = f'<w:rPr>{rpr}</w:rPr>' if rpr else ''
    return (f'<w:r>{r}<w:fldChar w:fldCharType="begin"/></w:r><w:r>{r}<w:instrText xml:space="preserve"> {escape(instr)} </w:instrText></w:r>'
            f'<w:r>{r}<w:fldChar w:fldCharType="separate"/></w:r><w:r>{r}<w:t xml:space="preserve">{escape(cached)}</w:t></w:r>'
            f'<w:r>{r}<w:fldChar w:fldCharType="end"/></w:r>')


def hf(kind, inner):
    tag = 'hdr' if kind == 'h' else 'ftr'
    return XML + f'<w:{tag} {W_NS}>{inner}</w:{tag}>'


def hpara(style, content, jc=None):
    j = f'<w:jc w:val="{jc}"/>' if jc else ''
    return f'<w:p><w:pPr><w:pStyle w:val="{style}"/>{j}</w:pPr>{content}</w:p>'


def t(s):
    return f'<w:r><w:t xml:space="preserve">{escape(s)}</w:t></w:r>'


def header_parts():
    """Liefert dict name -> xml."""
    P = {}
    P['hdr_empty'] = hf('h', '<w:p><w:pPr><w:pStyle w:val="Header"/><w:pBdr><w:bottom w:val="nil"/></w:pBdr></w:pPr></w:p>')
    P['hdr_toc'] = hf('h', hpara('Header', t('Inhaltsverzeichnis')))
    # gerade Seite: Teil (Nummer + Titel)
    P['hdr_even'] = hf('h', hpara('Header', fld('STYLEREF "Überschrift 1" \\n', 'Teil') + t('  ') + fld('STYLEREF "Überschrift 1"', 'Hilbert Meyer: Gesamthandbuch'), jc='left'))
    # ungerade Seite: Kapitel
    P['hdr_odd'] = hf('h', hpara('Header', fld('STYLEREF "Überschrift 2" \\n', '0.1') + t('  ') + fld('STYLEREF "Überschrift 2"', 'Kapitel'), jc='right'))
    P['hdr_odd_teil'] = hf('h', hpara('Header', fld('STYLEREF "Überschrift 1" \\n', 'Teil') + t('  ') + fld('STYLEREF "Überschrift 1"', 'Hilbert Meyer: Gesamthandbuch'), jc='right'))
    P['ftr_even'] = hf('f', hpara('Footer', fld('PAGE', '2'), jc='left'))
    P['ftr_odd'] = hf('f', hpara('Footer', fld('PAGE', '1'), jc='right'))
    P['ftr_first'] = hf('f', hpara('Footer', fld('PAGE', '1'), jc='center'))
    P['ftr_empty'] = hf('f', '<w:p><w:pPr><w:pStyle w:val="Footer"/></w:pPr></w:p>')
    return P

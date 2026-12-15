#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Baut aus einer Praxisfassung-Markdown-Datei eine druckreife Word-Datei (.docx)
und ein druckreifes PDF (.pdf) mit Inhaltsverzeichnis, Seitenzahlen und Lesezeichen.

Aufruf:
    python3 build_praxisfassung.py <quelle.md> <ziel_ohne_endung> [--title "..."] [--subtitle "..."]
                                   [--nur-docx] [--fonts-dir <ordner>]

Optionen:
    --nur-docx   Nur die Word-Datei bauen (kein PDF, kein Chrome noetig) - fuer Kurzproben.
    --fonts-dir  Schriftenordner fuer das PDF (Standard: ../pdf-build/fonts relativ zum Skript).

Chrome/Chromium wird gesucht in der Reihenfolge: Umgebungsvariable CHROME_PATH,
macOS-Pfad, /opt/pw-browsers/*/chrome-linux*/chrome, chromium, google-chrome.
"""

import argparse
import datetime
import glob
import html
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
from docx.shared import Cm, Pt, RGBColor

# ---------------------------------------------------------------------------
# Konfiguration & Farben
# ---------------------------------------------------------------------------
ACCENT_HEX = "1B4965"
ACCENT2_HEX = "2C5E7A"
LIGHT_BG_HEX = "EEF4F8"
ALT_ROW_HEX = "F7F9FB"
BORDER_HEX = "D0DAE0"
MUTED_HEX = "5A6B78"
TEXT_HEX = "1E252B"

ACCENT_RGB = RGBColor(0x1B, 0x49, 0x65)
ACCENT2_RGB = RGBColor(0x2C, 0x5E, 0x7A)
MUTED_RGB = RGBColor(0x5A, 0x6B, 0x78)
TEXT_RGB = RGBColor(0x1E, 0x25, 0x2B)

DEFAULT_TITLE = "Hilbert Meyer: Gesamthandbuch mit Praxisleitfaden"
DEFAULT_SUBTITLE = "Synthese aus vier Werken von Hilbert Meyer \u2013 Praxisleitfaden und Hintergrund"
DOC_AUTHOR = "Hilbert Meyer (Synthese)"
COVER_FOOTER = "Synthese aus vier Werken von Hilbert Meyer"

# ---------------------------------------------------------------------------
# Lesefilter (gemeinsam fuer PDF und DOCX): entfernt Material, das nicht fuer Lesende ist
# ---------------------------------------------------------------------------
# Mehrzeilige Muster (werden auf den ganzen Text angewendet)
LESEFILTER_BLOCK_PATTERNS = [
    r"<!--.*?-->",  # HTML-Kommentare, auch mehrzeilig
]
# Zeilenmuster: jede Zeile, die darauf passt, wird entfernt
LESEFILTER_LINE_PATTERNS = [
    r"\bTODO\b",
    r"\bGemini\b",
    r"\bBauplan\b",
    r"\bEtappe[- ]\d",  # Projektetappe, nicht das Wort an sich (Galperin)
    r"[\w./-]+\.md\b",  # Dateipfade auf Markdown-Dateien
]


def apply_lesefilter(md_text: str, verbose: bool = True) -> str:
    """Entfernt vor dem Rendern Kommentare und Arbeitszeilen (identisch fuer PDF und DOCX)."""
    for pat in LESEFILTER_BLOCK_PATTERNS:
        md_text = re.sub(pat, "", md_text, flags=re.S)
    line_res = [re.compile(p) for p in LESEFILTER_LINE_PATTERNS]
    kept, removed = [], []
    for line in md_text.splitlines():
        if any(r.search(line) for r in line_res):
            removed.append(line)
        else:
            kept.append(line)
    if verbose and removed:
        print(f"Lesefilter: {len(removed)} Zeile(n) entfernt", file=sys.stderr)
    return "\n".join(kept) + "\n"


def find_chrome():
    """Chrome/Chromium suchen: CHROME_PATH, bekannte Pfade, PATH."""
    env = os.environ.get("CHROME_PATH")
    if env and Path(env).exists():
        return env
    candidates = ["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"]
    for pat in ("/opt/pw-browsers/*/chrome-linux*/chrome", "/opt/pw-browsers/*/*/chrome-linux*/chrome"):
        candidates += sorted(glob.glob(pat))
    for c in candidates:
        if Path(c).exists():
            return c
    for name in ("chromium", "chromium-browser", "google-chrome", "google-chrome-stable"):
        w = shutil.which(name)
        if w:
            return w
    raise RuntimeError(
        "Kein Chrome/Chromium gefunden. Umgebungsvariable CHROME_PATH setzen oder --nur-docx verwenden."
    )


NBSP_RULES = [
    (r"\bz\. B\.", "z.\u00a0B."),
    (r"\bd\. h\.", "d.\u00a0h."),
    (r"\bu\. a\.", "u.\u00a0a."),
    (r"\bu\. U\.", "u.\u00a0U."),
    (r"\bz\. T\.", "z.\u00a0T."),
    (r"\bi\. d\. R\.", "i.\u00a0d.\u00a0R."),
    (r"\b(S\.|Kap\.|Teil|Schritt|Merkmal|Anhang|Nr\.) (?=\d)", "\\1\u00a0"),
]


def apply_nbsp(text: str) -> str:
    for pat, rep in NBSP_RULES:
        text = re.sub(pat, rep, text)
    return text


# ---------------------------------------------------------------------------
# Markdown-Parser (Block-Ebene)
# ---------------------------------------------------------------------------
def parse_markdown(md_text: str):
    """Zerlegt Markdown in strukturierte Bloecke."""
    lines = md_text.splitlines()
    blocks = []
    i = 0
    n = len(lines)

    while i < n:
        line = lines[i]
        stripped = line.strip()

        if not stripped:
            i += 1
            continue

        # Horizontale Linie
        if re.match(r"^-{3,}$|^\*{3,}$", stripped):
            blocks.append({"type": "hr"})
            i += 1
            continue

        # Ueberschrift
        m_h = re.match(r"^(#{1,4})\s+(.*)$", stripped)
        if m_h:
            blocks.append({
                "type": "heading",
                "level": len(m_h.group(1)),
                "text": m_h.group(2).strip(),
            })
            i += 1
            continue

        # Blockquote (Callout / Kasten)
        if stripped.startswith(">"):
            q_lines = []
            while i < n and lines[i].strip().startswith(">"):
                q_lines.append(re.sub(r"^>\s?", "", lines[i].strip()))
                i += 1
            # In Absaetze/Listen innerhalb der Box zerlegen
            blocks.append({"type": "blockquote", "lines": q_lines})
            continue

        # Tabelle
        if stripped.startswith("|") and i + 1 < n and re.match(r"^\|[\s:|-]+\|?\s*$", lines[i + 1].strip()):
            header = [c.strip() for c in stripped.strip("|").split("|")]
            i += 2  # Header + Separator ueberspringen
            rows = []
            while i < n and lines[i].strip().startswith("|"):
                row = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                # Spaltenzahl angleichen
                while len(row) < len(header):
                    row.append("")
                rows.append(row[: len(header)])
                i += 1
            blocks.append({"type": "table", "header": header, "rows": rows})
            continue

        # Ungeordnete Liste
        if re.match(r"^(\s*)[-*]\s+", line):
            items = []
            while i < n and re.match(r"^(\s*)[-*]\s+", lines[i]):
                m_li = re.match(r"^(\s*)[-*]\s+(.*)$", lines[i])
                indent = len(m_li.group(1)) // 2
                item_text = m_li.group(2).strip()
                # Checkboxen verschoenern
                item_text = re.sub(r"^\[ \]\s*", "☐ ", item_text)
                item_text = re.sub(r"^\[x\]\s*", "☑ ", item_text, flags=re.I)
                items.append((indent, item_text))
                i += 1
            blocks.append({"type": "ul", "items": items})
            continue

        # Geordnete Liste
        if re.match(r"^(\s*)\d+\.\s+", line):
            items = []
            while i < n and re.match(r"^(\s*)\d+\.\s+", lines[i]):
                m_ol = re.match(r"^(\s*)(\d+)\.\s+(.*)$", lines[i])
                indent = len(m_ol.group(1)) // 2
                items.append((indent, m_ol.group(2), m_ol.group(3).strip()))
                i += 1
            blocks.append({"type": "ol", "items": items})
            continue

        # Normaler Absatz (bis Leerzeile oder naechster Block)
        p_lines = [stripped]
        i += 1
        while i < n:
            nxt = lines[i]
            ns = nxt.strip()
            if (
                not ns
                or ns.startswith("#")
                or ns.startswith(">")
                or ns.startswith("|")
                or re.match(r"^-{3,}$|^\*{3,}$", ns)
                or re.match(r"^(\s*)[-*]\s+", nxt)
                or re.match(r"^(\s*)\d+\.\s+", nxt)
            ):
                break
            p_lines.append(ns)
            i += 1
        text = " ".join(p_lines)
        # Metazeile (Belege / Hintergrund / Fundstelle)
        if re.match(r"^\*(Belege|Hintergrund|Fundstelle):", text) and text.endswith("*") and not text.endswith("\\*"):
            blocks.append({"type": "meta", "text": text})
        else:
            blocks.append({"type": "p", "text": text})

    return blocks


# ---------------------------------------------------------------------------
# Inline-Tokenizer: liefert Liste von (text, bold, italic, code)
# ---------------------------------------------------------------------------
# Ein «*» zwischen zwei Buchstaben (Gender-Stern, z. B. Schueler*innen) ist nie Kursiv-Markierung:
# Kursiv beginnt nur, wenn davor kein Wortzeichen/«*» steht, und endet nur, wenn danach keines folgt.
INLINE_RE = re.compile(
    r"(?P<bi>\*\*\*(?=\S)(?P<bi_t>.+?)(?<=\S)\*\*\*)"
    r"|(?P<b>\*\*(?=[^\s*])(?P<b_t>.+?)(?<=[^\s])\*\*(?!\*))"
    r"|(?P<i>(?<![\w*])\*(?=[^\s*])(?P<i_t>(?:[^*\n]|(?<=\w)\*(?=\w))+?)(?<=[^\s*])\*(?![\w*]))"
    r"|(?P<c>`(?P<c_t>[^`\n]+?)`)"
    r"|(?P<l>\[(?P<l_t>[^\]]+)\]\((?P<l_u>[^)]+)\))"
)
_ESC_RE = re.compile(r"\\([\\`*_{}\[\]()#+.!|<>~-])")
_ESC_BASE = 0xE000  # Private-Use-Zeichen als Platzhalter fuer maskierte Zeichen


def _unescape(t: str) -> str:
    return re.sub("[\ue000-\ue0ff]", lambda m: chr(ord(m.group(0)) - _ESC_BASE), t)


def _tokenize(text: str, bold=False, italic=False):
    tokens = []
    pos = 0
    for m in INLINE_RE.finditer(text):
        if m.start() > pos:
            tokens.append((text[pos : m.start()], bold, italic, False))
        if m.group("bi"):
            tokens += _tokenize(m.group("bi_t"), True, True)
        elif m.group("b"):
            tokens += _tokenize(m.group("b_t"), True, italic)
        elif m.group("i"):
            tokens += _tokenize(m.group("i_t"), bold, True)
        elif m.group("c"):
            # Code-Spannen erscheinen als normaler Text (ohne sichtbare Backticks)
            tokens.append((m.group("c_t"), bold, italic, False))
        elif m.group("l"):
            tokens += _tokenize(m.group("l_t"), bold, italic)
        pos = m.end()
    if pos < len(text):
        tokens.append((text[pos:], bold, italic, False))
    return tokens


def parse_inline(text: str):
    text = apply_nbsp(text)
    text = _ESC_RE.sub(lambda m: chr(_ESC_BASE + ord(m.group(1))), text)
    return [(_unescape(t), b, i, c) for t, b, i, c in _tokenize(text) if t]


def inline_to_html(text: str) -> str:
    out = []
    for txt, bold, italic, code in parse_inline(text):
        esc = html.escape(txt)
        if bold and italic:
            esc = f"<strong><em>{esc}</em></strong>"
        elif bold:
            esc = f"<strong>{esc}</strong>"
        elif italic:
            esc = f"<em>{esc}</em>"
        out.append(esc)
    return "".join(out)


def strip_md_inline(text: str) -> str:
    return "".join(t for t, _, _, _ in parse_inline(text))


def content_blocks(blocks):
    """Inhalt ab der Ueberschrift «Teil 0» (davor liegt Titelmaterial); ohne «Teil 0» (Kurzprobe) alles."""
    for idx, blk in enumerate(blocks):
        if blk["type"] == "heading" and blk["level"] == 1 and blk["text"].startswith("Teil 0"):
            return blocks[idx:]
    return blocks


def in_toc(level: int, plain_text: str) -> bool:
    """Ebene 1-2 sowie die «Schritt N»-Ueberschriften (Ebene 3) kommen ins Verzeichnis/die Lesezeichen."""
    return level in (1, 2) or (level == 3 and plain_text.startswith("Schritt"))


def toc_headings(blocks):
    """Ueberschriften fuer das Inhaltsverzeichnis: Liste von (Ebene, Klartext)."""
    out = []
    for b in content_blocks(blocks):
        if b["type"] == "heading":
            t = strip_md_inline(b["text"])
            if in_toc(b["level"], t):
                out.append((b["level"], t))
    return out


# ---------------------------------------------------------------------------
# WORD (.docx) BUILDER
# ---------------------------------------------------------------------------
def set_cell_shading(cell, fill_hex: str):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    tcPr.append(shd)


def set_cell_margins(cell, top=100, bottom=100, left=140, right=140):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement("w:tcMar")
    for side, val in (("top", top), ("bottom", bottom), ("left", left), ("right", right)):
        node = OxmlElement(f"w:{side}")
        node.set(qn("w:w"), str(val))
        node.set(qn("w:type"), "dxa")
        tcMar.append(node)
    tcPr.append(tcMar)


def set_cell_borders(cell, left=None, right=None, top=None, bottom=None):
    tcPr = cell._tc.get_or_add_tcPr()
    tcBorders = OxmlElement("w:tcBorders")
    for side, cfg in (("left", left), ("right", right), ("top", top), ("bottom", bottom)):
        el = OxmlElement(f"w:{side}")
        if cfg is None:
            el.set(qn("w:val"), "none")
        else:
            val, sz, color = cfg
            el.set(qn("w:val"), val)
            el.set(qn("w:sz"), str(sz))
            el.set(qn("w:space"), "0")
            el.set(qn("w:color"), color)
        tcBorders.append(el)
    tcPr.append(tcBorders)


def set_row_cant_split(row):
    trPr = row._tr.get_or_add_trPr()
    trPr.append(OxmlElement("w:cantSplit"))


def set_row_header(row):
    trPr = row._tr.get_or_add_trPr()
    trPr.append(OxmlElement("w:tblHeader"))


def add_field(paragraph, field_text: str, font_size=9, color=MUTED_RGB):
    run = paragraph.add_run()
    run.font.size = Pt(font_size)
    run.font.color.rgb = color
    fldChar1 = OxmlElement("w:fldChar")
    fldChar1.set(qn("w:fldCharType"), "begin")
    instrText = OxmlElement("w:instrText")
    instrText.set(qn("xml:space"), "preserve")
    instrText.text = f" {field_text} "
    fldChar2 = OxmlElement("w:fldChar")
    fldChar2.set(qn("w:fldCharType"), "separate")
    fldChar3 = OxmlElement("w:fldChar")
    fldChar3.set(qn("w:fldCharType"), "end")
    run._r.append(fldChar1)
    run._r.append(instrText)
    run._r.append(fldChar2)
    run._r.append(fldChar3)


def add_bookmark(paragraph, name: str, bm_id: int):
    start = OxmlElement("w:bookmarkStart")
    start.set(qn("w:id"), str(bm_id))
    start.set(qn("w:name"), name)
    end = OxmlElement("w:bookmarkEnd")
    end.set(qn("w:id"), str(bm_id))
    paragraph._p.insert(1 if paragraph._p.pPr is not None else 0, start)
    paragraph._p.append(end)


def add_internal_link(paragraph, text: str, anchor: str, font_size, color, bold=False):
    link = OxmlElement("w:hyperlink")
    link.set(qn("w:anchor"), anchor)
    link.set(qn("w:history"), "1")
    r = OxmlElement("w:r")
    rPr = OxmlElement("w:rPr")
    if bold:
        rPr.append(OxmlElement("w:b"))
    col = OxmlElement("w:color")
    col.set(qn("w:val"), str(color))
    rPr.append(col)
    sz = OxmlElement("w:sz")
    sz.set(qn("w:val"), str(int(font_size * 2)))
    rPr.append(sz)
    r.append(rPr)
    t = OxmlElement("w:t")
    t.set(qn("xml:space"), "preserve")
    t.text = text
    r.append(t)
    link.append(r)
    paragraph._p.append(link)


def add_inline_runs(p, text: str, font_size=10.5, color=TEXT_RGB, base_italic=False):
    for txt, bold, italic, code in parse_inline(text):
        r = p.add_run(txt)
        r.bold = bold
        r.italic = italic or base_italic
        r.font.size = Pt(font_size)
        r.font.color.rgb = color


def build_docx(blocks, out_docx: Path, title: str, subtitle: str):
    doc = Document()

    # Metadaten
    cp = doc.core_properties
    now = datetime.datetime.now()
    cp.title = title
    cp.subject = subtitle
    cp.author = DOC_AUTHOR
    cp.last_modified_by = DOC_AUTHOR
    cp.comments = ""
    cp.keywords = ""
    cp.category = ""
    cp.language = "de-CH"
    cp.created = now
    cp.modified = now
    cp.revision = 1

    # Seite: A4
    section = doc.sections[0]
    section.page_width = Cm(21.0)
    section.page_height = Cm(29.7)
    section.top_margin = Cm(2.2)
    section.bottom_margin = Cm(2.2)
    section.left_margin = Cm(2.3)
    section.right_margin = Cm(2.3)
    section.different_first_page_header_footer = True

    # Grundschrift
    normal = doc.styles["Normal"]
    normal.font.name = "Georgia"
    normal.font.size = Pt(10.5)
    normal.font.color.rgb = TEXT_RGB
    normal.paragraph_format.line_spacing = 1.2
    normal.paragraph_format.space_after = Pt(5)

    # Ueberschriften-Styles
    h_specs = [
        ("Heading 1", "Helvetica Neue", 18, ACCENT_RGB, 14, 8),
        ("Heading 2", "Helvetica Neue", 13.5, ACCENT_RGB, 14, 5),
        ("Heading 3", "Helvetica Neue", 11.5, ACCENT2_RGB, 10, 3),
        ("Heading 4", "Helvetica Neue", 10.5, TEXT_RGB, 8, 2),
    ]
    for name, fname, fsize, rgb, sb, sa in h_specs:
        st = doc.styles[name]
        st.font.name = fname
        st.font.size = Pt(fsize)
        st.font.bold = True
        st.font.color.rgb = rgb
        st.paragraph_format.space_before = Pt(sb)
        st.paragraph_format.space_after = Pt(sa)
        st.paragraph_format.keep_with_next = True

    # Kopf- & Fusszeile (ab Seite 2)
    hdr = section.header
    hp = hdr.paragraphs[0]
    hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    hr = hp.add_run(title)
    hr.font.name = "Helvetica Neue"
    hr.font.size = Pt(8.5)
    hr.font.color.rgb = MUTED_RGB

    ftr = section.footer
    fp = ftr.paragraphs[0]
    fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    fr1 = fp.add_run("Seite ")
    fr1.font.name = "Helvetica Neue"
    fr1.font.size = Pt(8.5)
    fr1.font.color.rgb = MUTED_RGB
    add_field(fp, "PAGE", font_size=8.5, color=MUTED_RGB)
    fr2 = fp.add_run(" von ")
    fr2.font.name = "Helvetica Neue"
    fr2.font.size = Pt(8.5)
    fr2.font.color.rgb = MUTED_RGB
    add_field(fp, "NUMPAGES", font_size=8.5, color=MUTED_RGB)

    # --- TITELSEITE ---
    for _ in range(5):
        doc.add_paragraph("")
    p_kicker = doc.add_paragraph()
    rk = p_kicker.add_run("HANDBUCH FÜR LEHRPERSONEN")
    rk.font.name = "Helvetica Neue"
    rk.font.size = Pt(10)
    rk.font.bold = True
    rk.font.color.rgb = ACCENT2_RGB

    p_title = doc.add_paragraph()
    p_title.paragraph_format.space_before = Pt(8)
    p_title.paragraph_format.space_after = Pt(10)
    rt = p_title.add_run(title)
    rt.font.name = "Helvetica Neue"
    rt.font.size = Pt(26)
    rt.font.bold = True
    rt.font.color.rgb = ACCENT_RGB

    p_sub = doc.add_paragraph()
    p_sub.paragraph_format.space_after = Pt(24)
    rs = p_sub.add_run(subtitle)
    rs.font.name = "Georgia"
    rs.font.size = Pt(13)
    rs.font.italic = True
    rs.font.color.rgb = MUTED_RGB

    # Akzentlinie auf Titelseite
    tbl_line = doc.add_table(rows=1, cols=1)
    tbl_line.alignment = WD_TABLE_ALIGNMENT.LEFT
    c_line = tbl_line.cell(0, 0)
    c_line.width = Cm(6)
    set_cell_borders(c_line, top=("single", 18, ACCENT_HEX))
    c_line.paragraphs[0].paragraph_format.space_after = Pt(0)

    for _ in range(10):
        doc.add_paragraph("")
    p_foot = doc.add_paragraph()
    rf = p_foot.add_run(COVER_FOOTER)
    rf.font.name = "Helvetica Neue"
    rf.font.size = Pt(9.5)
    rf.font.color.rgb = MUTED_RGB

    doc.add_page_break()

    # --- INHALTSVERZEICHNIS ---
    p_toc_h = doc.add_paragraph()
    p_toc_h.paragraph_format.space_after = Pt(8)
    rtoc = p_toc_h.add_run("Inhaltsverzeichnis")
    rtoc.font.name = "Helvetica Neue"
    rtoc.font.size = Pt(16)
    rtoc.font.bold = True
    rtoc.font.color.rgb = ACCENT_RGB

    # Statisches Inhaltsverzeichnis (Ebene 1-2, mit internen Links auf Lesezeichen)
    toc_list = toc_headings(blocks)
    for k, (lvl, ttxt) in enumerate(toc_list):
        pt = doc.add_paragraph()
        pt.paragraph_format.left_indent = Cm({1: 0.0, 2: 0.6}.get(lvl, 1.3))
        pt.paragraph_format.space_before = Pt(6 if lvl == 1 else 0)
        pt.paragraph_format.space_after = Pt(1.5)
        add_internal_link(
            pt, ttxt, f"_Toc{k + 1:04d}", 10 if lvl == 1 else 9.5,
            ACCENT_HEX if lvl == 1 else TEXT_HEX, bold=(lvl == 1),
        )
    doc.add_page_break()

    # --- INHALT ---
    # Ueberspringe die Markdown-Kopfzeilen vor "# Teil 0" (weil Titelseite + TOC schon gebaut sind)
    first_teil = True
    toc_idx = 0

    for blk in content_blocks(blocks):
        btype = blk["type"]

        if btype == "hr":
            continue

        if btype == "heading":
            lvl = blk["level"]
            txt = strip_md_inline(blk["text"])
            if lvl == 1:
                if not first_teil:
                    doc.add_page_break()
                first_teil = False
            h = doc.add_heading(txt, level=lvl)
            if in_toc(lvl, txt):
                toc_idx += 1
                add_bookmark(h, f"_Toc{toc_idx:04d}", toc_idx)
            if lvl == 1:
                # Dezente Linie unter H1
                pPr = h._p.get_or_add_pPr()
                pBdr = parse_xml(
                    f'<w:pBdr {nsdecls("w")}><w:bottom w:val="single" w:sz="12" w:space="4" w:color="{ACCENT_HEX}"/></w:pBdr>'
                )
                pPr.append(pBdr)
            continue

        if btype == "p":
            p = doc.add_paragraph()
            add_inline_runs(p, blk["text"], font_size=10.5, color=TEXT_RGB)
            continue

        if btype == "meta":
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after = Pt(8)
            raw = blk["text"][1:-1]
            add_inline_runs(p, raw, font_size=9.0, color=MUTED_RGB, base_italic=True)
            continue

        if btype == "ul":
            for indent, item_text in blk["items"]:
                p = doc.add_paragraph(style="List Bullet")
                p.paragraph_format.left_indent = Cm(0.7 + indent * 0.5)
                p.paragraph_format.space_after = Pt(2.5)
                p.paragraph_format.line_spacing = 1.15
                add_inline_runs(p, item_text, font_size=10.5, color=TEXT_RGB)
            continue

        if btype == "ol":
            for indent, num_str, item_text in blk["items"]:
                p = doc.add_paragraph()
                p.paragraph_format.left_indent = Cm(0.8 + indent * 0.5)
                p.paragraph_format.first_line_indent = Cm(-0.5)
                p.paragraph_format.space_after = Pt(3)
                p.paragraph_format.line_spacing = 1.15
                rnum = p.add_run(f"{num_str}. ")
                rnum.bold = True
                rnum.font.size = Pt(10.5)
                rnum.font.color.rgb = ACCENT_RGB
                add_inline_runs(p, item_text, font_size=10.5, color=TEXT_RGB)
            continue

        if btype == "blockquote":
            tbl = doc.add_table(rows=1, cols=1)
            tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
            tbl.autofit = False
            cell = tbl.cell(0, 0)
            cell.width = Cm(16.4)
            set_cell_shading(cell, LIGHT_BG_HEX)
            set_cell_margins(cell, top=120, bottom=120, left=180, right=160)
            set_cell_borders(
                cell,
                left=("single", 24, ACCENT_HEX),
                top=("single", 4, BORDER_HEX),
                right=("single", 4, BORDER_HEX),
                bottom=("single", 4, BORDER_HEX),
            )
            if len(blk["lines"]) <= 12:
                set_row_cant_split(tbl.rows[0])

            first_p = True
            for ql in blk["lines"]:
                ql_s = ql.strip()
                if not ql_s:
                    continue
                p = cell.paragraphs[0] if first_p else cell.add_paragraph()
                first_p = False
                p.paragraph_format.space_after = Pt(3)
                p.paragraph_format.line_spacing = 1.15
                if re.match(r"^#{1,4}\s+", ql_s):
                    htxt = re.sub(r"^#{1,4}\s+", "", ql_s)
                    p.paragraph_format.space_after = Pt(4)
                    r = p.add_run(strip_md_inline(htxt))
                    r.bold = True
                    r.font.name = "Helvetica Neue"
                    r.font.size = Pt(10.5)
                    r.font.color.rgb = ACCENT_RGB
                elif re.match(r"^[-*]\s+", ql_s):
                    p.paragraph_format.left_indent = Cm(0.45)
                    p.paragraph_format.first_line_indent = Cm(-0.3)
                    rb = p.add_run("• ")
                    rb.bold = True
                    rb.font.color.rgb = ACCENT_RGB
                    rb.font.size = Pt(10)
                    add_inline_runs(p, re.sub(r"^[-*]\s+", "", ql_s), font_size=10, color=TEXT_RGB)
                else:
                    add_inline_runs(p, ql_s, font_size=10, color=TEXT_RGB)

            sp = doc.add_paragraph()
            sp.paragraph_format.space_after = Pt(3)
            sp.paragraph_format.space_before = Pt(0)
            continue

        if btype == "table":
            header = blk["header"]
            rows = blk["rows"]
            ncols = len(header)
            tbl = doc.add_table(rows=1 + len(rows), cols=ncols)
            tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
            tbl.autofit = True

            # Header-Zeile
            hdr_row = tbl.rows[0]
            set_row_header(hdr_row)
            set_row_cant_split(hdr_row)
            for ci, htxt in enumerate(header):
                cell = hdr_row.cells[ci]
                set_cell_shading(cell, ACCENT_HEX)
                set_cell_margins(cell, top=90, bottom=90, left=110, right=110)
                set_cell_borders(cell, bottom=("single", 8, ACCENT_HEX))
                p = cell.paragraphs[0]
                p.paragraph_format.space_after = Pt(0)
                r = p.add_run(strip_md_inline(htxt))
                r.bold = True
                r.font.name = "Helvetica Neue"
                r.font.size = Pt(9.5)
                r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)

            # Datenzeilen
            for ri, rdata in enumerate(rows):
                row = tbl.rows[ri + 1]
                set_row_cant_split(row)
                bg = ALT_ROW_HEX if ri % 2 == 1 else "FFFFFF"
                for ci, ctxt in enumerate(rdata):
                    cell = row.cells[ci]
                    if bg != "FFFFFF":
                        set_cell_shading(cell, bg)
                    set_cell_margins(cell, top=75, bottom=75, left=110, right=110)
                    set_cell_borders(cell, bottom=("single", 4, BORDER_HEX))
                    p = cell.paragraphs[0]
                    p.paragraph_format.space_after = Pt(0)
                    p.paragraph_format.line_spacing = 1.12
                    add_inline_runs(p, ctxt, font_size=9.5, color=TEXT_RGB)

            sp = doc.add_paragraph()
            sp.paragraph_format.space_after = Pt(4)
            sp.paragraph_format.space_before = Pt(0)

    doc.save(str(out_docx))


# ---------------------------------------------------------------------------
# HTML + PDF BUILDER (2-Pass fuer exakte TOC-Seitenzahlen + PDF-Lesezeichen)
# ---------------------------------------------------------------------------
def build_html_doc(blocks, title: str, subtitle: str, fonts_dir: Path, page_map: dict):
    """Erzeugt druckfertiges HTML mit eingebetteten lokalen Fonts und TOC."""
    font_uri = fonts_dir.resolve().as_uri()

    # Ueberschriften sammeln (ab Teil 0)
    toc_entries = []
    content_html = []
    first_teil = True
    hid = 0

    for blk in content_blocks(blocks):
        btype = blk["type"]

        if btype == "hr":
            continue

        if btype == "heading":
            lvl = blk["level"]
            raw_txt = blk["text"]
            plain_txt = strip_md_inline(raw_txt)
            hid += 1
            anchor = f"sec-{hid}"
            if in_toc(lvl, plain_txt):
                toc_entries.append((lvl, anchor, plain_txt))
            cls = ""
            if lvl == 1:
                cls = ' class="teil-heading"' if not first_teil else ' class="teil-heading first-teil"'
                first_teil = False
            content_html.append(f'<h{lvl} id="{anchor}"{cls}>{inline_to_html(raw_txt)}</h{lvl}>')
            continue

        if btype == "p":
            content_html.append(f"<p>{inline_to_html(blk['text'])}</p>")
            continue

        if btype == "meta":
            raw = blk["text"][1:-1]
            content_html.append(f'<p class="meta-line">{inline_to_html(raw)}</p>')
            continue

        if btype == "ul":
            lis = []
            for indent, item_text in blk["items"]:
                icls = ' class="sub-item"' if indent > 0 else ""
                lis.append(f"<li{icls}>{inline_to_html(item_text)}</li>")
            content_html.append("<ul>" + "".join(lis) + "</ul>")
            continue

        if btype == "ol":
            lis = []
            for indent, num_str, item_text in blk["items"]:
                lis.append(f'<li value="{html.escape(num_str)}">{inline_to_html(item_text)}</li>')
            content_html.append("<ol>" + "".join(lis) + "</ol>")
            continue

        if btype == "blockquote":
            parts = []
            in_ul = False
            for ql in blk["lines"]:
                qs = ql.strip()
                if not qs:
                    continue
                if re.match(r"^#{1,4}\s+", qs):
                    if in_ul:
                        parts.append("</ul>")
                        in_ul = False
                    htxt = re.sub(r"^#{1,4}\s+", "", qs)
                    parts.append(f'<p class="callout-title">{inline_to_html(htxt)}</p>')
                elif re.match(r"^[-*]\s+", qs):
                    if not in_ul:
                        parts.append("<ul>")
                        in_ul = True
                    li_clean = re.sub(r"^[-*]\s+", "", qs)
                    parts.append(f"<li>{inline_to_html(li_clean)}</li>")
                else:
                    if in_ul:
                        parts.append("</ul>")
                        in_ul = False
                    parts.append(f"<p>{inline_to_html(qs)}</p>")
            if in_ul:
                parts.append("</ul>")
            content_html.append('<div class="callout">' + "".join(parts) + "</div>")
            continue

        if btype == "table":
            ths = "".join(f"<th>{inline_to_html(h)}</th>" for h in blk["header"])
            trs = []
            for rdata in blk["rows"]:
                tds = "".join(f"<td>{inline_to_html(c)}</td>" for c in rdata)
                trs.append(f"<tr>{tds}</tr>")
            content_html.append(
                f"<table><thead><tr>{ths}</tr></thead><tbody>{''.join(trs)}</tbody></table>"
            )

    # TOC-HTML
    toc_rows = []
    for lvl, anchor, plain_txt in toc_entries:
        pno = page_map.get(anchor, "")
        pno_str = str(pno) if pno else ""
        toc_rows.append(
            f'<div class="toc-row toc-l{lvl}">'
            f'<a href="#{anchor}"><span class="toc-title">{html.escape(plain_txt)}</span>'
            f'<span class="toc-dots"></span>'
            f'<span class="toc-pno">{pno_str}</span></a></div>'
        )

    css = f"""
    @font-face {{
      font-family: 'Source Serif 4';
      src: url('{font_uri}/source-serif-4-latin-400-normal.woff2') format('woff2');
      font-weight: 400; font-style: normal;
    }}
    @font-face {{
      font-family: 'Source Serif 4';
      src: url('{font_uri}/source-serif-4-latin-400-italic.woff2') format('woff2');
      font-weight: 400; font-style: italic;
    }}
    @font-face {{
      font-family: 'Source Serif 4';
      src: url('{font_uri}/source-serif-4-latin-600-normal.woff2') format('woff2');
      font-weight: 600; font-style: normal;
    }}
    @font-face {{
      font-family: 'Source Serif 4';
      src: url('{font_uri}/source-serif-4-latin-700-normal.woff2') format('woff2');
      font-weight: 700; font-style: normal;
    }}
    @font-face {{
      font-family: 'Nunito';
      src: url('{font_uri}/nunito-latin-400-normal.woff2') format('woff2');
      font-weight: 400; font-style: normal;
    }}
    @font-face {{
      font-family: 'Nunito';
      src: url('{font_uri}/nunito-latin-600-normal.woff2') format('woff2');
      font-weight: 600; font-style: normal;
    }}
    @font-face {{
      font-family: 'Nunito';
      src: url('{font_uri}/nunito-latin-700-normal.woff2') format('woff2');
      font-weight: 700; font-style: normal;
    }}
    @page {{
      size: A4;
      margin: 22mm 21mm 23mm 21mm;
      @top-right {{
        content: "{html.escape(title)}";
        font-family: 'Nunito', sans-serif;
        font-size: 8pt;
        color: #{MUTED_HEX};
      }}
      @bottom-center {{
        content: counter(page);
        font-family: 'Nunito', sans-serif;
        font-size: 8.5pt;
        color: #{MUTED_HEX};
      }}
    }}
    @page :first {{
      @top-right {{ content: none; }}
      @bottom-center {{ content: none; }}
    }}
    * {{ box-sizing: border-box; }}
    body {{
      font-family: 'Source Serif 4', Georgia, serif;
      font-size: 10.2pt;
      line-height: 1.48;
      color: #{TEXT_HEX};
      margin: 0;
      padding: 0;
      hyphens: auto;
      -webkit-hyphens: auto;
    }}
    .cover {{
      page-break-after: always;
      padding-top: 48mm;
      display: flex;
      flex-direction: column;
      min-height: 245mm;
    }}
    .cover-kicker {{
      font-family: 'Nunito', sans-serif;
      font-size: 9.5pt;
      font-weight: 700;
      letter-spacing: 0.12em;
      text-transform: uppercase;
      color: #{ACCENT2_HEX};
      margin-bottom: 10pt;
    }}
    .cover-title {{
      font-family: 'Nunito', sans-serif;
      font-size: 27pt;
      font-weight: 700;
      line-height: 1.18;
      color: #{ACCENT_HEX};
      margin: 0 0 14pt 0;
    }}
    .cover-sub {{
      font-family: 'Source Serif 4', Georgia, serif;
      font-size: 13pt;
      font-style: italic;
      color: #{MUTED_HEX};
      margin: 0 0 24pt 0;
      max-width: 140mm;
    }}
    .cover-rule {{
      width: 55mm;
      height: 3pt;
      background: #{ACCENT_HEX};
      margin-bottom: 24pt;
    }}
    .cover-footer {{
      margin-top: auto;
      font-family: 'Nunito', sans-serif;
      font-size: 9pt;
      color: #{MUTED_HEX};
      border-top: 0.5pt solid #{BORDER_HEX};
      padding-top: 10pt;
    }}
    .toc-page {{
      page-break-after: always;
    }}
    .toc-heading {{
      font-family: 'Nunito', sans-serif;
      font-size: 17pt;
      font-weight: 700;
      color: #{ACCENT_HEX};
      border-bottom: 1.5pt solid #{ACCENT_HEX};
      padding-bottom: 4pt;
      margin: 0 0 12pt 0;
    }}
    .toc-row a {{
      display: flex;
      align-items: baseline;
      text-decoration: none;
      color: #{TEXT_HEX};
    }}
    .toc-l1 {{
      font-family: 'Nunito', sans-serif;
      font-weight: 700;
      font-size: 10pt;
      color: #{ACCENT_HEX};
      margin-top: 7pt;
    }}
    .toc-l1 a {{ color: #{ACCENT_HEX}; }}
    .toc-l2 {{
      font-family: 'Nunito', sans-serif;
      font-size: 9.2pt;
      padding-left: 12pt;
      margin-top: 2pt;
    }}
    .toc-l3 {{
      font-family: 'Nunito', sans-serif;
      font-size: 8.6pt;
      padding-left: 24pt;
      color: #{MUTED_HEX};
      margin-top: 1.5pt;
    }}
    .toc-l3 a {{ color: #{MUTED_HEX}; }}
    .toc-dots {{
      flex: 1;
      border-bottom: 0.6pt dotted #{BORDER_HEX};
      margin: 0 6pt;
      min-width: 10pt;
    }}
    .toc-pno {{ font-variant-numeric: tabular-nums; }}
    h1, h2, h3, h4 {{
      font-family: 'Nunito', sans-serif;
      break-after: avoid;
      page-break-after: avoid;
    }}
    h1.teil-heading {{
      page-break-before: always;
      font-size: 18pt;
      font-weight: 700;
      color: #{ACCENT_HEX};
      border-bottom: 1.5pt solid #{ACCENT_HEX};
      padding-bottom: 4pt;
      margin: 0 0 12pt 0;
    }}
    h1.first-teil {{
      page-break-before: auto;
    }}
    h2 {{
      font-size: 13pt;
      font-weight: 700;
      color: #{ACCENT_HEX};
      margin: 16pt 0 6pt 0;
    }}
    h3 {{
      font-size: 11pt;
      font-weight: 700;
      color: #{ACCENT2_HEX};
      margin: 12pt 0 4pt 0;
    }}
    h4 {{
      font-size: 10.2pt;
      font-weight: 700;
      color: #{TEXT_HEX};
      margin: 9pt 0 3pt 0;
    }}
    p {{
      margin: 0 0 6pt 0;
      orphans: 3;
      widows: 3;
    }}
    p.meta-line {{
      font-size: 8.8pt;
      font-style: italic;
      color: #{MUTED_HEX};
      margin: 3pt 0 10pt 0;
    }}
    ul, ol {{
      margin: 0 0 7pt 0;
      padding-left: 16pt;
    }}
    li {{
      margin-bottom: 2.5pt;
    }}
    li.sub-item {{
      margin-left: 12pt;
      list-style-type: circle;
    }}
    .callout {{
      background: #{LIGHT_BG_HEX};
      border-left: 3.5pt solid #{ACCENT_HEX};
      border-top: 0.5pt solid #{BORDER_HEX};
      border-right: 0.5pt solid #{BORDER_HEX};
      border-bottom: 0.5pt solid #{BORDER_HEX};
      padding: 8pt 11pt;
      margin: 9pt 0 10pt 0;
      font-size: 9.6pt;
      break-inside: avoid;
    }}
    .callout p:last-child, .callout ul:last-child {{
      margin-bottom: 0;
    }}
    .callout-title {{
      font-family: 'Nunito', sans-serif;
      font-weight: 700;
      font-size: 10.2pt;
      color: #{ACCENT_HEX};
      margin: 0 0 5pt 0;
    }}
    table {{
      width: 100%;
      border-collapse: collapse;
      margin: 8pt 0 11pt 0;
      font-size: 9pt;
      line-height: 1.35;
    }}
    thead {{ display: table-header-group; }}
    tr {{ break-inside: avoid; }}
    th {{
      background: #{ACCENT_HEX};
      color: #ffffff;
      font-family: 'Nunito', sans-serif;
      font-weight: 700;
      text-align: left;
      padding: 5pt 7pt;
      border-bottom: 1pt solid #{ACCENT_HEX};
    }}
    td {{
      padding: 4.5pt 7pt;
      border-bottom: 0.5pt solid #{BORDER_HEX};
      vertical-align: top;
    }}
    tbody tr:nth-child(even) {{
      background: #{ALT_ROW_HEX};
    }}
    """

    toc_section = (
        '<section class="toc-page"><div class="toc-heading">Inhaltsverzeichnis</div>'
        + "".join(toc_rows)
        + "</section>"
        if toc_rows
        else ""
    )

    html_doc = f"""<!DOCTYPE html>
<html lang="de-CH">
<head>
<meta charset="utf-8">
<title>{html.escape(title)}</title>
<style>{css}</style>
</head>
<body>
  <section class="cover">
    <div class="cover-kicker">Handbuch für Lehrpersonen</div>
    <h1 class="cover-title">{html.escape(title)}</h1>
    <p class="cover-sub">{html.escape(subtitle)}</p>
    <div class="cover-rule"></div>
    <div class="cover-footer">
      {html.escape(COVER_FOOTER)}
    </div>
  </section>

  {toc_section}

  <main>
    {''.join(content_html)}
  </main>
</body>
</html>
"""
    return html_doc, toc_entries


def render_pdf_chrome(html_path: Path, pdf_path: Path):
    chrome = find_chrome()
    with tempfile.TemporaryDirectory() as profile_dir:
        cmd = [
            chrome,
            "--headless=new",
            "--disable-gpu",
            "--no-sandbox",
            "--no-first-run",
            "--no-default-browser-check",
            f"--user-data-dir={profile_dir}",
            "--no-pdf-header-footer",
            f"--print-to-pdf={pdf_path}",
            html_path.resolve().as_uri(),
        ]
        res = subprocess.run(cmd, capture_output=True, text=True)
        if res.returncode != 0 or not pdf_path.exists():
            raise RuntimeError(f"Chrome PDF-Export fehlgeschlagen (rc={res.returncode}): {res.stderr}")


def extract_toc_pages(pdf_path: Path, toc_entries):
    """Findet die exakten Seitenzahlen der TOC-Eintraege ueber die internen Links im PDF."""
    try:
        import pymupdf as fitz  # PyMuPDF (nur fuer das PDF noetig)
    except ImportError:
        import fitz

    doc = fitz.open(str(pdf_path))
    page_map = {}

    # Methode 1: Interne Links auf den TOC-Seiten (am zuverlaessigsten!)
    toc_links = []
    for pno in range(min(8, len(doc))):
        page = doc[pno]
        for lnk in page.get_links():
            if lnk.get("kind") == fitz.LINK_GOTO and "page" in lnk:
                # 1-basierte Seitenzahl
                toc_links.append((pno, lnk["from"].y0, lnk["page"] + 1))

    if len(toc_links) == len(toc_entries):
        for (_, anchor, _), (_, _, target_page) in zip(toc_entries, toc_links):
            page_map[anchor] = target_page
    else:
        # Fallback: Textsuche ab nach dem TOC
        start_p = 2
        for lvl, anchor, title in toc_entries:
            needle = title[:40]
            for pno in range(start_p, len(doc)):
                if needle in doc[pno].get_text():
                    page_map[anchor] = pno + 1
                    start_p = pno
                    break

    doc.close()
    return page_map


def attach_pdf_bookmarks(pdf_path: Path, toc_entries, page_map: dict):
    """Schreibt native PDF-Lesezeichen (Outline) in die fertige PDF-Datei."""
    try:
        import pymupdf as fitz  # PyMuPDF (nur fuer das PDF noetig)
    except ImportError:
        import fitz

    doc = fitz.open(str(pdf_path))
    outline = []
    for lvl, anchor, title in toc_entries:
        pno = page_map.get(anchor)
        if pno:
            clean_title = title.replace("\u00a0", " ")
            outline.append([lvl, clean_title, pno])
    if outline:
        doc.set_toc(outline)
        tmp_out = pdf_path.with_suffix(".tmp.pdf")
        doc.save(str(tmp_out), garbage=3, deflate=True)
        doc.close()
        os.replace(tmp_out, pdf_path)
    else:
        doc.close()


def build_pdf(blocks, out_pdf: Path, title: str, subtitle: str, fonts_dir: Path):
    try:
        import pymupdf as fitz  # PyMuPDF (nur fuer das PDF noetig)
    except ImportError:
        import fitz

    with tempfile.TemporaryDirectory() as tmpdir:
        tmp_html = Path(tmpdir) / "book.html"

        # Pass 1: Ohne Seitenzahlen rendern
        html1, toc_entries = build_html_doc(blocks, title, subtitle, fonts_dir, {})
        tmp_html.write_text(html1, encoding="utf-8")
        render_pdf_chrome(tmp_html, out_pdf)
        page_map = extract_toc_pages(out_pdf, toc_entries)

        # Pass 2: Mit exakten Seitenzahlen rendern
        html2, _ = build_html_doc(blocks, title, subtitle, fonts_dir, page_map)
        tmp_html.write_text(html2, encoding="utf-8")
        render_pdf_chrome(tmp_html, out_pdf)
        page_map2 = extract_toc_pages(out_pdf, toc_entries)

        # Falls sich durch die Seitenzahlen etwas verschoben hat, Pass 3
        if page_map2 != page_map:
            html3, _ = build_html_doc(blocks, title, subtitle, fonts_dir, page_map2)
            tmp_html.write_text(html3, encoding="utf-8")
            render_pdf_chrome(tmp_html, out_pdf)
            page_map = extract_toc_pages(out_pdf, toc_entries)
        else:
            page_map = page_map2

        attach_pdf_bookmarks(out_pdf, toc_entries, page_map)
        doc = fitz.open(str(out_pdf))
        doc.set_metadata({
            "title": title, "author": DOC_AUTHOR, "subject": subtitle,
            "keywords": "", "creator": "", "producer": "",
        })
        tmp_meta = out_pdf.with_suffix(".tmp.pdf")
        doc.save(str(tmp_meta), garbage=3, deflate=True)
        doc.close()
        os.replace(tmp_meta, out_pdf)
        doc = fitz.open(str(out_pdf))
        pages = len(doc)
        doc.close()
        return pages, len(page_map), len(toc_entries)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("src", help="Pfad zur Markdown-Quelldatei")
    ap.add_argument("out_base", help="Ausgabepfad ohne Dateiendung (.docx / .pdf)")
    ap.add_argument("--title", default=DEFAULT_TITLE)
    ap.add_argument("--subtitle", default=DEFAULT_SUBTITLE)
    ap.add_argument("--fonts-dir", default=None)
    ap.add_argument("--nur-docx", action="store_true", help="Nur DOCX bauen (kein PDF)")
    args = ap.parse_args()

    src = Path(args.src)
    out_base = Path(args.out_base)
    fonts_dir = (
        Path(args.fonts_dir)
        if args.fonts_dir
        else Path(__file__).resolve().parent.parent / "pdf-build" / "fonts"
    )

    md_text = apply_lesefilter(src.read_text(encoding="utf-8"))
    blocks = parse_markdown(md_text)

    out_docx = Path(str(out_base) + ".docx")
    build_docx(blocks, out_docx, args.title, args.subtitle)
    print(f"DOCX erstellt: {out_docx} ({out_docx.stat().st_size:,} Bytes)")

    if args.nur_docx:
        return
    out_pdf = Path(str(out_base) + ".pdf")
    pages, mapped, total = build_pdf(blocks, out_pdf, args.title, args.subtitle, fonts_dir)
    print(f"PDF erstellt:  {out_pdf} ({out_pdf.stat().st_size:,} Bytes, {pages} Seiten, TOC {mapped}/{total} Eintraege)")


if __name__ == "__main__":
    main()

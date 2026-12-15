// Baut das Methodenhandbuch (Landkarte + Karten T0–T11) als eine Word-Datei.
const fs = require('fs');
const path = require('path');
const {
  Document, Packer, Paragraph, TextRun, Table, TableRow, TableCell, WidthType, ShadingType, BorderStyle,
  HeadingLevel, AlignmentType, LevelFormat, PageOrientation, Footer, Header, PageNumber, TableLayoutType,
  TableOfContents, PageBreak, VerticalAlign, SectionType, Bookmark, InternalHyperlink, TabStopType, TabStopPosition,
} = require('docx');

// Aufruf: node build_handbuch.js <repoDir> <outFile> <stand> [--lesefassung]
// Mit --lesefassung wird lesefilter.json auf jede Quelldatei angewendet (Fassung für Lesende).
// Ohne Option bleibt der Inhalt unverändert (Arbeitsfassung).
const argv = process.argv.slice(2);
const LESEFASSUNG = argv.includes('--lesefassung');
const [repoDir, outFile, stand] = argv.filter(a => a !== '--lesefassung');
const T2 = path.join(repoDir, 'unterrichtsmethoden-teil-2');

// ---------- Lesefilter ----------
// Wendet die Einträge aus lesefilter.json an: Abschnitte (H2) entfernen, Zeilen streichen, Text ersetzen.
// H1-Zeilen bleiben unverändert (Inhaltsübersicht und Titelersetzung hängen daran).
const FILTER = LESEFASSUNG
  ? JSON.parse(fs.readFileSync(path.join(__dirname, 'lesefilter.json'), 'utf8'))
  : null;
const filterWarnungen = [];
const filterZaehler = { abschnitte: 0, zeilen: 0, ersetzungen: 0 };
const passtDatei = (e, name) => !e.datei || e.datei === '*' || e.datei === name;

function bereinige(text, dateiname) {
  if (!FILTER) return text;
  // 1. Ersetzungen im Satz (vor dem Zeilenfilter, auf dem Rohtext)
  for (const e of FILTER.ersetzungen || []) {
    if (!passtDatei(e, dateiname)) continue;
    if (!text.includes(e.suche)) { filterWarnungen.push(`Ersetzung nicht gefunden in ${dateiname}: ${e.suche.slice(0, 60)}`); continue; }
    text = text.split(e.suche).join(e.ersatz);
    filterZaehler.ersetzungen++;
  }
  // 2. Abschnitte (ab H2 bis zur nächsten H2/H1 oder Dateiende), samt vorangehender «---»-Zeile
  const abschnitte = (FILTER.abschnitte || []).filter(e => passtDatei(e, dateiname)).map(e => ({ e, re: new RegExp(e.ueberschrift), n: 0 }));
  const zeilenRes = (FILTER.zeilen || []).filter(e => passtDatei(e, dateiname)).map(e => ({ e, re: new RegExp(e.muster), n: 0 }));
  const out = [];
  let skipping = false;
  for (const l of text.split('\n')) {
    let m;
    if ((m = l.match(/^## (.*)$/))) {
      const hit = abschnitte.find(a => a.re.test(m[1].trim()));
      skipping = !!hit;
      if (hit) {
        hit.n++; filterZaehler.abschnitte++;
        while (out.length && !out[out.length - 1].trim()) out.pop();
        if (out.length && /^-{3,}\s*$/.test(out[out.length - 1])) out.pop();
        out.push('');
      }
    } else if (/^# /.test(l)) skipping = false;
    if (skipping) continue;
    const z = zeilenRes.find(r => r.re.test(l));
    if (z) { z.n++; filterZaehler.zeilen++; continue; }
    out.push(l);
  }
  for (const a of abschnitte) if (!a.n && !a.e.optional) filterWarnungen.push(`Abschnitt nicht gefunden in ${dateiname}: ${a.e.ueberschrift}`);
  for (const r of zeilenRes) if (!r.n) filterWarnungen.push(`Zeilenmuster ohne Treffer in ${dateiname}: ${r.e.muster}`);
  return out.join('\n');
}
const cache = new Map();
const lies = (pfad) => {
  if (!cache.has(pfad)) cache.set(pfad, bereinige(fs.readFileSync(pfad, 'utf8'), path.basename(pfad)));
  return cache.get(pfad);
};

// ---------- Design ----------
const FONT = 'Calibri';
const C = { navy: '1B3A5C', teal: '1F6F78', tealLight: 'E3F1F2', grey: '6B6B6B', line: 'B8C4CC', headFill: 'D5E6E8', zebra: 'F6F9FA', cardFill: 'EEF5F6' };
const A4 = { w: 11906, h: 16838 };
const M_PORT = 1134;               // 2 cm
const M_LAND = 1020;               // 1,8 cm
const W_PORT = A4.w - 2 * M_PORT;  // 9638
const W_LAND = A4.h - 2 * M_LAND;  // 14798

// ---------- Inline-Formatierung ----------
// **fett**, *kursiv* (nicht bei Gender-Stern wie Expert*innen), `code`, [Text](Link)
function runs(text, base = {}) {
  text = text.replace(/\[([^\]]+)\]\([^)]+\)/g, '$1').replace(/<br\s*\/?>/g, ' ');
  const out = [];
  const re = /(\*\*(?:(?!\*\*).)+?\*\*|`[^`]+`|(?<![\p{L}\p{N}*])\*(?![\s*])[^*\n]+?(?<!\s)\*(?![\p{L}\p{N}*]))/gu;
  let last = 0, m;
  while ((m = re.exec(text))) {
    if (m.index > last) out.push(new TextRun({ text: text.slice(last, m.index), ...base }));
    const tok = m[0];
    if (tok.startsWith('**')) out.push(...runs(tok.slice(2, -2), { ...base, bold: true }));
    else if (tok.startsWith('`')) out.push(new TextRun({ text: tok.slice(1, -1), ...base, font: 'Consolas', size: (base.size || 21) - 2 }));
    else out.push(...runs(tok.slice(1, -1), { ...base, italics: true }));
    last = m.index + tok.length;
  }
  if (last < text.length) out.push(new TextRun({ text: text.slice(last), ...base }));
  return out;
}

// ---------- Tabellen ----------
const bd = { style: BorderStyle.SINGLE, size: 4, color: C.line };
const borders = { top: bd, bottom: bd, left: bd, right: bd };
const splitRow = l => l.trim().replace(/^\|/, '').replace(/\|$/, '').split(/(?<!\\)\|/);

function widthsFor(header, body, total, landkarte) {
  const n = header.length;
  if (landkarte) {
    const h0 = header[0].trim();
    if (n === 8) return [800, 2150, 2250, 1700, 2650, 2250, 1350, 1648];
    if (n === 2) return [3000, total - 3000];
    if (n === 4) return [2600, 4500, 4200, total - 11300];
    if (n === 3 && h0 === 'Familie') return [3300, 4700, total - 8000];
    if (n === 3) return [3800, total - 6800, 3000];
  }
  // proportional zur Textlänge, mit Mindest- und Höchstwert
  const len = header.map((h, i) => {
    const all = [h, ...body.map(r => r[i] || '')].map(s => s.replace(/\*\*|`/g, '').trim().length);
    const avg = all.reduce((a, b) => a + b, 0) / all.length;
    return Math.min(Math.max(Math.max(...all) * 0.35 + avg * 0.65, 7), 70);
  });
  const sum = len.reduce((a, b) => a + b, 0);
  const w = len.map(x => Math.floor((x / sum) * total));
  w[n - 1] = total - w.slice(0, -1).reduce((a, b) => a + b, 0);
  return w;
}

function makeTable(rows, total, landkarte) {
  const header = splitRow(rows[0]);
  const body = rows.slice(2).map(splitRow).map(r => { while (r.length < header.length) r.push(''); return r.slice(0, header.length); });
  const widths = widthsFor(header, body, total, landkarte);
  const fs_ = landkarte ? 17 : 18;
  const mk = (cells, isHead, idx) => new TableRow({
    tableHeader: isHead,
    cantSplit: true,
    children: cells.map((c, i) => new TableCell({
      borders,
      width: { size: widths[i], type: WidthType.DXA },
      shading: isHead ? { fill: C.headFill, type: ShadingType.CLEAR, color: 'auto' }
        : (idx % 2 ? { fill: C.zebra, type: ShadingType.CLEAR, color: 'auto' } : undefined),
      margins: { top: 50, bottom: 50, left: 90, right: 90 },
      verticalAlign: VerticalAlign.TOP,
      children: [new Paragraph({ spacing: { before: 0, after: 0, line: 252 }, children: runs(c.trim().replace(/\\\|/g, '|'), { size: fs_, bold: isHead || undefined, color: isHead ? C.navy : undefined }) })],
    })),
  });
  return new Table({
    width: { size: total, type: WidthType.DXA },
    columnWidths: widths,
    layout: TableLayoutType.FIXED,
    rows: [mk(header, true, 0), ...body.map((r, k) => mk(r, false, k))],
  });
}

// ---------- Markdown -> Blöcke ----------
let numInstance = 0;
const tocEntries = [];
let anchorNo = 0;
function anchored(level, txt, kids) {
  const anchor = 'abschnitt' + (++anchorNo);
  tocEntries.push({ level, txt, anchor });
  return [new Bookmark({ id: anchor, children: kids })];
}
function convert(md, { total, landkarte, skipSections = [] }) {
  const lines = md.split('\n');
  const out = [];
  let inNumbered = false;
  let skipping = false;
  for (let i = 0; i < lines.length; i++) {
    const l = lines[i];
    let m;
    if ((m = l.match(/^## (.*)$/))) skipping = skipSections.includes(m[1].trim());
    if (skipping) continue;

    if (l.trim().startsWith('|')) {
      const block = [];
      while (i < lines.length && lines[i].trim().startsWith('|')) block.push(lines[i++]);
      i--;
      if (block.length >= 2) {
        out.push(makeTable(block, total, landkarte));
        out.push(new Paragraph({ spacing: { before: 0, after: 100 }, children: [] }));
      }
      inNumbered = false;
      continue;
    }
    if (!l.trim()) continue;

    if ((m = l.match(/^(#{1,4}) (.*)$/))) {
      const lvl = m[1].length;
      const txt = m[2].trim();
      inNumbered = false;
      if (lvl === 1) {
        out.push(new Paragraph({ heading: HeadingLevel.HEADING_1, pageBreakBefore: true, children: anchored(1, txt, runs(txt)) }));
        out.push(new Paragraph({ border: { bottom: { style: BorderStyle.SINGLE, size: 12, color: C.teal, space: 1 } }, spacing: { before: 0, after: 200 }, children: [] }));
      } else if (lvl === 3 && /^Karte /.test(txt)) {
        // Kartenkopf: farbiger Balken
        const mm = txt.match(/^Karte (T\d+-\d+):\s*(.*)$/);
        const kids = mm
          ? [new TextRun({ text: mm[1] + '  ', bold: true, color: C.teal }), ...runs(mm[2], { bold: true, color: C.navy })]
          : runs(txt, { bold: true, color: C.navy });
        out.push(new Paragraph({
          heading: HeadingLevel.HEADING_3,
          shading: { fill: C.cardFill, type: ShadingType.CLEAR, color: 'auto' },
          border: { left: { style: BorderStyle.SINGLE, size: 36, color: C.teal, space: 8 } },
          spacing: { before: 320, after: 140 },
          children: kids,
        }));
      } else {
        const heading = [null, null, HeadingLevel.HEADING_2, HeadingLevel.HEADING_3, HeadingLevel.HEADING_4][lvl];
        const kids = (landkarte && lvl === 2 && /^\d\. /.test(txt)) ? anchored(2, txt, runs(txt)) : runs(txt);
        out.push(new Paragraph({ heading, children: kids }));
      }
      continue;
    }
    if (/^-{3,}\s*$/.test(l)) {
      out.push(new Paragraph({ border: { bottom: { style: BorderStyle.SINGLE, size: 4, color: C.line, space: 1 } }, spacing: { before: 60, after: 160 }, children: [] }));
      inNumbered = false;
      continue;
    }
    if ((m = l.match(/^(\s*)[-*] (.*)$/))) {
      const level = Math.min(Math.floor(m[1].length / 2), 2);
      out.push(new Paragraph({ numbering: { reference: 'bullets', level }, spacing: { before: 0, after: 50 }, children: runs(m[2]) }));
      continue;
    }
    if ((m = l.match(/^(\s*)(\d+)\. (.*)$/))) {
      const level = m[1].length >= 2 ? 1 : 0;
      if (m[2] === '1' || (level === 0 && !inNumbered)) numInstance++;
      inNumbered = true;
      out.push(new Paragraph({ numbering: { reference: level ? 'numbersIndented' : 'numbers', level: 0, instance: numInstance }, spacing: { before: 0, after: 50 }, children: runs(m[3]) }));
      continue;
    }
    inNumbered = false;
    // Feldbezeichnung «**Label:** Text» hervorheben
    if ((m = l.match(/^\*\*((?:(?!\*\*).){2,60}?):\*\*\s*(.*)$/))) {
      const kids = [new TextRun({ text: m[1] + ': ', bold: true, color: C.teal })];
      if (m[2]) kids.push(...runs(m[2]));
      out.push(new Paragraph({ spacing: { before: 120, after: 60 }, keepNext: !m[2], children: kids }));
      continue;
    }
    out.push(new Paragraph({ spacing: { before: 0, after: 100 }, children: runs(l.trim()) }));
  }
  return out;
}

// ---------- Inhalte ----------
const landkarte = lies(path.join(T2, 'M2-Methodenlandkarte.md'));
const files = fs.readdirSync(path.join(T2, 'karten'))
  .filter(f => /^T\d+-.*\.md$/.test(f))
  .sort((a, b) => parseInt(a.slice(1)) - parseInt(b.slice(1)));

const landBlocks = convert(landkarte, { total: W_LAND, landkarte: true, skipSections: ['Inhalt'] });
landBlocks[0] = new Paragraph({ heading: HeadingLevel.HEADING_1, children: [new Bookmark({ id: tocEntries[0].anchor, children: [new TextRun('M2 – Methodenlandkarte')] })] });
tocEntries[0].txt = 'M2 – Methodenlandkarte';
const cardBlocks = [];
files.forEach((f, idx) => {
  const b = convert(lies(path.join(T2, 'karten', f)), { total: W_PORT, landkarte: false });
  cardBlocks.push(...b);
});
// Erste Kartenüberschrift ohne Seitenumbruch (neuer Abschnitt beginnt ohnehin auf neuer Seite)
{
  const firstTitle = lies(path.join(T2, 'karten', files[0])).split('\n').find(l => l.startsWith('# ')).slice(2);
  const e = tocEntries.find(x => x.txt === firstTitle);
  cardBlocks[0] = new Paragraph({ heading: HeadingLevel.HEADING_1, children: [new Bookmark({ id: e.anchor, children: runs(firstTitle) })] });
}

// ---------- Titelseite ----------
const band = (fill, kids, h) => new Table({
  width: { size: W_PORT, type: WidthType.DXA }, columnWidths: [W_PORT], layout: TableLayoutType.FIXED,
  borders: { top: { style: BorderStyle.NONE, size: 0, color: 'FFFFFF' }, bottom: { style: BorderStyle.NONE, size: 0, color: 'FFFFFF' }, left: { style: BorderStyle.NONE, size: 0, color: 'FFFFFF' }, right: { style: BorderStyle.NONE, size: 0, color: 'FFFFFF' }, insideHorizontal: { style: BorderStyle.NONE, size: 0, color: 'FFFFFF' }, insideVertical: { style: BorderStyle.NONE, size: 0, color: 'FFFFFF' } },
  rows: [new TableRow({ height: { value: h, rule: 'atLeast' }, children: [new TableCell({ width: { size: W_PORT, type: WidthType.DXA }, shading: { fill, type: ShadingType.CLEAR, color: 'auto' },
    margins: { top: 360, bottom: 360, left: 480, right: 480 }, verticalAlign: VerticalAlign.CENTER, children: kids })] })],
});
const cover = [
  new Paragraph({ spacing: { before: 1800, after: 0 }, children: [] }),
  band(C.navy, [
    new Paragraph({ spacing: { after: 0, line: 300, lineRule: 'auto' }, children: [new TextRun({ text: 'METHODENHANDBUCH', size: 22, bold: true, color: 'A9D3D8', characterSpacing: 40 })] }),
    new Paragraph({ spacing: { before: 240, after: 160, line: 240, lineRule: 'auto' }, children: [new TextRun({ text: 'Unterrichtsmethoden', size: 64, bold: true, color: 'FFFFFF' })] }),
    new Paragraph({ spacing: { after: 0 }, children: [new TextRun({ text: 'nach Hilbert Meyer und Carola Junghans', size: 30, color: 'FFFFFF' })] }),
  ], 3000),
  band(C.teal, [
    new Paragraph({ spacing: { after: 60 }, children: [new TextRun({ text: 'Teil A  ', size: 24, bold: true, color: 'A9D3D8' }), new TextRun({ text: 'Methodenlandkarte – die passende Methode schnell finden', size: 24, color: 'FFFFFF' })] }),
    new Paragraph({ spacing: { after: 0 }, children: [new TextRun({ text: 'Teil B  ', size: 24, bold: true, color: 'A9D3D8' }), new TextRun({ text: 'Methodenkarten T0 bis T11 – Ablauf, Rollen, Gelingensbedingungen', size: 24, color: 'FFFFFF' })] }),
  ], 1200),
  new Paragraph({ spacing: { before: 2400, after: 80 }, children: [new TextRun({ text: LESEFASSUNG ? 'Grundlage: Hilbert Meyer / Carola Junghans, Unterrichtsmethoden II – Praxisband.' : 'Grundlage: Hilbert Meyer / Carola Junghans, Unterrichtsmethoden II – Praxisband (Q3).', size: 20, color: C.grey })] }),
  new Paragraph({ spacing: { after: 80 }, children: [new TextRun({ text: 'Alle Seitenangaben beziehen sich auf die gedruckten Buchseiten.', size: 20, color: C.grey })] }),
  new Paragraph({ spacing: { after: 80 }, children: [new TextRun({ text: stand, size: 20, color: C.grey })] }),
  ...(LESEFASSUNG ? [new Paragraph({ spacing: { after: 80 }, children: [new TextRun({ text: 'Übergangsfassung – nur für den eigenen Gebrauch', size: 20, bold: true, color: C.grey })] })] : []),
];

const makeToc = () => [
  new Paragraph({ spacing: { after: 120 }, children: [new TextRun({ text: 'Inhalt', size: 40, bold: true, color: C.navy })] }),
  new Paragraph({ border: { bottom: { style: BorderStyle.SINGLE, size: 12, color: C.teal, space: 1 } }, spacing: { after: 240 }, children: [] }),
  new Paragraph({ spacing: { after: 200 }, children: [new TextRun({ text: 'Ein Klick auf einen Eintrag führt direkt zum Kapitel. In Word zeigt der Navigationsbereich (Ansicht → Navigationsbereich) zusätzlich alle Unterkapitel und Karten.', size: 19, italics: true, color: C.grey })] }),
  new Paragraph({ spacing: { before: 120, after: 80 }, children: [new TextRun({ text: 'Teil A · Methodenlandkarte', size: 24, bold: true, color: C.teal })] }),
  ...tocEntries.filter((e, i) => i < tocEntries.findIndex(x => /^(Methodenkarten |T0 )/.test(x.txt))).map(e => new Paragraph({
    spacing: { before: e.level === 1 ? 60 : 0, after: 40 }, indent: { left: e.level === 1 ? 0 : 400 },
    children: [new InternalHyperlink({ anchor: e.anchor, children: [new TextRun({ text: e.txt, size: e.level === 1 ? 22 : 20, bold: e.level === 1, color: C.navy })] })] })),
  new Paragraph({ spacing: { before: 280, after: 80 }, children: [new TextRun({ text: 'Teil B · Methodenkarten', size: 24, bold: true, color: C.teal })] }),
  ...tocEntries.filter(e => e.level === 1 && /^(Methodenkarten |T0 )/.test(e.txt)).map(e => {
    const mm = e.txt.match(/^(?:Methodenkarten )?(T\d+)[: ]\s*(.*)$/) || [null, '', e.txt];
    return new Paragraph({ spacing: { after: 60 }, tabStops: [{ type: TabStopType.LEFT, position: 700 }],
      children: [new InternalHyperlink({ anchor: e.anchor, children: [new TextRun({ text: mm[1], size: 22, bold: true, color: C.teal }), new TextRun({ text: '\t' + mm[2], size: 22, color: C.navy })] })] });
  }),
];

// ---------- Kopf- und Fusszeilen ----------
const footer = new Footer({ children: [new Paragraph({ alignment: AlignmentType.RIGHT, children: [
  new TextRun({ text: 'Methodenhandbuch · Unterrichtsmethoden nach Meyer/Junghans   ', size: 16, color: C.grey }),
  new TextRun({ children: [PageNumber.CURRENT], size: 16, color: C.teal, bold: true })] })] });
const header = txt => new Header({ children: [new Paragraph({ alignment: AlignmentType.LEFT,
  border: { bottom: { style: BorderStyle.SINGLE, size: 4, color: C.line, space: 4 } },
  children: [new TextRun({ text: txt, size: 16, color: C.grey })] })] });

const port = { page: { size: { width: A4.w, height: A4.h }, margin: { top: M_PORT, bottom: M_PORT, left: M_PORT, right: M_PORT } } };
const land = { page: { size: { width: A4.w, height: A4.h, orientation: PageOrientation.LANDSCAPE }, margin: { top: M_LAND, bottom: M_LAND, left: M_LAND, right: M_LAND } } };

const hs = (size, before, after, color, extra = {}) => ({ run: { font: FONT, size, bold: true, color }, paragraph: { spacing: { before, after }, keepNext: true, keepLines: true, ...extra } });
const doc = new Document({
  creator: 'Methodenhandbuch',
  title: 'Methodenhandbuch – Methodenlandkarte und Methodenkarten T0 bis T11',
  
  styles: {
    default: {
      document: { run: { font: FONT, size: 21 }, paragraph: { spacing: { line: 276 } } },
      heading1: hs(36, 0, 80, C.navy),
      heading2: hs(28, 320, 120, C.teal),
      heading3: hs(23, 240, 100, C.navy),
      heading4: hs(21, 200, 80, C.teal),
    },
  },
  numbering: {
    config: [
      { reference: 'bullets', levels: [0, 1, 2].map(level => ({ level, format: LevelFormat.BULLET, text: ['•', '–', '·'][level], alignment: AlignmentType.LEFT,
        style: { paragraph: { indent: { left: 340 * (level + 1), hanging: 240 } }, run: { color: C.teal } } })) },
      { reference: 'numbers', levels: [{ level: 0, format: LevelFormat.DECIMAL, text: '%1.', alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 400, hanging: 300 } } } }] },
      { reference: 'numbersIndented', levels: [{ level: 0, format: LevelFormat.DECIMAL, text: '%1.', alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 800, hanging: 300 } } } }] },
    ],
  },
  sections: [
    { properties: { ...port }, children: cover },
    { properties: { ...port, type: SectionType.NEXT_PAGE }, footers: { default: footer }, children: makeToc() },
    { properties: { ...land, type: SectionType.NEXT_PAGE }, headers: { default: header('Teil A · Methodenlandkarte') }, footers: { default: footer }, children: landBlocks },
    { properties: { ...port, type: SectionType.NEXT_PAGE }, headers: { default: header('Teil B · Methodenkarten T0 bis T11') }, footers: { default: footer }, children: cardBlocks },
  ],
});
Packer.toBuffer(doc).then(b => { fs.writeFileSync(outFile, b); if (LESEFASSUNG) { console.log('Lesefilter:', JSON.stringify(filterZaehler)); filterWarnungen.forEach(w => console.error('WARNUNG:', w)); }
  console.log('ok', landBlocks.length, cardBlocks.length, files.join(' ')); });

const fs = require('fs');
const d = require('docx');
const { Document, Packer, Paragraph, TextRun, Table, TableRow, TableCell, WidthType, ShadingType,
  BorderStyle, HeadingLevel, AlignmentType, LevelFormat, PageOrientation, Footer, PageNumber, TableLayoutType } = d;

const [, , inFile, outFile] = process.argv;
const lines = fs.readFileSync(inFile, 'utf8').split('\n');

const FONT = 'Arial';
const CONTENT_W = 16838 - 2 * 1020; // A4 quer, Ränder 1,8 cm

// Inline-Formatierung: **fett**, *kursiv*, `code`, [Text](Link)
function runs(text, base = {}) {
  text = text.replace(/\[([^\]]+)\]\([^)]+\)/g, '$1');
  const out = [];
  const re = /(\*\*[^*]+\*\*|\*[^*]+\*|`[^`]+`)/g;
  let last = 0, m;
  while ((m = re.exec(text))) {
    if (m.index > last) out.push(new TextRun({ text: text.slice(last, m.index), ...base }));
    const tok = m[0];
    if (tok.startsWith('**')) out.push(...runs(tok.slice(2, -2), { ...base, bold: true }));
    else if (tok.startsWith('`')) out.push(new TextRun({ text: tok.slice(1, -1), ...base, font: 'Consolas' }));
    else out.push(...runs(tok.slice(1, -1), { ...base, italics: true }));
    last = m.index + tok.length;
  }
  if (last < text.length) out.push(new TextRun({ text: text.slice(last), ...base }));
  return out;
}

function colWidths(header) {
  const h = header.map(s => s.trim());
  const n = h.length;
  const presets = {
    8: [800, 2150, 2250, 1700, 2650, 2250, 1350, 1648],
    2: [3000, CONTENT_W - 3000],
    4: [2600, 4500, 4200, CONTENT_W - 11300],
  };
  if (presets[n]) return presets[n];
  if (n === 3 && h[0] === 'Familie') return [3300, 4700, CONTENT_W - 8000];
  if (n === 3) return [3800, CONTENT_W - 3800 - 3000, 3000];
  if (n === 6) return [600, 1300, 2600, 3600, 3600, CONTENT_W - 11700];
  const w = Math.floor(CONTENT_W / n);
  return Array(n).fill(w).map((x, i) => (i === n - 1 ? CONTENT_W - w * (n - 1) : x));
}

const border = { style: BorderStyle.SINGLE, size: 4, color: 'A6A6A6' };
const borders = { top: border, bottom: border, left: border, right: border };

function splitRow(l) {
  return l.trim().replace(/^\|/, '').replace(/\|$/, '').split('|');
}

function makeTable(rows) {
  const header = splitRow(rows[0]);
  const body = rows.slice(2).map(splitRow);
  const widths = colWidths(header);
  const mk = (cells, isHead) => new TableRow({
    tableHeader: isHead,
    cantSplit: true,
    children: cells.map((c, i) => new TableCell({
      borders,
      width: { size: widths[i], type: WidthType.DXA },
      shading: isHead ? { fill: 'DCE6F0', type: ShadingType.CLEAR, color: 'auto' } : undefined,
      margins: { top: 50, bottom: 50, left: 90, right: 90 },
      children: [new Paragraph({ spacing: { before: 0, after: 0 }, children: runs(c.trim(), { size: 17, bold: isHead || undefined }) })],
    })),
  });
  return new Table({
    width: { size: CONTENT_W, type: WidthType.DXA },
    columnWidths: widths,
    layout: TableLayoutType.FIXED,
    rows: [mk(header, true), ...body.map(r => mk(r, false))],
  });
}

const children = [];
let numInstance = 0;
let inNumbered = false;
for (let i = 0; i < lines.length; i++) {
  const l = lines[i];
  if (l.trim().startsWith('|')) {
    const block = [];
    while (i < lines.length && lines[i].trim().startsWith('|')) block.push(lines[i++]);
    i--;
    children.push(makeTable(block));
    children.push(new Paragraph({ spacing: { before: 0, after: 120 }, children: [] }));
    inNumbered = false;
    continue;
  }
  if (!l.trim()) { continue; }
  let m;
  if ((m = l.match(/^(#{1,4}) (.*)$/))) {
    const lvl = m[1].length;
    const heading = [HeadingLevel.TITLE, HeadingLevel.HEADING_1, HeadingLevel.HEADING_2, HeadingLevel.HEADING_3][lvl - 1];
    children.push(new Paragraph({ heading, children: runs(m[2]) }));
    inNumbered = false;
    continue;
  }
  if (/^---\s*$/.test(l)) {
    children.push(new Paragraph({ border: { bottom: { style: BorderStyle.SINGLE, size: 6, color: 'A6A6A6', space: 1 } }, spacing: { before: 60, after: 180 }, children: [] }));
    inNumbered = false;
    continue;
  }
  if ((m = l.match(/^(\s*)- (.*)$/))) {
    const level = Math.min(Math.floor(m[1].length / 2), 2);
    children.push(new Paragraph({ numbering: { reference: 'bullets', level }, spacing: { before: 0, after: 60 }, children: runs(m[2]) }));
    continue;
  }
  if ((m = l.match(/^(\s*)(\d+)\. (.*)$/))) {
    const level = Math.min(Math.floor(m[1].length / 2), 1);
    if (m[2] === '1' || (level === 0 && !inNumbered)) { numInstance++; }
    inNumbered = true;
    children.push(new Paragraph({ numbering: { reference: level ? 'numbersIndented' : 'numbers', level: 0, instance: numInstance }, spacing: { before: 0, after: 60 }, children: runs(m[3]) }));
    continue;
  }
  inNumbered = false;
  children.push(new Paragraph({ spacing: { before: 0, after: 120 }, children: runs(l.trim()) }));
}

const hstyle = (size, before, after, color) => ({ run: { font: FONT, size, bold: true, color }, paragraph: { spacing: { before, after }, keepNext: true } });
const doc = new Document({
  creator: 'Methodenhandbuch Meyer',
  title: 'M2 – Methodenlandkarte',
  styles: {
    default: {
      document: { run: { font: FONT, size: 20 } },
      title: hstyle(40, 0, 160, '1F3864'),
      heading1: hstyle(30, 320, 140, '1F3864'),
      heading2: hstyle(24, 240, 100, '2E5597'),
      heading3: hstyle(21, 200, 80, '2E5597'),
    },
  },
  numbering: {
    config: [
      { reference: 'bullets', levels: [0, 1, 2].map(level => ({ level, format: LevelFormat.BULLET, text: ['•', '–', '·'][level], alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 360 * (level + 1), hanging: 260 } } } })) },
      { reference: 'numbersIndented', levels: [{ level: 0, format: LevelFormat.DECIMAL, text: '%1.', alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 800, hanging: 300 } } } }] },
      { reference: 'numbers', levels: [0, 1].map(level => ({ level, format: LevelFormat.DECIMAL, text: `%${level + 1}.`, alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 400 * (level + 1), hanging: 300 } } } })) },
    ],
  },
  sections: [{
    properties: { page: { size: { width: 11906, height: 16838, orientation: PageOrientation.LANDSCAPE }, margin: { top: 1020, bottom: 1020, left: 1020, right: 1020 } } },
    footers: { default: new Footer({ children: [new Paragraph({ alignment: AlignmentType.RIGHT, children: [new TextRun({ text: 'M2 – Methodenlandkarte · Seite ', size: 16, color: '7F7F7F' }), new TextRun({ children: [PageNumber.CURRENT], size: 16, color: '7F7F7F' })] })] }) },
    children,
  }],
});
Packer.toBuffer(doc).then(b => { fs.writeFileSync(outFile, b); console.log('ok', children.length); });

# -*- coding: utf-8 -*-
"""Markdown -> einfache Blockstruktur (mit markdown-it-py)."""
import re
from markdown_it import MarkdownIt


def inline_segments(children):
    """Inline-Tokens -> Liste von Segmenten (text, strong, em) bzw. ('BR',)."""
    segs = []
    strong = em = 0
    for c in children:
        t = c.type
        if t == 'text':
            if c.content == '':
                continue
            segs.append((c.content, strong > 0, em > 0))
        elif t == 'softbreak':
            segs.append((' ', strong > 0, em > 0))
        elif t == 'hardbreak':
            segs.append(('BR',))
        elif t == 'strong_open':
            strong += 1
        elif t == 'strong_close':
            strong -= 1
        elif t == 'em_open':
            em += 1
        elif t == 'em_close':
            em -= 1
        elif t == 'code_inline':
            segs.append((c.content, strong > 0, em > 0))
        elif t in ('html_inline',):
            segs.append((c.content, strong > 0, em > 0))
        else:
            raise ValueError('inline token ' + t)
    # benachbarte gleiche Formate zusammenfassen
    out = []
    for s in segs:
        if out and len(s) == 3 and len(out[-1]) == 3 and out[-1][1:] == s[1:]:
            out[-1] = (out[-1][0] + s[0], s[1], s[2])
        else:
            out.append(s)
    return out


def plain(segs):
    return ''.join(s[0] for s in segs if len(s) == 3)


def parse(text):
    md = MarkdownIt('commonmark').enable('table')
    toks = md.parse(text)
    pos = 0

    def parse_blocks(end_types):
        nonlocal pos
        blocks = []
        while pos < len(toks):
            t = toks[pos]
            if t.type in end_types:
                return blocks
            if t.type == 'heading_open':
                lvl = int(t.tag[1])
                inl = toks[pos + 1]
                blocks.append({'t': 'h', 'lvl': lvl, 'segs': inline_segments(inl.children)})
                pos += 3
            elif t.type == 'paragraph_open':
                inl = toks[pos + 1]
                blocks.append({'t': 'p', 'segs': inline_segments(inl.children)})
                pos += 3
            elif t.type == 'hr':
                blocks.append({'t': 'hr'})
                pos += 1
            elif t.type in ('bullet_list_open', 'ordered_list_open'):
                ordered = t.type == 'ordered_list_open'
                start = int(t.attrGet('start') or 1) if ordered else 1
                pos += 1
                items = []
                while toks[pos].type == 'list_item_open':
                    pos += 1
                    items.append(parse_blocks({'list_item_close'}))
                    pos += 1  # list_item_close
                pos += 1  # list close
                blocks.append({'t': 'ol' if ordered else 'ul', 'start': start, 'items': items})
            elif t.type == 'blockquote_open':
                pos += 1
                inner = parse_blocks({'blockquote_close'})
                pos += 1
                blocks.append({'t': 'bq', 'blocks': inner})
            elif t.type == 'table_open':
                pos += 1
                head, rows, aligns = [], [], []
                section = None
                while toks[pos].type != 'table_close':
                    tt = toks[pos]
                    if tt.type == 'thead_open':
                        section = 'h'
                    elif tt.type == 'tbody_open':
                        section = 'b'
                    elif tt.type == 'tr_open':
                        row = []
                    elif tt.type in ('th_open', 'td_open'):
                        style = tt.attrGet('style') or ''
                        al = 'left'
                        m = re.search(r'text-align:(\w+)', style)
                        if m:
                            al = m.group(1)
                        inl = toks[pos + 1]
                        row.append({'segs': inline_segments(inl.children), 'align': al})
                        pos += 2
                    elif tt.type == 'tr_close':
                        if section == 'h':
                            head = row
                        else:
                            rows.append(row)
                    pos += 1
                pos += 1
                blocks.append({'t': 'table', 'head': head, 'rows': rows})
            else:
                raise ValueError('block token ' + t.type)
        return blocks

    return parse_blocks(set())

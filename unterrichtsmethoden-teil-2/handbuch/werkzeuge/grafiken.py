"""Grafiken des Methodenhandbuchs: eigene Zeichnungen in den Farben des Designsystems Basix.

    python3 grafiken.py      zeichnet alle Bilder neu nach handbuch/grafiken/ (SVG und PNG)

Drei Arten: Kapitelbilder (kap-*), Methodenskizzen (skizze-*) und Symbole fürs Kurzprofil (sym-*).
Regeln: flache Formen, keine Schatten, Bedeutung steht immer auch als Text im Bild.
"""
import math
import os
import subprocess

GOLD, SAND, HELL, BRAUN, MITTEL, DUNKEL, GRAU, WEISS = (
    '#C49A6C', '#DCD0C2', '#F4EEE7', '#5B3A29', '#976B3F', '#241812', '#8C7B6B', '#FFFFFF')
ZIEL = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'grafiken'))
B = 1740      # 174 mm Satzspiegel, 10 Einheiten = 1 mm

# ------------------------------------------------------------------ Grundformen


def re_(x, y, w, h, f=HELL, extra=''):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{f}" {extra}/>'


def kr(x, y, r, f=HELL, extra=''):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{f}" {extra}/>'


def li(x1, y1, x2, y2, f=BRAUN, w=4, extra=''):
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{f}" stroke-width="{w}" {extra}/>'


def pf(d, f='none', s=BRAUN, w=4, extra=''):
    return f'<path d="{d}" fill="{f}" stroke="{s}" stroke-width="{w}" stroke-linejoin="round" {extra}/>'


def tx(x, y, t, g=34, f=DUNKEL, a='middle', fett=False):
    aus = ''
    for i, z in enumerate(t.split('\n')):
        z = z.replace('&', '&amp;')
        aus += (f'<text x="{x:.1f}" y="{y + i * g * 1.25:.1f}" font-size="{g}" fill="{f}" text-anchor="{a}"'
                f'{" font-weight=" + chr(34) + "700" + chr(34) if fett else ""}>{z}</text>')
    return aus


def pfeil(x1, y1, x2, y2, f=GRAU, w=6, kopf=22):
    a = math.atan2(y2 - y1, x2 - x1)
    bx, by = x2 - kopf * math.cos(a), y2 - kopf * math.sin(a)
    p = [(x2, y2)] + [(bx + s * kopf * .55 * math.sin(a), by - s * kopf * .55 * math.cos(a)) for s in (1, -1)]
    return li(x1, y1, bx, by, f, w) + '<polygon points="%s" fill="%s"/>' % (' '.join(f'{a:.1f},{b:.1f}' for a, b in p), f)


def mensch(x, y, s=1.0, f=BRAUN, b=None, bf=WEISS):
    """Person als Piktogramm; (x, y) = Mitte der Figur; b = Buchstabe auf der Brust."""
    aus = kr(x, y - 38 * s, 22 * s, f)
    aus += (f'<path d="M{x - 38 * s:.1f} {y + 50 * s:.1f} V{y + 22 * s:.1f} Q{x - 38 * s:.1f} {y - 10 * s:.1f} '
            f'{x:.1f} {y - 10 * s:.1f} Q{x + 38 * s:.1f} {y - 10 * s:.1f} {x + 38 * s:.1f} {y + 22 * s:.1f} '
            f'V{y + 50 * s:.1f} Z" fill="{f}"/>')
    if b:
        aus += tx(x, y + 37 * s, b, 36 * s, bf, fett=True)
    return aus


def blase(x, y, w, h, f=WEISS, s=BRAUN, spitze='l', inhalt='zeilen', d=4):
    """Sprechblase; (x, y) = linke obere Ecke; Spitze unten links (l) oder rechts (r)."""
    k = 1 if spitze == 'l' else -1
    a = x + (w * .25 if k == 1 else w * .75)
    aus = pf(f'M{x} {y} H{x + w} V{y + h} H{max(a, a + k * h * .3):.1f} '
             + (f'L{a - k * h * .12:.1f} {y + h * 1.32:.1f} L{a:.1f} {y + h} ' if k == 1 else
                f'M{a:.1f} {y + h}') + (f'H{x} Z' if k == 1 else ''), f, s, d) if k == 1 else \
        pf(f'M{x} {y} H{x + w} V{y + h} H{a:.1f} L{a + h * .12:.1f} {y + h * 1.32:.1f} L{a - h * .3:.1f} {y + h} H{x} Z', f, s, d)
    if inhalt == 'zeilen':
        for i, l in enumerate((.72, .5)):
            aus += li(x + w * .14, y + h * (.36 + .3 * i), x + w * (.14 + l), y + h * (.36 + .3 * i), GOLD if i else s, 7)
    elif inhalt:
        aus += tx(x + w / 2, y + h * .5 + 15, inhalt, 42, DUNKEL, fett=True)
    return aus


def kreis_leute(cx, cy, r, n, s=.6, f=BRAUN, ry=None, start=-90, bogen=360, b=None):
    aus = []
    for i in range(n):
        t = math.radians(start + bogen * i / (n if bogen == 360 else n - 1))
        aus.append((cy + (ry or r) * math.sin(t), mensch(cx + r * math.cos(t), cy + (ry or r) * math.sin(t), s,
                                                       f if isinstance(f, str) else f[i % len(f)], b[i] if b else None)))
    return ''.join(a for _, a in sorted(aus, key=lambda q: q[0]))


def blatt(x, y, w=110, h=145, f=WEISS, n=4, s=BRAUN):
    aus = pf(f'M{x} {y} H{x + w * .74} L{x + w} {y + w * .26} V{y + h} H{x} Z', f, s, 4)
    aus += pf(f'M{x + w * .74} {y} V{y + w * .26} H{x + w}', 'none', s, 4)
    for i in range(n):
        yy = y + h * (.38 + .5 * i / max(n - 1, 1))
        aus += li(x + w * .16, yy, x + w * (.84 if i % 2 == 0 else .62), yy, GOLD if i == 0 else SAND, 7)
    return aus


def tisch(x, y, w=170, h=80, f=SAND):
    return re_(x - w / 2, y - h / 2, w, h, f)


def rahmen(w, h, inhalt, grund=HELL):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'font-family="TeX Gyre Adventor, Century Gothic, sans-serif">' + (re_(0, 0, w, h, grund) if grund else '') + inhalt + '</svg>')

# ------------------------------------------------------------------ Kapitelbilder (1740 x 330)


KH = 330


def kapitelbild(inhalt, boden=True):
    return rahmen(B, KH, (re_(0, KH - 40, B, 40, SAND) if boden else '') + inhalt)


def kap_gebrauch():
    a = re_(860, 40, 20, 250, BRAUN)
    for y, d, f, t in ((55, 1, GOLD, 'Situation'), (125, -1, BRAUN, 'Übersicht'), (195, 1, MITTEL, 'Kapitel')):
        x = 850 if d == 1 else 890
        e = x + d * 330
        a += pf(f'M{x} {y} H{e} L{e + d * 35} {y + 27} L{e} {y + 54} H{x} Z', f, f, 1)
        a += tx((x + e) / 2, y + 38, t, 32, DUNKEL if f == GOLD else WEISS, fett=True)
    return kapitelbild(a + mensch(400, 210, 1.55, BRAUN) + blase(470, 40, 110, 90, inhalt='?'))


def kap_landkarte():
    a = ''
    for i in range(4):
        x, k = 390 + i * 240, 30 * (i % 2)
        a += pf(f'M{x} {55 + k} L{x + 240} {85 - k} V{285 - k} L{x} {255 + k} Z', WEISS if i % 2 else SAND, BRAUN, 4)
    a += pf('M450 215 C560 120 640 240 760 165 S960 110 1040 190 S1200 210 1270 125', 'none', BRAUN, 7, 'stroke-dasharray="22 16"')
    for x, y, f in ((450, 215, BRAUN), (760, 165, GOLD), (1040, 190, MITTEL), (1270, 125, DUNKEL)):
        a += pf(f'M{x} {y} C{x - 60} {y - 75} {x - 30} {y - 112} {x} {y - 112} S{x + 60} {y - 75} {x} {y} Z', f, f, 1) + kr(x, y - 72, 14, WEISS)
    return kapitelbild(a, False)


def sechseck(cx, cy, r):
    return [(cx + r * math.sin(math.radians(60 * i)), cy - r * math.cos(math.radians(60 * i))) for i in range(6)]


def kap_grundlagen():
    a = ''
    for i, (t, f) in enumerate((('Mikro', GOLD), ('Meso', MITTEL), ('Makro', BRAUN))):
        a += re_(330 - i * 40, 50 + i * 80, 420 + i * 80, 66, f) + tx(540, 95 + i * 80, t, 34, DUNKEL if f == GOLD else WEISS, fett=True)
    p = sechseck(1230, 162, 118)
    a += '<polygon points="%s" fill="%s" stroke="%s" stroke-width="5"/>' % (' '.join(f'{x:.0f},{y:.0f}' for x, y in p), WEISS, BRAUN)
    for i, (x, y) in enumerate(p):
        a += li(1230, 162, x, y, SAND, 4) + kr(x, y, 20, (GOLD, BRAUN)[i % 2])
    return kapitelbild(a + kr(1230, 162, 42, WEISS) + mensch(1230, 166, .55, BRAUN), False)


def kap_karten():
    a = ''
    for i in range(5):
        x = 440 + i * 175
        a += re_(x, 45 + (i % 2) * 22, 150, 205, WEISS, f'stroke="{BRAUN}" stroke-width="4"')
        y = 45 + (i % 2) * 22
        a += re_(x, y, 150, 34, (GOLD, BRAUN, MITTEL, GOLD, BRAUN)[i])
        for j in range(4):
            a += li(x + 20, y + 72 + j * 32, x + (128 if j % 2 == 0 else 98), y + 72 + j * 32, SAND, 8)
    return kapitelbild(a)


def kap_t1():
    a = mensch(560, 215, 1.5, BRAUN) + mensch(1180, 215, 1.5, GOLD)
    a += blase(640, 45, 190, 95) + blase(910, 45, 190, 95, spitze='r', inhalt='…')
    a += kr(870, 215, 50, WEISS, f'stroke="{DUNKEL}" stroke-width="10"') + li(905, 250, 950, 290, DUNKEL, 16)
    return kapitelbild(a + li(845, 215, 895, 215, GOLD, 8) + li(845, 232, 880, 232, SAND, 8))


def kap_t2():
    a = pf('M1040 290 A190 190 0 0 1 1420 290 Z', GOLD, GOLD, 1)
    for i in range(7):
        t = math.radians(180 + 30 * i)
        if 0 < i < 6:
            a += li(1230 + 215 * math.cos(t), 290 + 215 * math.sin(t), 1230 + 250 * math.cos(t), 290 + 250 * math.sin(t), GOLD, 12)
    for i in range(4):
        a += re_(330 + i * 150, 290 - 35 * (i + 1), 150, 35 * (i + 1), (SAND, GRAU, MITTEL, BRAUN)[i])
    return kapitelbild(a + mensch(405, 190, 1.05, DUNKEL) + mensch(705, 120, 1.05, BRAUN))


def kap_t3():
    a = ''
    for x, y, f in ((330, 80, GOLD), (330, 230, MITTEL), (690, 80, MITTEL), (690, 230, GOLD)):
        a += li(510, 155, x, y, GRAU, 6) + f'<ellipse cx="{x}" cy="{y}" rx="80" ry="36" fill="{f}"/>'
    a += '<ellipse cx="510" cy="155" rx="105" ry="50" fill="%s"/>' % BRAUN + tx(510, 167, 'Thema', 34, WEISS, fett=True)
    a += blatt(960, 50, 180, 232, n=0)
    for i in range(4):
        y = 118 + i * 40
        a += re_(985, y - 13, 26, 26, HELL, f'stroke="{BRAUN}" stroke-width="4"') + li(1030, y, 1110, y, SAND, 8)
        if i < 3:
            a += pf(f'M989 {y} l8 9 l16 -22', 'none', DUNKEL, 6)
    for i, (w, f) in enumerate(((230, BRAUN), (200, GOLD), (215, MITTEL))):
        a += re_(1250, 240 - i * 50, w, 50, f) + re_(1270, 240 - i * 50, 12, 50, SAND)
    return kapitelbild(a)


def kap_t4():
    a = mensch(430, 175, 1.5, BRAUN) + pf('M350 200 H510 L490 290 H370 Z', MITTEL, MITTEL, 1)
    a += blase(520, 35, 230, 105)
    for i in range(6):
        a += mensch(850 + i * 110, 240, .95, (GOLD, BRAUN, MITTEL)[i % 3])
    return kapitelbild(a + blase(1080, 60, 120, 75, inhalt='?') + blase(1310, 60, 120, 75, inhalt='!'))


def kap_t5():
    a = blatt(330, 45, 190, 245, n=5)
    a += tisch(900, 170, 300, 130)
    for x, y, b in ((820, 85, 'A'), (980, 85, 'B'), (820, 235, 'C'), (980, 235, 'D')):
        a += mensch(x, y, .95, dict(A=GOLD, B=BRAUN, C=MITTEL, D=DUNKEL)[b], b, DUNKEL if b == 'A' else WEISS)
    for i, (dx, dy, f) in enumerate(((0, 0, GOLD), (100, 0, BRAUN), (0, 100, MITTEL), (100, 100, SAND))):
        a += re_(1280 + dx, 60 + dy, 96, 96, f)
    for x, y, f in ((1378, 108, GOLD), (1328, 158, GOLD), (1428, 158, BRAUN), (1378, 208, MITTEL)):
        a += kr(x, y, 20, f)
    return kapitelbild(a)


def kap_t6():
    a = re_(330, 25, 1080, 265, WEISS)
    for i in range(5):
        for x in (330 + i * 34, 1376 - i * 34):
            a += re_(x, 25, 34, 265 - i * 14, (BRAUN, MITTEL)[i % 2])
    a += re_(330, 15, 1080, 26, DUNKEL)
    a += mensch(720, 200, 1.4, GOLD) + mensch(1020, 200, 1.4, DUNKEL) + blase(790, 60, 160, 80)
    return kapitelbild(a)


def kap_t7():
    a = ''
    for r, f in ((130, BRAUN), (98, SAND), (66, MITTEL), (34, GOLD)):
        a += kr(480, 155, r, f)
    for x, y in ((455, 120), (520, 150), (440, 200), (545, 90)):
        a += kr(x, y, 11, WEISS, f'stroke="{DUNKEL}" stroke-width="4"')
    a += re_(800, 30, 110, 255, DUNKEL)
    for i, (f, t) in enumerate(((WEISS, '–'), (GOLD, '?'), (SAND, '+'))):
        a += kr(855, 75 + i * 82, 33, f) + tx(855, 89 + i * 82, t, 42, DUNKEL, fett=True)
    a += mensch(1130, 215, 1.4, BRAUN) + mensch(1380, 215, 1.4, GOLD) + blase(1180, 40, 170, 85)
    return kapitelbild(a)


def kap_t8():
    a = re_(560, 25, 620, 165, DUNKEL, f'stroke="{MITTEL}" stroke-width="12"')
    a += li(620, 75, 860, 75, SAND, 8) + li(620, 110, 790, 110, GOLD, 8) + pf('M960 145 V65 M960 145 H1110 M975 130 L1015 95 L1050 112 L1100 60', 'none', HELL, 7)
    a += mensch(470, 170, 1.45, GOLD)
    for i in range(8):
        a += mensch(600 + i * 90, 262, .7, (BRAUN, MITTEL)[i % 2])
    return kapitelbild(a)


def kap_t9():
    a = ''
    for i in range(3):
        x = 460 + i * 410
        a += mensch(x - 60, 95, .85, BRAUN) + mensch(x + 60, 95, .85, GOLD) + tisch(x, 170, 260, 100, MITTEL if i == 1 else GRAU)
        a += re_(x - 45, 140, 40, 52, WEISS) + re_(x + 10, 148, 50, 38, HELL)
        a += mensch(x - 60, 235, .85, GOLD) + mensch(x + 60, 235, .85, DUNKEL)
    return kapitelbild(a)


def kap_t10():
    a = mensch(520, 160, 1.35, BRAUN) + mensch(690, 160, 1.35, GOLD) + re_(420, 212, 370, 24, MITTEL) + re_(440, 236, 18, 54, MITTEL) + re_(752, 236, 18, 54, MITTEL)
    a += blase(560, 15, 100, 62)
    a += mensch(1180, 160, 1.35, BRAUN) + re_(1050, 212, 330, 24, MITTEL) + re_(1070, 236, 18, 54, MITTEL) + re_(1342, 236, 18, 54, MITTEL)
    a += pf('M1330 212 V120 L1290 85', 'none', DUNKEL, 9) + pf('M1262 112 L1296 66 L1318 88 Z', GOLD, GOLD, 1)
    return kapitelbild(a + re_(1100, 196, 60, 16, WEISS))


def kap_t11():
    a = pf('M470 95 L870 15 L1270 95 Z', DUNKEL, DUNKEL, 1)
    for x, f, t in ((520, GOLD, 'EA'), (780, MITTEL, 'PL'), (1040, BRAUN, 'GA')):
        a += re_(x, 105, 180, 160, f) + tx(x + 90, 200, t, 48, DUNKEL if f == GOLD else WEISS, fett=True)
    return kapitelbild(a + re_(470, 265, 800, 25, DUNKEL))


def kap_anhang():
    a = ''
    for i, t in enumerate('A–F G–L M–R S–Z'.split()):
        x = 420 + i * 235
        a += re_(x, 60, 205, 195, (BRAUN, MITTEL)[i % 2]) + re_(x + 40, 95, 125, 58, HELL) + tx(x + 102, 137, t, 36, DUNKEL, fett=True) + re_(x + 72, 190, 60, 16, GOLD)
    return kapitelbild(a)

# ------------------------------------------------------------------ Methodenskizzen


def spalten(titel, zeichner, h=430, texte=None):
    """Ablauf in Spalten mit Pfeilen: Titel oben, Bild, Text unten."""
    n = len(titel)
    w = B / n
    a = ''
    for i, t in enumerate(titel):
        cx = w * (i + .5)
        a += tx(cx, 58, t, 34, BRAUN, fett=True) + zeichner[i](cx, h * .52)
        if texte:
            a += tx(cx, h - 62, texte[i], 28)
        if i < n - 1:
            a += pfeil(w * (i + 1) - 32, h * .52, w * (i + 1) + 32, h * .52)
    return rahmen(B, h, a)


def paar(cx, cy, s=1.25, a=None, b=None):
    return (mensch(cx - 58, cy + 10, s, GOLD, a, DUNKEL) + mensch(cx + 58, cy + 10, s, BRAUN, b))


def s_tps():
    return spalten(('1  Denken', '2  Austauschen', '3  Vorstellen'), (
        lambda x, y: mensch(x, y + 15, 1.4, BRAUN) + kr(x + 68, y - 55, 9, GOLD) + kr(x + 90, y - 80, 13, GOLD) + kr(x + 126, y - 105, 19, GOLD),
        lambda x, y: paar(x, y + 10) + blase(x - 45, y - 118, 90, 55),
        lambda x, y: ''.join(mensch(x - 150 + i * 60, y + 55, .75, (BRAUN, MITTEL)[i % 2]) for i in range(6)) + paar(x, y - 50, .9)),
        450, ('allein, mit Notizen', 'zu zweit oder zu dritt', 'in der ganzen Klasse'))


def vier(cx, cy, buch, s=.95):
    f = dict(A=GOLD, B=BRAUN, C=MITTEL, D=DUNKEL)
    a = tisch(cx, cy, 150, 90)
    for (dx, dy), b in zip(((-62, -62), (62, -62), (-62, 62), (62, 62)), buch):
        a += mensch(cx + dx, cy + dy, s * .85, f[b], b, DUNKEL if b == 'A' else WEISS)
    return a


def s_puzzle():
    return spalten(('1  Stammgruppe', '2  Expertengruppe', '3  Stammgruppe'), (
        lambda x, y: vier(x - 125, y, 'ABCD') + vier(x + 125, y, 'ABCD'),
        lambda x, y: vier(x - 125, y, 'AAAA') + vier(x + 125, y, 'BBBB'),
        lambda x, y: vier(x - 125, y, 'ABCD') + vier(x + 125, y, 'ABCD')),
        500, ('Jede Person liest\nihr Teilthema A, B, C oder D.', 'Gleiche Buchstaben\nklären ihr Teilthema.', 'Alle erklären einander\nihr Teilthema.'))


def s_fishbowl():
    a = '<ellipse cx="600" cy="310" rx="205" ry="112" fill="%s"/>' % SAND
    a += kreis_leute(600, 300, 480, 15, .75, GRAU, 215)
    a += kreis_leute(600, 300, 135, 5, .85, GOLD, 62) + re_(572, 286, 56, 38, WEISS, f'stroke="{BRAUN}" stroke-width="3"')
    a += tx(1190, 170, 'Innenkreis', 34, BRAUN, 'start', True) + tx(1190, 212, 'fünf Personen diskutieren,\nder Impuls liegt in der Mitte', 28, a='start')
    a += tx(1190, 335, 'Aussenkreis', 34, BRAUN, 'start', True) + tx(1190, 377, 'hört zu; wer mitreden will,\nlöst jemanden ab', 28, a='start')
    return rahmen(B, 600, a)


def s_placemat():
    x, y, w, h = 330, 95, 620, 380
    a = re_(x, y, w, h, WEISS, f'stroke="{BRAUN}" stroke-width="5"')
    for p, q in (((x, y), (x + 170, y + 110)), ((x + w, y), (x + w - 170, y + 110)), ((x, y + h), (x + 170, y + h - 110)), ((x + w, y + h), (x + w - 170, y + h - 110))):
        a += li(*p, *q, BRAUN, 5)
    a += re_(x + 170, y + 110, w - 340, h - 220, GOLD, f'stroke="{BRAUN}" stroke-width="5"')
    a += tx(x + w / 2, y + 180, 'Gemeinsame\nAntwort', 32, DUNKEL, fett=True)
    for t, px, py in (('Feld 1', x + w / 2, y + 66), ('Feld 3', x + w / 2, y + h - 44), ('Feld 4', x + 84, y + h / 2 + 10), ('Feld 2', x + w - 84, y + h / 2 + 10)):
        a += tx(px, py, t, 30)
    for px, py in ((640, 48), (640, 530), (265, 285), (1015, 285)):
        a += mensch(px, py, .72, BRAUN)
    for i, (t, u) in enumerate((('1  Allein', 'Jede Person füllt ihr Feld.'), ('2  Reihum', 'Alle stellen ihr Feld vor.'), ('3  Gemeinsam', 'Die Antwort kommt in die Mitte.'))):
        a += tx(1110, 140 + i * 130, t, 34, BRAUN, 'start', True) + tx(1110, 182 + i * 130, u, 28, a='start')
    return rahmen(B, 580, a)


def s_galerie():
    a = re_(120, 70, 1500, 14, BRAUN)
    for i in range(4):
        x = 200 + i * 360
        a += re_(x, 84, 190, 215, WEISS, f'stroke="{BRAUN}" stroke-width="5"') + re_(x + 25, 112, 140, 70, (GOLD, SAND, MITTEL, GOLD)[i])
        a += li(x + 25, 215, x + 160, 215, SAND, 8) + li(x + 25, 245, x + 120, 245, SAND, 8)
        a += mensch(x + 235, 300, .85, DUNKEL if i == 1 else GRAU)
    for i in range(7):
        a += mensch(560 + i * 68, 430 + (i % 2) * 14, .85, (BRAUN, GOLD, MITTEL)[i % 3])
    a += pfeil(420, 440, 500, 440) + pfeil(1030, 440, 1110, 440)
    a += tx(870, 540, 'Die Klasse geht von Poster zu Poster. Wer es gestaltet hat, steht daneben und kommentiert.', 28)
    return rahmen(B, 580, a)


def s_ecken():
    a = re_(330, 40, 760, 420, WEISS, f'stroke="{BRAUN}" stroke-width="5"')
    for i, (x, y) in enumerate(((430, 105), (990, 105), (430, 385), (990, 385))):
        a += re_(x - 85, y - 48, 100, 66, (GOLD, SAND, SAND, GOLD)[i], f'stroke="{BRAUN}" stroke-width="3"') if x < 700 else re_(x - 15, y - 48, 100, 66, (GOLD, SAND, SAND, GOLD)[i], f'stroke="{BRAUN}" stroke-width="3"')
        k = 1 if x < 700 else -1
        for j in range(3):
            a += mensch(x + k * (60 + j * 52), y + 12, .62, (BRAUN, MITTEL, DUNKEL)[j])
    a += pfeil(640, 250, 780, 250) + pfeil(780, 250, 640, 250)
    a += tx(710, 315, 'vorstellen, nachfragen', 28)
    a += tx(1150, 145, 'In jeder Ecke', 34, BRAUN, 'start', True) + tx(1150, 187, 'ordnet eine Gruppe die\nSchlüsselbegriffe und\nzeigt ihre Beziehungen.', 28, a='start')
    return rahmen(B, 500, a)


def s_linie():
    a = li(180, 330, 1560, 330, GOLD, 16)
    for x, i in ((250, 0), (360, 1), (640, 2), (900, 3), (1180, 4), (1290, 5), (1470, 6)):
        a += mensch(x, 240, 1.15, (BRAUN, MITTEL, GOLD)[i % 3])
    a += re_(110, 375, 230, 80, WEISS, f'stroke="{BRAUN}" stroke-width="4"') + tx(225, 427, 'dafür', 34, fett=True)
    a += re_(1400, 375, 230, 80, WEISS, f'stroke="{BRAUN}" stroke-width="4"') + tx(1515, 427, 'dagegen', 34, fett=True)
    a += tx(870, 427, 'Jede Person steht dort, wo ihre Meinung liegt.', 30) + blase(700, 60, 130, 72)
    return rahmen(B, 490, a)


def s_neunerfeld():
    a = ''
    for i in range(9):
        x, y = 420 + i % 3 * 150, 45 + i // 3 * 150
        a += re_(x, y, 142, 142, (WEISS, SAND)[i % 2], f'stroke="{BRAUN}" stroke-width="4"') + tx(x + 71, y + 88, str(i + 1), 46, MITTEL)
    a += pfeil(1040, 130, 810, 262, BRAUN) + kr(790, 272, 24, GOLD, f'stroke="{DUNKEL}" stroke-width="5"')
    a += mensch(1090, 120, 1.15, BRAUN)
    a += tx(1010, 300, 'Der Zufall entscheidet', 34, BRAUN, 'start', True) + tx(1010, 342, 'Münze, Stein oder Würfel\nbestimmt, welcher Inhalt\nbearbeitet wird.', 28, a='start')
    return rahmen(B, 540, a)


def s_debatte():
    a = tisch(870, 110, 260, 70, MITTEL) + mensch(870, 62, .85, DUNKEL) + tx(870, 122, 'Moderation', 28, WEISS)
    for i in range(3):
        a += mensch(500, 150 + i * 85, .85, GOLD) + mensch(1240, 150 + i * 85, .85, BRAUN)
    a += re_(560, 125, 60, 240, SAND) + re_(1120, 125, 60, 240, SAND)
    a += tx(360, 245, 'Pro', 44, BRAUN, fett=True) + tx(1385, 245, 'Kontra', 44, BRAUN, fett=True)
    a += pfeil(760, 250, 980, 250) + pfeil(980, 250, 760, 250)
    for i in range(12):
        a += mensch(485 + i * 70, 435, .7, GRAU)
    return rahmen(B, 555, a + tx(870, 525, 'Beobachtende: stimmen vorher und nachher ab', 28))


def s_muehle():
    def lauf(x, y):
        a = ''
        for i, (dx, dy) in enumerate(((-120, -40), (-30, 30), (60, -50), (130, 35), (-125, 65))):
            a += mensch(x + dx, y + dy, .75, (BRAUN, GOLD, MITTEL)[i % 3])
        return a + tx(x + 5, y - 90, '♪', 60, MITTEL)
    return spalten(('Musik läuft', 'Musik stoppt', 'Signal', 'Musik läuft'), (
        lauf, lambda x, y: paar(x, y + 15, 1.15, 'A', 'B') + blase(x - 95, y - 115, 85, 52), lambda x, y: paar(x, y + 15, 1.15, 'A', 'B') + blase(x + 10, y - 115, 85, 52, spitze='r'), lauf),
        450, ('schlendern,\nnicht sprechen', 'A spricht,\nB hört zu', 'B spricht,\nA hört zu', 'neue Paare\nfinden sich'))


def s_partner():
    return spalten(('1  Allein lesen', '2  A erklärt', '3  B erklärt'), (
        lambda x, y: mensch(x - 120, y + 15, 1.15, GOLD, 'A', DUNKEL) + blatt(x - 68, y - 25, 62, 82, n=3) + mensch(x + 65, y + 15, 1.15, BRAUN, 'B') + blatt(x + 117, y - 25, 62, 82, n=3),
        lambda x, y: paar(x, y + 15, 1.2, 'A', 'B') + blase(x - 100, y - 115, 90, 55),
        lambda x, y: paar(x, y + 15, 1.2, 'A', 'B') + blase(x + 12, y - 115, 90, 55, spitze='r')),
        450, ('zwei gleich schwere Hälften', 'B hört zu und fragt nach', 'A hört zu und fragt nach'))


def s_tempo():
    a = ''
    for i, (t, f, e, b) in enumerate((('Person 1', GOLD, 620, 'A'), ('Person 2', BRAUN, 760, 'B'), ('Person 3', GOLD, 980, 'A'), ('Person 4', BRAUN, 1090, 'B'))):
        y = 85 + i * 78 + (i // 2) * 24
        a += mensch(180, y + 18, .62, f, b, DUNKEL if b == 'A' else WEISS) + re_(250, y, e - 250, 40, f) + tx(270, y + 30, f'liest Text {b}', 26, DUNKEL if b == 'A' else WEISS, 'start')
    for x, y in ((760, 85), (1090, 265)):
        a += re_(x + 20, y, 330, 118, WEISS, f'stroke="{BRAUN}" stroke-width="4"') + tx(x + 185, y + 50, 'bilden ein Tandem\nund erklären', 28)
    return rahmen(B, 470, a + pfeil(250, 420, 1480, 420) + tx(1510, 430, 'Zeit', 28, a='start'))


def s_stationen():
    a = ''
    p = [(870 + 520 * math.cos(math.radians(-90 + 60 * i)), 290 + 185 * math.sin(math.radians(-90 + 60 * i))) for i in range(6)]
    for i, (x, y) in enumerate(p):
        x2, y2 = p[(i + 1) % 6]
        a += li(x, y, x2, y2, SAND, 9, 'stroke-dasharray="20 14"')
    for i, (x, y) in enumerate(p):
        a += re_(x - 90, y - 45, 180, 90, (GOLD, WEISS)[i % 2], f'stroke="{BRAUN}" stroke-width="4"') + tx(x, y + 12, f'Station {i + 1}', 30, fett=True)
        if i in (1, 2, 4, 5):
            a += mensch(x + (135 if x > 870 else -135), y, .85, BRAUN) + (mensch(x + (200 if x > 870 else -200), y, .85, MITTEL) if i in (2, 5) else '')
    a += blatt(790, 205, 130, 165, n=0)
    for i in range(3):
        a += pf(f'M812 {270 + i * 32} l8 9 l16 -20', 'none', BRAUN, 5) + li(850, 270 + i * 32, 900, 270 + i * 32, SAND, 7)
    return rahmen(B, 580, a + tx(955, 290, 'Laufzettel', 30, BRAUN, 'start', True))


def s_theke():
    a = re_(560, 60, 620, 110, MITTEL)
    for i in range(6):
        a += re_(585 + i * 98, 82, 78, 62, WEISS) + li(600 + i * 98, 103, 648 + i * 98, 103, GOLD, 6) + li(600 + i * 98, 122, 635 + i * 98, 122, SAND, 6)
    a += tx(870, 42, 'Theke mit Aufgaben zur Wahl', 32, BRAUN, fett=True)
    for i, x in enumerate((300, 620, 940, 1300)):
        a += pfeil(720 + i * 100, 185, x + 25, 265)
        a += mensch(x, 325, 1.05, (BRAUN, GOLD, MITTEL, BRAUN)[i]) + (mensch(x + 85, 325, 1.05, GOLD) if i == 3 else '')
        a += re_(x - 70, 372, 140 if i < 3 else 230, 22, GRAU)
    return rahmen(B, 470, a + tx(870, 442, 'Alle wählen selbst und arbeiten allein oder zu zweit.', 28))


def s_zukunft():
    return kette((('Kritik', 'Was stört?'), ('Utopie', 'Wie wäre es ideal?'), ('Verwirklichung', 'Was ist machbar?'), ('Umsetzung', 'Was ist der\nerste Schritt?'), ('Dokumentation', 'Wem zeigen wir\nes?')))


def kette(teile):
    n, a = len(teile), ''
    w = (B - 80) / n
    for i, (t, u) in enumerate(teile):
        x = 40 + i * w
        f = (GOLD, BRAUN, MITTEL)[i % 3]
        a += pf(f'M{x} 50 H{x + w - 45} L{x + w - 8} 115 L{x + w - 45} 180 H{x} ' + (f'L{x + 37} 115 Z' if i else 'Z'), f, f, 1)
        a += tx(x + w / 2 + (8 if i else -10), 126, t, 30, DUNKEL if f == GOLD else WEISS, fett=True) + tx(x + w / 2, 230, u, 28)
    return rahmen(B, 300, a)


def s_mindmap():
    a = ''
    for x, y, t, f, u in ((500, 110, 'Hauptast', GOLD, -1), (1240, 110, 'Hauptast', GOLD, 1), (500, 340, 'Hauptast', GOLD, -1), (1240, 340, 'Hauptast', GOLD, 1)):
        a += pf(f'M870 225 Q{(870 + x) / 2} {y} {x} {y}', 'none', BRAUN, 12)
        for d in (-42, 42):
            a += pf(f'M{x} {y} Q{x + u * 110} {y + d} {x + u * 190} {y + d}', 'none', GRAU, 5) + tx(x + u * 205, y + d + 9, 'Zweig', 28, a='end' if u < 0 else 'start')
        a += re_(x - 92, y - 29, 184, 58, f) + tx(x, y + 11, t, 30, fett=True)
    a += '<ellipse cx="870" cy="225" rx="165" ry="68" fill="%s"/>' % BRAUN + tx(870, 238, 'Thema', 38, WEISS, fett=True)
    return rahmen(B, 450, a)


def s_concept():
    p = {'Begriff A': (870, 80), 'Begriff B': (480, 245), 'Begriff C': (1260, 245), 'Begriff D': (870, 385)}
    a = ''
    for x, y, t in (('Begriff A', 'Begriff B', 'führt zu'), ('Begriff A', 'Begriff C', 'besteht aus'), ('Begriff B', 'Begriff D', 'hängt ab von'), ('Begriff C', 'Begriff D', 'beeinflusst')):
        (x1, y1), (x2, y2) = p[x], p[y]
        k = -1 if x2 < x1 else 1
        q = (x1 + k * 125, y1 + (20 if y2 > y1 else -20), x2 - k * 60 if y == 'Begriff D' and False else x2, y2 - 42) if x == 'Begriff A' else (x1, y1 + 42, x2 - k * 125, y2 - 5)
        a += pfeil(*q, BRAUN, 5)
        mx, my = (q[0] + q[2]) / 2, (q[1] + q[3]) / 2
        links = mx < 870
        a += tx(mx + (-20 if links else 20), my + (-14 if x == 'Begriff A' else 34), t, 28, MITTEL, 'end' if links else 'start')
    for t, (x, y) in p.items():
        a += re_(x - 122, y - 38, 244, 76, GOLD if t == 'Begriff A' else WEISS, f'stroke="{BRAUN}" stroke-width="4"') + tx(x, y + 11, t, 32, fett=True)
    return rahmen(B, 460, a)


def s_schreib():
    a = re_(390, 60, 700, 380, WEISS, f'stroke="{BRAUN}" stroke-width="5"')
    a += '<ellipse cx="740" cy="250" rx="125" ry="58" fill="%s"/>' % GOLD + tx(740, 262, 'Thema', 36, fett=True)
    for x, y, d in ((450, 120, 0), (870, 115, 1), (440, 355, 2), (890, 350, 3)):
        a += li(x, y, x + 150, y, BRAUN, 7) + li(x, y + 26, x + 105, y + 26, GRAU, 7)
    a += pfeil(620, 125, 850, 122) + pfeil(930, 330, 930, 165) + pfeil(560, 335, 635, 295) + pfeil(520, 165, 520, 330)
    for x, y in ((335, 160), (335, 340), (1145, 160), (1145, 340)):
        a += mensch(x, y, .85, BRAUN)
    a += tx(1240, 180, 'Niemand spricht', 34, BRAUN, 'start', True) + tx(1240, 222, 'Alle schreiben Kommentare\nund verbinden sie mit\nPfeilen und Strichen.', 28, a='start')
    return rahmen(B, 500, a)


def s_scheibe():
    a = ''
    cx, cy = 560, 290
    for r, f in ((235, SAND), (180, WEISS), (125, SAND), (70, GOLD)):
        a += kr(cx, cy, r, f, f'stroke="{BRAUN}" stroke-width="3"')
    for i in range(6):
        t = math.radians(60 * i)
        a += li(cx, cy, cx + 235 * math.cos(t), cy + 235 * math.sin(t), BRAUN, 3)
        u = t + math.radians(30)
        a += tx(cx + 268 * math.cos(u), cy + 268 * math.sin(u) + 12, str(i + 1), 32, BRAUN, fett=True)
        for r, d in ((50, .1), (95, -.2), (150, .18), (100, .25)):
            a += kr(cx + r * (1 + .12 * (i % 3)) * math.cos(u + d), cy + r * (1 + .12 * (i % 3)) * math.sin(u + d), 10, DUNKEL)
    a += tx(980, 190, 'Mitte = sehr gut', 34, BRAUN, 'start', True) + tx(980, 232, 'Je weiter aussen, desto kritischer.', 28, a='start')
    a += tx(980, 340, 'Felder 1 bis 6', 34, BRAUN, 'start', True) + tx(980, 382, 'Jedes Feld steht für ein Merkmal\ndes Unterrichts. Pro Feld klebt\njede Person einen Punkt.', 28, a='start')
    return rahmen(B, 590, a)


def s_stuhlkreis():
    a = kreis_leute(600, 270, 350, 14, .8, (BRAUN, MITTEL), 170) + mensch(600, 96, .9, GOLD)
    a += tx(1100, 210, 'Alle sehen einander', 34, BRAUN, 'start', True) + tx(1100, 252, 'Die Lehrperson sitzt mit im Kreis,\nes stehen keine Tische dazwischen.', 28, a='start')
    return rahmen(B, 520, a)


def s_saeulen():
    a = pf('M180 120 L870 25 L1560 120 Z', DUNKEL, DUNKEL, 1) + tx(870, 98, 'Marktplatzarbeit', 34, WEISS, fett=True)
    for x, f, t, u in ((200, GOLD, 'Individualisierender\nUnterricht', 'viel Einzelarbeit'), (650, MITTEL, 'Direkte\nInstruktion', 'viel Plenum'), (1100, BRAUN, 'Kooperativer\nUnterricht', 'viel Gruppenarbeit')):
        g = DUNKEL if f == GOLD else WEISS
        a += re_(x, 135, 440, 230, f) + tx(x + 220, 215, t, 36, g, fett=True) + tx(x + 220, 325, u, 28, g)
    return rahmen(B, 480, a + re_(180, 380, 1380, 70, DUNKEL) + tx(870, 427, 'Einrichtungsarbeit', 34, WEISS, fett=True))


def s_sechseck():
    cx, cy = 870, 300
    p = sechseck(cx, cy, 215)
    a = '<polygon points="%s" fill="%s" stroke="%s" stroke-width="6"/>' % (' '.join(f'{x:.0f},{y:.0f}' for x, y in p), WEISS, BRAUN)
    for i in range(6):
        for j in range(i + 1, 6):
            a += li(*p[i], *p[j], SAND, 3)
    a += kr(cx, cy, 78, WEISS) + mensch(cx - 26, cy - 2, .55, BRAUN) + mensch(cx + 26, cy - 2, .55, GOLD) + tx(cx, cy + 58, 'Akteure', 26)
    for i, t in enumerate(('Ziele', 'Inhalte', 'Handlung', 'Raum', 'Sozialform', 'Zeit')):
        x, y = p[i]
        f = GOLD if i < 2 else BRAUN
        a += re_(x - 118, y - 34, 236, 68, f) + tx(x, y + 12, t, 32, DUNKEL if f == GOLD else WEISS, fett=True)
    a += tx(60, 220, 'Didaktik', 34, BRAUN, 'start', True) + tx(60, 262, 'Ziele und Inhalte\n(helle Felder)', 28, a='start')
    a += tx(1370, 220, 'Methodik', 34, BRAUN, 'start', True) + tx(1370, 262, 'Zeit, Handlung,\nSozialform und Raum\n(dunkle Felder)', 28, a='start')
    return rahmen(B, 600, a)


def s_ebenen():
    a = ''
    for i, (t, u, f) in enumerate((('Mikroebene', 'einzelne Situationen, Fragen, Körpersprache', GOLD), ('Mesoebene', 'Verlauf, Handlungsmuster, Sozialform, Raum', MITTEL), ('Makroebene', 'fünf Grundformen des Unterrichts', BRAUN))):
        g = DUNKEL if f == GOLD else WEISS
        a += re_(340 - i * 120, 40 + i * 125, 1060 + i * 240, 100, f) + tx(870, 82 + i * 125, t, 34, g, fett=True) + tx(870, 120 + i * 125, u, 27, g)
    return rahmen(B, 430, a)




SKIZZEN = {   # Anker -> (Zeichnung, Beschriftung)
    't2-03': (s_linie, 'Meinungslinie: Standpunkte werden im Raum sichtbar'),
    't2-06': (s_neunerfeld, 'Neunerfeld: neun Inhalte, der Zufall wählt aus'),
    't2-10': (s_stuhlkreis, 'Stuhlkreis: Sitzordnung'),
    't3-01': (s_mindmap, 'Mindmap: Thema, Hauptäste und Zweige'),
    't3-02': (s_concept, 'Conceptmap: Begriffe und beschriftete Beziehungen'),
    't3-03': (s_placemat, 'Placemat: vier Einzelfelder und ein gemeinsames Feld'),
    't3-05': (s_galerie, 'Galeriegang: Rundgang von Poster zu Poster'),
    't3-06': (s_ecken, 'Vier-Ecken-Gespräch: Aufteilung im Raum'),
    't3-07': (s_fishbowl, 'Fishbowl: Innenkreis und Aussenkreis'),
    't3-08': (s_schreib, 'Stummes Schreibgespräch: ein Bogen pro Tisch'),
    't4-08': (s_debatte, 'Pro-und-Kontra-Debatte: Sitzordnung'),
    't4-09': (s_muehle, 'Sprechmühle: Ablauf einer Runde'),
    't5-03': (s_tps, 'Think-Pair-Share: drei Phasen'),
    't5-06': (s_partner, 'Partnerpuzzle: Ablauf im Tandem'),
    't5-08': (s_tempo, 'Lerntempoduett: Wer fertig ist, findet die nächste Partnerperson'),
    't5-09': (s_puzzle, 'Gruppenpuzzle: Wechsel zwischen Stamm- und Expertengruppe'),
    't6-05': (s_stationen, 'Stationenlernen: Aufgaben im Raum und ein Laufzettel'),
    't6-08': (s_zukunft, 'Zukunftswerkstatt: fünf Phasen'),
    't7-04': (s_scheibe, 'Feedbackscheibe: Zielscheibe mit sechs Feldern'),
    't10-04': (s_theke, 'Lerntheke: Auswahl und Arbeit am Platz'),
    't11-01': (s_saeulen, 'Drei-Säulen-Modell mit fünf Grundformen'),
    'b2': (s_ebenen, 'Drei Ebenen der Unterrichtsmethoden'),
    'b3': (s_sechseck, 'Didaktisches Sechseck: sechs Grunddimensionen'),
}
KAPITEL = {'gebrauch': kap_gebrauch, 'landkarte': kap_landkarte, 'grundlagen': kap_grundlagen, 'karten': kap_karten,
           'anhang': kap_anhang, 't1': kap_t1, 't2': kap_t2, 't3': kap_t3, 't4': kap_t4, 't5': kap_t5, 't6': kap_t6,
           't7': kap_t7, 't8': kap_t8, 't9': kap_t9, 't10': kap_t10, 't11': kap_t11}

# ------------------------------------------------------------------ Symbole (Höhe 100)


def symbole():
    s = {}

    def leute(n):
        return ''.join(mensch(38 + i * 56, 56, .8, (BRAUN, GOLD)[i % 2]) for i in range(n)), 76 + (n - 1) * 56
    for name, n in (('ea', 1), ('ta', 2), ('ga', 4)):
        a, w = leute(n)
        s[name] = rahmen(w, 100, a, None)
    s['pl'] = rahmen(190, 100, kreis_leute(95, 52, 72, 9, .42, (BRAUN, GOLD), 28), None)
    s['person'] = rahmen(100, 100, mensch(42, 56, .85, BRAUN) + re_(70, 12, 26, 34, GOLD), None)
    s['mix'] = rahmen(150, 100, mensch(32, 60, .7, BRAUN) + mensch(82, 60, .7, GOLD) + mensch(120, 60, .7, MITTEL), None)
    s['zeit'] = rahmen(100, 100, kr(50, 50, 40, WEISS, f'stroke="{BRAUN}" stroke-width="8"') + pf('M50 26 V52 L68 62', 'none', GOLD, 8), None)
    s['phase'] = rahmen(130, 100, ''.join(re_(6 + i * 42, 68 - i * 24, 34, 26 + i * 24, (GOLD, MITTEL, BRAUN)[i]) for i in range(3)), None)
    for n in range(4):
        s[f'stufe{n}'] = rahmen(130, 100, ''.join(
            re_(6 + i * 42, 34, 32, 32, BRAUN if i < n else WEISS, f'stroke="{BRAUN}" stroke-width="6"') for i in range(3)), None)
    return s


def zeichne():
    os.makedirs(ZIEL, exist_ok=True)
    bilder = {f'kap-{k}': f() for k, f in KAPITEL.items()}
    bilder.update({f'skizze-{k}': f() for k, (f, _) in SKIZZEN.items()})
    bilder.update({f'sym-{k}': v for k, v in symbole().items()})
    for name, svg in bilder.items():
        p = os.path.join(ZIEL, name)
        with open(p + '.svg', 'w', encoding='utf-8') as f:
            f.write(svg)
        subprocess.run(['rsvg-convert', '-z', '1' if not name.startswith('sym') else '1.5', p + '.svg', '-o', p + '.png'], check=True)
    print(len(bilder), 'Bilder in', ZIEL)


if __name__ == '__main__':
    zeichne()

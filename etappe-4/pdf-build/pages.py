import sys, json, re
from pypdf import PdfReader
pdf, heads, out = sys.argv[1:4]
r = PdfReader(pdf)
flat = []
def walk(o):
    for it in o:
        if isinstance(it, list): walk(it)
        else: flat.append((it.title, r.get_destination_page_number(it) + 1))
walk(r.outline)
H = json.load(open(heads))
norm = lambda s: re.sub(r'\s+', '', s)
pages = {}; p = 0; miss = []
for h in H:
    t = norm(h['title'])
    q = p
    while q < len(flat) and t not in norm(flat[q][0]):
        q += 1
    if q >= len(flat):
        q = next((k for k in range(len(flat)) if t in norm(flat[k][0])), len(flat))
        if q < len(flat):
            pages[h['id']] = flat[q][1]; continue
    if q >= len(flat):
        miss.append(h['id'] + ' ' + h['title']); continue
    pages[h['id']] = flat[q][1]; p = q + 1
for m in list(miss):
    hid = m.split()[0]; nxt = 'h%d' % (int(hid[1:]) + 1)
    if nxt in pages and 'Phase' in m:
        pages[hid] = pages[nxt]; miss.remove(m)
print('matched', len(pages), 'of', len(H), 'missing', miss[:10])
printed = dict(pages)
json.dump(printed, open(out, 'w'))

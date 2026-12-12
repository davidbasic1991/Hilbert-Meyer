import sys, json, re, subprocess
docx, heads_json, out = sys.argv[1:4]
pdf = docx.replace('.docx', '.pdf')
txt = subprocess.run(['pdftotext', '-layout', pdf, '-'], capture_output=True, text=True).stdout
pages = txt.split('\f')
heads = json.load(open(heads_json))
norm = lambda s: re.sub(r'(?<=\S)- (?=\S)', '-', re.sub(r'\s+', ' ', s.replace('\u00a0', ' ')).strip())
p0 = next(i for i, p in enumerate(pages) if 'Teil 0' in p and 'Einstieg' in p and '.....' not in p)
full = ''; offs = []
for i in range(p0, len(pages)):
    offs.append(len(full)); full += ' ' + norm(pages[i]) + ' '
res = {}; pos = 0; missing = []
for h in heads:
    t = norm(h['title'])[:42]
    idx = -1
    if h['label']:
        idx = full.find(norm(h['label'] + ' ' + h['title'])[:46], pos)
    if idx < 0:
        idx = full.find(t, pos)
    if idx < 0:
        missing.append(h['title']); continue
    pg = max(i for i, o in enumerate(offs) if o <= idx) + 1
    res[h['bm']] = str(pg); pos = idx + 1
json.dump(res, open(out, 'w'))
print('front pages', p0, 'found', len(res), 'missing', missing[:5], len(missing))

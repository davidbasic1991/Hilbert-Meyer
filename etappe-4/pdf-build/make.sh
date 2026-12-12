#!/bin/bash
set -e
cd /home/claude/pdf
SRC=${1:-/home/claude/work/stepC.md}
python3 build_pdf.py $SRC book.html
node render.js $PWD/book.html $PWD/book.pdf
python3 pages.py book.pdf book.html.heads.json pages.json
python3 build_pdf.py $SRC book.html pages.json
node render.js $PWD/book.html $PWD/book.pdf
python3 pages.py book.pdf book.html.heads.json pages2.json
cmp pages.json pages2.json && echo PAGES-STABLE || { cp pages2.json pages.json; python3 build_pdf.py $SRC book.html pages.json; node render.js $PWD/book.html $PWD/book.pdf; python3 pages.py book.pdf book.html.heads.json pages3.json; cmp pages.json pages3.json && echo PAGES-STABLE2; }
pdfinfo book.pdf | grep Pages

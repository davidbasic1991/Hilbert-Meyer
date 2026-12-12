#!/bin/bash
set -e
S=/root/.claude/skills/synced/3a7e325a-e838-43a9-8772-efca9523c0db_87562bff-f025-4fa1-bbdd-434a8e4fe8ea/docx/scripts/office
SRC=${1:-stepC.md}; OUT=${2:-book.docx}
python3 build.py $SRC $OUT | tail -1
python3 $S/soffice.py --headless --convert-to pdf $OUT >/dev/null 2>&1
python3 pages.py $OUT $OUT.heads.json pages.json
python3 build.py $SRC $OUT pages.json | tail -1
python3 $S/soffice.py --headless --convert-to pdf $OUT >/dev/null 2>&1
python3 pages.py $OUT $OUT.heads.json pages_check.json
python3 -c "
import json;a=json.load(open('pages.json'));b=json.load(open('pages_check.json'));print('TOC stable',a==b)"
python3 $S/validate.py $OUT | tail -1
pdfinfo ${OUT%.docx}.pdf | grep Pages

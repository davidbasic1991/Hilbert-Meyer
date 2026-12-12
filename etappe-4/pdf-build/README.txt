PDF-Buch aus Gesamthandbuch_Quellen-Meyer.md
Voraussetzungen: Python 3 (markdown-it-py, pypdf), Node mit playwright (Chromium).
Ablauf: make.sh baut HTML, rendert mit Chromium zu PDF, liest die Seitenzahlen aus den PDF-Lesezeichen und baut ein zweites Mal (Inhaltsverzeichnis mit Seitenzahlen).
Pfade in den Skripten sind auf /home/claude/pdf und /home/claude/work (mdparse.py) ausgerichtet.
Schriften: Source Serif 4, Fredoka, Nunito (alle SIL Open Font License, via @fontsource).

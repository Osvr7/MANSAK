# Source

`content.py` holds all the data (requirements, use cases, personas, stories...). `build.py` turns it into the PDFs, backlog and README.

To rebuild: edit `content.py`, then run
`python3 build.py <output folder> "<path to Feasability Study.docx>"`
Needs Python 3 with playwright (Chromium), pypdf, reportlab and LibreOffice.

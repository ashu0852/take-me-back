#!/bin/bash
# Rebuilds the PRD: .docx -> HTML -> PDF
set -e
cd "$(dirname "$0")"
.venv/bin/python build_prd.py
.venv/bin/python - <<'PY'
import mammoth
head=open('prd_style.html').read()
body=mammoth.convert_to_html(open('Take-Me-Back-PRD.docx','rb')).value
open('prd.html','w').write(head+'<body>'+body+'</body></html>')
PY
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --disable-gpu --user-data-dir="$(mktemp -d)" --no-pdf-header-footer --print-to-pdf=Take-Me-Back-PRD.pdf "file://$PWD/prd.html" 2>/dev/null

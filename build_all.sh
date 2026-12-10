#!/bin/bash
# Rebuilds the PRD: prd_content.py -> .docx and prd.html -> PDF
set -e
cd "$(dirname "$0")"
.venv/bin/python build_prd.py
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --disable-gpu --user-data-dir="$(mktemp -d)" --no-pdf-header-footer --print-to-pdf=Take-Me-Back-PRD.pdf "file://$PWD/prd.html" 2>/dev/null

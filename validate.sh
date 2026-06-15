#!/usr/bin/env bash
set -euo pipefail

python -m py_compile streamlit_app.py
python scripts/smoke_check.py

echo "Pair Compass package without skip answer is valid."

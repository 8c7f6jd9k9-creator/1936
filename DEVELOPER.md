# Developer notes

This repository is prepared for Codex/Kodex-style coding agents.

Start here:

1. Read `AGENTS.md`.
2. Validate the app:
   ```bash
   python -m py_compile streamlit_app.py
   python scripts/smoke_check.py
   ```
3. Run the app:
   ```bash
   pip install -r requirements.txt
   streamlit run streamlit_app.py
   ```

The project intentionally has a small dependency surface. Do not add a database, persistent storage, remote tracking, or external APIs without updating privacy documentation.

Note: the questionnaire currently contains 50 questions. Keep this count unless the task explicitly changes it.

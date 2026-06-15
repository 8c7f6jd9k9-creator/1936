# Codex/Kodex task prompts

Use these prompts after uploading the repository to Codex/Kodex.

## 1. Refactor without changing behavior

Refactor `streamlit_app.py` into smaller modules while preserving behavior exactly. Keep `streamlit_app.py` as the Streamlit entrypoint. After the refactor, run:

```bash
python -m py_compile streamlit_app.py
python scripts/smoke_check.py
```

## 2. Add category selection

Add a start step where users can select question categories. The questionnaire should include only selected categories. Preserve the privacy model: do not reveal individual answers.

## 3. Add result passcode

Add an optional session-only passcode gate before the matches screen. Do not write the passcode to disk. Update `PRIVACY.md`.

## 4. Improve mobile layout

Review the CSS and Streamlit layout for narrow screens. Improve spacing and button order for phones without changing desktop/iPad appearance.

## 5. Add tests

Create simple tests for:

- matching logic;
- reset behavior;
- first unanswered question selection;
- export payload shape.

Avoid adding heavy dependencies.

Note: the questionnaire currently contains 50 questions. Keep this count unless the task explicitly changes it.

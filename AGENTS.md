# AGENTS.md

## Project overview

Pair Compass is a Streamlit web app for adult couples. Two partners complete the same questionnaire one after another. Individual answers are hidden, and the app shows only mutually matched topics.

The app is written as a single Streamlit entrypoint:

- `streamlit_app.py`

Supporting files:

- `requirements.txt` — Python dependencies for Streamlit Community Cloud.
- `.streamlit/config.toml` — visual theme and server settings.
- `assets/logo.svg` and `assets/hero.svg` — local decorative assets.
- `docs/preview.png` — GitHub README preview image.
- `PRIVACY.md` — privacy and data-handling notes.

## How to run locally

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run streamlit_app.py
```

On Windows:

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
streamlit run streamlit_app.py
```

## Validation commands

Run these before committing changes:

```bash
python -m py_compile streamlit_app.py
python scripts/smoke_check.py
```

Optional manual check:

```bash
streamlit run streamlit_app.py
```

## Deployment target

For Streamlit Community Cloud use:

```text
Branch: main
Main file path: streamlit_app.py
```

Keep `streamlit_app.py` in the repository root unless you also update deployment instructions.

## Coding guidelines

- Keep the app dependency-light. Do not add third-party packages unless necessary.
- Prefer standard Python and Streamlit APIs.
- Keep user-facing text in Russian unless a task explicitly asks otherwise.
- Preserve privacy behavior: do not show one partner's individual answers to the other partner.
- Do not add persistent storage for answers unless the privacy model is updated in `PRIVACY.md`.
- Do not send questionnaire answers to external APIs.
- Do not add analytics, tracking pixels, remote fonts, or remote image URLs.
- Keep decorative assets local inside `assets/`.

## Content and safety guidelines

This project is adult-oriented but should remain consent-focused and non-explicit in its UI copy.

Allowed style:

- romantic;
- elegant;
- mythological;
- privacy-focused;
- suggestive but not explicit.

Avoid:

- explicit sexual instructions in UI labels;
- wording that pressures a partner;
- content involving minors or non-consent;
- public or illegal scenarios presented as acceptable;
- storing identifying personal information.

## Suggested next tasks for Codex

1. Split `streamlit_app.py` into smaller modules:
   - `app_state.py`
   - `questions.py`
   - `ui_theme.py`
   - `screens.py`

2. Add lightweight tests using only the Python standard library.

3. Add an optional session-only passcode gate for the results screen.

4. Add category filtering before the questionnaire while preserving the hidden-answer model.

5. Add a language toggle only after extracting all strings into a dictionary.

## Important invariants

- Matches are calculated only when both partners answered with `interested` or `discuss`.
- Results must contain only matched topics, not raw answers.
- Reset must clear both partners' answers.
- Streamlit deployment must continue to work with `streamlit_app.py` as the main file.

Note: the questionnaire currently contains 50 questions. Keep this count unless the task explicitly changes it.

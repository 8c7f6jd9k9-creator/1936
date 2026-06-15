from __future__ import annotations

import ast
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
APP = ROOT / "streamlit_app.py"

def top_level_names(tree: ast.Module) -> set[str]:
    names: set[str] = set()
    for node in tree.body:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            names.add(node.name)
        if isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Name):
                    names.add(target.id)
        if isinstance(node, ast.AnnAssign) and isinstance(node.target, ast.Name):
            names.add(node.target.id)
    return names

def main() -> None:
    source = APP.read_text(encoding="utf-8")
    tree = ast.parse(source)
    names = top_level_names(tree)
    required_names = {
        "QUESTIONS", "CHOICES", "MATCHABLE_CHOICES", "matched_questions",
        "reset_session", "render_consent", "render_home", "render_survey",
        "render_matches", "main",
    }
    missing = sorted(required_names - names)
    if missing:
        raise SystemExit(f"Missing required names: {', '.join(missing)}")
    requirements = (ROOT / "requirements.txt").read_text(encoding="utf-8").lower()
    if "streamlit" not in requirements:
        raise SystemExit("requirements.txt must include streamlit")
    required_files = [
        "assets/logo.svg", "assets/hero.svg", ".streamlit/config.toml",
        "AGENTS.md", "CODEX_TASKS.md", "DEVELOPER.md", "PRIVACY.md",
    ]
    for rel_path in required_files:
        if not (ROOT / rel_path).exists():
            raise SystemExit(f"Missing required file: {rel_path}")
    app_source = APP.read_text(encoding="utf-8")
    forbidden = [
        '("skip",',
        '⏭️ Пропустить',
        'Я не хочу отвечать на этот вопрос.',
    ]
    for marker in forbidden:
        if marker in app_source:
            raise SystemExit(f"Forbidden skip answer option found: {marker}")

    print("Smoke check passed.")

if __name__ == "__main__":
    main()

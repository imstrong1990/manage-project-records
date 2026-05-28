from __future__ import annotations

import argparse
from pathlib import Path

from render_project_record_office import move_source_files_into_hidden_folder
from render_project_record_office import render_directory

PLACEHOLDERS = {
    "{{PROJECT_NAME}}": "",
    "{{PROJECT_TYPE}}": "",
    "{{CLIENT_NAME}}": "",
    "{{PROJECT_LOCATION}}": "",
    "{{TODAY}}": "",
}


def replace_tokens(text: str, values: dict[str, str]) -> str:
    for key, value in values.items():
        text = text.replace(key, value)
    return text


def copy_scaffold(source: Path, target: Path, values: dict[str, str]) -> None:
    for path in source.rglob("*"):
        relative = path.relative_to(source)
        destination = target / relative
        if path.is_dir():
            destination.mkdir(parents=True, exist_ok=True)
            continue
        destination.parent.mkdir(parents=True, exist_ok=True)
        if path.suffix.lower() in {".md", ".csv", ".txt"}:
            content = path.read_text(encoding="utf-8")
            destination.write_text(replace_tokens(content, values), encoding="utf-8")
        else:
            destination.write_bytes(path.read_bytes())


def main() -> None:
    parser = argparse.ArgumentParser(description="Create a project record scaffold.")
    parser.add_argument("--project-name", required=True)
    parser.add_argument("--output-dir", required=True)
    parser.add_argument("--project-type", default="")
    parser.add_argument("--client-name", default="")
    parser.add_argument("--project-location", default="")
    parser.add_argument("--today", default="")
    args = parser.parse_args()

    script_dir = Path(__file__).resolve().parent
    skill_dir = script_dir.parent
    scaffold_dir = skill_dir / "assets" / "project-scaffold"
    target_dir = Path(args.output_dir).expanduser().resolve() / args.project_name

    if target_dir.exists():
        raise SystemExit(f"Target already exists: {target_dir}")

    values = dict(PLACEHOLDERS)
    values["{{PROJECT_NAME}}"] = args.project_name
    values["{{PROJECT_TYPE}}"] = args.project_type
    values["{{CLIENT_NAME}}"] = args.client_name
    values["{{PROJECT_LOCATION}}"] = args.project_location
    values["{{TODAY}}"] = args.today

    target_dir.mkdir(parents=True, exist_ok=False)
    copy_scaffold(scaffold_dir, target_dir, values)
    render_directory(target_dir)
    move_source_files_into_hidden_folder(target_dir)
    print(target_dir)


if __name__ == "__main__":
    main()

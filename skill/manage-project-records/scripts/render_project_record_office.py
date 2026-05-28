from __future__ import annotations

import argparse
import csv
import ctypes
from pathlib import Path

from docx import Document
from openpyxl import Workbook


def parse_markdown_table(lines: list[str], start: int) -> tuple[list[str], list[list[str]], int] | None:
    if start + 1 >= len(lines):
        return None
    header = lines[start].strip()
    divider = lines[start + 1].strip()
    if "|" not in header or not divider.startswith("|---"):
        return None
    headers = [cell.strip() for cell in header.strip("|").split("|")]
    rows: list[list[str]] = []
    index = start + 2
    while index < len(lines):
        line = lines[index].rstrip()
        if not line.strip().startswith("|"):
            break
        rows.append([cell.strip() for cell in line.strip().strip("|").split("|")])
        index += 1
    return headers, rows, index


def markdown_to_docx(source: Path, destination: Path) -> None:
    doc = Document()
    lines = source.read_text(encoding="utf-8").splitlines()
    i = 0
    while i < len(lines):
        line = lines[i].rstrip()
        stripped = line.strip()
        if not stripped:
            i += 1
            continue
        table = parse_markdown_table(lines, i)
        if table:
            headers, rows, next_index = table
            word_table = doc.add_table(rows=1, cols=len(headers))
            word_table.style = "Table Grid"
            for col, header in enumerate(headers):
                word_table.rows[0].cells[col].text = header
            for row in rows:
                cells = word_table.add_row().cells
                for col, value in enumerate(row):
                    if col < len(cells):
                        cells[col].text = value
            i = next_index
            continue
        if stripped.startswith("# "):
            doc.add_heading(stripped[2:].strip(), level=1)
        elif stripped.startswith("## "):
            doc.add_heading(stripped[3:].strip(), level=2)
        elif stripped.startswith("### "):
            doc.add_heading(stripped[4:].strip(), level=3)
        elif stripped.startswith("- "):
            doc.add_paragraph(stripped[2:].strip(), style="List Bullet")
        else:
            doc.add_paragraph(stripped)
        i += 1
    destination.parent.mkdir(parents=True, exist_ok=True)
    doc.save(destination)


def csv_to_xlsx(source: Path, destination: Path) -> None:
    workbook = Workbook()
    sheet = workbook.active
    sheet.title = source.stem[:31] or "Sheet1"
    with source.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.reader(handle)
        for row_index, row in enumerate(reader, start=1):
            for col_index, value in enumerate(row, start=1):
                sheet.cell(row=row_index, column=col_index, value=value)
    destination.parent.mkdir(parents=True, exist_ok=True)
    workbook.save(destination)


def markdown_table_to_xlsx(source: Path, destination: Path) -> None:
    workbook = Workbook()
    sheet = workbook.active
    sheet.title = source.stem[:31] or "Sheet1"
    lines = source.read_text(encoding="utf-8").splitlines()
    row_number = 1
    for i, line in enumerate(lines):
        stripped = line.strip()
        if not stripped.startswith("|"):
            continue
        if i + 1 < len(lines) and lines[i + 1].strip().startswith("|---"):
            values = [cell.strip() for cell in stripped.strip("|").split("|")]
            for col_index, value in enumerate(values, start=1):
                sheet.cell(row=row_number, column=col_index, value=value)
            row_number += 1
            j = i + 2
            while j < len(lines) and lines[j].strip().startswith("|"):
                values = [cell.strip() for cell in lines[j].strip().strip("|").split("|")]
                for col_index, value in enumerate(values, start=1):
                    sheet.cell(row=row_number, column=col_index, value=value)
                row_number += 1
                j += 1
            break
    destination.parent.mkdir(parents=True, exist_ok=True)
    workbook.save(destination)


def render_directory(project_dir: Path) -> None:
    source_dir = project_dir / "_source"
    if not source_dir.exists():
        source_dir = project_dir

    mapping = {
        "00-项目概览.md": "00-项目概览.docx",
        "01-项目大记事.csv": "01-项目大记事.xlsx",
        "02-关键时间线.md": "02-关键时间线.docx",
        "05-相关文件索引.md": "05-相关文件索引.docx",
        "06-待办清单.md": "06-待办清单.xlsx",
        "07-风险与问题清单.md": "07-风险与问题清单.xlsx",
    }
    for source_name, destination_name in mapping.items():
        source = source_dir / source_name
        destination = project_dir / destination_name
        if not source.exists():
            continue
        if source.suffix.lower() == ".csv":
            csv_to_xlsx(source, destination)
        elif destination.suffix.lower() == ".xlsx":
            markdown_table_to_xlsx(source, destination)
        else:
            markdown_to_docx(source, destination)

    for md_file in (source_dir / "03-阶段纪要").glob("*.md"):
        destination = project_dir / "03-阶段纪要" / md_file.with_suffix(".docx").name
        markdown_to_docx(md_file, destination)
    for md_file in (source_dir / "04-周报").glob("*.md"):
        destination = project_dir / "04-周报" / md_file.with_suffix(".docx").name
        markdown_to_docx(md_file, destination)


def move_source_files_into_hidden_folder(project_dir: Path) -> None:
    source_dir = project_dir / "_source"
    source_dir.mkdir(exist_ok=True)

    source_names = [
        "00-项目概览.md",
        "01-项目大记事.csv",
        "02-关键时间线.md",
        "05-相关文件索引.md",
        "06-待办清单.md",
        "07-风险与问题清单.md",
    ]
    for name in source_names:
        source = project_dir / name
        if source.exists():
            destination = source_dir / name
            destination.parent.mkdir(parents=True, exist_ok=True)
            source.replace(destination)

    for folder_name in ("03-阶段纪要", "04-周报"):
        source_folder = project_dir / folder_name
        if source_folder.exists():
            destination_folder = source_dir / folder_name
            destination_folder.mkdir(parents=True, exist_ok=True)
            for md_file in source_folder.glob("*.md"):
                md_file.replace(destination_folder / md_file.name)
            if not any(source_folder.iterdir()):
                source_folder.rmdir()

    if hasattr(ctypes, "windll"):
        FILE_ATTRIBUTE_HIDDEN = 0x02
        ctypes.windll.kernel32.SetFileAttributesW(str(source_dir), FILE_ATTRIBUTE_HIDDEN)


def main() -> None:
    parser = argparse.ArgumentParser(description="Render project record files into Office formats.")
    parser.add_argument("--project-dir", required=True)
    args = parser.parse_args()
    project_dir = Path(args.project_dir).resolve()
    render_directory(project_dir)
    if not (project_dir / "_source").exists():
        move_source_files_into_hidden_folder(project_dir)


if __name__ == "__main__":
    main()

"""Refresh exam navigation and align Markdown tables using the Moodler formatter.

The File row follows the edited 2021/22 Applied Scripting repeat paper:
PDF, PNG and source site in text files; Markdown, PDF and source in PNG viewers.
Run with --check to report pending changes without writing files.
"""
from __future__ import annotations

import argparse
import os
from pathlib import Path
import re
from urllib.parse import quote, unquote

import md_table_unwrap as tables

ASSETS = "https://the-moodler.github.io/assets/v/latest"
FILE_TABLE = re.compile(r"^\|\s*File\b[^\n]*\n(?:\|[^\n]*(?:\n|$))+", re.M)
DEFINITION = re.compile(r"^\[([^\]\n]+)\]:\s*(.+?)\s*$", re.M)

# Reuse the Moodler's table parser, padding and alignment. This task only asks
# for formatting: preserve <br> within cells rather than splitting their data.
tables.unwrap_row = lambda cells: [cells]
tables.BR = re.compile(r"(?!)")


def relative(source: Path, target: Path) -> str:
    return quote(Path(os.path.relpath(target, source.parent)).as_posix(), safe="/.-_")


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8-sig")


def save(path: Path, text: str, check: bool = False) -> bool:
    old = path.read_bytes() if path.exists() else b""
    newline = "\r\n" if b"\r\n" in old else "\n"
    data = text.replace("\r\n", "\n").replace("\n", newline).encode("utf-8")
    if old.startswith(b"\xef\xbb\xbf"):
        data = b"\xef\xbb\xbf" + data
    if data == old:
        return False
    if not check:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
    return True


def format_markdown(text: str) -> str:
    text = text.replace("/link-icons/moodle-16.png", "/site-icons/moodle-16.png")
    return tables.unwrap_tables(text)


def header_parts(text: str):
    boundary = re.search(r"^---[ \t]*$", text, re.M)
    head = text[:boundary.start()] if boundary else text
    match = FILE_TABLE.search(head)
    if not match:
        return None
    rows = [tables.split_row(line) for line in match.group().strip().splitlines()]
    definitions = dict(DEFINITION.findall(head))
    return head, match, rows, definitions


def text_navigation(text: str, markdown: Path, viewer: Path) -> str:
    parts = header_parts(text)
    if parts is None:
        raise ValueError(f"No File table: {markdown}")
    head, match, rows, definitions = parts
    primary = rows[0][1] if len(rows[0]) > 1 else ""
    if "![pdf]" not in primary:
        primary = next((cell for row in rows[2:] for cell in row if "![pdf]" in cell), primary)
    source = next((cell for cell in rows[0][2:] if "![moodle]" in cell or "![url]" in cell), "")
    columns = 4 if source else 3
    new_rows = [["File", primary, "[![png]][png-link]"] + ([source] if source else [])]
    new_rows.append(["---"] * columns)
    for row in rows[2:]:
        if any("![png]" in cell for cell in row):
            continue
        if any("![pdf]" in cell for cell in row):
            continue
        # Existing metadata, solution and questions-only rows retain their text.
        new_rows.append((row[:2] + [""] * columns)[:columns])
    replacement = "\n".join("| " + " | ".join(row) + " |" for row in new_rows) + "\n"
    text = text[:match.start()] + replacement + text[match.end():]
    updates = {
        "png": f"{ASSETS}/file-icons/p/png-16.png",
        "png-link": f"<{relative(markdown, viewer)}>",
    }
    if "moodle" in definitions:
        updates["moodle"] = f"{ASSETS}/site-icons/moodle-16.png"
    for key, value in updates.items():
        pattern = rf"^\[{re.escape(key)}\]:[^\n]*$"
        if re.search(pattern, text, re.M):
            text = re.sub(pattern, lambda _: f"[{key}]: {value}", text, flags=re.M)
        else:
            boundary = re.search(r"^---[ \t]*$", text, re.M)
            if boundary is None:
                raise ValueError(f"No header separator: {markdown}")
            text = text[:boundary.start()].rstrip() + f"\n[{key}]: {value}\n\n" + text[boundary.start():]
    return format_markdown(text)


def viewer_header(markdown: Path, pdf: Path, viewer: Path, dpi: int) -> str:
    source_text = read(markdown)
    parts = header_parts(source_text)
    if parts is None:
        raise ValueError(f"No File table: {markdown}")
    _, _, rows, definitions = parts
    title = re.search(r"^#\s+(.+)$", source_text, re.M).group(1)
    navigation = next((line for line in source_text.splitlines() if line.startswith('[🏠 Revision home]')), '')
    title_block = f"# {title}\n\n" + (navigation + '\n\n' if navigation else '')
    primary = rows[0][1]
    label = re.search(r"\[!\[pdf\]\s*([^\]]*)\]", primary)
    label = label.group(1).strip() if label else pdf.stem
    site = next((cell for cell in rows[0][2:] if "![moodle]" in cell or "![url]" in cell), "")
    columns = 4 if site else 3
    new_rows = [["File", f"[![md] {label}][md-link]", "[![pdf]][pdf-link]"] + ([site] if site else [])]
    new_rows.append(["---"] * columns)
    for row in rows[2:]:
        if row[0] or not any(row):
            new_rows.append((row[:2] + [""] * columns)[:columns])
    table = "\n".join("| " + " | ".join(row) + " |" for row in new_rows)
    refs = {"md": f"{ASSETS}/file-icons/m/md-16.png", "pdf": f"{ASSETS}/file-icons/p/pdf-16.png"}
    if site:
        for key in re.findall(r"!\[([^\]]+)\]", site) + re.findall(r"\]\[([^\]]+)\]", site):
            if key in definitions:
                refs[key] = definitions[key]
    refs["pdf-link"] = f"<{relative(viewer, pdf)}>"
    refs["md-link"] = f"<{relative(viewer, markdown)}>"
    links = "\n".join(f"[{key}]: {value}" for key, value in refs.items())
    return format_markdown(
        f"{title_block}{table}\n\n<!-- Reusable icon and file link references -->\n\n{links}\n\n"
        f"Full-page images rendered at {dpi} DPI. A4 pages use a uniform A4 canvas in their original orientation.\n\n---\n\n"
    )


def pdf_reference(markdown: Path) -> Path | None:
    parts = header_parts(read(markdown))
    if parts:
        for value in parts[3].values():
            target = value.strip("<>")
            if target.lower().endswith(".pdf") and "://" not in target:
                return (markdown.parent / unquote(target)).resolve()
    return None


def refresh_all(root: Path, check: bool = False) -> int:
    from pdf_pages_to_png import discover_pdfs, module_of
    pdfs = discover_pdfs(root)
    viewers = {pdf.resolve(): module_of(pdf, root) / "png" / f"{pdf.stem}.md" for pdf in pdfs}
    changed = set()
    for markdown in sorted(root.glob("**/markdown/*.md")):
        pdf = pdf_reference(markdown)
        if pdf in viewers:
            if save(markdown, text_navigation(read(markdown), markdown, viewers[pdf]), check):
                changed.add(markdown)
    for pdf, viewer in viewers.items():
        markdown = module_of(pdf, root) / "markdown" / f"{pdf.stem}.md"
        if not viewer.exists() or not markdown.exists():
            continue
        text = read(viewer)
        first_page = re.search(r"^## Page 1\s*$", text, re.M)
        if first_page is None:
            raise ValueError(f"Missing Page 1: {viewer}")
        resolution = re.search(r"rendered at (\d+) DPI", text)
        dpi = int(resolution.group(1)) if resolution else 150
        updated = viewer_header(markdown, pdf, viewer, dpi) + text[first_page.start():]
        if save(viewer, updated, check):
            changed.add(viewer)
    for markdown in sorted(root.rglob("*.md")):
        if any(part.startswith(".") for part in markdown.relative_to(root).parts):
            continue
        if save(markdown, format_markdown(read(markdown)), check):
            changed.add(markdown)
    return len(changed)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    count = refresh_all(args.root.resolve(), args.check)
    print(f"{'Would update' if args.check else 'Updated'} {count} Markdown files.")
    if args.check and count:
        raise SystemExit(1)


if __name__ == "__main__":
    main()

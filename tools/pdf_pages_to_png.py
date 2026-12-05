"""Render exam PDFs as full-page PNGs and connect their Markdown versions.

Run from any directory. The default repository is the parent of tools/.
Dependencies: PyMuPDF and Pillow.
"""
from __future__ import annotations

import argparse
from io import BytesIO
import os
from pathlib import Path
import re
import tempfile
from urllib.parse import quote, unquote

import pymupdf
from PIL import Image, ImageOps


ICONS = "https://the-moodler.github.io/assets/v/latest/file-icons"
PAGE_LINK = "| | [![png] Page images][png-link] | |"


def write_atomic(path: Path, content: bytes) -> None:
    """Replace a completed file without exposing a partly written image or page."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as stream:
        temporary = Path(stream.name)
        stream.write(content)
    try:
        temporary.replace(path)
    finally:
        temporary.unlink(missing_ok=True)


def link_from(source: Path, target: Path) -> str:
    relative = Path(os.path.relpath(target, source.parent)).as_posix()
    return quote(relative, safe="/.-_")


def discover_pdfs(root: Path) -> list[Path]:
    """Include PDF directories and the third module's existing flat layout."""
    result = []
    for module in sorted(root.iterdir()):
        if not module.is_dir() or module.name.startswith((".", "_")) or module.name == "tools":
            continue
        pdfs = [path for path in module.iterdir() if path.is_file() and path.suffix.lower() == ".pdf"]
        for base in [module, module / "EX"]:
            if not base.exists():
                continue
            for directory in base.iterdir():
                if directory.is_dir() and directory.name.lower() in {"pdf", "pdfs"}:
                    pdfs.extend(path for path in directory.rglob("*") if path.is_file() and path.suffix.lower() == ".pdf")
        stems = [path.stem.casefold() for path in pdfs]
        if len(stems) != len(set(stems)):
            raise ValueError(f"PDF filenames collide within {module.name}.")
        result.extend(sorted(pdfs))
    return result


def module_of(pdf: Path, root: Path) -> Path:
    parts = pdf.relative_to(root).parts
    module = root / parts[0]
    return module / "EX" if len(parts) > 2 and parts[1] == "EX" else module


def page_image(page: pymupdf.Page, dpi: int) -> Image.Image:
    """Render the entire displayed page, preserving rotation and landscape layout."""
    pixmap = page.get_pixmap(dpi=dpi, colorspace=pymupdf.csRGB, alpha=False, annots=True)
    image = Image.frombytes("RGB", (pixmap.width, pixmap.height), pixmap.samples)
    width, height = sorted((page.rect.width, page.rect.height))
    a4_width = 210 / 25.4 * 72
    a4_height = 297 / 25.4 * 72
    if abs(width - a4_width) <= 1 and abs(height - a4_height) <= 1:
        canvas_size = (round(210 / 25.4 * dpi), round(297 / 25.4 * dpi))
        if page.rect.width > page.rect.height:
            canvas_size = canvas_size[::-1]
        if image.size != canvas_size:
            fitted = ImageOps.contain(image, canvas_size, Image.Resampling.LANCZOS)
            canvas = Image.new("RGB", canvas_size, "white")
            offset = ((canvas.width - fitted.width) // 2, (canvas.height - fitted.height) // 2)
            canvas.paste(fitted, offset)
            image = canvas
    return image


def title_for(markdown: Path, pdf: Path) -> str:
    if markdown.exists():
        match = re.search(r"^#\s+(.+)$", markdown.read_text(encoding="utf-8-sig"), flags=re.M)
        if match:
            return match.group(1).strip()
    return pdf.stem.replace("-", " ").title()


def add_image_link(markdown: Path, image_page: Path) -> bool:
    """Keep the PDF, PNG and source links together in the top File row."""
    from refresh_exam_markdown import read, save, text_navigation
    return save(markdown, text_navigation(read(markdown), markdown, image_page))


def create_navigation(markdown: Path, image_page: Path, pdf: Path) -> None:
    """Give a PDF with no transcription a Markdown navigation counterpart."""
    title = title_for(markdown, pdf)
    content = (
        f"# {title}\n\n"
        "| File | Version | |\n| --- | --- | --- |\n"
        "| | [![pdf] Original PDF][pdf-link] | |\n"
        f"{PAGE_LINK}\n\n"
        f"[pdf]: {ICONS}/p/pdf-16.png\n"
        f"[png]: {ICONS}/p/png-16.png\n"
        f"[pdf-link]: <{link_from(markdown, pdf)}>\n"
        f"[png-link]: <{link_from(markdown, image_page)}>\n\n"
        "---\n\n"
        "Open the page images to read the complete paper. This page provides navigation while a text transcription is pending.\n"
    )
    write_atomic(markdown, content.encode("utf-8"))


def render_pdf(pdf: Path, root: Path, dpi: int) -> int:
    module = module_of(pdf, root)
    image_page = module / "png" / f"{pdf.stem}.md"
    markdown = module / "markdown" / f"{pdf.stem}.md"
    image_directory = image_page.parent / "images" / pdf.stem
    pages = []
    with pymupdf.open(pdf) as document:
        if document.needs_pass or not len(document):
            raise ValueError(f"PDF is locked or has no pages: {pdf}")
        for number, page in enumerate(document, start=1):
            image = page_image(page, dpi)
            destination = image_directory / f"page-{number:02d}.png"
            buffer = BytesIO()
            image.save(buffer, format="PNG", dpi=(dpi, dpi))
            write_atomic(destination, buffer.getvalue())
            pages.append(f"## Page {number}\n\n![Page {number}]({link_from(image_page, destination)})")
    if not markdown.exists():
        create_navigation(markdown, image_page, pdf)
    add_image_link(markdown, image_page)
    from refresh_exam_markdown import viewer_header
    header = viewer_header(markdown, pdf, image_page, dpi)
    write_atomic(image_page, (header + "\n\n---\n\n".join(pages) + "\n").encode("utf-8"))
    add_image_link(markdown, image_page)
    return len(pages)


def update_related_markdown(root: Path, pdfs: list[Path]) -> int:
    """Link study solutions to the images of their referenced original paper too."""
    viewers = {pdf.resolve(): module_of(pdf, root) / "png" / f"{pdf.stem}.md" for pdf in pdfs}
    count = 0
    for module in sorted({module_of(pdf, root) for pdf in pdfs}):
        for markdown in sorted((module / "markdown").glob("*.md")):
            source = markdown.read_text(encoding="utf-8-sig")
            references = re.findall(r"^\[[^\]\n]+\]:\s*<?([^>\n]+\.pdf)>?\s*$", source, flags=re.M | re.I)
            for reference in references:
                if "://" in reference:
                    continue
                pdf = (markdown.parent / unquote(reference)).resolve()
                if pdf in viewers:
                    count += add_image_link(markdown, viewers[pdf])
                    break
    return count


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--dpi", type=int, default=150)
    parser.add_argument("--navigation-only", action="store_true", help="Refresh tables and links without rendering images again")
    args = parser.parse_args()
    root = args.root.resolve()
    if args.navigation_only:
        from refresh_exam_markdown import refresh_all
        print(f"Updated {refresh_all(root)} Markdown files.")
        return
    if not 72 <= args.dpi <= 600:
        parser.error("--dpi must be between 72 and 600")
    pdfs = discover_pdfs(root)
    if not pdfs:
        parser.error("No PDFs found in module folders")
    total = 0
    for pdf in pdfs:
        count = render_pdf(pdf, root, args.dpi)
        total += count
        print(f"{pdf.relative_to(root)} -> {count} page images", flush=True)
    linked = update_related_markdown(root, pdfs)
    print(f"Rendered {total} pages from {len(pdfs)} PDFs. Updated {linked} additional Markdown navigation links.")


if __name__ == "__main__":
    main()

"""
md_table_unwrap.py

Turns <br> inside markdown table cells into extra table rows. It is Excel's
"wrap text" in reverse: a cell that holds two lines becomes two rows.

Each table row is rebuilt like this:

    | Input            | Result                       |
    |---|---|
    | 1200<br>Standard | Price: 1200<br>Category: Std |

becomes

    | Input    | Result        |
    |----------|---------------|
    | 1200     | Price: 1200   |
    | Standard | Category: Std |

The first part of every cell stays on the original row. The second part of
every cell goes on a new row directly under it, in its own column, and so on.
A cell with fewer parts than the others is left blank on the extra rows. Then
every column is padded so the table lines up again.

Only tables are changed. Every other line is copied through untouched, and
tables inside code fences are left alone.

How to run it:

    python md_table_unwrap.py notes.md              prints the result
    python md_table_unwrap.py notes.md -o fixed.md  writes it to fixed.md
    python md_table_unwrap.py notes.md -o           rewrites notes.md itself
    python md_table_unwrap.py < notes.md            reads standard input

Put the file name before -o. With -o and no name after it, the file being read
is overwritten and no backup is kept. Its line endings (Windows or Unix) are
kept, and a file that needs no change is left alone.

With no file name it reads standard input, so in an online compiler paste the
markdown into the input box. In Jupyter, use it as a function:

    from md_table_unwrap import unwrap_tables
    print(unwrap_tables(text))

Notes:
  - A table is a run of lines that start with a pipe, with a separator row such
    as |---|---| as the second line.
  - <br>, <br/> and <br /> all count, in any case.
  - A <br> in the header row is replaced by a space, because a table can only
    have one header row.
  - Alignment markers in the separator row (:--- ---: :---:) are kept and used
    when padding.
  - An escaped pipe, \\|, stays inside its cell.
"""

import argparse
import re
import sys

BR = re.compile(r"<br\s*/?>", re.IGNORECASE)
CELL_SPLIT = re.compile(r"(?<!\\)\|")
SEPARATOR_CELL = re.compile(r":?-+:?")
FENCE = ("```", "~~~")
MIN_WIDTH = 3


def split_row(line):
    """'| a | b |' becomes ['a', 'b']."""
    text = line.strip()
    if text.startswith("|"):
        text = text[1:]
    if text.endswith("|") and not text.endswith("\\|"):
        text = text[:-1]
    return [cell.strip() for cell in CELL_SPLIT.split(text)]


def is_separator(line):
    """True for a row such as |---|:---:|---:|."""
    if not line.lstrip().startswith("|"):
        return False
    return all(SEPARATOR_CELL.fullmatch(cell) for cell in split_row(line))


def alignment(cell):
    if cell.startswith(":") and cell.endswith(":"):
        return "center"
    if cell.endswith(":"):
        return "right"
    if cell.startswith(":"):
        return "left"
    return None


def pad(text, width, align):
    if align == "right":
        return text.rjust(width)
    if align == "center":
        return text.center(width)
    return text.ljust(width)


def rule(width, align):
    if align == "center":
        return ":" + "-" * (width - 2) + ":"
    if align == "right":
        return "-" * (width - 1) + ":"
    if align == "left":
        return ":" + "-" * (width - 1)
    return "-" * width


def unwrap_row(cells):
    """One row whose cells may hold <br> becomes one or more plain rows."""
    parts = [[part.strip() for part in BR.split(cell)] for cell in cells]
    depth = max(len(cell_parts) for cell_parts in parts)
    return [
        [cell_parts[level] if level < len(cell_parts) else "" for cell_parts in parts]
        for level in range(depth)
    ]


def unwrap_table(table_lines, indent=""):
    """Take the lines of one table. Return the lines of the rebuilt table."""
    header = [BR.sub(" ", cell) for cell in split_row(table_lines[0])]
    aligns = [alignment(cell) for cell in split_row(table_lines[1])]
    body = []
    for line in table_lines[2:]:
        body.extend(unwrap_row(split_row(line)))

    columns = max(len(header), len(aligns), *(len(row) for row in body)) if body else len(header)
    header += [""] * (columns - len(header))
    aligns += [None] * (columns - len(aligns))
    body = [row + [""] * (columns - len(row)) for row in body]

    widths = [
        max([MIN_WIDTH, len(header[c])] + [len(row[c]) for row in body])
        for c in range(columns)
    ]

    def line_of(cells):
        padded = [pad(cell, widths[c], aligns[c]) for c, cell in enumerate(cells)]
        return indent + "| " + " | ".join(padded) + " |"

    separator = indent + "|" + "|".join(rule(w + 2, a) for w, a in zip(widths, aligns)) + "|"
    return [line_of(header), separator] + [line_of(row) for row in body]


def unwrap_tables(markdown):
    """Unwrap every table in a piece of markdown. Everything else is untouched."""
    lines = markdown.replace("\r\n", "\n").split("\n")
    out, i, in_fence = [], 0, False
    while i < len(lines):
        line = lines[i]
        if line.lstrip().startswith(FENCE):
            in_fence = not in_fence
        starts_table = (
            not in_fence
            and line.lstrip().startswith("|")
            and i + 1 < len(lines)
            and is_separator(lines[i + 1])
        )
        if not starts_table:
            out.append(line)
            i += 1
            continue
        end = i + 2
        while end < len(lines) and lines[end].lstrip().startswith("|"):
            end += 1
        indent = line[: len(line) - len(line.lstrip())]
        out.extend(unwrap_table(lines[i:end], indent))
        i = end
    return "\n".join(out)


def main():
    parser = argparse.ArgumentParser(description="Turn <br> in markdown table cells into extra rows.")
    parser.add_argument("file", nargs="?", help="markdown file to read (default: standard input)")
    parser.add_argument(
        "-o", "--output", nargs="?", const=True, metavar="FILE",
        help="write the result to FILE instead of the screen. With no FILE, rewrite the "
             "file being read. Put the file name to read before -o.",
    )
    args = parser.parse_args()
    in_place = args.output is True  # -o given with no file name after it

    if in_place and not args.file:
        parser.error("-o with no file name rewrites the file being read, so give that "
                     "file name before -o, for example: md_table_unwrap.py notes.md -o")

    if args.file:
        with open(args.file, encoding="utf-8", newline="") as f:  # newline="": keep CRLF as it is
            text = f.read()
    elif sys.stdin.isatty():
        if args.output:
            parser.error("no file to read. Give the file name before -o, "
                         "for example: md_table_unwrap.py notes.md -o fixed.md")
        parser.print_help()
        return
    else:
        text = sys.stdin.read()

    if not text.strip():
        print("Nothing to convert. Give a file name, pipe the markdown in, or paste it into the input box.",
              file=sys.stderr)
        return

    result = unwrap_tables(text)
    if args.output is None:
        sys.stdout.write(result)
        if not result.endswith("\n"):
            sys.stdout.write("\n")
        return

    target = args.file if in_place else args.output
    if in_place and result == text.replace("\r\n", "\n"):
        print(f"No changes needed in {target}", file=sys.stderr)
        return
    newline = "\r\n" if "\r\n" in text else "\n"
    with open(target, "w", encoding="utf-8", newline="") as f:
        f.write(result.replace("\n", newline))
    if in_place:
        print(f"Rewrote {target}", file=sys.stderr)


if __name__ == "__main__":
    main()

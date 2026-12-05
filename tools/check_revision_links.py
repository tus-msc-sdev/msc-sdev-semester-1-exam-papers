"""Check every local Markdown link and icon in the two revision modules."""
from __future__ import annotations

import argparse
from collections import Counter
import csv
import hashlib
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit

from markdown_it import MarkdownIt


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    root = args.root.resolve()
    markdown = MarkdownIt('commonmark').enable('table')
    files = list(root.glob('*.md'))
    for module in ['applied-scripting', 'object-oriented-programming-i']:
        files.extend((root / module).rglob('*.md'))
    missing, icons, hashes = [], [], []
    count = 0
    for path in files:
        text = path.read_text(encoding='utf-8-sig')
        for token in markdown.parse(text):
            for child in token.children or []:
                if child.type not in ['link_open', 'image']:
                    continue
                url = child.attrGet('href') or child.attrGet('src')
                if not url or urlsplit(url).scheme:
                    continue
                target = (path.parent / unquote(urlsplit(url).path)).resolve() if urlsplit(url).path else path
                count += 1
                if not target.exists():
                    missing.append((str(path.relative_to(root)), url))
        if '/.icons/' in text or '/link-icons/moodle-16.png' in text:
            icons.append(str(path.relative_to(root)))
        # A missing shortcut icon definition renders as literal Markdown.
        clean = re.sub(r'(?ms)^[ \t]*```.*?^[ \t]*```[^\n]*', '', text)
        clean = re.sub(r'`[^`\n]*`', '', clean)
        for icon in set(re.findall(r'!\[([a-z][a-z0-9-]*)\](?!\()', clean)):
            if not re.search(rf'^\[{re.escape(icon)}\]:', text, re.M):
                icons.append(f'{path.relative_to(root)}: undefined [{icon}]')
    for manifest in root.glob('*/EX/sources.csv'):
        with manifest.open(encoding='utf-8', newline='') as stream:
            for row in csv.DictReader(stream):
                file = manifest.parent / row['file']
                if not file.exists() or hashlib.sha256(file.read_bytes()).hexdigest() != row['copy_sha256']:
                    hashes.append(str(file.relative_to(root)))
    print(f'Checked {len(files)} Markdown files and {count} local links.')
    for label, errors in [('Missing destinations', missing), ('Icon problems', icons), ('Changed/missing source copies', hashes)]:
        print(f'{label}: {len(errors)}')
        for error in errors[:20]:
            print(error)
    if missing or icons or hashes:
        raise SystemExit(1)


if __name__ == '__main__':
    main()

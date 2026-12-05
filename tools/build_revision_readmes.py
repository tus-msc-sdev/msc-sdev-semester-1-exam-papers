"""Build the two-module revision navigation from the files actually present."""
from pathlib import Path
import sys
import re

ROOT = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
from refresh_exam_markdown import format_markdown, save

ASSETS = 'https://the-moodler.github.io/assets/v/latest'
DEFINITIONS = '\n'.join(f'[{ext}]: {ASSETS}/file-icons/{ext[0]}/{ext}-16.png' for ext in ['md', 'pdf', 'png', 'py', 'java', 'ipynb'])
DEFINITIONS += f'\n[moodle]: {ASSETS}/site-icons/moodle-16.png\n'


def icon(ext, target, label=''):
    return f'[![{ext}]' + (f' {label}' if label else '') + f']({target})'


def versions(module, stem, solution=False):
    cells = []
    for folder, ext, label in [('markdown', 'md', 'Read'), ('pdf', 'pdf', 'PDF'), ('png', 'md', 'Pages')]:
        path = module / folder / f'{stem}.{ext}'
        if path.exists():
            cells.append(icon('png' if folder == 'png' else ext, f'{folder}/{path.name}', label))
    code = module / 'python' / f'{stem}.py'
    if code.exists():
        cells.append(icon('py', f'python/{code.name}', 'Code'))
    return ' · '.join(cells) or 'Not supplied'


def module_readme(slug, title, emoji, course_id):
    module = ROOT / slug
    papers = sorted((module / 'markdown').glob('*-paper.md'), reverse=True)
    text = f'# {emoji} {title}\n\n[🏠 Revision home](../README.md) · [📚 Exams](#exam-papers)'
    if (module / 'EX/README.md').exists():
        text += ' · [🧩 Quizzes, exercises and code](EX/README.md)'
    text += f' · [![moodle] Course](https://moodle.midlands.tus.ie/course/view.php?id={course_id})\n\n'
    text += 'Choose **Read** for searchable Markdown, **PDF** for the original, or **Pages** for complete page images.\n\n## Exam papers\n\n'
    text += '| Year | Exam | Sitting | Paper | Solution |\n| --- | --- | --- | --- | --- |\n'
    for paper in papers:
        stem = paper.stem
        year = stem[:9].replace('-', '/')
        code = next((part.upper() for part in stem.split('-') if part.startswith(('scrp', 'sftw'))), 'ASL')
        tail = stem[10:]
        sitting = 'Sample question 1' if 'sample-question' in tail else 'Sample' if 'sample' in tail else 'Autumn repeat' if 'autumn-repeat' in tail else 'Repeat' if 'repeat' in tail else 'Summer' if 'summer' in tail else 'Winter'
        solstem = stem.removesuffix('-paper') + '-solution'
        text += f'| {year} | {code} | {sitting} | {versions(module, stem)} | {versions(module, solstem, True)} |\n'
    if slug == 'applied-scripting':
        appendix = '2026-2027-applied-scripting-scrp09005-exam-appendix'
        text += f'\n## Exam appendix\n\n{versions(module, appendix)}\n\n'
        text += 'The appendix is the current 2026/27 course version. Older papers retain their own question wording.\n\n'
        text += '## How to use the solutions\n\nThe solutions reproduce the supplied examiner answers, with correction notes and separate Python answer scripts. The sample Question 1 has no supplied solution. See [source records](sources.csv) for the original Moodler filenames and URLs.\n'
    else:
        text += '\n## How to use the solutions\n\nThe solution files contain revision answers, rather than official examiner marking schemes. Each links back to its original paper.\n'
    if (module / 'EX/README.md').exists():
        text += '\n## Quizzes, exercises and code\n\n[🧩 Open the practice index](EX/README.md) for question/solution pairs and source code.\n\n'
        index = module / 'EX/index-table.md'
        if index.exists():
            tables = index.read_text(encoding='utf-8-sig')
            tables = re.sub(r'\]\((?!https?://|#)([^)]+)\)', lambda match: '](EX/' + match[1] + ')', tables)
            text += tables + '\n'
    text += '\n---\n\n[🏠 Revision home](../README.md)\n\n' + DEFINITIONS
    save(module / 'README.md', format_markdown(text))


def main():
    text = '# 📚 Software Development Revision\n\nExam papers, solutions and practice material for Python and Java.\n\n'
    text += '| Module | Language | Open |\n| --- | --- | --- |\n'
    text += '| 🐍 Applied Scripting | Python | [Exams and solutions](applied-scripting/README.md)'
    if (ROOT / 'applied-scripting/EX/README.md').exists():
        text += ' · [Quizzes and exercises](applied-scripting/EX/README.md)'
    text += ' |\n| ☕ Object Oriented Programming I | Java | [Exams and solutions](object-oriented-programming-i/README.md)'
    if (ROOT / 'object-oriented-programming-i/EX/README.md').exists():
        text += ' · [Labs and exercises](object-oriented-programming-i/EX/README.md)'
    text += ' |\n\n'
    text += '## Finding your way around\n\nOpen a module, choose the year and sitting, then open the paper or its solution. The file icons offer Markdown text, the original PDF and full-page PNG images where those versions exist.\n\n'
    text += 'Study solutions and personal quiz reviews are labelled separately from supplied examiner solutions. Each imported practice file records its original Moodle page and source copy.\n\n[📝 Formatting and file rules](EXAM-PAPER-RULES.md)\n'
    if (ROOT / 'MORE-EXAM-PAPERS.md').exists():
        text += '\n## More exam papers\n\n[🔎 Online archive search and additional candidates](MORE-EXAM-PAPERS.md) — lecturer checks and download status are recorded separately from the verified papers above.\n'
    text = text.replace('[Exams and solutions](', '[![md] Exams and solutions](').replace('[Quizzes and exercises](', '[![md] Quizzes and exercises](').replace('[Labs and exercises](', '[![md] Labs and exercises](')
    text += '\n' + DEFINITIONS
    save(ROOT / 'README.md', format_markdown(text))
    module_readme('applied-scripting', 'Applied Scripting', '🐍', 29561)
    module_readme('object-oriented-programming-i', 'Object Oriented Programming I', '☕', 29567)
    for module in ['applied-scripting', 'object-oriented-programming-i']:
        for folder in ['markdown', 'png']:
            for path in (ROOT / module / folder).glob('*.md'):
                text = path.read_text(encoding='utf-8-sig')
                nav = '[🏠 Revision home](../../README.md) · [📚 Module index](../README.md) · [🧩 Practice](../EX/README.md)'
                if '[🏠 Revision home]' not in text:
                    match = re.search(r'^# .+$', text, re.M)
                    if match:
                        text = text[:match.end()] + '\n\n' + nav + '\n\n' + text[match.end():].lstrip()
                        save(path, text)
    print('Built root README and both module exam indexes.')


if __name__ == '__main__':
    main()

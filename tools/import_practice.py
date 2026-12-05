"""Import saved Moodler practice questions, answers and code with provenance.

Usage: python tools/import_practice.py --moodler-files PATH
Sources are read only. No account data, crawl logs or browser sessions are copied.
"""
from __future__ import annotations

import argparse
import ast
import csv
import hashlib
import html
import json
from pathlib import Path
import re
import shutil
import sys
from urllib.parse import unquote, urlsplit

from refresh_exam_markdown import ASSETS, format_markdown, read, relative, save, text_navigation

ICON_NAMES = ['md', 'pdf', 'png', 'py', 'java', 'ipynb', 'csv', 'txt', 'docx', 'zip']
ICONS = '\n'.join(f'[{ext}]: {ASSETS}/file-icons/{ext[0]}/{ext}-16.png' for ext in ICON_NAMES)
ICONS += f'\n[moodle]: {ASSETS}/site-icons/moodle-16.png\n'


def icon(ext, target, label=''):
    return f'[![{ext}]' + (f' {label}' if label else '') + f']({target})'


def normalized(name):
    return re.sub(r'^\d+-', '', name).casefold()


def slug(name):
    return re.sub(r'[^a-z0-9]+', '-', name.lower()).strip('-')


class Importer:
    def __init__(self, root, files, course, module):
        self.root, self.files = root, files
        self.course, self.private = files / course, files / '_private' / course
        self.ex = root / module / 'EX'
        self.rows, self.mapping, self.pending = [], {}, []
        self.destinations = {}
        self.by_name = {}
        self.not_found = []
        self.groups = []
        self.render_cache = None
        self.code_checks = []
        for folder in [self.course, self.private]:
            for path in folder.rglob('*'):
                if path.is_file() and 'data' not in path.relative_to(folder).parts:
                    self.by_name.setdefault(normalized(path.name), []).append(path)
        fallback = files.parents[6] / 'tus-msc-sdev-2027-moodler-mc' / course
        # The older private checkout may hold a quiz's recorded plot image.
        if not fallback.exists():
            fallback = Path(r'C:\Users\user\GitHub\the-moodler\tus-msc-sdev-2027-moodler-mc') / course
        self.fallback = fallback
        if fallback.exists():
            for path in fallback.rglob('*'):
                if path.is_file():
                    self.by_name.setdefault(normalized(path.name), []).append(path)

    def source_path(self, source):
        try:
            return source.relative_to(self.files).as_posix()
        except ValueError:
            return 'tus-msc-sdev-2027-moodler-mc/' + source.relative_to(self.fallback.parent).as_posix()

    def url(self, source):
        m = re.search(r'-m-([dqrbu])(\d+)', str(source))
        if not m:
            return ''
        kind = {'d': 'folder', 'q': 'quiz', 'r': 'resource', 'b': 'book', 'u': 'url'}[m[1]]
        return f'https://moodle.midlands.tus.ie/mod/{kind}/view.php?id={m[2]}'

    def record(self, source, destination, transformation='Byte-for-byte copy', url=''):
        self.rows.append({
            'file': destination.relative_to(self.ex).as_posix(),
            'source_repository': 'the-moodler/the-moodler-ts' if source.is_relative_to(self.files) else 'the-moodler/tus-msc-sdev-2027-moodler-mc',
            'source_path': self.source_path(source),
            'moodle_url': url or self.url(source),
            'source_sha256': hashlib.sha256(source.read_bytes()).hexdigest(),
            'transformation': transformation,
        })

    def resolve(self, source, url):
        value = unquote(urlsplit(url).path)
        direct = (source.parent / value).resolve()
        if direct.exists() and direct.is_file():
            return direct
        choices = self.by_name.get(normalized(Path(value).name), [])
        if choices:
            # Prefer the same course and nearest source folder when several
            # versions of a class or image have the same basename.
            return max(choices, key=lambda p: len(set(p.parent.parts) & set(source.parent.parts)))
        return None

    def destination(self, source):
        ext = source.suffix.lower()
        name = re.sub(r'^\d+-', '', source.stem)
        if ext == '.md':
            return self.ex / 'markdown' / f'{name}.md'
        if ext == '.pdf':
            return self.ex / 'pdf' / f'{name}.pdf'
        if ext == '.java':
            text = source.read_text(encoding='utf-8-sig', errors='replace')
            clean = re.sub(r'/\*.*?\*/|//[^\n]*', '', text, flags=re.S)
            decl = re.search(r'\bpublic\s+(?:(?:abstract|final|strictfp)\s+)*(?:class|interface|enum|record)\s+(\w+)', clean)
            if not decl:
                decl = re.search(r'\b(?:class|interface|enum|record)\s+(\w+)', clean)
            filename = decl[1] if decl else name.split('-m-')[0]
            resource = re.search(r'-m-([a-z]\d+)', str(source))
            group = resource[1] if resource else 'worked-answers'
            package = re.search(r'^\s*package\s+([\w.]+)\s*;', clean, re.M)
            parts = package[1].split('.') if package else []
            return self.ex / 'java' / group / Path(*parts) / f'{filename}.java'
        if ext in ['.py', '.ipynb']:
            return self.ex / 'python' / source.name
        if ext in ['.png', '.jpg', '.jpeg', '.svg', '.gif', '.webp']:
            digest = hashlib.sha256(source.read_bytes()).hexdigest()[:10]
            return self.ex / 'markdown/images' / f'{digest}-{source.name}'
        return self.ex / ('original' if ext in ['.docx', '.zip'] else 'data') / f'{name}{ext}'

    def reserve(self, source, destination=None):
        source = source.resolve()
        if source in self.mapping:
            return self.mapping[source]
        target = destination or self.destination(source)
        previous = self.destinations.get(target)
        if previous and previous != source:
            if previous.read_bytes() != source.read_bytes():
                target = target.with_name(target.stem + '-' + hashlib.sha256(source.read_bytes()).hexdigest()[:8] + target.suffix)
        self.mapping[source] = target
        self.destinations[target] = source
        self.pending.append(source)
        return target

    def rewrite(self, text, source, destination):
        def link(match):
            value = match.group(1)
            plain = value.strip('<>')
            if urlsplit(plain).scheme or plain.startswith('#'):
                return match.group(0)
            if '.icons/' in plain:
                key = Path(plain).stem.removesuffix('-16').removesuffix('-b')
                asset = f'{ASSETS}/site-icons/{key}-16.png' if key in ['moodle', 'github', 'teams', 'zoom'] else f'{ASSETS}/file-icons/{key[0]}/{key}-16.png'
                return match.group(0).replace(value, asset)
            if urlsplit(plain).path.endswith('/'):
                target = self.ex / ('java/README.md' if 'solution' in plain else 'README.md')
            elif Path(urlsplit(plain).path).name.lower() in ['home.md', 'readme.md']:
                target = self.ex / 'README.md'
            else:
                original = self.resolve(source, plain)
                if original is None:
                    self.not_found.append((str(source), plain))
                    # Preserve the source reference as a Moodle link when a
                    # referenced binary was never cached, instead of making
                    # an unopenable relative link in this portable archive.
                    fallback = self.url(source)
                    if not fallback:
                        fallback = f'https://moodle.midlands.tus.ie/course/view.php?id={29561 if "applied" in self.course.name else 29567}'
                    return match.group(0).replace(value, fallback)
                if original.suffix.lower() in ['.mp4', '.mp3', '.webm', '.pptx', '.ppt']:
                    return match.group(0).replace(value, self.url(original) or self.url(source))
                target = self.reserve(original)
            new = relative(destination, target)
            if '#' in plain:
                new += '#' + plain.split('#', 1)[1]
            return match.group(0).replace(value, new)
        text = re.sub(r'\]\((<?[^\s)>]+>?)\)', link, text)
        text = re.sub(r'(?m)^\[[^\]\n]+\]:\s*(<?[^\s>]+>?)', link, text)
        return text.replace('/link-icons/moodle-16.png', '/site-icons/moodle-16.png')

    def navigation(self, destination):
        return f'[🏠 Revision home]({relative(destination, self.root / "README.md")}) · [📚 Module]({relative(destination, self.ex.parent / "README.md")}) · [🧩 Practice index]({relative(destination, self.ex / "README.md")})'

    def flush(self):
        while self.pending:
            source = self.pending.pop(0)
            target = self.mapping[source]
            target.parent.mkdir(parents=True, exist_ok=True)
            if source.suffix.lower() == '.md':
                text = self.rewrite(read(source), source, target)
                first = re.search(r'^# .+$', text, re.M)
                nav = self.navigation(target)
                if first:
                    text = text[:first.end()] + '\n\n' + nav + '\n\n' + text[first.end():].lstrip()
                else:
                    text = f'# {source.stem}\n\n{nav}\n\n' + text
                text += f'\n\n---\n\n{nav} · [Source record]({relative(target, self.ex / "sources.csv")})\n'
                save(target, format_markdown(text))
                self.record(source, target, 'Copied Markdown; local links, icons, tables and navigation updated')
            else:
                shutil.copyfile(source, target)
                self.record(source, target)

    def quiz_document(self, source, stem, title, activity_id, role, body=None, other=None, note=''):
        target = self.ex / 'markdown' / f'{stem}-{role}.md'
        text = read(source) if body is None else body
        if body is None or re.search(r'^#\s', text, re.M):
            # Start at the actual questions, skipping attempt dates, scores and
            # the Moodle access instructions that precede the archived quiz.
            begin = re.search(r'^(?:#{2,4}\s+Question\s+1\b|1\.\s+)', text, re.M)
            if begin:
                text = text[begin.start():]
            else:
                text = re.sub(r'^# .+\n', '', text, count=1).strip()
        text = re.sub(r'^\s*_?(?:Correct|Incorrect|Partially correct)\s*[-–].*?out of.*?_*\s*$', '', text, flags=re.M | re.I)
        text = re.sub(r'^.*theme/image\.php.*Flag question.*\n?', '', text, flags=re.M)
        text = re.sub(r'^(?:Not complete|Marked out of [\d.]+|#### Question text)\s*\n', '', text, flags=re.M)
        text = self.rewrite(text, source, target)
        pair = f'{stem}-{"solution" if role == "paper" else "paper"}.md'
        url = f'https://moodle.midlands.tus.ie/mod/quiz/view.php?id={activity_id}'
        label = 'Questions' if role == 'paper' else 'Solution / saved review'
        header = (
            f'# {title}' + (': Solution' if role == 'solution' else '') + '\n\n' + self.navigation(target) + '\n\n'
            '| File | [![md] Questions][q-link] | [![md] Solution][s-link] | [![moodle]][m-link] |\n| --- | --- | --- | --- |\n'
            f'| **Copy** | {label} | | |\n\n{ICONS}\n[q-link]: <{stem}-paper.md>\n[s-link]: <{stem}-solution.md>\n[m-link]: <{url}>\n\n---\n\n'
        )
        if note:
            header += f'> [!NOTE]\n> {note}\n\n'
        header += text.strip() + f'\n\n---\n\n{self.navigation(target)} · [Source record](../sources.csv)\n'
        save(target, format_markdown(header))
        self.record(source, target, 'Archived question/answer text; attempt metadata omitted; paired navigation and corrected activity URL', url)
        return target

    def write_sources(self):
        target = self.ex / 'sources.csv'
        target.parent.mkdir(parents=True, exist_ok=True)
        fields = ['file', 'source_repository', 'source_path', 'moodle_url', 'source_sha256', 'transformation', 'copy_sha256']
        unique = {}
        for row in self.rows:
            path = self.ex / row['file']
            row['copy_sha256'] = hashlib.sha256(path.read_bytes()).hexdigest() if path.exists() else ''
            unique[(row['file'], row['source_path'])] = row
        with target.open('w', encoding='utf-8', newline='') as stream:
            writer = csv.DictWriter(stream, fieldnames=fields)
            writer.writeheader()
            writer.writerows(unique[key] for key in sorted(unique))


PYTHON_QUIZZES = [
    (0, 'sample-multiple-choice-quiz', 'Sample multiple-choice quiz', 928390, None, '002-sample-moodle-multiple-choice-quiz-answers-m-q928390.md'),
    (1, 'week-01-python-basics-quiz', 'Python basics', 928394, 'mine/003-weekly-pre-reading-quiz-1-python-basics-m-q928394.md', '004-weekly-pre-reading-quiz-1-python-basics-answers-m-q928394.md'),
    (2, 'week-02-decision-making-quiz', 'Decision making', 928410, 'mine/009-weekly-quiz-pre-reading-2-decision-making-m-q928410.md', '010-weekly-quiz-pre-reading-2-decision-making-answers-m-q928410.md'),
    (3, 'week-03-loops-quiz', 'Loops', 928420, 'mine/013-weekly-pre-reading-quiz-3-loops-m-q928420.md', 'mine/013-weekly-pre-reading-quiz-3-loops-answers-m-q928420.md'),
    (4, 'week-04-functions-quiz', 'Functions', 928428, 'mine/016-weekly-pre-reading-quiz-4-functions-m-q928428.md', '017-weekly-pre-reading-quiz-4-functions-answers-m-q928428.md'),
    (5, 'week-05-data-structures-quiz', 'Lists, tuples and sets', 928439, 'mine/020-weekly-pre-reading-quiz-5-lists-tuples-and-sets-m-q928439.md', '022-weekly-pre-reading-quiz-5-lists-tuples-and-sets-answers-m-q928439.md'),
    (6, 'week-06-files-exceptions-quiz', 'Exceptions and file I/O', 928450, 'mine/024-weekly-pre-reading-quiz-6-exceptions-and-file-i-o-m-q928450.md', '026-weekly-pre-reading-quiz-6-exceptions-and-file-i-o-answers-m-q928450.md'),
    (7, 'week-07-dictionaries-datetime-quiz', 'Dictionaries and datetime', 928464, 'mine/028-weekly-pre-reading-quiz-7-dictionaries-and-datetime-m-q928464.md', '030-weekly-pre-reading-quiz-7-dictionaries-and-datetime-answers-m-q928464.md'),
    (8, 'week-08-matplotlib-quiz', 'Visualisation with matplotlib', 928477, '032-weekly-pre-reading-quiz-8-visualisation-with-matplotlib-paper.md', '034-weekly-pre-reading-quiz-8-visualisation-with-matplotlib-m-q928477.md'),
    (9, 'week-09-regex-quiz', 'Regular expressions', 928498, '15-weekly-pre-reading-quiz-9-regular-expressions-paper.md', '036-weekly-pre-reading-quiz-9-regular-expressions-answers-m-q928498.md'),
]
PYTHON_EXERCISES = [
    (1, 'week-01-python-basics-coderunner', 'Python basics · CodeRunner', 928403, 'mine/007-weekly-programming-exercises-1-python-basics-m-q928403.md', None),
    (2, 'week-02-decisions-coderunner', 'Decision making · CodeRunner', 928416, 'mine/011-weekly-programming-exercises-2-decision-making-m-q928416.md', 'mine/012-weekly-programming-exercises-2-decision-making-answers-m-q928416.md'),
    (3, 'week-03-loops-coderunner', 'Loops · CodeRunner', 928426, None, 'mine/015-weekly-programming-exercises-3-loops-coderunner-answers-m-q928426.md'),
    (4, 'week-04-functions-coderunner', 'User-defined functions · CodeRunner', 928437, 'mine/018-weekly-programming-exercises-4-user-defined-functions-coderunner-m-q928437.md', 'mine/019-weekly-programming-exercises-4-user-defined-functions-coderunner-answers-m-q928437.md'),
    (5, 'week-05-data-structures-coderunner', 'Data structures · CodeRunner', 928448, 'mine/022-exercises-5-data-structures-1-coderunner-m-q928448.md', 'mine/023-exercises-5-data-structures-1-coderunner-answers-m-q928448.md'),
    (6, 'week-06-files-coderunner', 'File input and exceptions · CodeRunner', 928459, 'mine/026-exercises-6-file-input-and-exceptions-coderunner-m-q928459.md', 'mine/027-exercises-6-file-input-and-exceptions-coderunner-answers-m-q928459.md'),
    (7, 'week-07-dictionaries-coderunner', 'Dictionaries and datetime · CodeRunner', 928474, '030-exercises-7-dictionaries-and-datetime-code-runner-paper.md', '030-exercises-7-dictionaries-and-datetime-code-runner-solution.md'),
    (9, 'week-09-regex-coderunner', 'Regular expressions · CodeRunner', 928516, '16-exercises-9-regular-expressions-code-runner-paper.md', '16-exercises-9-regular-expressions-code-runner-solution.md'),
]


def question_only(text):
    text = re.sub(r'(?ms)^#{2,4} Answer\s+\d+[^\n]*\n.*?(?=^#{2,4} (?:Question|Answer)\s+\d+|\Z)', '', text)
    text = text.replace('- [x]', '- [ ]').replace('- [X]', '- [ ]')
    text = re.sub(r'^\s*(?:The correct answer is:|The correct answers are:).*$', '', text, flags=re.M)
    text = re.sub(r'^\s*_?(?:Correct|Incorrect|Partially correct)\s*[-–].*$', '', text, flags=re.M | re.I)
    return text


def python_import(imp):
    activities = []
    for week, stem, title, activity, paper, solution in PYTHON_QUIZZES + PYTHON_EXERCISES:
        source = imp.private / (paper or solution)
        body = question_only(read(source))
        imp.quiz_document(source, stem, title, activity, 'paper', body=body)
        answer = imp.private / solution if solution else None
        if answer:
            imp.quiz_document(answer, stem, title, activity, 'solution', note='Imported existing answers for revision. A selected option in a saved review can differ from Moodle’s correction; read the feedback as well.')
        else:
            # The saved HTML preserves the five submitted Python programs.
            from bs4 import BeautifulSoup
            source = imp.private / 'mine/008-weekly-programming-exercises-1-python-basics-answers-m-q928403.html'
            soup = BeautifulSoup(read(source), 'html.parser')
            body = ''
            for number, question in enumerate(soup.select('div.que'), 1):
                answer = question.select_one('textarea.coderunner-answer')
                if answer:
                    body += f'## Answer {number}\n\n```python\n{answer.get_text().strip()}\n```\n\n'
            imp.quiz_document(source, stem, title, activity, 'solution', body=body, note='Existing submitted code recovered from the saved private quiz review; it is not an examiner marking scheme.')
        activities.append((week, title, stem))
    # The sample CodeRunner review has two author solutions, but no cached
    # question wording. Preserve this distinction rather than invent a prompt.
    source = imp.private / '006-sample-coderunner-quiz-answers-m-q928405.md'
    stem = 'sample-coderunner-quiz'
    body = 'The saved review identifies two questions, but their question wording was not cached. [Open the original CodeRunner sample](https://moodle.midlands.tus.ie/mod/quiz/view.php?id=928405).'
    imp.quiz_document(source, stem, 'Sample CodeRunner quiz', 928405, 'paper', body=body)
    code = '## Answer 1\n\n```python\nprint("Hello World")\n```\n\n## Answer 2\n\n```python\n# Purpose of Program: Display a Greeting using a person\'s name\n# Student ID: A00123456\nname = input("Enter your name: ")\nprint(f"Hello {name}")\n```'
    imp.quiz_document(source, stem, 'Sample CodeRunner quiz', 928405, 'solution', body=code, note='Author solution code reformatted from the saved review. The original prompt is not in this cached copy.')
    activities.insert(1, (0, 'Sample CodeRunner quiz', stem))
    practice = [(1, 978993, '039-practice-exercises-1-python-basics-m-q978993.md'), (2, 979315, '040-practice-exercises-2-decision-making-m-q979315.md'), (3, 979317, '041-practice-exercises-3-loops-m-q979317.md'), (4, 979318, '042-practice-exercises-4-user-defined-functions-m-q979318.md')]
    for week, activity, filename in practice:
        source = imp.private / filename
        stem = f'practice-{week:02d}-moodle-entry'
        body = f'The local source contains the introduction only. The questions and solutions were not captured in this backup.\n\n[![moodle] Open the practice quiz](https://moodle.midlands.tus.ie/mod/quiz/view.php?id={activity})'
        target = imp.quiz_document(source, stem, f'Extra practice {week}', activity, 'paper', body=body)
        # No fake solution link for a source that has no saved answers.
        text = read(target).replace('[![md] Solution][s-link]', 'Not cached')
        text = re.sub(r'^\[s-link\]:.*\n?', '', text, flags=re.M)
        save(target, text)
        activities.append((week, f'Extra practice {week} · introduction only', stem))
    # Keep every existing private Python/notebook, including proof scripts and
    # matplotlib examples, under its own folder so local data paths survive.
    for source in imp.private.rglob('*'):
        if source.is_file() and source.suffix.lower() in ['.py', '.ipynb', '.csv', '.txt'] and 'data' not in source.relative_to(imp.private).parts:
            if source.name == 'md_table_unwrap.py':
                continue
            target = imp.ex / 'python' / source.relative_to(imp.private)
            imp.reserve(source, target)
    # Course data required by the imported CodeRunner questions is brought in
    # by the normal local-link walk, rather than copying the whole course.
    imp.flush()
    export_python_answers(imp)
    table = '| Week | Quiz / exercise | Questions | Solution |\n| --- | --- | --- | --- |\n'
    for week, title, stem in activities:
        p = f'markdown/{stem}-paper.md'
        s = f'markdown/{stem}-solution.md'
        answer = icon('md', s, 'Solution') if (imp.ex / s).exists() else 'Not cached'
        table += f'| {week or "Sample"} | {title} | {icon("md", p, "Questions")} | {answer} |\n'
    write_ex_readme(imp, '🐍 Applied Scripting Practice', table)


def export_python_answers(imp):
    for markdown in sorted((imp.ex / 'markdown').glob('*-solution.md')):
        text = read(markdown)
        downloads = []
        for number, block in enumerate(re.findall(r'```python[^\n]*\n(.*?)\n```', text, re.S), 1):
            target = imp.ex / 'python/answer-snippets' / f'{markdown.stem}-{number:02d}.py'
            code = f'# Extracted from {markdown.name}; see that file for question context.\n' + html.unescape(block).strip() + '\n'
            save(target, code)
            source = next((Path(imp.files / row['source_path']) for row in imp.rows if row['file'] == markdown.relative_to(imp.ex).as_posix() and row['source_repository'] == 'the-moodler/the-moodler-ts'), None)
            if source:
                imp.record(source, target, f'Python fenced block {number} extracted from {markdown.name}; no answer changes')
            try:
                ast.parse(code)
                status = 'Syntax OK'
            except SyntaxError as exc:
                status = f'Existing source syntax error: line {exc.lineno}, {exc.msg}'
            imp.code_checks.append((target, status))
            downloads.append((target, status))
        if downloads:
            section = '\n\n## Downloadable code\n\n| Python file | Check |\n| --- | --- |\n'
            for target, status in downloads:
                section += f'| {icon("py", relative(markdown, target), target.name)} | {status} |\n'
            save(markdown, format_markdown(text.rstrip() + section + '\n'))
    if imp.code_checks:
        report = '# Python snippet checks\n\nThese checks parse the imported code; they do not prove the answers correct or run interactive programs. Existing source errors are retained and labelled.\n\n| File | Result |\n| --- | --- |\n'
        for target, status in imp.code_checks:
            report += f'| [{target.name}]({relative(imp.ex / "python/CHECKS.md", target)}) | {status} |\n'
        save(imp.ex / 'python/CHECKS.md', format_markdown(report))


def java_import(imp):
    lab_index = imp.course / 'md/lab-solutions.md'
    source_text = read(lab_index)
    start = source_text.index('| Week')
    end = source_text.find('\n\n', start)
    lab_table = source_text[start:end]
    refs = re.findall(r'\]\(([^ )]+)(?: "[^"]*")?\)', lab_table)
    for url in refs:
        if ':' not in url and not url.startswith('#'):
            source = imp.resolve(lab_index, url)
            if source:
                imp.reserve(source)
    practice_ids = ['959521', '959524', '959526', '959594', '959596', '959598', '959600', '959602', '959604', '959606', '959608']
    for source in (imp.course / 'md').rglob('*.md'):
        if any(f'-m-{kind}{number}' in str(source) for number in practice_ids for kind in ['d', 'r', 'u']):
            imp.reserve(source)
    for source in (imp.course / 'original').rglob('*'):
        if source.is_file() and (source.suffix.lower() == '.java' or ('d959522' in source.name and source.suffix.lower() == '.txt')):
            imp.reserve(source)
    for source in (imp.course / 'md/solutions').rglob('*'):
        if source.is_file():
            imp.reserve(source, imp.ex / 'java/worked-answers' / source.relative_to(imp.course / 'md/solutions'))
    imp.flush()
    # Reuse the course's carefully matched lab/solution table, resolving the
    # crawler's renumbered filenames against the actual saved source files.
    labs = lab_table
    labs = imp.rewrite(labs, lab_index, imp.ex / 'README.md')
    def decorate(match):
        label, target = match.groups()
        ext = Path(urlsplit(target).path).suffix.lstrip('.')
        return icon(ext, target, label) if ext in ICON_NAMES else match.group(0)
    labs = re.sub(r'(?<!!)\[([^!\]\n][^\]\n]*)\]\(([^)]+)\)', decorate, labs)
    imp.flush()
    table = labs + '\n'
    mcqs = '\n## Java topic quizzes\n\n| Topic | Questions | Solution |\n| --- | --- | --- |\n'
    topics = [('Java basics', 'java-basic-questions', 'java-basic-solutions'), ('Data types', 'datatypes-q', 'datatypes-sol'), ('Operations and decisions', 'ops-decisions-questions', 'ops-decisions-sols'), ('Loops', 'loops-questions', 'loops-solutions'), ('Constructors and encapsulation', 'constructor-q', 'constructor-sol'), ('Inheritance', 'inheritance-q', 'inheritance-s'), ('Arrays', 'arrays-questions', 'arrays-solutions'), ('Exceptions', 'exceptions-q-and-ans', 'exceptions-q-and-ans')]
    for title, question, answer in topics:
        def find(prefix):
            return next((target for source, target in imp.mapping.items() if source.suffix == '.md' and re.sub(r'^\d+-', '', source.stem).startswith(prefix + '-m-')), None)
        q, a = find(question), find(answer)
        qlink = icon('md', relative(imp.ex / 'README.md', q), 'Questions') if q else 'Not cached'
        alink = icon('md', relative(imp.ex / 'README.md', a), 'Solution') if a else 'Not cached'
        if question == answer:
            qlink += ' (combined questions and answers)'
        mcqs += f'| {title} | {qlink} | {alink} |\n'
    write_ex_readme(imp, '☕ Java Labs and Practice', table, mcqs)


def write_ex_readme(imp, title, table, extra=''):
    nav = '[🏠 Revision home](../../README.md) · [📚 Module exams](../README.md)'
    text = f'# {title}\n\n{nav}\n\n'
    text += '[Questions and solutions](#questions-and-solutions) · [Markdown](markdown/README.md) · [PDF](pdf/README.md) · [PNG pages](png/README.md)'
    code = 'python' if 'applied' in imp.course.name else 'java'
    text += f' · [![{ "py" if code == "python" else "java" }] Source code]({code}/README.md) · [Source records](sources.csv)\n\n'
    text += '## Questions and solutions\n\n' + table + extra
    text += '\n## Source copies\n\nEvery imported document, code file and asset is recorded in [sources.csv](sources.csv), with its original repository path, Moodle URL, SHA-256 hash and any transformation. Source folders are read only.\n\n'
    if code == 'python':
        text += 'Quiz answers are existing private study copies or saved reviews. They are not new examiner marking schemes. A saved selected answer can be wrong: check Moodle’s feedback. The four extra practice entries and the sample CodeRunner prompt are explicitly labelled where only an introduction or answer was cached.\n\n[Python snippet checks](python/CHECKS.md) identify syntax errors already present in imported snippets; interactive scripts have not been run.\n\n'
    else:
        text += 'The Java practice questions and supplied answers come from the course files. Additional worked lab answers are labelled in their source documents. Java files keep their class names and package folders, with separate resource folders for different versions.\n\n'
    text += '\n---\n\n' + nav + '\n\n' + ICONS
    save(imp.ex / 'README.md', format_markdown(text))
    # Keep this index independently navigable. The module README generator
    # rebases its relative links into EX/ when embedding the same tables.
    save(imp.ex / 'index-table.md', format_markdown(table + extra + '\n' + ICONS))


def folder_readmes(imp):
    for name in ['markdown', 'pdf', 'png', 'python' if 'applied' in imp.course.name else 'java', 'data', 'original']:
        directory = imp.ex / name
        directory.mkdir(parents=True, exist_ok=True)
        index = directory / 'README.md'
        files = sorted(p for p in directory.rglob('*') if p.is_file() and p.name != 'README.md' and 'images' not in p.relative_to(directory).parts)
        text = f'# {name.upper() if name in ["pdf", "png"] else name.title()} files\n\n{imp.navigation(index)}\n\n'
        if files:
            text += '| File | Open |\n| --- | --- |\n'
            for file in files:
                ext = file.suffix.lstrip('.')
                ext = ext if ext in ICON_NAMES else 'txt'
                text += f'| {file.relative_to(directory).as_posix()} | {icon(ext, relative(index, file), "Open")} |\n'
        else:
            text += 'No source files of this type were present in the saved material. The questions and existing answers are available from the practice index.\n'
        text += '\n' + ICONS
        save(index, format_markdown(text))


def render_pdfs(imp):
    from pdf_pages_to_png import render_pdf, add_image_link
    count = 0
    for pdf in sorted((imp.ex / 'pdf').glob('*.pdf')):
        md = imp.ex / 'markdown' / f'{pdf.stem}.md'
        if not md.exists():
            source = imp.destinations.get(pdf)
            title = pdf.stem.replace('-m-', ' · ').replace('-', ' ').title()
            url = imp.url(source) if source else ''
            content = f'# {title}\n\n{imp.navigation(md)}\n\n| File | [![pdf] Original PDF][pdf-link] | [![moodle]][m-link] |\n| --- | --- | --- |\n\n{ICONS}\n[pdf-link]: <../pdf/{pdf.name}>\n[m-link]: <{url}>\n\n---\n\nText transcription was not present in the source backup. Read the original PDF or its complete page images.\n'
            save(md, format_markdown(content))
            if source:
                imp.record(source, md, 'Navigation stub for original PDF; transcription not cached')
        viewer = imp.ex / 'png' / f'{pdf.stem}.md'
        if not viewer.exists() and imp.render_cache:
            cached = imp.render_cache / imp.ex.relative_to(imp.root) / 'png'
            if (cached / viewer.name).exists():
                viewer.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(cached / viewer.name, viewer)
                shutil.copytree(cached / 'images' / pdf.stem, viewer.parent / 'images' / pdf.stem, dirs_exist_ok=True)
        if not viewer.exists():
            count += render_pdf(pdf, imp.root, 150)
        add_image_link(md, viewer)
        source = imp.destinations.get(pdf)
        if source:
            imp.record(source, viewer, 'PNG viewer rendered from original PDF at 150 DPI')
            for image in (imp.ex / 'png/images' / pdf.stem).glob('*.png'):
                imp.record(source, image, 'Complete PDF page rendered at 150 DPI; A4 canvas preserved')
        # Viewer headers are generated from the source metadata; add the
        # practice breadcrumbs separately so format and index navigation coexist.
        text = read(viewer)
        title_end = text.index('\n')
        nav = imp.navigation(viewer)
        if nav not in text:
            text = text[:title_end] + '\n\n' + nav + text[title_end:]
        save(viewer, text)
    return count


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument('--moodler-files', type=Path, required=True)
    parser.add_argument('--render-cache', type=Path, help='Reuse already rendered pages from an earlier import preview')
    args = parser.parse_args()
    for course, module, action in [
        ('applied-scripting-al-kcncm-9-1-37758--id-29561', 'applied-scripting', python_import),
        ('object-oriented-programming-i-al-kcncm-9-1-29468--id-29567', 'object-oriented-programming-i', java_import),
    ]:
        imp = Importer(args.root.resolve(), args.moodler_files.resolve(), course, module)
        imp.render_cache = args.render_cache.resolve() if args.render_cache else None
        action(imp)
        pages = render_pdfs(imp)
        folder_readmes(imp)
        imp.write_sources()
        missing = sorted(set((Path(a).name, b) for a, b in imp.not_found))
        if missing:
            report = '# References not present in the backup\n\nThese original references were not cached. Their links open the source Moodle activity instead of an absent local file.\n\n| Source file | Original reference |\n| --- | --- |\n'
            report += '\n'.join(f'| `{a}` | `{b}` |' for a, b in missing)
            save(imp.ex / 'UNCACHED.md', format_markdown(report + '\n'))
        print(f'{module}: {len(imp.rows)} source records; {pages} new page images; {len(missing)} uncached original references.', flush=True)


if __name__ == '__main__':
    main()

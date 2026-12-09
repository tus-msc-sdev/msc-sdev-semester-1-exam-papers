# 📝 Exam paper markdown rules

How every exam paper in this repo is turned into markdown, and how its solution file is set out. The goal is one shape for every paper, so a question and its answer always sit at the same heading level with the same number.

**Contents:** [Files](#-files) · [Headings](#-headings) · [What to drop](#-what-to-drop) · [Content](#-content) · [Solution files](#-solution-files) · [Workflow](#-workflow) · [More reading](#-more-reading)

> [!IMPORTANT]
> In the solution, every question heading is followed by a matching answer heading at the same level: `## Question 1` → `## Answer 1`, `### Question 1.a` → `### Answer 1.a`, `#### Question 1.a.1` → `#### Answer 1.a.1`. No Roman numerals anywhere in a heading.

## 📁 Files

Use `pdf/` for the originals, `markdown/` for text and solutions, and `png/` for full-page image viewers. Store the numbered images under `png/images/<pdf-name>/`. The converter also supports the existing Object Oriented Programming II PDFs stored directly in their module folder.

| File                 | Folder                   | Name                                      |
|----------------------|--------------------------|-------------------------------------------|
| The paper (PDF)      | `pdf/`                   | `<year>-<module>-<code>-paper.pdf`        |
| The paper (markdown) | `markdown/`              | `<year>-<module>-<code>-paper.md`         |
| The solution         | `markdown/`              | `<year>-<module>-<code>-solution.md`      |
| The image viewer     | `png/`                   | Same basename as the PDF, ending in `.md` |
| Whole-page images    | `png/images/<pdf-name>/` | `page-01.png`, `page-02.png`, and so on   |

- `<year>` is the academic year the paper prints, e.g. `2023-2024` for Winter Examinations 2023/2024.
- A paper that prints only a calendar year goes under the academic year the sitting falls in: Winter Examinations 2025 becomes `2025-2026`, and Spring Examinations 2019 (January) becomes `2018-2019`. The H1 keeps the year as printed.
- `<module>` is the module name in lower case with dashes, e.g. `object-oriented-programming-i`.
- `<code>` is the module code in lower case, e.g. `sftw09055` (not the paper's own number after it, such as -29468).
- Add the sitting after the year (`2024-2025-summer-…`) only when the same module has more than one sitting a year, and `repeat` for a repeat paper (`2024-2025-repeat-…`). If the paper prints its exact date, that can go in instead of the year.
- Example: `2023-2024-object-oriented-programming-i-sftw09055-paper.md`.
- One paper per file. Never merge two years into one file.

## 🔢 Headings

| On the paper                | In the paper and the solution                      | Added in the solution                                                          | Level |
|-----------------------------|----------------------------------------------------|--------------------------------------------------------------------------------|-------|
| Title                       | `# <CODE> <Module>: <Sitting> Examinations <Year>` | `# <CODE> <Module>: <Sitting> Examinations <Year>: Solution` (replaces the H1) | H1    |
| Notices from the front page | `## Exam Notices`, at the bottom                   | nothing                                                                        | H2    |
| QUESTION 1                  | `## Question 1 [25 Marks]`                         | `## Answer 1`                                                                  | H2    |
| Q 1(a)                      | `### Question 1.a [10 Marks]`                      | `### Answer 1.a`                                                               | H3    |
| Q 1(a)(i) or 1(a)1          | `#### Question 1.a.1 [4 Marks]`                    | `#### Answer 1.a.1`                                                            | H4    |
| MCQ 5 inside Question 1     | `### Question 1.5`                                 | `### Answer 1.5`                                                               | H3    |

- Roman numerals become Arabic numbers: (i) → 1, (ii) → 2, (iv) → 4.
- Part letters are lower case and joined with dots: `1.a`, never `1(a)`, `1A` or `1 a`.
- A question numbered on the paper (an MCQ, a numbered sub-question) keeps the paper's own number at the next level down: `1.5`.
- Only one H1 per file, and every heading is unique (that's why each repeats its full number).
- Marks go on the heading itself, in square brackets: `## Question 1 [25 Marks]`, `### Question 3.a [5 Marks]`. Answer headings carry no marks.
- MCQs inside a question carry no marks of their own unless the paper gives them.

## 🧹 What to drop

| From the OCR                                          | Do this                                   |
|-------------------------------------------------------|-------------------------------------------|
| `## Page N` blocks                                    | remove; the questions carry the structure |
| Page headers and footers (`Page 3 of 7`, module line) | remove                                    |
| `[End of Question N]`, `[END OF EXAM]`                | remove                                    |
| Bullet glyphs (Word's symbol-font bullets, `o`, `▪`)  | real nested markdown lists                |
| Bare `Q 1` labels under a question                    | remove                                    |
| "on the next page", "see page 7"                      | "below"                                   |
| Line breaks inside a sentence                         | join into one line                        |

## ✍️ Content

- **Header (top of the file):** under the H1, a Moodler-style link table, then its icon and link definitions, then `---`:

  ```markdown
  | File             | [![pdf] Exam paper][p-link] | [![png]][png-link] | [![moodle]][m-link] |
  |------------------|----------------------------|-------------------|--------------------|
  |                  | [![md] Solution][s-link]    |                   |                    |
  | **Modification** | Jul 10, 2024 - 12:17        |                   |                    |
  |                  |                            |                   |                    |
  ```

  - Use the edited `applied-scripting/markdown/2021-2022-applied-scripting-scrp09001-repeat-paper.md` and its `png/` counterpart as the templates. Keep the title, Created and Modification dates; put version links in the top File row. Keep existing solution or questions-only rows.
  - `p-link` (or `o-link`): the original PDF. `png-link`: the full-page viewer in `../png/`. `m-link`: the original Moodle resource or folder. For exam-site papers, retain their original `[![url] Exam papers site][e-link]` source link. A paper that isn't on the exam site (one the user uploaded, say) has no `e-link`; add a `**Source**` row naming the file it came from instead, and list the original file names in the module README. `s-link`: solution; `q-link`: questions only.
  - PNG viewer headers link to the text Markdown (`md-link`), original PDF (`pdf-link`) and the same source site, preserving the original date metadata. Viewer images are separated by a blank line, `---`, and a blank line.
  - Icons use `https://the-moodler.github.io/assets/v/latest/`: `file-icons/p/pdf-16.png`, `file-icons/p/png-16.png`, `file-icons/m/md-16.png`, and **`site-icons/moodle-16.png`** for Moodle. Use `link-icons/url-16.png` for an external site without a dedicated site icon.
  - Module README paper tables (`container-design-and-deployment/README.md` is the template) put an icon on every link: `[![md-exam] Paper]`, `[![md-solution] Solution]`, `[![pdf] PDF]` and `[![png] Pages]`, the last in its own Pages column linking the paper's `png/` viewer. The icon references sit at the bottom of the README. In every other README, a Markdown link to a `-paper.md` file uses `md-exam` and one to a `-solution.md` file uses `md-solution`; other Markdown links keep `md`.
  - **Icons still to make:** `md-exam` (a Markdown exam paper) and `md-solution` (a Markdown solution) don't exist in the Moodler icon pack yet, so both point at `file-icons/m/md-16.png` for now. Once they're published, change only the two reference lines in each README.
  - Run `python tools/pdf_pages_to_png.py --navigation-only` to refresh links and align every Markdown table using the existing Moodler formatter; `python tools/refresh_exam_markdown.py --check` checks that another run would leave files unchanged.
- **Front page:** only `**Time Allowed:**` and `**Instructions:**` go under the header. Drop the university, sitting, module, programmes, year of study and examiners. Move the standard notices ("MAKE SURE YOU HAVE RECEIVED...", calculators, extra questions, requirements) to `## Exam Notices` at the bottom. Drop "There are no additional requirements for this paper."
- **Code goes in backticks, never italics:** Java keywords (`abstract`, `private`, `static`, `true`), class, interface and method names (`MatchStickImpl`, `main()`), enum constants (`VENUS`, `MANSION`), packages (`java.lang`), and string values the question gives (`"Des Gibson"`, `"4MB"`). Use the class's real name from the UML even when the marking scheme misspells it (`QualityJournalism`, not *QualityJorrnalism*).
- **Text is the paper's:** copy the wording exactly, apart from the backticks.
- **Lists:** "Extra instructions" become nested lists; numbered steps stay numbered (Arabic).
- **Sample output:** a `text` code block, spacing as printed.
- **Code shown as a picture:** transcribe it into a `java` (or the right language) code block. If the question refers to line numbers, say which line the listing starts at, or keep the numbers when they're part of the question.
- **UML diagrams:** a `mermaid` `classDiagram`, with the package named above it. What Mermaid can't draw goes in a short "Notes on the diagram" list under it: class visibility (`+`, `~`, `-`), nested (inner) classes, static members, and the diagram's own notes, quoted.
- **Marking schemes:** a table with `Part` and `Marks`, the marks column right-aligned (`|:---|---:|`).
  - A part that stands alone, or that's a total for the rows under it, is **bold** in both columns.
  - The rows that make up a total are *italic* in both columns, straight under it.
  - "X and Y interfaces [2 marks = 1 mark each]" becomes two rows, one per interface, 1 mark each.

  ```markdown
  | Part                       | Marks |
  |:---------------------------|------:|
  | **`MatchStick` interface** | **1** |
  | **`BoxOfMatches` class**   | **8** |
  | *`MatchStickImpl` class*   | *6*   |
  | *`buyBox()` method*        | *2*   |
  ```
- **MCQs:** the question text, any code, then `*Please select N option(s)*`, then the options as a list lettered `(a)`, `(b)`, `(c)`… from the top. Code options go in backticks.

## 🧾 Solution files

- The solution starts as a complete copy of the paper's markdown, renamed `-paper` → `-solution`.
- H1 is the paper's title with `: Solution` on the end.
- Under the header's `---`, a note that these are study answers, not the examiner's:

  ```markdown
  > [!NOTE]
  > Study answers written for revision, not official solutions from the examiners.
  ```

- Each question keeps its heading and text, and its answer goes straight under it at the same level: `### Question 1.a` is followed by `### Answer 1.a`. A question with no parts gets `## Answer 1` after its text.
- MCQ answers give the letter(s) first, then the reason: `**(c)** It must have exactly one abstract method...`.
- Answers follow the same backtick rule as the paper: no code in italics.
- Code answers go in fenced blocks with a language tag.

## 🔁 Workflow

1. Put the PDF in `pdf/` under its new name, then convert it with the OCR tool (text layer where there is one, RapidOCR for picture-only pages):

   ```powershell
   & C:\Users\user\GitHub\the-moodler\the-moodler-ts\server\.venv-ocr\Scripts\python.exe C:\Users\user\GitHub\the-moodler\the-moodler-ts\server\ocr\ocr_pdf.py pdf\<name>-paper.pdf markdown\<name>-paper.md <scratch image folder>
   ```

2. Commit the raw OCR markdown on its own, so the clean-up shows as a diff.
3. Review the markdown against the PDF page by page and rewrite it to these rules. Pictures (UML, code, MCQ boxes) have no text layer, so they're transcribed by hand.
4. Mark reviews the diff before the clean-up is committed.
5. Copy the finished paper to `-solution.md`, commit the copy, then write the answers into it.

> [!TIP]
> The three Object Oriented Programming I papers (SFTW09055, 2023/24 to 2025/26, in `markdown/`) are the worked examples of every rule here.

## 📚 More reading

| Doc                                                                                     | What's in it                                                     |
|-----------------------------------------------------------------------------------------|------------------------------------------------------------------|
| [_index/index.md](_index/index.md)                                                      | Every folder on the exam papers site, with file counts and sizes |
| [The Moodler's exam-papers README](../the-moodler/the-moodler-ts/exam-papers/README.md) | The extension and server that download the papers here           |

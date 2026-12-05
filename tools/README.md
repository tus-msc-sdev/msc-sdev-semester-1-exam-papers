# Exam PDF images and Markdown maintenance

`pdf_pages_to_png.py` renders every complete PDF page and connects the PDF, text Markdown and PNG viewer. The File tables follow the edited 2021/22 Applied Scripting repeat paper and its PNG viewer. Text headers put PDF, PNG and source-site links in the File row. PNG viewers put Markdown, PDF and source-site links there and retain the original date metadata.

Install the packages in `requirements-png.txt`, then render from the repository root:

```powershell
cd C:\Users\user\GitHub\exam-papers-2026
Get-Location
python tools/pdf_pages_to_png.py
# all done
```

Each viewer is `png/<pdf-name>.md`, with numbered images in `png/images/<pdf-name>/page-01.png`, `page-02.png`, and so on. There is a horizontal rule between page images. The default resolution is 150 DPI: portrait A4 uses 1240 × 1754 pixels; landscape uses 1754 × 1240. Other paper sizes retain their dimensions at the requested resolution. Use `--dpi 200` for higher resolution or `--root PATH` for another repository.

PDFs in a module's `pdf/` or `pdfs/` folder and PDFs directly under a module are included. When text Markdown is absent, a navigation page is created and explicitly marks the transcription as pending.

To refresh navigation and prettify tables without regenerating the images:

```powershell
cd C:\Users\user\GitHub\exam-papers-2026
Get-Location
python tools/pdf_pages_to_png.py --navigation-only
python tools/refresh_exam_markdown.py --check
# all done
```

`refresh_exam_markdown.py --check` reports pending changes without writing and returns a nonzero exit code if anything needs updating. The refresh is repeatable and preserves date metadata, existing solution links, table alignment and fenced code. Moodle uses `site-icons/moodle-16.png`; PNG, PDF and Markdown use the corresponding Moodler file icons.

`md_table_unwrap.py` is copied unchanged from the Moodler's `tools/quiz-to-markdown/md_table_unwrap.py`. The refresh imports its table parser and alignment functions, configured to keep `<br>` inside its original cell. The standalone formatter still has its original behaviour of turning `<br>` into additional rows.

`repair_exam_archive.py --course PATH` applies the Applied Scripting import repairs: it maps old filenames through `sources.csv`, copies the current exam appendix and its referenced assets, transcribes the four specified documentation/table images in both papers and solutions, then refreshes navigation. `PATH` is the Moodler Applied Scripting course folder. The source course and Claude worktree are read only. The ISSN image is removed because its table and correction note already exist beneath it; the original image assets are retained.


## Practice imports and navigation

Install `requirements-practice.txt` as well as `requirements-png.txt` for the practice importer and link checker.

`import_practice.py --moodler-files PATH` imports the saved Applied Scripting private questions, reviews, Python scripts and notebooks, plus the OOP I course labs, Java source and topic MCQs. `PATH` is the Moodler `server/data/user-1/srv-1/files` directory. Each module has a separate `EX/` tree with `markdown/`, `pdf/`, `png/`, source code and `sources.csv`. Every imported content file records the original path, source URL, original hash, transformation and resulting hash. Grades, crawl logs, account pages and recordings are excluded.

The importer keeps original question wording, copies existing solutions, extracts Python fenced code into downloadable snippets, and explicitly labels source gaps and existing code syntax errors. It does not invent missing quiz questions or answers. Original PDFs get complete page images at 150 DPI. Existing PDFs and notebooks are copied rather than reconstructed.

`build_revision_readmes.py` rebuilds the root and two module indexes from the files present, including the EX question/solution tables. It leaves OOP II outside this navigation.

`check_revision_links.py` parses the Markdown and checks local destinations, Moodler icon definitions and hashes in both practice source manifests. It does not contact Moodle or execute imported programs.

```powershell
cd C:\Users\user\GitHub\exam-papers-2026
Get-Location
python tools/build_revision_readmes.py
python tools/check_revision_links.py
# all done
```

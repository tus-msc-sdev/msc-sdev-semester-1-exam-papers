"""Index relevant university exam listings without treating titles as verified papers."""
from collections import defaultdict
import csv
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import re
from urllib.parse import unquote

from refresh_exam_markdown import ASSETS, format_markdown, save

ROOT = Path(__file__).resolve().parents[1]
SITE = 'https://exat-tus-ie.ezproxy.tus.ie'


def main():
    source = ROOT / '_index/site-index.json'
    data = json.loads(source.read_text(encoding='utf-8-sig'))
    results = []
    for entry in data['files']:
        path = unquote(entry['path'])
        name = path.rsplit('/', 1)[-1]
        if not re.search(r'applied scripting|\bscripting\b|\bjava\b|object[ -]+oriented prog', name, re.I):
            continue
        if re.search(r'programming (?:ii|2)\b|SFTW09057', name, re.I):
            continue
        group = 'Applied Scripting' if 'applied scripting' in name.lower() else 'Related scripting' if 'scripting' in name.lower() else 'Java and OOP I'
        years = re.findall(r'20\d{2}[-/]20\d{2}|20\d{2}-\d{2}|20\d{2}', path)
        year = years[-1] if years else 'Not stated in listing'
        results.append({
            'topic': group, 'year_from_listing': year, 'title': name,
            'course_and_sitting': path.rsplit('/', 1)[0].removeprefix('/exam_papers/Exam Papers/'),
            'source_url': SITE + entry['path'], 'listed_modified': entry.get('modified', ''),
            'examiner_status': 'Not verified from this PDF',
            'download_status': 'Candidate listing; no new local PDF verified',
        })
    destination = ROOT / 'exam-search'
    destination.mkdir(exist_ok=True)
    fields = list(results[0])
    with (destination / 'candidates.csv').open('w', encoding='utf-8', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(sorted(results, key=lambda row: (row['topic'], row['year_from_listing'], row['source_url'])))
    provenance = {
        'source_file': '_index/site-index.json',
        'source_sha256': hashlib.sha256(source.read_bytes()).hexdigest(),
        'archive_url': SITE,
        'index_finished_utc': datetime.fromtimestamp(data['finished'] / 1000, timezone.utc).isoformat(),
        'live_search_date': '2026-12-05',
        'live_query': 'Applied Scripting', 'live_result_count': 12,
        'exclusions': ['Object Oriented Programming II / SFTW09057'],
        'verification': 'Browser search completed through existing student SSO. Browser download/export failed. Public direct file request returned HTTP 403. No new examiner match claimed.',
    }
    save(destination / 'sources.json', json.dumps(provenance, indent=2) + '\n')
    text = '# 🔎 Additional Exam Paper Search\n\n[🏠 Revision home](README.md) · [🐍 Applied Scripting](applied-scripting/README.md) · [☕ OOP I](object-oriented-programming-i/README.md)\n\n'
    text += '## What was checked\n\nThe [TUS Midlands exam archive](https://exat-tus-ie.ezproxy.tus.ie/) was opened through the existing student sign-in on 5 December 2026. Its live **Applied Scripting** search returned **12 listings**. One additional module is **SCRP09004-33254 — Applied Scripting Languages 2**, listed for the 2021/22 augmented and virtual reality programmes. The two programme listings may be the same paper; the PDF content has not been compared.\n\n'
    text += 'The saved archive index was also filtered for Applied Scripting, other scripting, Java and object-oriented programming. The tables below group repeated title/year listings. [The complete candidate CSV](exam-search/candidates.csv) retains every matching course path and source URL; [the source record](exam-search/sources.json) identifies the index snapshot.\n\n'
    text += '## Lecturer checks and download status\n\nThe existing 2025/26 papers name **Cormac Mac Giolla Éain** for Applied Scripting and **Dr. Seán Kennedy / Mr. John Barrett** for OOP I. These are names to check on the first pages of additional papers. A matching topic or course title alone does not establish that it is by the same lecturer.\n\n'
    text += 'The browser could display the additional scripting PDF URL, but both browser download/export attempts failed. A separate public file request returned **HTTP 403**. Therefore the additional candidates have **not** been imported as verified papers, and their examiners have **not** been confirmed. The existing exam and practice indexes remain the verified local material.\n\n'
    text += 'To complete the lecturer check, save candidate PDFs from the signed-in archive, read their examiner blocks, and compare SHA-256 hashes against existing PDFs before adding another copy.\n\n'
    for group in ['Applied Scripting', 'Related scripting', 'Java and OOP I']:
        grouped = defaultdict(list)
        for row in results:
            if row['topic'] == group:
                grouped[(row['year_from_listing'], row['title'])].append(row)
        text += f'## {group}\n\n| Year in listing | Paper title | Listings | Open candidate |\n| --- | --- | --- | --- |\n'
        for (year, title), rows in sorted(grouped.items(), reverse=True):
            text += f'| {year} | {title.removesuffix(".pdf")} | {len(rows)} | [![pdf] Archive PDF]({rows[0]["source_url"]}) |\n'
        text += '\n'
    text += f'---\n\n[🏠 Revision home](README.md) · [![csv] Complete source list](exam-search/candidates.csv)\n\n[pdf]: {ASSETS}/file-icons/p/pdf-16.png\n[csv]: {ASSETS}/file-icons/c/csv-16.png\n'
    save(ROOT / 'MORE-EXAM-PAPERS.md', format_markdown(text))
    print(f'Recorded {len(results)} candidate listings with source URLs and verification status.')


if __name__ == '__main__':
    main()

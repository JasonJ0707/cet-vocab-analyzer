---
name: cet-vocab-analyzer
description: Analyze PEP (人教版) textbook vocabulary against CET/Gaokao exam questions — extract matching sentences with year/paper labels, identify derivatives, and generate Obsidian-ready teaching docs + HTML lesson plans.
runAs: subagent
allowed-tools: read_file, search_content, run_command, write_file, list_directory, glob, get_file_info, search_files, edit_file, multi_edit, ask_choice
---
# CET Vocabulary Analyzer

Analyze PEP (人教版) high school English textbook vocabulary against Gaokao (CET) exam question banks. For each textbook word, find every real exam sentence where it appears, identify all derivative/variant forms tested, and generate structured output for classroom use.

## When to Use

- User wants to cross-reference textbook vocabulary with exam questions
- User asks "这个单元的单词在高考题里怎么考的"
- Building vocabulary review materials from real exam data
- Generating classroom-ready HTML lesson plans from vocabulary-exam matches

## Input Requirements

Before starting, ask the user or check the workspace for:

1. **Textbook vocabulary file** — A markdown file containing PEP word lists in table format (see Format below). Typically named `人教版单词.md`.
2. **Exam question files** — A directory of markdown files containing Gaokao exam questions (十年真题分类汇编). Files should be named in English (e.g., `reading-comprehension.md`, `cloze-test.md`).
3. **Target scope** — Which book number (1-7) and which units to analyze. Book mapping:
   - Book 1-3 = 必修一至三
   - Book 4-7 = 选择性必修一至四 (选必一至四)
4. **Output directory** — Where to write results.

### Textbook Vocabulary File Format

The file must contain tables like:
```
## 选择性必修三
### Unit 1
| 序号 | 英文 | 中文 | 音标 |
| --- | --- | --- | --- |
| 1 | precise | a.准确的;精确的 | /prɪˈsaɪs/ |
```

## Workflow

### Phase 1: Extract Word Lists

1. Read the textbook vocabulary file and locate the target book + units.
2. Parse the table rows. Extract the English word and Chinese meaning for each entry.
3. Build a list of base words for regex matching.

### Phase 2: Cross-Match with Exam Files

1. For each exam file in the CET directory, scan line by line.
2. Use a regex pattern that matches any word starting with a textbook base word followed by zero or more letters: `\b(base1|base2|...)\w*`
3. For each match, record: the matched form, the full sentence (trimmed to 400 chars), the file name, and line number.
4. **Extract year/paper labels**: Pre-scan each file to map line numbers to year+paper labels. Supported patterns:
   - `【2025全国一卷】` (bracket style)
   - `（2025年全国一卷）` (parenthesis style)
   - `# 2026年...（全国一卷）` (heading style)
   - `## 2025年新高考Ⅰ卷` (section header)
5. Normalize labels to standard format: `2025全国一卷`, `2024新课标Ⅰ卷`, etc.

### Phase 3: Deduplicate & Sort

1. Deduplicate by sentence similarity (first 120 chars).
2. Group results by base word.
3. Count variant forms per word (e.g., absorb → absorbed×6, absorbing×3, absorb×4).

### Phase 4: Generate Output Files

Generate these files in sequence:

#### A. `vocab_with_years.txt` — Full Sentence Database
A line-by-line reference with every exam sentence, its year label, and file source. Format:
```
### [absorb]  (15 处)  变式：`Absorb`×1、`absorbed`×6、`absorbing`×3

1. In line with longstanding initiatives...trees absorb a surprising amount of airborne carbon...
   — 2026全国一卷  |  reading-comprehension:161
```

#### B. Obsidian Knowledge Doc — `book{N}-unit{A}&{B}-CET.md`
Place in `CET/textbookWords-CET/`. Frontmatter with tags, then:
- Statistics table (hit rate, total occurrences)
- Per-word sections (max 8 sentences each)
- Derivative analysis TOP 15 table
- Summary statistics

#### C. HTML Lesson Plan — `book{N}-unit{A}&{B}-lesson.html`
Classroom-ready HTML with three-stage interactive cards for the top 8-10 words:
- **Stage 1**: Derivative challenge — show base word, students call out variants, click to reveal Chinese meanings
- **Stage 2**: Cloze fill-in — real exam sentences with blanks, click to reveal answers
- **Stage 3**: Year timeline — word appearances across different exam years
- Fullscreen button, reset/reveal-all controls
- Collapsible summary table of ALL textbook words with exam data
- Smart-board compatible: click-driven (no hover), large fonts (22-38px), high contrast

Smart board design rules (ALWAYS apply to HTML output):
- All interactions are click-driven — never rely on `:hover` for critical content
- Bubble popups flip direction when near viewport top (bubble-below class)
- Bubbles auto-dismiss after 3 seconds; only one bubble visible at a time
- Knowledge highlight blocks use blue theme: background `#D6EAF8`, left border `4px solid #2980B9`
- Vocabulary annotation chips use gold theme: background `#FFF3B0`, left border `4px solid #E6A817`
- Base font ≥22px, card headers ≥38px, table text ≥20px
- All variant/derivative text must be black+bold (not gray)

### Phase 5: Cleanup

Remove intermediate scripts. Keep only the three output files and the skill files.

## Key Implementation Details

### Year Label Extraction Regex

```
Pattern 1 (bracket): 【(\d{4})\s*年?\s*(.{1,30}?[卷ⅠIⅡVⅢ]+)[^】]*】
Pattern 2 (parenthesis): [（(](\d{4})年\s*(.{1,20}?[卷ⅠIⅡVⅢ]+)[^）)]*[）)]
Pattern 3 (heading with parens): ^#\s+(\d{4})年.*?（(.+?卷)）
Pattern 4 (heading): ^#{1,4}\s+(\d{4})年(.+?[卷ⅠIⅡVⅢ]+)
```

Propagate labels downward: each line inherits the most recent label above it.

### Label Normalization Rules

```python
label = re.sub(r'新高考全国', '新高考', label)
label = re.sub(r'新高考1', '新高考Ⅰ', label)
label = re.sub(r'新高考2', '新高考Ⅱ', label)
label = re.sub(r'Ⅰ{2,}', 'Ⅰ', label)  # fix doubled roman numerals
label = re.sub(r'I{3}', 'Ⅲ', label)
if not label.endswith('卷'): label += '卷'
```

### Sentence Cleaning
Remove markdown formatting (`**`, `__`), horizontal rules (`───`), leading list markers.

## Filter Rules

Exclude from exam file scanning:
- `人教版单词.md` (the textbook file itself)
- Any `*.ps1`, `*.py` scripts
- `analysis-workflow-skill.md`
- `*analysis*.md` (analysis summaries, to avoid double-counting)
- Files without `.md` extension

Exclude from sentence output:
- Lines that are purely parser explanations (match `【解析】` or `考查.*辨析`)
- Lines starting with `重难点词`
- Lines shorter than 8 characters

## Output File Naming Convention

```
CET/textbookWords-CET/
  book6-unit1&2-CET.md          # Obsidian knowledge doc
  book6-unit1&2-CET-sentences.md # (optional) full sentence dump
  ../book6-unit1&2-lesson.html   # HTML lesson plan
```

## Notes

- The word matching regex uses `\b(base)\w*` to catch all inflected forms (decline → declined, declines, declining)
- Common false positives occur with short words (e.g., `nut` matches `nutrition`, `arch` matches `architect`). These are features, not bugs — they reveal real exam derivatives.
- The HTML lesson plan only covers the top 8-10 words (those with ≥2 clean sentences in the exam corpus). The summary table covers ALL matched words.
- For the HTML, embed word data directly in JavaScript `const` arrays rather than loading from external files (works offline on USB drives).

#!/usr/bin/env python3
"""
CET Vocabulary Analyzer — Companion Script
==========================================
Cross-references PEP textbook vocabulary against Gaokao exam question banks.

USAGE:
    python cet_vocab_analyzer.py \\
        --textbook "人教版单词.md" \\
        --exam-dir "./CET/" \\
        --book 6 \\
        --units "1,2" \\
        --output "./output/"

The script is designed to be called by the cet-vocab-analyzer skill agent,
but can also be run standalone for batch processing.

PREREQUISITES:
    - Python 3.7+
    - 人教版单词.md (textbook vocabulary file)
    - CET exam files in markdown format (English-named)
"""

import os, re, sys, json, argparse
from collections import defaultdict

# ═══════════════════════════════════════════════════════════════
# TEXTBOOK WORD EXTRACTION
# ═══════════════════════════════════════════════════════════════

def parse_textbook(filepath, book_num, unit_nums):
    """
    Parse PEP textbook markdown and extract word lists for given book+units.
    
    Book mapping:
        1-3 = 必修一至三
        4-7 = 选择性必修一至四

    Returns: dict {unit_label: [word1, word2, ...]}
    """
    book_names = {
        1: '必修一', 2: '必修二', 3: '必修三',
        4: '选择性必修一', 5: '选择性必修二',
        6: '选择性必修三', 7: '选择性必修四',
    }
    book_name = book_names.get(book_num)
    if not book_name:
        raise ValueError(f"Unknown book number: {book_num}. Must be 1-7.")

    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # Find the book section
    pattern = re.compile(r'## ' + re.escape(book_name) + r'\n\n.*?(?=\n## |\Z)', re.DOTALL)
    m = pattern.search(content)
    if not m:
        raise ValueError(f"Book section '{book_name}' not found in {filepath}")
    
    book_section = m.group(0)
    unit_words = {}

    for unit_num in unit_nums:
        unit_pattern = re.compile(rf'### Unit {unit_num}\n\n.*?\n((?:.*?\n)+?)(?=###|$)', re.DOTALL)
        um = unit_pattern.search(book_section)
        if not um:
            print(f"  ⚠ Unit {unit_num} not found, skipping...")
            continue

        table = um.group(1)
        words = []
        for row in re.finditer(r'\|\s*\d+\s*\|\s*([\w\s\-\']+?)\s*\|\s*(.+?)\s*\|', table):
            word = row.group(1).strip().lower()
            cn = row.group(2).strip()
            # Skip proper names, phrases with spaces (handle later)
            if ' ' in word or len(word) < 2:
                continue
            words.append(word)

        unit_words[f'Unit {unit_num}'] = words
        print(f"  ✓ Unit {unit_num}: {len(words)} words extracted")

    return unit_words


# ═══════════════════════════════════════════════════════════════
# YEAR LABEL EXTRACTION
# ═══════════════════════════════════════════════════════════════

def build_line_labels(filepath):
    """Pre-scan file: assign year+paper label to every line."""
    labels = {}
    
    with open(filepath, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    
    for i, line in enumerate(lines):
        ln = i + 1
        
        # 【2025全国一卷】 or 【2019年全国卷III】
        m = re.search(r'【(\d{4})\s*年?\s*(.{1,30}?[卷ⅠIⅡVⅢ]+)[^】]*】', line)
        if m:
            labels[ln] = m.group(1) + m.group(2).strip()
            continue
        
        # （2025年全国一卷）
        m = re.search(r'[（(](\d{4})年\s*(.{1,20}?[卷ⅠIⅡVⅢ]+)[^）)]*[）)]', line)
        if m:
            labels[ln] = m.group(1) + m.group(2).strip()
            continue
        
        # # 2026年...（全国一卷）英语
        m = re.search(r'^#\s+(\d{4})年.*?（(.+?卷)）', line)
        if m:
            labels[ln] = m.group(1) + m.group(2)
            continue
        
        # ## 2025年新高考Ⅰ卷
        m = re.search(r'^#{1,4}\s+(\d{4})年(.+?[卷ⅠIⅡVⅢ]+)', line)
        if m:
            labels[ln] = m.group(1) + m.group(2).strip()
            continue

    # Propagate downward
    last_label = None
    for i in range(1, len(lines)+1):
        if i in labels:
            last_label = labels[i]
        elif last_label:
            labels[i] = last_label
    
    return labels


def normalize_label(label):
    """Normalize to standard format: 2025全国一卷, 2024新课标Ⅰ卷, etc."""
    label = label.strip()
    label = re.sub(r'[（()）]', '', label)
    label = re.sub(r'\s+', '', label)
    label = re.sub(r'[▪·•]', '', label)
    label = re.sub(r'新高考全国', '新高考', label)
    label = re.sub(r'新高考1', '新高考Ⅰ', label)
    label = re.sub(r'新高考2', '新高考Ⅱ', label)
    label = re.sub(r'I&II', 'Ⅰ&Ⅱ', label)
    label = re.sub(r'Ⅰ{2,}', 'Ⅰ', label)
    label = re.sub(r'Ⅱ{2,}', 'Ⅱ', label)
    label = re.sub(r'Ⅲ{2,}', 'Ⅲ', label)
    label = re.sub(r'I{3}', 'Ⅲ', label)
    label = re.sub(r'I{2}(?!I)', 'Ⅱ', label)
    if not label.endswith('卷'):
        if re.search(r'[卷ⅠIⅡVⅢ甲乙]', label):
            label += '卷'
    return label


# ═══════════════════════════════════════════════════════════════
# CROSS-MATCHING ENGINE
# ═══════════════════════════════════════════════════════════════

def clean_text(s):
    """Remove markdown artifacts from sentence text."""
    s = re.sub(r'[*_]{2,}', '', s)
    s = re.sub(r'[─━═]+', '', s)
    s = re.sub(r'^[\s\|\[\]\-]+', '', s)
    return s.strip()


def analyze(all_words, exam_dirs, exclude_files=None):
    """
    Scan exam files for occurrences of textbook words.
    
    Args:
        all_words: list of base words to search for
        exam_dirs: list of directory paths containing exam markdown files
        exclude_files: set of filenames to skip
    
    Returns: dict {base_word: [{file, line, form, text, year}, ...]}
    """
    if exclude_files is None:
        exclude_files = set()
    
    escaped = '|'.join(re.escape(w) for w in all_words)
    word_pattern = re.compile(r'\b(' + escaped + r')\w*', re.IGNORECASE)
    results = defaultdict(list)

    for target_dir in exam_dirs:
        if not os.path.isdir(target_dir):
            continue
        for fname in os.listdir(target_dir):
            if fname in exclude_files:
                continue
            fpath = os.path.join(target_dir, fname)
            if not os.path.isfile(fpath) or not fname.endswith('.md'):
                continue

            labels = build_line_labels(fpath)
            
            with open(fpath, 'r', encoding='utf-8') as f:
                for i, line in enumerate(f, 1):
                    line_text = line.strip()
                    if not line_text:
                        continue
                    for m in word_pattern.finditer(line_text):
                        fw = m.group(0).lower()
                        base = None
                        for w in all_words:
                            if fw.startswith(w.lower()):
                                base = w
                                break
                        if base:
                            sentence = clean_text(line_text[:400])
                            if len(sentence) < 8:
                                continue
                            raw = labels.get(i, '')
                            if raw and re.match(r'^\d{4}', raw):
                                year_label = normalize_label(raw)
                            else:
                                year_label = '未知'
                            results[base].append({
                                'file': fname.replace('.md', ''),
                                'line': i,
                                'form': m.group(0),
                                'text': sentence,
                                'year': year_label
                            })

    # Deduplicate
    for base in results:
        seen = set()
        unique = []
        for r in results[base]:
            key = r['text'][:120]
            if key not in seen:
                seen.add(key)
                unique.append(r)
        results[base] = unique

    return results


# ═══════════════════════════════════════════════════════════════
# OUTPUT GENERATORS
# ═══════════════════════════════════════════════════════════════

def write_sentence_database(results, unit_words, outpath):
    """Write the full sentence database (vocab_with_years.txt)."""
    with open(outpath, 'w', encoding='utf-8') as out:
        out.write('# 教材词汇 → 高考题原句对照（含年份卷别）\n\n')
        hit_count = sum(1 for w in results if results[w])
        out.write(f'> 命中单词数：{hit_count} 个\n\n')

        for unit_label, words in unit_words.items():
            out.write(f'\n{"="*80}\n')
            out.write(f'## {unit_label}\n')
            out.write(f'{"="*80}\n\n')

            for w in words:
                if w not in results or not results[w]:
                    continue
                entries = results[w]
                forms = defaultdict(int)
                for e in entries:
                    forms[e['form']] += 1
                forms_str = '、'.join(f'`{k}`×{v}' for k, v in sorted(forms.items()))

                out.write(f'### [{w}]  ({len(entries)} 处)  变式：{forms_str}\n\n')
                for j, e in enumerate(entries, 1):
                    out.write(f'{j}. {e["text"]}\n')
                    out.write(f'   — {e["year"]}  |  {e["file"]}:{e["line"]}\n\n')
                out.write('---\n\n')

    print(f"  ✓ Sentence database → {outpath}")


def write_stats(results, unit_words):
    """Print statistics summary."""
    total_hits = sum(len(results[w]) for w in results)
    words_hit = sum(1 for w in results if results[w])
    total_words = sum(len(words) for words in unit_words.values())
    
    labels_found = set()
    for base in results:
        for e in results[base]:
            if e['year'] != '未知':
                labels_found.add(e['year'])
    
    print(f"\n  📊 Statistics:")
    print(f"     Total textbook words: {total_words}")
    print(f"     Words found in exams: {words_hit} ({words_hit/total_words*100:.0f}%)")
    print(f"     Total sentence matches: {total_hits}")
    print(f"     Unique year/paper labels: {len(labels_found)}")
    
    return {
        'total_words': total_words,
        'words_hit': words_hit,
        'total_hits': total_hits,
        'hit_rate': f'{words_hit/total_words*100:.0f}%',
        'unique_labels': len(labels_found),
    }


# ═══════════════════════════════════════════════════════════════
# MAIN
# ═══════════════════════════════════════════════════════════════

def main():
    parser = argparse.ArgumentParser(
        description='CET Vocabulary Analyzer — Cross-reference textbook words with exam questions'
    )
    parser.add_argument('--textbook', required=True, help='Path to 人教版单词.md')
    parser.add_argument('--exam-dir', required=True, nargs='+', help='Directories with CET exam files')
    parser.add_argument('--book', type=int, required=True, help='Book number (1-7)')
    parser.add_argument('--units', required=True, help='Comma-separated unit numbers, e.g. "1,2"')
    parser.add_argument('--output', default='./output/', help='Output directory (default: ./output/)')
    parser.add_argument('--no-html', action='store_true', help='Skip HTML lesson plan generation')
    args = parser.parse_args()

    unit_nums = [int(u.strip()) for u in args.units.split(',')]
    os.makedirs(args.output, exist_ok=True)

    print(f'📘 CET Vocabulary Analyzer')
    print(f'   Book: {args.book} | Units: {args.units}')
    print(f'   Textbook: {args.textbook}')
    print(f'   Exam dirs: {args.exam_dir}')
    print()

    # Phase 1: Extract word lists
    print('Phase 1: Extracting word lists...')
    unit_words = parse_textbook(args.textbook, args.book, unit_nums)
    all_words = []
    for words in unit_words.values():
        all_words.extend(words)
    print(f'  Total words: {len(all_words)}')

    # Phase 2 & 3: Cross-match
    print('\nPhase 2-3: Cross-matching with exam files...')
    exclude = {'人教版单词.md', 'analysis-workflow-skill.md'}
    results = analyze(all_words, args.exam_dir, exclude_files=exclude)

    # Phase 4: Output
    print('\nPhase 4: Generating output...')
    sentence_path = os.path.join(args.output, 'vocab_with_years.txt')
    write_sentence_database(results, unit_words, sentence_path)
    stats = write_stats(results, unit_words)

    # Write summary JSON
    stats_path = os.path.join(args.output, 'analysis_stats.json')
    with open(stats_path, 'w', encoding='utf-8') as f:
        json.dump(stats, f, ensure_ascii=False, indent=2)
    print(f'  ✓ Statistics → {stats_path}')

    print(f'\n✅ Done! Output in {args.output}')


if __name__ == '__main__':
    main()

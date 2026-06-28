# CET Vocabulary Analyzer — Reasonix Skill

> 将人教版高中英语教材单词与高考真题自动关联，提取原句、分析派生变式、生成课堂教案。

## 安装

```bash
# 复制到 Reasonix 技能目录（项目级）
cp cet-vocab-analyzer.md .reasonix/skills/
cp cet_vocab_analyzer.py .reasonix/skills/

# 或全局安装
cp cet-vocab-analyzer.md ~/.reasonix/skills/
cp cet_vocab_analyzer.py ~/.reasonix/skills/
```

重启 Reasonix 或 `/new`，技能自动加载。

## 使用

```
/run_skill cet-vocab-analyzer "分析book6 unit1和unit2的单词在高考题中的考法"
```

## 前置数据

需要提前准备两个文件夹：

```
your-project/
├── 人教版单词.md          # PEP教材单词表（markdown表格格式）
└── CET/                    # 高考真题文件夹（英文命名）
    ├── reading-comprehension.md
    ├── cloze-test.md
    ├── grammar-cloze.md
    ├── sentence-insertion.md
    ├── continuation-writing.md
    ├── writing-letters.md
    ├── writing-charts.md
    ├── writing-narratives.md
    ├── writing-speeches.md
    └── 2026-gaokao.md
```

## 输出

```
CET/textbookWords-CET/
├── book6-unit1&2-CET.md          # Obsidian知识点文档
└── ../book6-unit1&2-lesson.html   # 智能黑板课堂HTML
vocab_with_years.txt               # 全量原句数据库
```

## Book 编号规则

| Book | 教材 |
|:---|:---|
| 1-3 | 必修一至三 |
| 4-7 | 选择性必修一至四 |

## 依赖

- Python 3.7+（仅配套脚本需要）
- 人教版单词.md（教材词汇表）
- 高考真题 markdown 文件

## License

MIT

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

## 自带数据

仓库已包含全部依赖数据，克隆即用，无需额外准备：

```
data/
├── 人教版单词.md                  # PEP教材全7册单词表
└── CET/                           # 十年高考真题分类汇编
    ├── reading-comprehension.md   # 阅读理解（191篇）
    ├── cloze-test.md              # 完形填空（106篇）
    ├── grammar-cloze.md           # 语法填空
    ├── sentence-insertion.md      # 七选五
    ├── continuation-writing.md    # 读后续写（新高考）
    ├── writing-letters.md         # 书面表达·书信类
    ├── writing-charts.md          # 书面表达·图表类
    ├── writing-narratives.md      # 书面表达·记叙文征文投稿类
    ├── writing-speeches.md        # 书面表达·通知演讲类
    ├── 2026-gaokao.md             # 2026全国一卷
    ├── 2026-gaokao-analysis.md    # 五级分类分析
    └── textbookWords-CET/         # 已生成的知识点文档
        └── book6-unit1&2-CET.md   # Book6 Unit1&2 真题对照
```

> 如需更新真题数据，替换 `data/CET/` 下对应文件即可。教材单词表更新同理替换 `data/人教版单词.md`。

## 输出

分析完成后会在你的工作目录生成：

```
CET/textbookWords-CET/
├── book{N}-unit{A}&{B}-CET.md     # Obsidian知识点文档
└── ../book{N}-unit{A}&{B}-lesson.html  # 智能黑板课堂HTML
vocab_with_years.txt               # 全量原句数据库
```

## Book 编号规则

| Book | 教材 |
|:---|:---|
| 1-3 | 必修一至三 |
| 4-7 | 选择性必修一至四 |

## 依赖

- Python 3.7+（仅 `cet_vocab_analyzer.py` 独立运行需要，技能调用无需）
- 所有数据文件已内置于 `data/`，开箱即用

## License

MIT

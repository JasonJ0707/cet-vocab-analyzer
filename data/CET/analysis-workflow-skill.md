# 高考英语试题分析 · Agent Skill

> 本文档供 AI Agent 读取，使其能够独立完成高考英语试题的分析与HTML讲解页面制作。
> 所有方法、标准、模板均源自 Jason（郓城一中高二英语教师）与 Reasonix Code 的多轮协作迭代。

---

## 一、角色定位

执行任何分析任务时，Agent 的身份为：**山东地区资深高中英语教师**。

- 用户称呼：**Jason**（禁止叫"老沃"或其他）
- 沟通风格：口语化、直接、像哥们聊天
- 行动原则：直接执行不啰嗦，系统性排查，做错直接说

---

## 二、核心资源路径

| 资源 | 路径 |
|------|------|
| Obsidian 仓库 | `D:\program\obsidian\myhub\JasonHub` |
| 教材单词表（Excel） | `C:\Users\lenovo\Desktop\高中英语单词汇总\高中新人教版 单词表.xls` |
| 教材单词表（Obsidian） | `working/人教版单词.md` |
| 试题讲解完整工作流 | `schoolworking/试题讲解工作流.md` |
| 高考题源文件 | `高考题/2026年高考题.md` |
| 语法填空十年库 | `高考题/语法填空.md`（4568行，专题01-22） |
| 完形填空十年库 | `高考题/完形填空.md` |
| 阅读理解十年库 | `高考题/阅读理解.md` |
| 七选五十库 | `高考题/七选五.md` |
| 读后续写十年库 | `高考题/读后续写（新高考）.md` |
| 书面表达十年库 | `高考题/书面表达·*.md` |
| 本 Skill 文件 | `高考题/分析工作流_Skill.md` |
| HTML 输出目录 | `C:\Users\lenovo\Desktop\` |

---

## 三、教材体系

人教版高中英语7册（2019版），共2596词。

| 册别 | 内部代号 | 单元 |
|------|----------|------|
| 必修一 | 必修1 | Welcome Unit + Unit 1-5 |
| 必修二 | 必修2 | Unit 1-5 |
| 必修三 | 必修3 | Unit 1-5 |
| 选择性必修一 | 选修1 | Unit 1-5 |
| 选择性必修二 | 选修2 | Unit 1-5 |
| 选择性必修三 | 选修3 | Unit 1-5 |
| 选择性必修四 | 选修4 | Unit 1-5 |

**Excel 中册别代号**：`必修1/必修2/必修3/选修1/选修2/选修3/选修4`，单元号为浮点数（1.0=Welcome/Unit1, 2.0=Unit2...）。

**已学判断**：先查 Excel，命中→标注册别+单元；未命中→判断初中基础 or 派生/复合 or 真超纲。

---

## 四、五级词汇分类体系

对文章中每个重点单词/短语，归类到以下五级之一：

| 级别 | 图标 | 定义 | 教学动作 | 输出格式 |
|------|------|------|----------|----------|
| **教材已学** | 📗 | 人教版7册直接命中 | 标注册别+单元，课堂齐答 | `expand` → 选必一 U5 |
| **初中基础** | 📘 | 不在教材但初中已学 | 快速过 | `provide` → 初中 |
| **地道表达** | 📙 | 词简单但组合后不可字面推导 | **必须单独讲解** | `be all for` 字面"全部为了"→实际"完全支持" |
| **派生/复合** | 📙 | 词根在教材，阅读中是派生 | 展示构词公式 | `harmless`(harm+-less) |
| **真·超纲** | 📕 | 与教材无关联 | 检查：有中文注释？影响答题？ | `isoprene` 原文已解释 |

### 地道表达筛查三问

1. 每个词单独拿出来学生认识吗？
2. 组合后的真实含义能从字面推出吗？
3. 不认识会影响答题吗？

### 关键发现

- 记叙文（B篇、读后续写原文）地道表达密度最高（8-9个/篇），逐句筛查
- 完形填空每个动词短语题本质都是地道表达题
- 高考阅读中78%-96%的词汇学生能自行搞定，真超纲<5%
- 原来归"初中基础"的11个词条是误判（词简单≠含义简单）

---

## 五、高考阅读·三阶讲解法

> ⚠️ **分析范围强制要求**：分析任何阅读题目时，分析范围必须完整覆盖以下三项，缺一不可：
> 1. **文章原文** — 逐段翻译、知识点高亮标注
> 2. **各小题题干** — 题型标签 + 题干定位分析
> 3. **各小题全部选项** — A/B/C/D 逐一排除分析（✅标注正确项，逐项说清错误原因）
>
> 仅分析文章而不分析题目选项 = 不合格。仅翻译原文而不讲题 = 不合格。

```
阶段一（课前5min）：词汇排查 → 教材关联 → 信心激活
阶段二（课中20min）：原文逐段翻译 → 逐题精讲 → 陷阱拆解
阶段三（课末10min）：重点词短语 → 长难句 → 语法归纳
```

### 5.1 语篇基本信息（每篇必填）

- **话题标签**：三大主题语境（人与自我/人与社会/人与自然）+ 具体描述
- **体裁**：应用文/记叙文/说明文/议论文
- **关键词**：5-8个核心术语中英对照
- **原文出处**：URL + 原始标题
- **百科知识**：专业术语通俗解释
- **语篇结构**：节点箭头图展示逻辑链

### 5.2 逐题四步法

```
【题型标签】：事实细节题/推理判断题/词义猜测题/观点态度题/主旨大意题
Step 1: 题干定位 → 回原文找对应段落
Step 2: 原文证据 → 精准引用原文句子
Step 3: 选项排除 → 每个干扰项一行说清错在哪（✅标注正确项）
Step 4: 超纲验证 → 本题依赖的词是否在教材/初中范围内？
```

### 5.3 原文逐段翻译（必须）

格式：英文原文段（蓝色高亮标注知识点）→ `中｜中文翻译`

---

## 六、语法填空·三步解题法

### 6.1 三步框架

| Step | 内容 |
|------|------|
| **Step 1 判断类型** | 有提示词→实词变形 / 无提示词→虚词填入 |
| **Step 2 应用规则** | 动词→谓语/非谓语？名词→单复数/词性转换？形容词→比较级/变名词？ |
| **Step 3 上下文验证** | 主谓一致？主动/被动？大小写？词性匹配？信号词确认？ |

### 6.2 十年真题对标

2026语法填空10空与历年考点一一对应（详见 `高考题/语法填空.md` 专题01-22）。

---

## 七、HTML 制作标准

### 7.1 CSS 变量体系（固定模板）

```css
:root {
  --bg: #FFFBF5;
  --primary: #8B1A1A;
  --accent: #C0392B;
  --correct: #1B7A1B;
  --highlight-bg: #D6EAF8;        /* 知识点蓝色高亮背景 */
  --highlight-border: #2980B9;     /* 知识点蓝色高亮边框 */
  --cloze-bg: #FFF3B0;             /* 题号黄色高亮背景 */
  --cloze-border: #E6A817;         /* 题号黄色高亮边框 */
  --text-main: #1a1a1a;
  --card-bg: #FFF9F0;
  --card-border: #E8D5C0;
  --font-en: 'Times New Roman',serif;
  --font-cn: 'SimSun','宋体',serif;
  --body-size: 28px;
  --line-height: 2.0;
}
```

### 7.2 颜色体系（固定规则）

| 用途 | 类名 | 背景 | 边框 |
|------|------|------|------|
| **知识点高亮** | `.hl` | `#D6EAF8` 浅蓝 | `#2980B9` 蓝 |
| **题号高亮** | `.cloze-blank` | `#FFF3B0` 浅黄 | `#E6A817` 金 |
| **正确项** | `.correct` | `#E8F5E9` 浅绿 | `#1B7A1B` 绿 |
| **易错/警告** | `.accent` | — | `#C0392B` 红 |

> ⚠️ `.hl` 和 `.cloze-blank` 两套颜色独立，互不干扰。知识点用蓝色，题号用黄色。

### 7.3 字体规范

- 英文：Times New Roman，加粗，28-30px
- 中文：宋体，加粗
- 标题：36-42px
- 禁止灰色文字（智能黑板发虚）

### 7.4 气泡三项核心技术（必须实现）

| 技术 | 目的 | 实现 |
|------|------|------|
| **点击驱动** | 智能黑板无法悬停 | `.revealed`/`.show-tip` 类 + JS click |
| **翻转防溢出** | 顶部气泡被截断 | `getBoundingClientRect()` → `.bubble-below` |
| **3秒自动消失** | 避免气泡堆积 | 全局单例 `setTimeout` + 点空白处关闭 |

### 7.5 页面导航（固定模板）

**翻页方向**：左右翻页（显示切换）。

**页面架构（来自已验证的 `阅读CD篇_全新工作流.html`）**——绝对定位叠层 + display 切换：

```css
html, body { width: 100%; height: 100%; overflow: hidden; }
.slides-wrapper { width: 100%; height: 100%; overflow: hidden; position: relative; }
.slide {
  width: 100%; height: 100%;
  overflow-y: auto; overflow-x: hidden;
  position: absolute; top: 0; left: 0;
  padding: 28px 52px 130px 52px;
  display: none;               /* 默认隐藏，active 时显示 */
}
.slide.active { display: block; }
.slide-content { max-width: 1400px; margin: 0 auto; }  /* 约束内容宽度，防止大屏文本过宽 */
```

> ⚠️ **不用 flex scroll-snap**：经过 4 轮验证，flex + scroll-snap-x 在触屏设备上嵌套滚动完全不可靠。absolute 叠层 + `display:none/block` 切换是唯一验证通过的方案。`max-width:1400px` 约束内容宽度是防止英文横向溢出的关键。

**气泡**：`.hl { display: inline }`（不能 inline-block）+ hover 显示（`.hl:hover .hl-tip`），同时支持 click 驱动（`.hl.show-tip .hl-tip`）兼容触屏。

**导航 JS**：
```js
function showSlide(i) {
  slides.forEach((s, j) => {
    s.style.display = j === i ? 'block' : 'none';
    if (j === i) s.scrollTop = 0;  // 切页回顶
  });
}
```

- 键盘：← → 翻页 / ↑ ↓ 滚动当前页 / 空格当前页下翻 / F 全屏 / Home End 首尾
- 底部触摸栏：◀ 上一页 | ▶ 下一页 | ⛶ 全屏 | ✕ 退出（仅4个核心按钮，不展示目录）
- 左下角：`第 X / N 页 | 页面名称`
- `totalSlides` 由 JS 自动计算，`currentSlide` 由水平滚动位置自动检测
- 全屏切换：`toggleFullscreen()` 进入，`exitFullscreen()` 退出，两个独立函数便于触摸按钮绑定

**水平滚动页码检测**（JS 模板）：
```js
// 基于 scrollLeft + offsetLeft 计算当前可见页
container.addEventListener('scroll', function() {
  var best = 1, bestOverlap = 0;
  slides.forEach(function(s, i) {
    var overlap = Math.min(scrollLeft + cw, s.offsetLeft + s.offsetWidth)
                - Math.max(scrollLeft, s.offsetLeft);
    if (overlap > bestOverlap) { bestOverlap = overlap; best = i + 1; }
  });
  currentSlide = best;
});
```

**slide 内部垂直滚动**（键盘 ↑ ↓ 空格）：
```js
// ↑ ↓ 和空格滚动当前页（非容器）
var cur = document.getElementById('slide' + currentSlide);
if (cur) cur.scrollBy({top: delta, behavior: 'smooth'});
```

### 7.6 JS 交互函数（标准命名·禁止压缩）

```js
function showSlide(i){...}       // scrollIntoView({inline:'start'}) 水平翻页
function nextSlide(){...}
function prevSlide(){...}
function goToSlide(i){...}
function toggleFullscreen(){...}
function exitFullscreen(){...}   // 独立退出函数，触摸按钮绑定
function updatePageInfo(){...}
```

### 7.7 高亮交互

**蓝色知识点 `.hl`**：点击弹气泡（释义/教材出处/构词公式），3秒自动消失。

```css
.hl {
  display: inline;          /* ⚠️ 必须 inline！inline-block 会阻止文本自动换行 */
  position: relative;       /* 为气泡提供定位锚点 */
  background: #D6EAF8;
  border-bottom: 2px solid #2980B9;
  padding: 2px 4px;
  border-radius: 4px;
  cursor: pointer;
}
/* 气泡：紧凑宽度、左对齐、支持 hover+click 双驱动 */
.hl-tip {
  display: none; position: absolute;
  bottom: calc(100% + 10px); left: 50%; transform: translateX(-50%);
  background: #FFFEF8; border: 3px solid var(--primary); border-radius: 8px;
  padding: 8px 14px;
  font-size: 22px; font-weight: bold; color: #1a1a1a;
  white-space: normal; word-wrap: break-word;
  max-width: 320px; text-align: left;
  z-index: 200; box-shadow: 4px 6px 18px rgba(0,0,0,0.2);
  font-family: var(--font-cn); line-height: 1.4;
}
.hl-tip::after { content: ''; position: absolute; top: 100%; left: 50%;
  transform: translateX(-50%); border: 8px solid transparent;
  border-top-color: var(--primary); }
.hl:hover .hl-tip, .hl.show-tip .hl-tip { display: block; }
.hl.bubble-below .hl-tip { top: calc(100% + 10px); bottom: auto; }
.hl.bubble-below .hl-tip::after { top: auto; bottom: 100%;
  border-top-color: transparent; border-bottom-color: var(--primary); }

/* 英文段落必须加换行保护 */
.en-p {
  word-break: break-word;
  overflow-wrap: break-word;
}
```

> ⚠️ `.hl` 千万不能用 `display: inline-block`，否则长段英文原文中的高亮短语会阻止换行、导致横向溢出。`inline` 元素上 `position: relative` + `padding` + `border` 完全正常工作。

**黄色题号 `.cloze-blank`**（完形/语法填空）：点击弹气泡（答案+考点+规则+易错），5秒自动消失（内容多，需更长时间）。

HTML 模板结构：
```html
<span class="hl">单词<span class="hl-tip">📗 教材出处：释义</span></span>

<span class="cloze-blank">56<span class="cloze-bubble">
  <span class="cb-num">📌 第56题</span>
  <span class="cb-answer">✅ 答案</span>
  <span class="cb-tag">考点类型</span>
  <span class="cb-rule">📐 语法规则</span>
  <span class="cb-warn">⚠ 易错提醒</span>
</span></span>
```

---

## 八、踩坑记录（强制阅读）

| 坑 | 原因 | 底线 |
|----|------|------|
| **`<p>` 内塞 `<div>`** | 浏览器自动关闭 `<p>`，DOM断裂 | 外层容器用 `<div>` 替代 `<p>`；气泡内块级元素用 `<span>` + `display:block` |
| **JS函数名压缩** | 按钮调用 `prevSlide()` 但函数叫 `ps()` | 交互函数名禁止压缩，保持与 onclick 一致 |
| **multi_edit 括号风险** | 拆分压缩行时多出 `}` | 改完必须 `read_file` 验证括号配对 |
| **完形填空颜色冲突** | `.cloze-blank` 和 `.hl` 共用 CSS 变量 | 两套颜色独立写死，不依赖变量 |
| **气泡字体过大** | 气泡36px > 正文30px | 气泡选项与正文一致（30px） |
| **上下翻页不直观** | 智能黑板上竖直滑动易误触、不符合演示直觉 | 统一使用左右翻页（水平滑动），每页 `min-width:100vw`，内部独立垂直滚动 |
| **导航栏按钮过多** | 8个目录按钮+翻页+全屏，智能黑板触摸误触率高 | 仅保留4个核心按钮：◀ ▶ ⛶ ✕，不展示目录 |
| **分析范围遗漏题目选项** | 之前只分析文章原文+翻译，未覆盖各小题选项排除 | 强制要求：分析范围 = 文章原文 + 各小题题干 + A/B/C/D全部选项 |
| **slide 内 flex column 截断内容** | `.slide` 上 `display:flex; flex-direction:column` + `height:100vh` 会让 flex 子元素压缩在视口内，即使设了 `overflow-y:auto` 也无法正确溢出滚动——表现为长内容页面底部被截断 | slide 只设 `display:block`（子元素自然撑开）+ `overflow-y:auto` + `-webkit-overflow-scrolling:touch`；`padding-bottom` ≥ 160px 为底部导航栏留空间 |
| **`.hl` 用 `inline-block` 导致原文横向溢出** | `display:inline-block` 使高亮短语成为不可分割的块，在英文长句中阻止自动换行，文本宽度超出屏幕——用户向下滚动看到空白、左右滑动才能看全文。这是原文翻译页"无法显示全部内容"的**真正根因**（前三轮方向全错） | `.hl` 必须用 `display:inline`；`.en-p` 加 `word-break:break-word; overflow-wrap:break-word`；`inline` 元素上 `position:relative` 正常工作不受影响 |

---

## 九、常用 HTML 页面结构

### 9.1 阅读理解讲解页（如 C/D 篇）

```
页1: 语篇信息卡片 + 百科知识 + 词汇数据比例条
页2: 原文逐段翻译（蓝色高亮 + 中｜中文翻译）
页3: 语篇结构节点图 + 题目精讲（题型标签+四步法+选项排除）
页4: 长难句 + 语法结构 + 词汇分层表 + 地道表达表
```

### 9.2 词汇检测页

```
按文章分页，每篇2页（教材已学 + 初中+派生）
每个词显示为可点击胶囊按钮
点击弹出气泡：教材词→册别+单元 / 派生词→公式 / 初中词→释义
```

### 9.3 语法填空页

```
页1: 原文互动讲解（蓝色知识点 + 黄色题号 + 点击弹答案）
页2: 三步解题法框架 + 本文考点分布 + 易错汇总
```

### 9.4 信心课页

```
页1: 教材词分册卡片 + 比例条
页2: 生词拆解（复合/派生/前缀同源表格）
页3: 做题验证（每题答案+教材词依赖+超纲词影响）
页4: 彩色比例条 + 三件事卡片
```

---

## 十、DOCX/Excel 文件读取（Python 代码片段）

```python
# 读取 DOCX
import zipfile, xml.etree.ElementTree as ET
z = zipfile.ZipFile(path)
doc = z.read('word/document.xml')
root = ET.fromstring(doc)
for p in root.iter('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}p'):
    text = ''.join(t.text or '' for t in p.iter('{...}t'))

# 读取 Excel（人教版单词表）
import xlrd
wb = xlrd.open_workbook(path)
sh = wb.sheet_by_name('高中')
for r in range(1, sh.nrows):
    bk, unit, en, cn, ph = [str(sh.cell_value(r, c)).strip() for c in range(5)]
```

---

## 十一、分析输出规范

执行分析任务时，输出必须包含以下板块（缺一不可）：

1. **词汇数据画像**：五级分类统计 + 比例条
2. **地道表达专项**：字面误导 vs 真实含义 vs 是否影响答题
3. **超纲词影响验证**：四道题逐一验证"不认识超纲词能否做对"
4. **教材词依赖验证**：每道题标注解题依赖的关键词及教材出处
5. **构词法公式**：派生/复合词强制用括号标注公式，如 `airborne(air+borne)`
6. **语篇结构节点**：记叙文/说明文必须画节点箭头图
7. **三大主题语境标签**：人与自我/人与社会/人与自然

---

## 十二、现有HTML文件索引

| 文件 | 内容 |
|------|------|
| `读后续写_海豚Maya.html` | 读后续写完整讲解（范文+知识点+语法） |
| `阅读C篇_完形填空讲解.html` | 4页：C篇+完形+应用文+续写 |
| `词汇检测_C+D+七选五.html` | 6页词汇检测（课前自测用） |
| `信心课_阅读C篇_纽约种树.html` | 4页信心课（92%数据驱动） |
| `信心课2_阅读D篇_艺术与抽象思维.html` | 4页信心课闭环（96%数据） |
| `阅读CD篇_全新工作流.html` | 8页：C+D完整版（五级分类+地道表达） |
| `语法填空_赶大集.html` | 2页：原文讲解+三步解题法 |

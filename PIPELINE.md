# PPT 生成 Pipeline 决策细则

> [AGENT.md](AGENT.md) 是契约（流程门、目录、commit 规则、多 thread 纪律），本文是细节（HTML 写法、章节比例、场合 narrative、素材策略）。

---

## 1. 工具链：单文件 HTML + 浏览器

零依赖。本地 Chrome / Edge / Firefox 任一 → **双击 `index.html`** 打开 → 顶部 tab 切页。

为什么是这套：
- **零安装**：不要 npm，不要 playwright，不要 server
- **双击就用**：file:// 协议直接打开，无 fetch / CORS 问题
- **多 thread 不冲突**：每页用大段分隔注释隔开，不同 thread 改不同段 git auto-merge 通常成功
- **改样式直接 CSS**：HTML 自由度最高
- **导 PDF**：浏览器 Ctrl+P → 另存为 PDF

不导 pptx。要 pptx 自己用 PowerPoint 重建（不在本流水线范围内）。

### 打开 + 看效果

**双击 deck 目录里的 `index.html`** → 浏览器打开，所有 6 页直接渲染（默认显示第 1 页，点 tab 或方向键切其他页）。

改完 HTML 内容 → 浏览器刷新（F5）即可。

### 出 PDF

**最简：**点底部"打印 / 出 PDF"按钮 → 弹出浏览器打印对话框 → 目标改"另存为 PDF" → 布局选**横向** → 边距选**无** → 保存。

打印 CSS 已经处理好：每页一张 1280×720 横向纸，撑满，无 tab / 无 footer。

---

## 2. 时长 → 章节比例

### 10 分钟（6 页 = 6 个 `<section>`）

| 时间 | 页 | section data-label | 占比 |
|---|---|---|---|
| 0:30 | 1. 自我介绍 + 一句话定位 | `1. 自我介绍` | 5% |
| 3:00 | 2. 已有研究 / 项目 | `2. 已有研究` | 30% |
| 2:00 | 3. 核心工作（论文 / 旗舰项目）深讲 | `3. 核心工作` | 20% |
| 3:00 | 4. 未来规划 / 应用前景 | `4. 未来规划` | 30% |
| 1:00 | 5. 团队 / 资源 / 落地 | `5. 团队需求` | 10% |
| 0:30 | 6. Q&A 引导（埋几个你希望被问的方向） | `6. Q&A 引导` | 5% |

### 15 分钟（8-9 页）

10 分钟版每段 ×1.5，多出来的 5 分钟分给"已有研究"和"未来规划"。这两段可拆成 2 个 `<section>`。

### 20 分钟（10-12 页）

+ 一段"方法论 / 关键技术细节"（2-3 分钟，1-2 个 section）
+ "已有研究"段从 2-3 个工作扩到 4-5 个（2-3 个 section）

### 30 分钟（学术 talk / 求职 onsite，15-18 页）

+ 拆出"相关工作" 3 分钟（1-2 个 section）
+ 拆出"实验设置 + 消融" 5 分钟（2-3 个 section）
+ Q&A 提到 8-10 分钟

---

## 3. 场合 → narrative 差异

| 场合 | 卖点 | 重点章节 | 避雷 |
|---|---|---|---|
| **海外优青答辩** | "我能成为方向带头人" | 已有研究 + 未来 3-5 年规划 + 团队需求 | 别全讲博士论文 |
| **博士答辩** | "论文是个完整闭环" | 问题 → 方法 → 结果 → 贡献 | 别堆未来规划 |
| **求职 talk** | "我能立刻产出价值" | 已有项目 + 工程能力 + 协作 | 别讲太多论文细节 |
| **技术分享** | "让你听懂这个技术" | 一条 narrative + demo + 实战 | 别炫数学 |
| **项目汇报** | "项目按计划/超预期" | 进度 + 风险 + 下一步 | 别堆已知问题 |

---

## 4. HTML 写作约定

### 4.1 单页结构

每页是 `index.html` 里的一个 `<section class="slide" data-page="N" data-label="...">` 块。前面用大段分隔注释隔开（多 thread 友好）：

```html
<!-- ╔══════════════════════════════════════════════════════════════════╗ -->
<!-- ║  PAGE 3 / 6 — 核心工作                                            ║ -->
<!-- ║  时长：3:30 - 5:30（2 分钟，20%）                                  ║ -->
<!-- ║  目标：选 1 个旗舰工作，背景 → 方法 → 结果 → 贡献                    ║ -->
<!-- ║  改这一段时其他 thread 不要碰其他 PAGE                             ║ -->
<!-- ╚══════════════════════════════════════════════════════════════════╝ -->
<section class="slide" data-page="3" data-label="3. 核心工作">
  <h2>{{ 旗舰工作标题 }}</h2>
  <p class="tagline">一句话定调</p>
  ...
  <aside class="speaker-notes">演讲者备注</aside>
</section>
```

`data-label` 是顶部 tab 按钮的文字，JS 从这里读。

### 4.2 公共类约定（写进 `style.css`）

| class | 用途 |
|---|---|
| `.slide` | 每页根容器，固定 16:9 比例（1280×720），默认 hidden |
| `.slide.active` | 当前显示的页 |
| `.title` / h1 | 主标题（48-60px） |
| `.subtitle` / h2 | 段标题（32-40px） |
| `.bullets` | 列表（每行 ≤ 30 字） |
| `.tagline` | 一句话副标题 |
| `.two-col` / `.three-col` | 多栏布局（CSS Grid） |
| `.figure` | 图 + caption |
| `.speaker-notes` | 演讲者备注（默认 `display: none`，按底部按钮切换） |
| `.dim` / `.accent` | 灰色辅助 / 高亮强调 |

### 4.3 排版红线

- 每页字 ≤ 30，宁可加页不要堆
- 关键图独占一页（不要塞文字）
- 一段大段 1-3 页（避免一段堆 5 页）
- 颜色不超过 3 种主色 + 黑/白/灰
- 字体：中文用系统默认或 `'Source Han Sans'`；英文 `'Inter'` / `'Helvetica'`

### 4.4 公式 / 代码

公式：用 [KaTeX](https://katex.org/) CDN（如果要），或者直接贴公式截图（最省事）。

代码块：
```html
<pre class="code"><code>def hello():
    print("hi")
</code></pre>
```
颜色靠 `style.css` 的 `.code` 类，不需要 highlight.js（增加依赖）。

---

## 5. `index.html` 切页逻辑

模板默认提供，不需要每次重写。逻辑：
1. JS 启动扫描所有 `<section class="slide">`
2. 顶部按钮根据 `data-label` 自动生成
3. 点击 tab / 方向键 ← → 切 `.active` class
4. 底部"打印 / 出 PDF"按钮：让所有页面 display 出来，触发 `window.print()`，浏览器打印 CSS 接管布局

详见 [templates/general/10min/index.html](templates/general/10min/index.html)。

---

## 6. 素材策略

| 类型 | 处理 |
|---|---|
| 关键示意图（< 500KB） | `assets/` 入库 |
| 实验图 / 模型图（500KB - 5MB） | 入库（除非明显冗余） |
| 论文 PDF / 数据集 / 视频（> 5MB） | `sources.md` 写绝对路径或网盘链接 |
| BibTeX / 引用库 | `sources.md` 写路径 |
| 关联仓库素材（JD、简历） | `sources.md` 写相对路径 |

**`sources.md` 模板**：

```markdown
# 素材清单

## 论文
- medllm-2024: D:/papers/2024-medllm.pdf
- transformer-orig: https://arxiv.org/abs/1706.03762

## 图（外部，未入库）
- exp-fig-3: D:/research/figs/exp3.png
- demo-video: OneDrive:/research/demo-2026.mp4

## 引用
- bib: D:/research/refs.bib
```

跨设备同步靠 OneDrive / 网盘，仓库只追踪"用到了什么"。

---

## 7. 多 thread 实操速查

详见 [AGENT.md §4](AGENT.md)。简版：

| 你要做的事 | 协作要求 |
|---|---|
| 改某个 `<section data-page="N">` 内容 | 声明"我接手 PAGE N"，开工 `git pull`，完工立刻 commit；只改那一段 |
| 改 `style.css` | 公共文件，先在群里/对话里声明，串行做 |
| 改 `index.html` 公共区（head/nav/footer/script） | 公共区，先声明，串行做 |
| 加新 `<section>` / 改 PAGE 顺序 | 结构改动，先声明，串行做 |
| 改 `meta.yml` | 公共文件，先声明，串行做 |
| 加新 `assets/<图>` | 不算共享，但 commit 时记得 git add |

冲突预防比冲突解决便宜得多。

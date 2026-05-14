# PPT 生成 Agent 契约

**给 Claude 看的硬规则。** 用户给主题/场合/时长，你按本文产出**单文件 HTML 网页**（顶部 page1/page2/... 切页按钮）+ 浏览器 Ctrl+P 出 PDF。

> 决策细则在 [PIPELINE.md](PIPELINE.md)，本文是 I/O 契约 + 目录布局 + 流程门 + commit 规则 + 多 thread 协作纪律。

---

## 0. 为什么是单文件 HTML

历史决策（2026-05-07，演化两版）：

**v1 弃用：Slidev**——多 thread 改同一 `slides.md` 一定冲突；npm + playwright 装重；导出 pptx 是图片塞进去现场不能改字。

**v2 弃用：多文件 HTML + fetch**——`index.html` + `pages/page-N-*.html` 物理分片，但 `fetch()` 在 file:// 双击时被浏览器安全策略拒绝，必须起本地 server（`start.bat` / `python -m http.server`），多绕一步用户体验差。

**v3（当前）：单文件 HTML**——`index.html` 里把所有页内容直接写成 `<section class="slide">`，CSS class 切换显示。**双击 index.html 直接看，零依赖**。

代价：多 thread 改同一文件，回到 git 文本 merge。但每页用大段分隔注释隔开，不同 thread 改不同段距离够远，git auto-merge 通常成功；偶尔冲突手工解。比"必须起 server"好得多。

---

## 1. I/O 契约

| 维度 | 内容 |
|---|---|
| **输入** | 自然语言（主题、场合、时长、受众、deadline）或现成 `meta.yml` |
| **输出（入库）** | `decks/<topic>/<slug>/{index.html, style.css, meta.yml, outline.md, sources.md, assets/, slides.pdf}` |
| **输出（不入库）** | `decks/.../build/V<N>.pdf` 迭代快照 |
| **依赖** | **零**。本地 Chrome / Edge / Firefox 任一即可。双击 `index.html` 直接看。出 PDF 用浏览器 Ctrl+P → 保存为 PDF |

定稿产物 `slides.pdf` 入库（`.gitignore` 例外放行）。**不导出 pptx**——浏览器放映就够用，需要 pptx 自己用 PPT 重做。

---

## 2. 目录布局

```
ppt_generator/
├── AGENT.md              ← 本文
├── PIPELINE.md           ← 决策细则（HTML 写法、章节比例、场合 narrative）
├── README.md
├── .gitignore
│
├── templates/
│   ├── general/          ← 按时长，每个时长一整套脚手架
│   │   └── 10min/
│   │       ├── outline.md           ← 章节骨架参考
│   │       ├── index.html           ← 单文件 PPT（所有 6 页都在里面）
│   │       ├── style.css            ← 公共样式
│   │       └── meta.yml.example
│   └── topics/           ← 按主题，每个主题一份 outline.md（不带 HTML，被 general 覆盖）
│       └── medical-llm/
│           └── outline.md
│
├── decks/                ← 实例（一次 PPT = 一目录）
│   └── <topic>/<YYYYMMDD-slug>/
│       ├── outline.md       ← 章节骨架
│       ├── index.html       ← 单文件 PPT ★多 thread 改这里★
│       ├── style.css        ← 公共样式
│       ├── meta.yml         ← 元数据
│       ├── sources.md       ← 素材指针
│       ├── assets/          ← 小图入库（< 500KB 单图）；超大走 sources.md
│       ├── slides.pdf       ← 定稿（入库）
│       └── build/           ← V1/V2/V3 沙盒（gitignore）
│
└── archive/<year>/       ← 终态搬运（手动 git mv）
```

**topic 必须是 `templates/topics/` 下已存在的目录名之一**，否则提议新建 topic（用户同意后双写：模板 + 实例）。

**slug 命名**：`<YYYYMMDD>-<场合-或-公司>`，例：
- `20260520-zju-yrd-海外优青`
- `20260601-毕业答辩`
- `20260615-xx公司-求职talk`

---

## 3. 工作流（5 步 + 决策门）

```
输入 ─►[1] 解析 ─►[2] 候选 ─►[3] 决策门 ⛔ ─►[4] 实例化 ─►[5] 迭代 ─►[6] 定稿 ─►[7] commit
                              ▲                          │
                              │                          └── V1 → V<N>
                       用户必须明确说
                  「生成 / 开始 / go / 就这个」
```

**两阶段分离**：

| 阶段 | 范围 | 是否动文件 |
|---|---|---|
| **Phase 1：规划（默认）** | Step 1-2（解析 + outline 草稿） | ❌ 草稿写在回复里给用户看 |
| **Phase 2：生成（需许可）** | Step 4-7 | ✅ 用户明确许可后 |

### Step 1 — 解析（Phase 1）
提取：topic、occasion、duration_minutes、audience、language、deadline。

### Step 2 — 找候选（Phase 1）
1. `templates/topics/<topic>` 命中 → 用其 outline 骨架做内容指引
2. 不命中 → 提议从最接近 topic 派生新主题
3. `templates/general/<duration>min/` 是 HTML/CSS 脚手架来源（必复制）

输出 outline 草稿（每页标题 + 时间分配）给用户，**报告"我打算用 X，等你确认"**，停。

### Step 3 — 决策门 ⛔
等用户明确许可才进 Phase 2。识别许可信号：

| 用户说 | 解读 |
|---|---|
| "生成" / "开始" / "go" / "动手" / "就这个" / "执行" | ✅ 许可 |
| "改成 X" / "再加 Y 段" | ✅ 许可 + 调整 |
| "再看看" / 沉默 / 问问题 | ❌ 不许可 |

**新 topic 还要额外问命名**（topic slug，例如 `medical-llm` / `cv-ml`）。

### Step 4 — 实例化
```bash
mkdir -p decks/<topic>/<slug>
cp -r templates/general/<duration>min/* decks/<topic>/<slug>/
# 或在 PowerShell：
# Copy-Item -Recurse templates/general/<duration>min/* decks/<topic>/<slug>/
cp templates/topics/<topic>/outline.md decks/<topic>/<slug>/outline.md  # 覆盖通用 outline
mv decks/<topic>/<slug>/meta.yml.example decks/<topic>/<slug>/meta.yml
# 编辑 meta.yml、sources.md
# 编辑 index.html 里 6 个 <section> 的内容
```

### Step 5 — 迭代沙盒
- **重要**：`index.html` 是当前最新；**双击 `index.html`** 浏览器直接打开看效果，改完刷新即可。零 server。
- 重要里程碑 → 浏览器 Ctrl+P 存 `build/V<N>.pdf`（N 自增，从 1 开始）
- 迭代过程**不 commit**（除非段落级别的小改且想留快照）

判 V<N> 编号：扫 `build/V*.pdf` 取最大 +1。

### Step 6 — 定稿
用户说"定稿/OK/可以" → 引导用户：
1. 双击 `decks/<topic>/<slug>/index.html`
2. 点底部"打印 / 出 PDF"按钮（或直接 Ctrl+P）
3. 目标改"另存为 PDF" → 布局选"横向" → 保存为 `slides.pdf` 放到 deck 目录
4. 删 `build/V*.pdf`

agent 不能自动做这步（需要浏览器交互）。在回复里给清楚的指引。

### Step 7 — commit
```
deck(decks/<topic>/<slug>): final V<N>

occasion: <场合>
duration: <X>min
language: zh | en | bilingual
notes: <一行摘要>
```
示例：`deck(decks/medical-llm/20260520-zju-yrd-海外优青): final V3`

不自动 push——等用户确认。

---

## 4. 多 thread 协作纪律 ★

**核心原则：按 PAGE 段编辑。`index.html` 里每个 `<section class="slide">` 用大段分隔注释隔开，不同 thread 改不同段时 git 文本 auto-merge 通常成功。**

### 4.1 改动归属表

| 改的内容 | 谁能改 | 冲突风险 |
|---|---|---|
| 某个 `<section data-page="N">` 内的内容 | 一个 thread 一段，开工时声明 | 低（不同段距离远） |
| `style.css` | **改样式时只能一个 thread 在改** | 高（公共文件） |
| `index.html` 的 `<head>` / `<nav>` / `<footer>` / `<script>` 区 | **改公共结构时只能一个 thread 在改** | 高（公共区） |
| `index.html` 加新页 / 改 PAGE 顺序 | **只能一个 thread 在改** | 高（结构改动） |
| `meta.yml` / `outline.md` / `sources.md` | **任意时刻只能一个 thread 在改** | 中 |

### 4.2 接到任务先做什么

如果用户在多 thread 环境下让你改某 deck：

1. **先 `git pull`** 拿最新（避免基于旧 base 改）
2. **声明你要改的段**（在回复开头一句话："我接手 PAGE 3 — 核心工作"）
3. **只动那一段的 `<section>` 内容**——不要顺手改其他 section、不要顺手改 head/nav/footer/script
4. **改完立刻 commit**（一段一 commit，缩短窗口）

### 4.3 公共改动协议

需要动 `style.css` / `index.html` 的公共区（head/nav/footer/script）/ 加新页 / `meta.yml` 时：

1. 在回复里声明："我要改 style.css，请确认其他 thread 暂停 style.css 改动"
2. 等用户口头确认
3. 改 + commit + push
4. 通知用户"style.css 改完，其他 thread 可以 git pull 了"

不要"顺手"改 —— 顺手是冲突源头。

### 4.4 万一冲突了

git merge 报 conflict 时，conflict markers 会出现在 `index.html` 的某处。诊断：

- 如果两个 thread 改的是**不同 PAGE**：99% 是 git 算法被段间空白行迷惑了，手工取两边即可
- 如果两个 thread 改的是**同一 PAGE**：违反纪律，需要协商哪边的内容保留，可能要重做一边
- 如果冲突在 `<head>` / `<script>` 区：违反 §4.3 协议，回到协议串行重做

---

## 5. 状态机 + Archive

`meta.yml` 的 `status` 字段：

```
planning → drafting → reviewing → final → archived
```

| 状态 | 触发 | 谁改 |
|---|---|---|
| planning | 立项，outline 还没定稿 | agent |
| drafting | index.html 在写 | agent |
| reviewing | 给人看了，等反馈 | 用户 |
| final | 定稿 + 用过了 | 用户 |
| archived | 历史归档 | 用户（git mv 到 archive/） |

**Archive**：用户手动触发 `git mv decks/<topic>/<slug>/ archive/<year>/<slug>/`。agent 不自动 archive。

---

## 6. `meta.yml` Schema

```yaml
topic: medical-llm
occasion: 海外优青答辩         # 自由文本
duration_minutes: 10
audience: 评委                # 自由文本
language: zh                 # zh | en | bilingual
template_used: templates/general/10min/
status: planning             # planning | drafting | reviewing | final | archived
deadline: 2026-05-15
created_at: 2026-05-07
notes: |
  自由文本：联系人、关联简历投递、注意事项
```

`topic` / `occasion` / `duration_minutes` / `language` / `template_used` / `status` 在 Step 4 实例化时必须写。其余可空。

页面顺序由 `index.html` 里 `<section>` 的物理顺序决定，不再单独维护 `pages` 字段。

---

## 7. 给 agent 的硬约束

- **🔴 收到任务默认只走 Phase 1**（解析 + outline 草稿写回复），**等用户明确"生成 / 开始 / go / 就这个 / 执行"才进 Phase 2**。没有许可不创建任何文件
- **决策前先告知**（Step 3），不要直接动文件
- **`index.html` 永远是当前最新**，历史看 `build/V<N>.pdf` 或 git log
- **迭代不 commit**，定稿才 commit（一次 PPT = 一个 commit）
- **多 thread 必须按 §4 纪律**：声明你的 PAGE、不顺手改公共区、改完立刻 commit
- **素材策略**：`assets/` 默认入库（小图，< 500KB 单图、总量 < 5MB）；超出走 `sources.md` 写绝对路径或网盘链接
- **不主动重构其他 topic / template**——一次只动本次任务涉及的文件
- **回流到 templates**：用户明确说"把这版回流"才做，把 deck 的 `style.css` 或某段 `<section>` 拷到 `templates/general/<x>/`，commit message: `templates(<topic>): backflow from decks/<slug>`
- **不自动 push**
- **不导出 pptx**——浏览器放映 + Ctrl+P 出 PDF 是唯一交付路径

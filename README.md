# PPT 生成

声明性 PPT 流水线。给主题/场合/时长，产出**单文件 HTML 网页**（顶部 page1/page2/... tab 切页）+ 浏览器 Ctrl+P 出 PDF。

工具链：**零依赖**。本地浏览器（Chrome / Edge / Firefox）双击 `index.html` 直接看。

## 入口

- 契约：[AGENT.md](AGENT.md)
- 决策细则：[PIPELINE.md](PIPELINE.md)
- 通用脚手架：[templates/general/10min/](templates/general/10min/)
- 主题骨架：[templates/topics/](templates/topics/)
- 投递实例：`decks/<topic>/<YYYYMMDD-slug>/`

## 为什么是单文件 HTML

历史决策（2026-05-07，演化两版）：

- **v1 弃用：Slidev** —— 多 thread 改同一文件冲突 + npm 装重 + pptx 不能改字
- **v2 弃用：多文件 HTML + fetch** —— 物理分片解决冲突，但 file:// 双击被浏览器拒绝 fetch，必须起 server，多绕一步
- **v3 当前：单文件 HTML** —— 所有页直接写在 `index.html` 里 `<section>`，CSS class 切换显示。**双击就用，零 server**

代价：多 thread 改同一文件，靠 git 文本 merge。每页用大段分隔注释隔开，不同 thread 改不同段时通常 auto-merge 成功；偶尔冲突手工解。

## 流程速览

1. 把任务（主题、场合、时长、受众、deadline）扔给 Claude
2. Claude 给 outline 草稿（**不动文件**）
3. 你说"生成 / 开始 / go / 执行"
4. Claude 起 `decks/<topic>/<slug>/`，从 [templates/general/10min/](templates/general/10min/) 复制脚手架，按 outline 填 `index.html` 里的 6 个 `<section>`
5. 你**双击 deck 目录里的 `index.html`** 看效果
6. 多 thread 同时改 → 每人钉死一个 `<section data-page="N">`
7. 改完点底部"打印 / 出 PDF"按钮 → 浏览器另存为 PDF → commit

## 多 thread 协作（重要）

多个 Claude thread / 多 worktree 同时工作时：

| 你要改的 | 怎么改 |
|---|---|
| 某个 `<section data-page="N">` 内容 | 声明"我接手 PAGE N"，git pull → 改 → commit；不要碰其他段 |
| `style.css` / `index.html` 公共区（head/nav/footer/script） / `meta.yml` | 公共改动，先声明再串行改 |

详见 [AGENT.md §4](AGENT.md)。

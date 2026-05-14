# tools/ — PPT 生成的小工具

## extract_ppt.py — 一次性 PPTX 拆解

把大 .pptx 拆成 markdown 文字 + 每页 PNG，避免每次让 Claude 重新解析整个文件。

```bash
# 基本用法
python tools/extract_ppt.py <input.pptx> <output_dir>

# 只要文字（跳过 PowerPoint 渲染）
python tools/extract_ppt.py <input.pptx> <output_dir> --no-images

# 自定义渲染宽度（默认 1280，16:9 高度自动算）
python tools/extract_ppt.py <input.pptx> <output_dir> --width 1600
```

输出：
```
<output_dir>/
├── content.md         ← 每页文字 + 字号 + 图片位置（markdown）
├── _summary.md        ← 总页数、layout 分布、字号统计
├── _extract.log       ← 抽取日志
├── slide-01.png       ← 渲染图（默认 1280x720）
├── slide-02.png
└── ...
```

## 依赖

```bash
pip install python-pptx pywin32
```

## Windows 注意

系统 `python` 命令可能是 WindowsApps 的 shim，会返回 exit 49。用真实路径：

```
C:\Users\<user>\AppData\Local\Programs\Python\Python39\python.exe
```

## 何时用

- 用户给参考 .pptx 想借鉴风格 → 先 extract，再读 content.md / 看 slide-NN.png
- 自己定稿了想留档 → 也可以 extract，方便以后回顾
- 文件 > 10 MB → 一定先 extract，别强行让 AI 直接吃 .pptx

## 何时不用

- .pptx < 1 MB 且只看一次：直接用 python-pptx 在内存里拆完即可
- 没装 PowerPoint：跳过渲染（`--no-images`），只拿文字

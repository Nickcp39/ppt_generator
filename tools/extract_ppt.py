"""
extract_ppt.py — One-shot PPTX extractor.

Given a .pptx, produces in <output_dir>:
  - content.md       : structured text per slide (markdown)
  - slide-NN.png     : rendered slide images via PowerPoint COM
  - _summary.md      : quick stats (slide count, layouts, font sizes seen)

Usage:
    python extract_ppt.py <input.pptx> <output_dir> [--no-images] [--width 1280]

Note (Windows):
    Use the real CPython, not the WindowsApps shim:
      C:\\Users\\<user>\\AppData\\Local\\Programs\\Python\\Python39\\python.exe
    The shim returns exit 49.

Dependencies:
    pip install python-pptx pywin32
"""

import os
import re
import sys
import shutil
import collections
from pathlib import Path

from pptx import Presentation


def emu_to_inches(emu):
    if emu is None:
        return None
    return round(emu / 914400, 2)


def extract_text_md(pptx_path, output_dir):
    """Extract slide text + structure into content.md."""
    prs = Presentation(pptx_path)
    md = [f"# {Path(pptx_path).name}", ""]
    md.append(f"- Total slides: {len(prs.slides)}")
    md.append(
        f"- Slide size: {emu_to_inches(prs.slide_width)} x "
        f"{emu_to_inches(prs.slide_height)} in"
    )
    md.append("")

    layouts = collections.Counter()
    sizes = collections.Counter()
    fonts = collections.Counter()

    for i, slide in enumerate(prs.slides, 1):
        layout_name = slide.slide_layout.name if slide.slide_layout else "?"
        layouts[layout_name] += 1
        md.append(f"## Slide {i}")
        md.append(f"_layout: {layout_name}_")
        md.append("")

        for shape in slide.shapes:
            if shape.has_text_frame:
                for para in shape.text_frame.paragraphs:
                    runs = [r for r in para.runs if r.text]
                    if not runs:
                        continue
                    first = runs[0].font
                    size_pt = first.size.pt if first.size else None
                    bold = bool(first.bold)
                    if size_pt:
                        sizes[round(size_pt)] += 1
                    if first.name:
                        fonts[first.name] += 1
                    text = "".join(r.text for r in runs)
                    tag = []
                    if size_pt:
                        tag.append(f"{size_pt:.0f}pt")
                    if bold:
                        tag.append("**bold**")
                    prefix = f"[{'/'.join(tag)}] " if tag else ""
                    md.append(f"- {prefix}{text}")
            elif shape.shape_type == 13:  # picture
                md.append(
                    f"- [PICTURE] "
                    f"pos=({emu_to_inches(shape.left)},{emu_to_inches(shape.top)}) "
                    f"size={emu_to_inches(shape.width)}x{emu_to_inches(shape.height)}"
                )
            elif type(shape).__name__ == "GraphicFrame":
                md.append(f"- [TABLE/CHART] {shape.name}")
        md.append("")

    out_dir = Path(output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "content.md").write_text("\n".join(md), encoding="utf-8")

    summary = ["# Summary", ""]
    summary.append(f"- Slides: {len(prs.slides)}")
    summary.append(f"- Layouts used: {dict(layouts)}")
    summary.append(
        f"- Font sizes seen: {sorted(sizes.most_common(), key=lambda x: -x[1])[:8]}"
    )
    summary.append(f"- Fonts seen: {dict(fonts)}")
    (out_dir / "_summary.md").write_text("\n".join(summary), encoding="utf-8")

    return len(prs.slides)


def render_slides(pptx_path, output_dir, width=1280):
    """Use PowerPoint COM to render each slide as PNG."""
    import win32com.client

    pptx_abs = str(Path(pptx_path).resolve())
    out_abs = Path(output_dir).resolve()
    out_abs.mkdir(parents=True, exist_ok=True)

    height = int(width * 9 / 16)

    powerpoint = win32com.client.Dispatch("PowerPoint.Application")
    deck = None
    try:
        deck = powerpoint.Presentations.Open(pptx_abs, WithWindow=False)
        n = deck.Slides.Count
        for idx in range(1, n + 1):
            slide = deck.Slides(idx)
            target = out_abs / f"slide-{idx:02d}.png"
            # Slide.Export(filename, format, width, height)
            slide.Export(str(target), "PNG", width, height)
        return n
    finally:
        if deck:
            deck.Close()
        powerpoint.Quit()


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(1)

    pptx_path = sys.argv[1]
    output_dir = sys.argv[2]
    no_images = "--no-images" in sys.argv

    width = 1280
    if "--width" in sys.argv:
        i = sys.argv.index("--width")
        width = int(sys.argv[i + 1])

    log_path = Path(output_dir) / "_extract.log"
    Path(output_dir).mkdir(parents=True, exist_ok=True)

    def log(msg):
        with open(log_path, "a", encoding="utf-8") as f:
            f.write(msg + "\n")

    log(f"input: {pptx_path}")
    log(f"output: {output_dir}")

    n = extract_text_md(pptx_path, output_dir)
    log(f"text: {n} slides -> content.md")

    if not no_images:
        try:
            r = render_slides(pptx_path, output_dir, width=width)
            log(f"images: rendered {r} slides at {width}px")
        except Exception as e:
            log(f"render FAILED: {e}")

    log("done")


if __name__ == "__main__":
    main()

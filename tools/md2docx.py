"""將 reports/*.md 轉成同名 .docx（標題、條列、表格、粗體；微軟正黑體；表格框線）。
用法: python -I tools/md2docx.py
"""
import re
from pathlib import Path

from docx import Document
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt

FONT = "微軟正黑體"
ROOT = Path(__file__).resolve().parent.parent
REPORTS = ROOT / "reports"


def set_font(run, size=None, bold=None):
    run.font.name = FONT
    rpr = run._element.get_or_add_rPr()
    rfonts = rpr.find(qn("w:rFonts"))
    if rfonts is None:
        rfonts = OxmlElement("w:rFonts")
        rpr.append(rfonts)
    for attr in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"):
        rfonts.set(qn(attr), FONT)
    if size:
        run.font.size = Pt(size)
    if bold is not None:
        run.font.bold = bold


def add_inline(par, text, size=None, force_bold=False):
    """處理 **粗體** 與 `code`。"""
    for part in re.split(r"(\*\*.+?\*\*)", text):
        if not part:
            continue
        if part.startswith("**") and part.endswith("**") and len(part) > 4:
            r = par.add_run(part[2:-2])
            set_font(r, size, True)
        else:
            r = par.add_run(part.replace("`", ""))
            set_font(r, size, True if force_bold else None)


def setup_styles(doc):
    for name in ["Normal", "List Bullet", "List Number", "Title"] + [f"Heading {i}" for i in range(1, 5)]:
        st = doc.styles[name]
        st.font.name = FONT
        rpr = st.element.get_or_add_rPr()
        rf = rpr.find(qn("w:rFonts"))
        if rf is None:
            rf = OxmlElement("w:rFonts")
            rpr.append(rf)
        for attr in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"):
            rf.set(qn(attr), FONT)
    doc.styles["Normal"].font.size = Pt(11)
    for i, sz in zip(range(1, 5), (20, 16, 13, 12)):
        doc.styles[f"Heading {i}"].font.size = Pt(sz)


def add_table(doc, rows):
    ncol = max(len(r) for r in rows)
    table = doc.add_table(rows=len(rows), cols=ncol)
    table.style = "Table Grid"  # 內建框線樣式
    for i, row in enumerate(rows):
        for j in range(ncol):
            cell = table.cell(i, j)
            cell.text = ""
            par = cell.paragraphs[0]
            add_inline(par, row[j] if j < len(row) else "", size=10, force_bold=(i == 0))
            if i == 0:
                tcpr = cell._element.get_or_add_tcPr()
                shd = OxmlElement("w:shd")
                shd.set(qn("w:val"), "clear")
                shd.set(qn("w:color"), "auto")
                shd.set(qn("w:fill"), "D9E2F3")
                tcpr.append(shd)
    doc.add_paragraph()


def split_row(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def convert(md_path):
    doc = Document()
    setup_styles(doc)
    lines = md_path.read_text(encoding="utf-8").splitlines()
    i = 0
    while i < len(lines):
        line = lines[i].rstrip()
        if not line.strip():
            i += 1
            continue
        if line.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                if not re.match(r"^\|\s*:?-{2,}", lines[i]):
                    rows.append(split_row(lines[i]))
                i += 1
            add_table(doc, rows)
            continue
        m = re.match(r"^(#{1,4})\s+(.*)", line)
        if m:
            level = len(m.group(1))
            h = doc.add_heading("", level=level)
            add_inline(h, m.group(2))
            for r in h.runs:
                set_font(r, None, True)
        elif re.match(r"^\s*[-*]\s+", line):
            indent = len(line) - len(line.lstrip())
            p = doc.add_paragraph(style="List Bullet")
            if indent >= 2:
                p.paragraph_format.left_indent = Pt(36)
            add_inline(p, re.sub(r"^\s*[-*]\s+", "", line))
        elif re.match(r"^\s*\d+\.\s+", line):
            indent = len(line) - len(line.lstrip())
            # 以手動編號保留原文數字，避免 Word 自動編號跨清單延續
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Pt(18 + indent * 9)
            p.paragraph_format.first_line_indent = Pt(-18)
            add_inline(p, line.strip())
        elif line.strip() == "---":
            pass
        elif line.startswith(">"):
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Pt(18)
            add_inline(p, line.lstrip("> "))
        else:
            p = doc.add_paragraph()
            add_inline(p, line)
        i += 1
    out = md_path.with_suffix(".docx")
    doc.save(out)
    return out


if __name__ == "__main__":
    for md in sorted(REPORTS.glob("導讀報告_*.md")):
        print("OK", convert(md))

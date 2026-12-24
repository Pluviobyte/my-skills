"""用法: convert.py <资料文件夹> <输出文件夹>。本机转换并核对漏字，不改动原文件。"""
import datetime, html, pathlib, re, sys, zipfile

OK = {".pdf", ".docx", ".pptx", ".xlsx", ".csv", ".txt", ".md", ".html", ".htm", ".json"}


def norm(s):
    return re.sub(r"[\s\\]", "", s)


def source_text(f):
    """返回 (原文片段, 图片数)；不支持核对的格式返回 (None, 0)。"""
    if f.suffix.lower() == ".pdf":
        import pypdfium2
        d = pypdfium2.PdfDocument(str(f))
        lines = [l for p in d for l in p.get_textpage().get_text_range().splitlines()]
        return lines, sum(o.type == 3 for p in d for o in p.get_objects())
    if f.suffix.lower() not in {".docx", ".pptx", ".xlsx"}:
        return None, 0
    z = zipfile.ZipFile(f)
    images = sum("/media/" in n for n in z.namelist())
    if f.suffix.lower() == ".xlsx":
        import openpyxl
        wb = openpyxl.load_workbook(f, data_only=True)
        return [c for w in wb.worksheets for r in w.iter_rows(values_only=True)
                for c in r if isinstance(c, str)], images
    out = []
    pat = r"(word/(document|header\d*|footer\d*|footnotes|comments)|ppt/(slides|notesSlides)/[^/]+)\.xml$"
    for n in z.namelist():
        if re.match(pat, n):
            for p in re.findall(r"<(?:w|a):p[ >].*?</(?:w|a):p>", z.read(n).decode("utf-8"), re.S):
                out.append(html.unescape("".join(re.findall(r"<(?:w|a):t(?: [^>]*)?>([^<]*)<", p))))
    return out, images


def main():
    src, out = map(pathlib.Path, sys.argv[1:3])
    if not src.is_dir():
        sys.exit(f"找不到文件夹：{src}")
    files = [f for f in sorted(src.rglob("*"))
             if f.is_file() and not f.name.startswith((".", "~$"))]
    if not files:
        sys.exit(f"{src} 是空的，没有改动任何东西")
    from markitdown import MarkItDown
    md = MarkItDown(enable_plugins=False)
    out.mkdir(parents=True, exist_ok=True)
    old = list(out.glob("*.md"))
    if old:
        a = out / "往期" / datetime.datetime.now().strftime("%Y-%m-%d_%H%M%S")
        a.mkdir(parents=True)
        for o in old:
            o.rename(a / o.name)
        print(f"旧结果 {len(old)} 份已移到 {a}")
    bad = 0
    for f in files:
        if f.suffix.lower() not in OK:
            print(f"跳过  {f}：不在本机转换的格式范围内")
            continue
        try:
            if f.suffix.lower() in {".docx", ".pptx", ".xlsx"} and not zipfile.is_zipfile(f):
                raise ValueError("文件损坏、加密或不是真正的 Office 文件")
            text = md.convert_local(str(f)).markdown
        except Exception as e:
            bad += 1
            print(f"失败  {f}：{type(e).__name__}: {str(e)[:200]}")
            continue
        base = "_".join(f.relative_to(src).with_suffix("").parts)
        t = out / f"{base}.md"
        if t.exists():
            t = out / f"{base}_{f.suffix[1:]}.md"
        i = 2
        while t.exists():
            t = out / f"{base}_{f.suffix[1:]}_{i}.md"
            i += 1
        t.write_text(text, encoding="utf-8")
        note = []
        try:
            chunks, images = source_text(f)
            if chunks is None:
                note.append("这种格式未核对")
            else:
                body = norm(html.unescape(text))
                miss = [c for c in chunks if norm(c) and norm(c) not in body]
                note.append(f"漏字 {len(miss)} 处：{miss[:10]}" if miss else "文字无遗漏")
            if images:
                note.append(f"有图片 {images} 张，图中文字未转出")
        except Exception as e:
            note.append(f"未能核对：{e}")
        if not text.strip():
            note.append("结果是空的，可能是扫描件")
        print(f"完成  {f} -> {t}：{'；'.join(note)}")
    sys.exit(1 if bad else 0)


main()

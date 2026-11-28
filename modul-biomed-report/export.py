"""Export local Markdown to standalone HTML, then HTML to DOCX with LibreOffice.

Uses Python's standard library only. Files are resolved relative to this script.
Existing HTML without a corresponding Markdown source is retained as-is.
"""

import argparse
import html
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import zipfile


BASE = Path(__file__).resolve().parent
CSS = """
:root{color-scheme:light;--ink:#292d28;--green:#365848;--soft:#edf2ea;--line:#deded2}
*{box-sizing:border-box}body{margin:0;background:#f4ede3;color:var(--ink);
font:16px/1.75 system-ui,-apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;overflow-wrap:anywhere}
main{width:min(100% - 32px,900px);margin:32px auto;background:#fffdf9;
border:1px solid #e6dfd4;border-radius:24px;overflow:hidden}
header{background:var(--green);color:white;padding:36px 42px}
.eyebrow{font-size:.76rem;letter-spacing:.13em;text-transform:uppercase;margin:0 0 12px}
h1{font-size:clamp(1.8rem,5vw,2.6rem);line-height:1.25;margin:0}
article{padding:12px 42px 32px}h2{color:var(--green);font-size:1.38rem;line-height:1.4;
margin:32px 0 16px;padding-top:22px;border-top:1px solid var(--line)}
h3{font-size:1.08rem;margin:24px 0 10px}p{margin:12px 0}li{margin:7px 0}
ul,ol{padding-left:25px}blockquote{margin:20px 0;padding:16px 20px;background:var(--soft);
border-left:4px solid var(--green);border-radius:0 12px 12px 0}blockquote p{margin:0}
.table-wrap{overflow-x:auto;margin:18px 0}table{border-collapse:collapse;width:100%;font-size:.92rem}
td,th{border:1px solid var(--line);padding:12px;text-align:left;vertical-align:top}
th{background:var(--soft);color:var(--green)}a{color:#245a79;text-underline-offset:3px}
.checklist{list-style:none;padding-left:0}.check{display:inline-block;width:1.5em;color:var(--green)}
footer{padding:18px 42px;background:#f0eee6;color:#62665e;font-size:.82rem}
@media(max-width:600px){body{font-size:15px}main{width:100%;margin:0;border:0;border-radius:0}
header{padding:30px 22px}article{padding:4px 22px 26px}h2{font-size:1.22rem}
td,th{padding:9px}footer{padding:18px 22px}}
@media print{body{background:white;font-size:10.5pt}main{width:100%;margin:0;border:0}
header{background:white;color:var(--ink);padding:0 0 20px}article{padding:0}
h2,h3{break-after:avoid}tr,blockquote{break-inside:avoid}.table-wrap{overflow:visible}
footer{padding:18px 0;background:white}@page{margin:16mm}}
"""


def inline(text):
    """Small, intentionally limited Markdown subset; escape HTML first."""
    text = html.escape(text)
    text = re.sub(
        r"\[([^\]]+)\]\((https?://[^\s)]+)\)",
        r'<a href="\2">\1</a>',
        text,
    )
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    return text


def table_cells(line):
    return [cell.strip() for cell in line.strip().strip("|").split("|")]


def markdown_to_html(source):
    lines = source.read_text(encoding="utf-8").splitlines()
    title = source.stem
    blocks = []
    i = 0
    while i < len(lines):
        line = lines[i].strip()
        if not line:
            i += 1
            continue
        heading = re.match(r"^(#{1,3}) (.+)$", line)
        if heading:
            level, text = len(heading[1]), heading[2]
            if level == 1:
                title = text
            else:
                blocks.append(f"<h{level}>{inline(text)}</h{level}>")
            i += 1
        elif line.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append(table_cells(lines[i]))
                i += 1
            if len(rows) < 2 or not all(re.fullmatch(r":?-+:?", c) for c in rows[1]):
                raise ValueError(f"Invalid Markdown table in {source.name}")
            count = len(rows[0])
            if any(len(row) != count for row in rows[2:]):
                raise ValueError(f"Inconsistent table column count in {source.name}")
            head = "".join(f"<th scope='col'>{inline(c)}</th>" for c in rows[0])
            body = "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in row) + "</tr>" for row in rows[2:])
            blocks.append(f'<div class="table-wrap"><table><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>')
        elif line.startswith("> "):
            quote = []
            while i < len(lines) and lines[i].strip().startswith("> "):
                quote.append(lines[i].strip()[2:])
                i += 1
            blocks.append(f"<blockquote><p>{inline(' '.join(quote))}</p></blockquote>")
        elif re.match(r"^(?:- |\d+\. )", line):
            ordered = bool(re.match(r"^\d+\. ", line))
            tag = "ol" if ordered else "ul"
            items, checklist = [], False
            pattern = r"^\d+\. " if ordered else r"^- "
            while i < len(lines) and re.match(pattern, lines[i].strip()):
                text = re.sub(pattern, "", lines[i].strip())
                check = re.match(r"^\[([ xX])\] (.*)$", text)
                if check:
                    checklist = True
                    mark = "☑" if check[1].lower() == "x" else "☐"
                    items.append(f'<li><span class="check">{mark}</span>{inline(check[2])}</li>')
                else:
                    items.append(f"<li>{inline(text)}</li>")
                i += 1
            cls = ' class="checklist"' if checklist else ""
            blocks.append(f"<{tag}{cls}>" + "".join(items) + f"</{tag}>")
        else:
            paragraph = [line]
            i += 1
            while i < len(lines) and lines[i].strip() and not re.match(r"^(?:#|> |\||- |\d+\. )", lines[i].strip()):
                paragraph.append(lines[i].strip())
                i += 1
            blocks.append(f"<p>{inline(' '.join(paragraph))}</p>")
    return f"""<!doctype html>
<html lang="vi">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="theme-color" content="#365848"><title>{html.escape(title)}</title>
<style>{CSS}</style></head>
<body><main><header><p class="eyebrow">Tắm nắng · Tài liệu thuyết trình</p>
<h1>{html.escape(title)}</h1></header><article>
{chr(10).join(blocks)}
</article><footer>Tài liệu phục vụ học tập và thuyết trình, không thay thế tư vấn y tế cá nhân. File độc lập, không dùng JavaScript hoặc tài nguyên ngoài.</footer></main></body></html>
"""


def find_libreoffice(override=None):
    if override:
        path = Path(override)
        if path.is_file():
            return str(path)
        raise FileNotFoundError(f"LibreOffice not found: {path}")
    for name in ("soffice", "libreoffice"):
        path = shutil.which(name)
        if path:
            return path
    for root in (os.environ.get("ProgramFiles"), os.environ.get("ProgramFiles(x86)")):
        if root:
            path = Path(root) / "LibreOffice/program/soffice.exe"
            if path.is_file():
                return str(path)
    raise FileNotFoundError("LibreOffice not found. Use --libreoffice PATH.")


def convert_docx(source, executable):
    temp_root = Path(os.environ.get("TEMP", tempfile.gettempdir())) / "opencode"
    temp_root.mkdir(parents=True, exist_ok=True)
    # An isolated profile avoids forwarding the conversion to an open GUI instance.
    with tempfile.TemporaryDirectory(prefix="biomed-export-", dir=temp_root) as work:
        work = Path(work)
        common = [executable, "--headless", f"-env:UserInstallation={(work / 'profile').as_uri()}"]

        def convert(path, output_format):
            result = subprocess.run(
                common + ["--convert-to", output_format, "--outdir", str(work), str(path)],
                capture_output=True, timeout=120,
            )
            output = work / f"{path.stem}.{output_format}"
            if result.returncode or not output.is_file() or not output.stat().st_size:
                logs = (result.stdout + result.stderr).decode("utf-8", errors="replace")
                raise RuntimeError(f"LibreOffice conversion failed: {path.name}\n{logs}")
            return output

        # Writer/Web HTML is first normalized to ODT, then exported by Writer.
        odt = convert(source, "odt")
        docx = convert(odt, "docx")
        with zipfile.ZipFile(docx) as archive:
            archive.read("word/document.xml")
            if archive.testzip():
                raise RuntimeError("Invalid DOCX archive")
        destination = source.with_suffix(".docx")
        shutil.copy2(docx, destination)
        print(f"DOCX: {destination.name} ({destination.stat().st_size:,} bytes)")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--only", help="Only this file stem, e.g. lo-trinh-sua-khung")
    parser.add_argument("--html-only", action="store_true", help="Skip DOCX conversion")
    parser.add_argument("--libreoffice", help="Path to soffice.exe")
    args = parser.parse_args()
    if args.only and Path(args.only).name != args.only:
        parser.error("--only must be a file stem, not a path")
    markdown = [BASE / f"{args.only}.md"] if args.only else sorted(BASE.glob("*.md"))
    markdown = [path for path in markdown if path.is_file() and path.name != "README.md"]
    for source in markdown:
        target = source.with_suffix(".html")
        target.write_text(markdown_to_html(source), encoding="utf-8")
        print(f"HTML: {target.name} ({target.stat().st_size:,} bytes)")
    pages = [BASE / f"{args.only}.html"] if args.only else sorted(BASE.glob("*.html"))
    pages = [path for path in pages if path.is_file()]
    if not pages:
        parser.error("No matching HTML or Markdown source found")
    if not args.html_only:
        executable = find_libreoffice(args.libreoffice)
        for source in pages:
            convert_docx(source, executable)


if __name__ == "__main__":
    main()

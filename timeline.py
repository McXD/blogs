#!/usr/bin/env python3
"""Read last 14 days from Obsidian Vault/Digests and render a timeline HTML report."""

import html
import re
import sys
from datetime import date, timedelta
from pathlib import Path
from urllib.parse import urlparse

VAULT_PATH = Path("/Users/fengyunlin/Documents/Obsidian Vault/Digests")
DAYS = 13

CSS = """
@page {
    margin: 20mm 25mm;
    @bottom-center {
        content: counter(page);
        font-family: 'Noto Sans', sans-serif;
        font-size: 10px;
        color: #999;
    }
}
* { box-sizing: border-box; margin: 0; padding: 0; }
body {
    font-family: 'Segoe UI', 'Noto Sans CJK SC', sans-serif;
    font-size: 12px;
    line-height: 1.6;
    color: #1a1a1a;
    margin: 0;
    padding: 0;
    text-align: left;
}
header {
    border-bottom: 2px solid #1a1a1a;
    padding-bottom: 10px;
    margin-bottom: 36px;
}
header h1 {
    font-size: 15px;
    font-weight: normal;
    letter-spacing: 0.05em;
    text-transform: uppercase;
}
header .range {
    font-size: 11px;
    color: #666;
    margin-top: 4px;
}
.day {
    margin-bottom: 8px;
}
.day-label {
    display: none;
}
.entry {
    display: grid;
    grid-template-columns: 64px 1fr;
    grid-template-areas:
        "date header"
        ". notes";
    column-gap: 20px;
    row-gap: 8px;
    margin-bottom: 24px;
}
.entry-date {
    grid-area: date;
    font-size: 10px;
    font-weight: bold;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: #aaa;
    text-align: right;
    padding-top: 3px;
    line-height: 1.4;
}
.entry-tags {
    display: flex;
    flex-wrap: wrap;
    gap: 4px;
    margin-top: 5px;
}
.entry-tags .tag {
    font-size: 9px;
    font-weight: 600;
    letter-spacing: 0.04em;
    text-transform: uppercase;
    color: #888;
    background: #f0f0f0;
    border-radius: 3px;
    padding: 1px 5px;
}
.entry-header {
    grid-area: header;
    min-width: 0;
}
.entry-title {
    font-size: 12px;
    font-weight: bold;
    line-height: 1.4;
    margin-bottom: 0;
}
.entry-title a {
    color: inherit;
    text-decoration: none;
}
.entry-title a:hover {
    text-decoration: underline;
}
.entry-meta {
    font-size: 11px;
    color: #999;
    letter-spacing: 0.02em;
    margin-top: 4px;
}
.entry-notes {
    grid-area: notes;
    font-size: 11px;
    color: #333;
    line-height: 1.65;
    min-width: 0;
}
.entry-notes p {
    margin-top: 8px;
}
.entry-notes p:first-child {
    margin-top: 0;
}
.entry-notes .callout {
    margin-top: 8px;
    padding: 6px 10px;
    border-left: 2px solid #ccc;
    color: #555;
}
.entry-notes .callout:first-child {
    margin-top: 0;
}
.entry-notes .callout p {
    margin-top: 6px;
}
.entry-notes .callout p:first-child {
    margin-top: 0;
}
"""


def parse_frontmatter(content):
    """Parse YAML-style frontmatter. Returns (meta_dict, body_str)."""
    if not content.startswith("---"):
        return {}, content
    end = content.find("---", 3)
    if end == -1:
        return {}, content
    fm = content[3:end].strip()
    body = content[end + 3:].strip()

    meta = {}
    current_list_key = None
    for line in fm.split("\n"):
        if not line.strip():
            continue
        if line.startswith("  - ") or line.startswith("\t- "):
            if current_list_key:
                meta[current_list_key].append(line.strip()[2:])
            continue
        if ":" in line:
            key, _, val = line.partition(":")
            key = key.strip()
            val = val.strip()
            current_list_key = None
            if val == "":
                meta[key] = []
                current_list_key = key
            else:
                if len(val) >= 2 and ((val[0] == '"' and val[-1] == '"') or (val[0] == "'" and val[-1] == "'")):
                    val = val[1:-1]
                meta[key] = val
    return meta, body


def inline_to_html(text):
    """Convert inline markdown (bold, links) to HTML, escaping text portions."""
    parts = []
    i = 0
    n = len(text)
    while i < n:
        # Bold: **text**
        if text[i:i+2] == "**":
            end = text.find("**", i + 2)
            if end != -1:
                parts.append(f"<strong>{inline_to_html(text[i+2:end])}</strong>")
                i = end + 2
                continue
        # Link: [text](url)
        if text[i] == "[":
            m = re.match(r"\[([^\]]+)\]\(([^)]+)\)", text[i:])
            if m:
                parts.append(f'<a href="{html.escape(m.group(2))}">{inline_to_html(m.group(1))}</a>')
                i += m.end()
                continue
        # Collect plain text until the next special character
        j = i + 1
        while j < n and text[j] not in ("*", "["):
            j += 1
        parts.append(html.escape(text[i:j]))
        i = j
    return "".join(parts)


def markdown_body_to_html(body):
    """Convert a markdown body to HTML, handling paragraphs and blockquotes."""
    parts = []
    lines = body.split("\n")
    i = 0

    while i < len(lines):
        line = lines[i]

        # Blockquote block: collect consecutive lines starting with >
        if line.startswith(">"):
            bq_paragraphs = []
            current_para = []
            while i < len(lines) and lines[i].startswith(">"):
                bq_line = lines[i][1:].lstrip()
                if bq_line == "":
                    if current_para:
                        bq_paragraphs.append(" ".join(current_para))
                        current_para = []
                else:
                    current_para.append(bq_line)
                i += 1
            if current_para:
                bq_paragraphs.append(" ".join(current_para))
            inner = "".join(f"<p>{inline_to_html(p)}</p>" for p in bq_paragraphs if p)
            parts.append(f'<div class="callout">{inner}</div>')
            continue

        # Skip blank lines
        if not line.strip():
            i += 1
            continue

        # Regular paragraph: collect until blank line or blockquote
        para_lines = []
        while i < len(lines) and lines[i].strip() and not lines[i].startswith(">"):
            para_lines.append(lines[i])
            i += 1
        parts.append(f"<p>{inline_to_html(' '.join(para_lines))}</p>")

    return "\n".join(parts)


def get_source(url):
    if not url:
        return ""
    try:
        domain = urlparse(url).netloc
        return re.sub(r"^www\.", "", domain)
    except Exception:
        return ""


def format_date_label(d):
    y, m, day = map(int, d.split("-"))
    return date(y, m, day).strftime("%b<br>%-d")


def load_entries(since):
    entries = []
    for path in VAULT_PATH.glob("*.md"):
        content = path.read_text(encoding="utf-8")
        meta, body = parse_frontmatter(content)
        entry_date = meta.get("date", "").strip("\"'")
        if not entry_date or entry_date < since:
            continue
        tags = meta.get("tags", [])
        if not isinstance(tags, list):
            tags = [tags] if tags else []
        entries.append({
            "title": path.stem,
            "date": entry_date,
            "url": meta.get("url", ""),
            "tags": tags,
            "body": body,
            "mtime": path.stat().st_mtime,
        })
    return entries


def main():
    since = (date.today() - timedelta(days=DAYS)).isoformat()
    since_fmt = (date.today() - timedelta(days=DAYS)).strftime("%b %-d")

    print(f"Loading entries since {since}...", file=sys.stderr)
    entries = load_entries(since)
    print(f"Found {len(entries)} entries.", file=sys.stderr)

    grouped = {}
    for entry in entries:
        grouped.setdefault(entry["date"], []).append(entry)

    latest_date = date.fromisoformat(max(grouped)) if grouped else date.today()
    today_fmt = latest_date.strftime("%b %-d, %Y")

    body_parts = []
    for d in sorted(grouped, reverse=True):
        entries_html = []
        for entry in sorted(grouped[d], key=lambda e: e["mtime"], reverse=True):
            title = html.escape(entry["title"])
            url = entry["url"]
            source = html.escape(get_source(url))
            tags_html = ""
            if entry["tags"]:
                chips = "".join(f'<span class="tag">{html.escape(t)}</span>' for t in entry["tags"])
                tags_html = f'<div class="entry-tags">{chips}</div>'
            title_html = f'<a href="{html.escape(url)}">{title}</a>' if url else title
            notes = markdown_body_to_html(entry["body"])
            notes_html = f'<div class="entry-notes">{notes}</div>' if notes else ""

            entries_html.append(f"""
  <div class="entry">
    <div class="entry-date">{format_date_label(d)}</div>
    <div class="entry-header">
      <div class="entry-title">{title_html}</div>
      {tags_html}
      <div class="entry-meta">{source}</div>
    </div>
    {notes_html}
  </div>""")

        body_parts.append(f"""
<div class="day">
  <div class="day-label">{format_date_label(d)}</div>
  {"".join(entries_html)}
</div>""")

    output = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<title>Biweekly News Digest · {since_fmt} – {today_fmt}</title>
<style>{CSS}</style>
</head>
<body>
<header>
  <h1>Biweekly News Digest</h1>
  <div class="range">{since_fmt} – {today_fmt}</div>
</header>
{"".join(body_parts)}
</body>
</html>"""

    today_str = date.today().strftime("%Y-%m-%d")
    out_path = Path(f"Digest {today_str}.html")
    out_path.write_text(output, encoding="utf-8")
    print(f"Written to {out_path}", file=sys.stderr)

    from weasyprint import HTML
    pdf_path = Path(f"Digest {today_str}.pdf")
    HTML(filename=str(out_path)).write_pdf(str(pdf_path))
    print(f"Written to {pdf_path}", file=sys.stderr)


if __name__ == "__main__":
    main()

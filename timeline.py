#!/usr/bin/env python3
"""Fetch last 14 days from Notion Biweekly News Digest and render a timeline HTML report."""

import html
import json
import sys
from datetime import date, timedelta
from pathlib import Path
import urllib.request

NOTION_TOKEN = Path("notion.txt").read_text().strip()
DATABASE_ID = "30523fc1-7201-80b2-9f25-e140dcf1d8f8"
NOTION_VERSION = "2022-06-28"
BASE_URL = "https://api.notion.com/v1"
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
.entry-notes p.note-heading {
    font-weight: bold;
    margin-top: 12px;
}
.entry-notes p.note-heading:first-child {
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
"""


def notion_request(method, path, body=None):
    url = BASE_URL + path
    data = json.dumps(body).encode() if body else None
    req = urllib.request.Request(url, data=data, method=method)
    req.add_header("Authorization", f"Bearer {NOTION_TOKEN}")
    req.add_header("Notion-Version", NOTION_VERSION)
    req.add_header("Content-Type", "application/json")
    with urllib.request.urlopen(req) as resp:
        return json.loads(resp.read())


def query_database(since: str):
    results = []
    cursor = None
    while True:
        body = {
            "page_size": 100,
            "filter": {"property": "Date", "date": {"on_or_after": since}},
            "sorts": [
                {"property": "Date", "direction": "descending"},
                {"timestamp": "last_edited_time", "direction": "descending"},
            ],
        }
        if cursor:
            body["start_cursor"] = cursor
        resp = notion_request("POST", f"/databases/{DATABASE_ID}/query", body)
        results.extend(resp["results"])
        if not resp.get("has_more"):
            break
        cursor = resp["next_cursor"]
    return results


def get_blocks(page_id: str):
    resp = notion_request("GET", f"/blocks/{page_id}/children")
    return resp.get("results", [])


def extract_text(rich_text):
    return "".join(rt["plain_text"] for rt in rich_text)


def rich_text_to_html(rich_text):
    parts = []
    for rt in rich_text:
        text = html.escape(rt["plain_text"])
        a = rt["annotations"]
        if a.get("bold"):
            text = f"<strong>{text}</strong>"
        if a.get("italic"):
            text = f"<em>{text}</em>"
        if a.get("strikethrough"):
            text = f"<s>{text}</s>"
        if a.get("code"):
            text = f"<code>{text}</code>"
        parts.append(text)
    return "".join(parts)


def blocks_to_html(blocks):
    parts = []
    for block in blocks:
        btype = block["type"]
        if btype == "callout":
            rt = block.get("callout", {}).get("rich_text", [])
            if not rt or not extract_text(rt).strip():
                continue
            inner = rich_text_to_html(rt)
            parts.append(f'<div class="callout">{inner}</div>')
            continue
        rt = block.get(btype, {}).get("rich_text", [])
        if not rt:
            continue
        if not extract_text(rt).strip():
            continue
        all_bold = all(r["annotations"]["bold"] for r in rt)
        inner = rich_text_to_html(rt)
        if all_bold:
            parts.append(f'<p class="note-heading">{inner}</p>')
        else:
            parts.append(f'<p>{inner}</p>')
    return "\n".join(parts)


def format_date_label(d: str):
    y, m, day = map(int, d.split("-"))
    return date(y, m, day).strftime("%b<br>%-d")


def main():
    since = (date.today() - timedelta(days=DAYS)).isoformat()
    since_fmt = (date.today() - timedelta(days=DAYS)).strftime("%b %-d")

    print(f"Fetching entries since {since}...", file=sys.stderr)
    pages = query_database(since)
    print(f"Found {len(pages)} entries.", file=sys.stderr)

    grouped = {}
    for page in pages:
        date_val = page["properties"]["Date"]["date"]
        if not date_val:
            continue
        d = date_val["start"]
        grouped.setdefault(d, []).append(page)

    latest_date = date.fromisoformat(max(grouped)) if grouped else date.today()
    today_fmt = latest_date.strftime("%b %-d, %Y")

    body_parts = []
    for d in sorted(grouped, reverse=True):
        entries_html = []
        for page in sorted(grouped[d], key=lambda p: p.get("last_edited_time", ""), reverse=True):
            title = html.escape(extract_text(page["properties"]["Title"]["title"]))
            url = page["properties"]["URL"]["url"] or ""
            source = html.escape(page["properties"]["Source"]["formula"].get("string", ""))
            raw_tags = page["properties"].get("Tags", {}).get("multi_select", [])
            tags_html = ""
            if raw_tags:
                chips = "".join(f'<span class="tag">{html.escape(t["name"])}</span>' for t in raw_tags)
                tags_html = f'<div class="entry-tags">{chips}</div>'

            title_html = f'<a href="{html.escape(url)}">{title}</a>' if url else title
            blocks = get_blocks(page["id"])
            notes = blocks_to_html(blocks)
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
    out_path.write_text(output)
    print(f"Written to {out_path}", file=sys.stderr)

    from weasyprint import HTML
    pdf_path = Path(f"Digest {today_str}.pdf")
    HTML(filename=str(out_path)).write_pdf(str(pdf_path))
    print(f"Written to {pdf_path}", file=sys.stderr)


if __name__ == "__main__":
    main()

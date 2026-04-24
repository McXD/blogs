#!/usr/bin/env python3
"""Export Notion Biweekly News Digest to an Obsidian-compatible Markdown vault.

Usage:
    python export_obsidian.py /path/to/vault          # last 14 days (default)
    python export_obsidian.py /path/to/vault --days 30
    python export_obsidian.py /path/to/vault --since 2026-01-01
"""

import argparse
import json
import re
import sys
from datetime import date, timedelta
from pathlib import Path
import urllib.request

NOTION_TOKEN = Path("notion.txt").read_text().strip()
DATABASE_ID = "30523fc1-7201-80b2-9f25-e140dcf1d8f8"
NOTION_VERSION = "2022-06-28"
BASE_URL = "https://api.notion.com/v1"


# ── Notion API ────────────────────────────────────────────────────────────────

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


# ── Text conversion ───────────────────────────────────────────────────────────

def extract_text(rich_text):
    return "".join(rt["plain_text"] for rt in rich_text)


def rich_text_to_md(rich_text):
    parts = []
    for rt in rich_text:
        text = rt["plain_text"]
        a = rt["annotations"]
        if a.get("bold"):
            text = f"**{text}**"
        if a.get("italic"):
            text = f"*{text}*"
        if a.get("strikethrough"):
            text = f"~~{text}~~"
        if a.get("code"):
            text = f"`{text}`"
        parts.append(text)
    return "".join(parts)


def blocks_to_md(blocks):
    parts = []
    for block in blocks:
        btype = block["type"]
        if btype == "callout":
            rt = block.get("callout", {}).get("rich_text", [])
            if not rt or not extract_text(rt).strip():
                continue
            parts.append(f"> {rich_text_to_md(rt)}")
            continue
        rt = block.get(btype, {}).get("rich_text", [])
        if not rt or not extract_text(rt).strip():
            continue
        all_bold = all(r["annotations"]["bold"] for r in rt)
        text = rich_text_to_md(rt)
        parts.append(f"**{text}**" if all_bold else text)
    return "\n\n".join(parts)


# ── Filename helpers ──────────────────────────────────────────────────────────

def sanitize(name: str, max_len: int = 60) -> str:
    """Strip characters that are invalid in filenames."""
    name = re.sub(r'[\\/:*?"<>|#\[\]]', "", name)
    name = re.sub(r"\s+", " ", name).strip()
    return name[:max_len].rstrip()


# ── Obsidian export ───────────────────────────────────────────────────────────

def export(pages, vault: Path):
    entries_dir = vault / "Digest" / "Entries"
    entries_dir.mkdir(parents=True, exist_ok=True)

    written = 0

    for page in pages:
        date_val = page["properties"]["Date"]["date"]
        if not date_val:
            continue
        d = date_val["start"]

        title = extract_text(page["properties"]["Title"]["title"])
        url = page["properties"]["URL"]["url"] or ""
        source = page["properties"]["Source"]["formula"].get("string", "")
        raw_tags = page["properties"].get("Tags", {}).get("multi_select", [])
        tags = [t["name"] for t in raw_tags]

        blocks = get_blocks(page["id"])
        notes_md = blocks_to_md(blocks)

        safe_title = sanitize(title)
        filepath = entries_dir / f"{d} - {safe_title}.md"

        # YAML frontmatter
        fm = ["---", f"date: {d}"]
        if source:
            fm.append(f"source: {source}")
        if url:
            fm.append(f"url: {url}")
        if tags:
            fm.append("tags:")
            for t in tags:
                fm.append(f"  - {sanitize(t)}")
        fm += ["---", ""]

        # Body
        body = []
        if url:
            body.append(f"# [{title}]({url})")
        else:
            body.append(f"# {title}")
        if source:
            body.append(f"*{source}*")
        if notes_md:
            body.append(notes_md)

        filepath.write_text("\n".join(fm) + "\n".join(body))
        written += 1

    print(f"Written {written} entry files → {entries_dir}", file=sys.stderr)


# ── CLI ───────────────────────────────────────────────────────────────────────

VAULT_CONFIG = Path("vault.txt")


def main():
    parser = argparse.ArgumentParser(description="Export Notion digest to Obsidian vault")
    parser.add_argument("vault", nargs="?",
                        help="Path to Obsidian vault root (falls back to vault.txt)")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--days", type=int, default=13,
                       help="How many days back to fetch (default: 13, i.e. last 14 days)")
    group.add_argument("--since", metavar="YYYY-MM-DD",
                       help="Fetch entries on or after this date")
    args = parser.parse_args()

    # Resolve vault path
    if args.vault:
        vault = Path(args.vault)
    elif VAULT_CONFIG.exists():
        vault = Path(VAULT_CONFIG.read_text().strip())
    else:
        parser.error("provide a vault path as argument, or create vault.txt with the path")

    if args.since:
        since = args.since
    else:
        since = (date.today() - timedelta(days=args.days)).isoformat()

    print(f"Vault: {vault}", file=sys.stderr)
    print(f"Fetching entries since {since} ...", file=sys.stderr)
    pages = query_database(since)
    print(f"Found {len(pages)} entries.", file=sys.stderr)

    export(pages, vault)


if __name__ == "__main__":
    main()

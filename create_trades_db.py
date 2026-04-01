"""
create_trades_db.py
-------------------
Creates a Trades database in the Notion workspace root and adds
a back-relation property to the existing News database.

Usage:
    pip install requests
    python create_trades_db.py

Configuration:
    Fill in the three variables in the CONFIG block below.
"""

import requests
import json

# ─────────────────────────────────────────
#  CONFIG  ← fill these in
# ─────────────────────────────────────────
NOTION_TOKEN = "ntn_b9659576833aHUDXQIaSuZ2OQ3pUQa4kfuuxmu9cloZ8UT"
NEWS_DB_ID = "30523fc1720180b29f25e140dcf1d8f8"  # 32-char, no dashes needed
CURRENCY     = "USD"   # "USD" or "JPY" — used as a label only
# ─────────────────────────────────────────

HEADERS = {
    "Authorization": f"Bearer {NOTION_TOKEN}",
    "Content-Type": "application/json",
    "Notion-Version": "2022-06-28",
}


def create_trades_db():
    url = "https://api.notion.com/v1/databases"

    payload = {
        "parent": {
            "type": "page_id",
            "page_id": "32623fc1-7201-800b-b444-c37c1428fd02",
        },
        "is_inline": False,
        "title": [{"type": "text", "text": {"content": "Trades"}}],
        "icon": {"type": "emoji", "emoji": "📈"},
        "properties": {
            # ── Identity ──────────────────────────────────────────────────
            "Ticker": {"title": {}},  # required title property
            "Trade Thesis": {"rich_text": {}},
            # ── Classification ────────────────────────────────────────────
            "Asset Class": {
                "select": {
                    "options": [
                        {"name": "US Equity", "color": "blue"},
                        {"name": "JP Equity", "color": "pink"},
                        {"name": "Crypto", "color": "orange"},
                        {"name": "FX / Macro", "color": "green"},
                        {"name": "Options", "color": "purple"},
                        {"name": "Other", "color": "gray"},
                    ]
                }
            },
            "Direction": {
                "select": {
                    "options": [
                        {"name": "Long", "color": "green"},
                        {"name": "Short", "color": "red"},
                    ]
                }
            },
            "Status": {
                "select": {
                    "options": [
                        {"name": "Open", "color": "blue"},
                        {"name": "Closed", "color": "gray"},
                        {"name": "Expired", "color": "orange"},
                    ]
                }
            },
            # ── Pricing ───────────────────────────────────────────────────
            "Entry Price": {"number": {"format": "number"}},
            "Current Price": {"number": {"format": "number"}},
            "Close Price": {"number": {"format": "number"}},
            # ── Position ──────────────────────────────────────────────────
            f"Position Size ({CURRENCY})": {"number": {"format": "number_with_commas"}},
            "Currency": {
                "select": {
                    "options": [
                        {"name": "USD", "color": "green"},
                        {"name": "JPY", "color": "red"},
                    ]
                }
            },
            # ── Risk management ───────────────────────────────────────────
            "Stop Loss": {"number": {"format": "number"}},
            "Target Price": {"number": {"format": "number"}},
            "Max Hold Days": {"number": {"format": "number"}},
            # ── Dates ─────────────────────────────────────────────────────
            "Entry Date": {"date": {}},
            "Close Date": {"date": {}},
            "Last Updated": {"date": {}},
            # ── P&L (formula) ─────────────────────────────────────────────
            # Notion formulas reference other properties by name.
            # Realized P&L % = (Close - Entry) / Entry * direction_sign * 100
            # Unrealized P&L % uses Current Price instead.
            # "Realized PnL %": {
            #     "formula": {
            #         "expression": (
            #             'if(or(empty(prop("Close Price")), empty(prop("Entry Price"))), 0, '
            #             'round(((prop("Close Price") - prop("Entry Price")) / prop("Entry Price")) '
            #             '* if(prop("Direction") == "Short", -1, 1) * 10000) / 100)'
            #         )
            #     }
            # },
            # f"Realized PnL ({CURRENCY})": {
            #     "formula": {
            #         "expression": (
            #             f'round(prop("Realized PnL %") / 100 * prop("Position Size ({CURRENCY})") * 100) / 100'
            #         )
            #     }
            # },
            # "Unrealized PnL %": {
            #     "formula": {
            #         "expression": (
            #             'if(or(empty(prop("Current Price")), empty(prop("Entry Price"))), 0, '
            #             'round(((prop("Current Price") - prop("Entry Price")) / prop("Entry Price")) '
            #             '* if(prop("Direction") == "Short", -1, 1) * 10000) / 100)'
            #         )
            #     }
            # },
            # f"Unrealized PnL ({CURRENCY})": {
            #     "formula": {
            #         "expression": (
            #             f'round(prop("Unrealized PnL %") / 100 * prop("Position Size ({CURRENCY})") * 100) / 100'
            #         )
            #     }
            # },
            # ── Relation to News DB ───────────────────────────────────────
            "News": {
                "relation": {
                    "database_id": NEWS_DB_ID,
                    "type": "dual_property",
                    "dual_property": {},  # Notion auto-creates the back-relation on News side
                }
            },
        },
    }

    response = requests.post(url, headers=HEADERS, data=json.dumps(payload))

    if response.status_code == 200:
        db = response.json()
        db_id = db["id"]
        db_url = db["url"]
        print("✅  Trades DB created successfully!")
        print(f"    ID  : {db_id}")
        print(f"    URL : {db_url}")
        print()
        print("Next steps:")
        print("  1. Open the DB in Notion and confirm all properties look correct.")
        print(
            "  2. Open your News DB — you should see a new 'Trades' back-relation property."
        )
        print(f"  3. Save the Trades DB ID for the MTM script: {db_id}")
        return db_id
    else:
        print(f"❌  Failed: {response.status_code}")
        print(response.text)
        return None


if __name__ == "__main__":
    create_trades_db()

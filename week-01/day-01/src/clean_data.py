"""Clean the local TWCS sample without publishing identifying fields."""
import csv
import re
from datetime import datetime, timezone
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"


def parse_date(value):
    date = datetime.strptime(value, "%a %b %d %H:%M:%S %z %Y")
    return date.astimezone(timezone.utc).isoformat()


def clean_text(text):
    text = text.replace("&amp;", "&").replace("&gt;", ">")
    text = re.sub(r"https?://\S+", "[URL]", text)
    text = re.sub(r"@\w+", "[USER]", text)
    text = re.sub(r"\d{5,}(?: +\d{3}\b){0,2}", "[NUMBER]", text)
    return " ".join(text.split())


def clean_rows(rows):
    seen = {}
    tweets = {}
    authors = {}
    result = []

    def tweet_key(value):
        if not value:
            return ""
        return tweets.setdefault(value, f"T{len(tweets) + 1}")

    for number, row in enumerate(rows, 1):
        if any(not (row.get(k) or "").strip() for k in
               ("tweet_id", "author_id", "created_at", "text", "inbound")):
            raise ValueError(f"Missing required value in record {number}")
        key = row["tweet_id"]
        if key in seen:
            if seen[key] != row:
                raise ValueError(f"Conflicting tweet ID in record {number}")
            continue
        seen[key] = row
        if row["inbound"] not in ("True", "False"):
            raise ValueError(f"Invalid inbound in record {number}")
        replies = (row.get("response_tweet_id") or "").split(",")
        parent = row.get("in_response_to_tweet_id") or ""
        if not all(re.fullmatch(r"[0-9]+", x) for x in [key, *replies, parent] if x):
            raise ValueError(f"Invalid tweet reference in record {number}")
        result.append({
            "tweet_id": tweet_key(key),
            "author_id": authors.setdefault(row["author_id"], f"A{len(authors) + 1}"),
            "inbound": row["inbound"],
            "created_at": parse_date(row["created_at"]),
            "text": clean_text(row["text"]),
            "response_tweet_id": ",".join(tweet_key(x) for x in replies),
            "in_response_to_tweet_id": tweet_key(parent),
        })
    return result


def export(source=DATA / "raw/sample.csv", target=DATA / "processed/clean.csv"):
    with source.open(encoding="utf-8-sig", newline="") as file:
        rows = clean_rows(csv.DictReader(file))
    if not rows:
        raise ValueError("Empty input")
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open("w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)
    print(f"Wrote {len(rows)} rows to {target.name}")


if __name__ == "__main__":
    export()

"""Print aggregate checks without exposing customer messages."""
import csv
import re
from datetime import datetime
from pathlib import Path

RAW = Path(__file__).resolve().parents[1] / "data/raw/sample.csv"
FORMAT = "%a %b %d %H:%M:%S %z %Y"


def valid_date(value):
    try:
        return datetime.strptime(value, FORMAT).strftime(FORMAT) == value
    except ValueError:
        return False


if __name__ == "__main__":
    with RAW.open(encoding="utf-8-sig", newline="") as file:
        rows = list(csv.DictReader(file))

    by_id = {r["tweet_id"]: r for r in rows}
    print("Rows", len(rows))
    for field in rows[0]:
        print(field, "blank", sum(not r[field].strip() for r in rows),
              "outer whitespace", sum(r[field] != r[field].strip() for r in rows))

    print("Extra duplicate records", len(rows) - len({tuple(r.values()) for r in rows}))
    print("Repeated IDs", len(rows) - len(by_id))
    print("Repeated texts", len(rows) - len({r["text"] for r in rows}))
    print("Invalid dates or format", sum(not valid_date(r["created_at"]) for r in rows))
    print("Invalid inbound", sum(r["inbound"] not in ("True", "False") for r in rows))
    print("Inbound", sum(r["inbound"] == "True" for r in rows))
    for field, pattern in {
        "tweet_id": r"[0-9]+", "author_id": r"[A-Za-z0-9_]+",
        "response_tweet_id": r"(?:[0-9]+(?:,[0-9]+)*)?",
        "in_response_to_tweet_id": r"[0-9]*"
    }.items():
        print("Invalid", field, sum(not re.fullmatch(pattern, r[field]) for r in rows))

    for field in ("response_tweet_id", "in_response_to_tweet_id"):
        links = [r[field].split(",") for r in rows]
        print(field, "outside sample", sum(any(x and x not in by_id for x in ids) for ids in links))
        print("Self links", sum(r["tweet_id"] in ids for r, ids in zip(rows, links)))
    print("Multiple replies", sum("," in r["response_tweet_id"] for r in rows))
    for pattern in (r"\s{2,}", r"[\r\n]", r"&amp;", r"&gt;", r"&\w+;",
                    r"@\w+", r"https?://", r"\S+@\S+", r"[^\x00-\x7f]"):
        print(pattern, sum(bool(re.search(pattern, r["text"])) for r in rows))
    stripped = [re.sub(r"https?://\S+|@\w+", "", r["text"]) for r in rows]
    print("Long numbers outside links and handles", sum(bool(re.search(r"\d{5,}", s)) for s in stripped))

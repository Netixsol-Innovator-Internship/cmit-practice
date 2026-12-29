import csv
from datetime import datetime

import pytest

from src.clean_data import DATA, clean_rows, clean_text, export, parse_date

ROW = dict(tweet_id="10", author_id="example", inbound="True",
           created_at="Wed Oct 11 06:55:44 +0000 2017", text="Hello",
           response_tweet_id="", in_response_to_tweet_id="")


def test_date_order():
    assert parse_date(ROW["created_at"]) == "2017-10-11T06:55:44+00:00"


def test_utc_conversion():
    assert parse_date("Wed Oct 11 01:00:00 +0500 2017") == "2017-10-10T20:00:00+00:00"


def test_optional_links():
    row = clean_rows([ROW])[0]
    assert row["response_tweet_id"] == row["in_response_to_tweet_id"] == ""


@pytest.mark.parametrize("changes", [
    {"text": "  "}, {"created_at": "invalid"}, {"inbound": "maybe"}, {"tweet_id": "abc"}
])
def test_invalid_input(changes):
    with pytest.raises(ValueError):
        clean_rows([ROW | changes])


def test_duplicates():
    assert len(clean_rows([ROW, ROW.copy()])) == 1
    with pytest.raises(ValueError, match="Conflicting"):
        clean_rows([ROW, ROW | {"text": "Different"}])


def test_spacing():
    assert clean_text("  Hello\n  there! 😊 ") == "Hello there! 😊"


def test_entities():
    assert clean_text("A &amp; B &gt; C") == "A & B > C"


def test_masking():
    assert clean_text("@example 12345 https://example.org") == "[USER] [NUMBER] [URL]"
    assert clean_text("Call 12345 678 901 option 2") == "Call [NUMBER] option 2"


def test_links():
    first, second = clean_rows([ROW | {"response_tweet_id": "11,12"},
                                ROW | {"tweet_id": "11", "in_response_to_tweet_id": "10"}])
    assert second["in_response_to_tweet_id"] == first["tweet_id"] != "10"
    assert first["response_tweet_id"].split(",") == [second["tweet_id"], "T3"]
    assert first["author_id"] == second["author_id"] != "example"


@pytest.mark.skipif(not (DATA / "raw/sample.csv").exists(), reason="Local TWCS sample required")
def test_sample_export(tmp_path):
    target = tmp_path / "clean.csv"
    export(target=target)
    with target.open(encoding="utf-8", newline="") as file:
        rows = list(csv.DictReader(file))
    with (DATA / "raw/sample.csv").open(encoding="utf-8-sig", newline="") as file:
        raw = list(csv.DictReader(file))
    assert len(raw) == len(rows) == len({r["tweet_id"] for r in rows}) == 93
    for original, row in zip(raw, rows):
        assert datetime.fromisoformat(row["created_at"]) == datetime.strptime(
            original["created_at"], "%a %b %d %H:%M:%S %z %Y")
        assert row["inbound"] == original["inbound"]
        text = row["text"]
        assert text and text == " ".join(text.split())
        assert not any(token in text for token in ("@", "https://", "http://", "&amp;", "&gt;"))
    assert sum(not r["response_tweet_id"] for r in rows) == 28
    assert sum(not r["in_response_to_tweet_id"] for r in rows) == 25

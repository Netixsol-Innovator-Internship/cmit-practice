# Day 1 — Preparing customer support messages

The goal was to clean the trainer's [TWCS sample](https://www.kaggle.com/datasets/thoughtvector/customer-support-on-twitter) while protecting customer details. I used the existing week-01/day-01 folder on Windows, Python 3.12.2, the standard library, pytest 8.4.2 and Git. GPU work was separate from the CSV task.

## Repeat the run

From this directory in PowerShell, put the trainer's sample at `data/raw/sample.csv`. Create the environment once if needed.

```powershell
py -3.12 -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe src/inspect_data.py
.venv\Scripts\python.exe src/clean_data.py
.venv\Scripts\python.exe -m pytest -q
```

In the sandbox the launcher could not locate Python. The existing repository interpreter worked with `..\..\.venv\Scripts\python.exe -m venv .venv`.

## Decisions

The [inspection](data_quality_report.md) found 93 unique tweets. Dropping every row with a blank field would remove useful messages. The 28 missing reply lists and 25 missing parent IDs describe conversation structure, so I left them blank. Seven tweets had more than one reply.

I replaced IDs in order of first appearance and reused each tweet key in the reply columns. I masked mentions, links and a grouped number, collapsed whitespace and preserved case, punctuation and emoji. My extra rule decodes two HTML escapes in eight messages. This keeps an ampersand from appearing as the word “amp” during later text analysis. The test uses a short synthetic example.

Both CSVs stay out of Git. The output is pseudonymized. Names, dates or details in the messages could still identify someone.

## Debugging the date

The source uses an English month abbreviation. After parsing it, I deliberately used `date.replace(month=date.day, day=date.month)` to reverse the two fields. I added `test_date_order` and ran `python -m pytest -q -k date_order`.

```text
Expected  2017-10-11T06:55:44+00:00
Actual    2017-11-10T06:55:44+00:00
1 failed in 0.16s
```

Both dates exist. Checking only whether parsing succeeded would miss the mistake. I removed the swap, kept the original month and day and converted the timestamp to UTC. The same test then reported `1 passed, 12 deselected in 0.08s`.

## Final checks

All 13 cases passed locally. They cover date order and offset conversion, blanks, invalid input, duplicates, conflicting IDs, whitespace, HTML, privacy masks, reply links and the exported sample. The sample test skips when the private CSV is absent. It checked all 93 timestamps against the original and confirmed the blank counts.

Two runs produced identical files at `data/processed/clean.csv` with 93 rows and seven columns. The raw SHA-256 stayed `22A2ABA84EF3B19CEB0AA452161474E9DB541B9C706F205645412A735E1F7F38`.

Reviewing the masked text revealed a [partial number](recovery-log.md). Checking the whole pattern mattered even after the first tests passed.

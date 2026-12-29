# day-01

### my understanding of data cleaning
first i inspected the raw sample before changing anything.
then i cleaned the messages and wrote a cleaned csv.
after that i ran tests to check the cleaning.
raw sample → inspect it → clean it → write a cleaned csv → run tests.

today i worked with the trainer twcs sample. it has 93 tweets.
i wanted to clean the messages without losing the reply links, and hide stuff like account names and phone numbers.
cleaning should keep the conversation structure. hiding a name or number should not break who replied to whom.

### how i run it
i put the sample at `data/raw/sample.csv` and ran these from this folder in powershell:

```powershell
py -3.12 -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe src/inspect_data.py
.venv\Scripts\python.exe src/clean_data.py
.venv\Scripts\python.exe -m pytest -q
```

the first command did not work in my sandbox. `py -3.12` could not find python, so i used the existing interpreter at `..\..\.venv\Scripts\python.exe` to set up the env instead.

### what i noticed and changed
i checked the file first. the full notes are in `data_quality_report.md`.
some tweets had no reply list or no parent tweet id. i left those blank. i did not want to guess ids.
7 tweets had more than one reply, so i kept all of them.

i gave tweet and author ids simple local labels, and used the same labels in the reply links.
i hid mentions, links and the one grouped number i found.
i cleaned extra spaces and line breaks, but left case, punctuation and emoji as they were.
a few messages had `&amp;` or `&gt;`, so i changed those back to `&` and `>`.

even after masking, the message text or date might still show who wrote it. so i kept both csv files out of git.

### a mistake i caught
i swapped the month and day by mistake when i changed the timestamps to utc. the test caught it.
the wrong date still looked valid, so just checking if a date can be read is not enough.
i fixed the order and the test passed.

### what i checked
all 13 tests passed on my machine.
they check dates, missing or invalid values, duplicate ids, text cleanup, masking, reply links and the exported sample.
the sample test skips if the local csv is missing.

i ran the export twice and got the same 93-row, 7-column file both times.
when i looked through the cleaned messages, i saw that part of one grouped number was still showing.
i wrote that fix in `recovery-log.md`.

### what i learned
i should inspect the data before cleaning it.
i should not guess missing ids.
a passing test is useful, but i also need to look at the actual cleaned text.

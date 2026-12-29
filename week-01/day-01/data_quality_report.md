# TWCS sample inspection

Run `python src/inspect_data.py` from the Day 1 directory. Counts refer to records in the supplied sample, not the full dataset. Categories overlap. Examples below are synthetic.

| Column or check | Records | Decision |
|---|---:|---|
| Entire file | 93 | Keep all seven fields and the original row order. |
| Duplicate rows, repeated tweet IDs, repeated messages | 0 each | Skip exact repeats if encountered. Stop on conflicting versions of one ID. |
| Missing tweet_id, author_id, inbound, created_at or text | 0 each | Stop for review if any required value is blank. |
| Outer whitespace | 0 in every field | No separate repair needed. |
| tweet_id and author_id | 0 malformed in either | Tweet keys are numeric strings. Authors include account names and numeric labels. Replace with consistent local keys for 93 tweets and 42 distinct authors. |
| inbound | 49 True, 44 False, 0 invalid | Keep customer and support directions. Check the two literal values explicitly. |
| created_at | 0 invalid or inconsistent | All 93 use the same Twitter timestamp with an offset. Export as ISO 8601 UTC. |
| response_tweet_id | 28 blank, 7 multi-value, 6 referencing tweets outside the sample | This lists replies. Keep blanks and every comma-separated reference, including external ones. |
| in_response_to_tweet_id | 25 blank, 2 outside the sample | This identifies the parent. An absent parent reference needs no invented ID. |
| Both reference fields | 0 malformed, 0 self-links in each | Use the same key mapping as tweet_id. |
| text | 8 with repeated whitespace, 2 with line breaks | Collapse whitespace so each message fits one line. |
| text | 5 with `&amp;`, 3 with `&gt;` | Decode these two escapes once. For example, `A &amp; B` becomes `A & B`. |
| text | 92 with mentions, 26 with web links | Replace handles and URLs with [USER] and [URL]. |
| text | 1 long number outside handles and links, 0 email-like matches | Mask the whole observed five-three-three digit pattern with [NUMBER]. |
| text | 15 with non-ASCII characters | Preserve Unicode, including emoji. |

The sample only covers part of each conversation. Missing links do not establish that nobody replied. Free text and timestamps may still identify people. Keep both CSVs local.

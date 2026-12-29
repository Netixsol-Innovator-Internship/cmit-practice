# twcs sample - what i found

### why i checked first
i checked the sample before cleaning it. it has 93 records.
these counts are only for this sample, not the full dataset.
some checks overlap, so one record can show up in more than one row.
the examples here are made up.
to run the check again, use `python src/inspect_data.py` from the day-01 folder.

### what i found
| what i checked | what i found | what i did |
|---|---:|---|
| whole file | 93 rows | i kept all 7 columns and the original row order. |
| duplicate rows, tweet ids and messages | none found | if an exact duplicate comes up, i skip it. if the same tweet id has different data, i stop and check it. |
| required fields (tweet_id, author_id, inbound, created_at, text) | no blanks found | cleaning stops if one of these is missing. |
| extra spaces around values | none found | nothing extra to clean here. |
| tweet and author ids | all looked fine | tweet ids are numbers. author ids have names and numeric labels. i replaced them with local labels for 93 tweets and 42 authors. |
| inbound | 49 True, 44 False | i kept both customer and support messages. i checked the values were exactly True or False. |
| created_at | all 93 were valid | the timestamps had time-zone offsets, so i converted them to utc. |
| response_tweet_id | 28 blank; 7 had more than one reply; 6 pointed outside this sample | this field lists replies. i kept blanks and every reply id, even if the reply is not in this sample. |
| in_response_to_tweet_id | 25 blank; 2 pointed outside this sample | this field points to the parent tweet. i left missing links blank. i did not make up ids. |
| conversation links | no bad ids or self-links | i used the same local labels for links as for tweet ids. |
| message spacing | 8 had extra spaces; 2 had line breaks | i cleaned extra spaces so each message is on one line. |
| html text | 5 had `&amp;`; 3 had `&gt;` | i changed these back once. like `A &amp; B` becomes `A & B`. |
| mentions and web links | 92 had mentions; 26 had links | i replaced handles with [USER] and links with [URL]. |
| long numbers and email-like text | 1 long number; no email-like matches | i hid the 5-3-3 digit number with [NUMBER]. |
| unicode and symbols | 15 messages had non-ascii text | i kept these, including emoji. |

### what this means
this file only has part of each conversation, so a missing reply link does not mean nobody replied.
hiding ids and phone numbers also does not make the text fully anonymous.
the message or date could still identify someone, so i kept both csv files local.

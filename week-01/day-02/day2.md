# day-02

i wanted to see how a model reads the same message in english, roman urdu and urdu. i counted tokens, tried a second tokenizer, checked next token guesses, and then estimated shop usage.

## prediction

i think roman urdu may use the most tokens. people write it with different spellings, and its words are often not in the tokenizer vocab. for example the same word can be written as "kya", "kia", or "kiya".

roman urdu also has a lot of informal writing, mixed english words, and spelling changes. because of this, the tokenizer may split many words into smaller parts, so the total tokens can get higher.

## task 2: my 10 sentences

i wrote 10 everyday sentences in `data.csv`. each one has english, roman urdu and urdu with the same meaning. i counted tokens with `o200k_base` using `count_tokens.py`, and saved the result in `my_token_counts.csv`.

the totals were:

- english: 62 tokens
- roman urdu: 100 tokens
- urdu: 89 tokens

so roman urdu used the most tokens in my sentences. this matched my first guess, but it is only for this tokenizer and these 10 lines.

## task 3: shop sentences

i kept the clothing shop sentences separate in `shop.csv`. i counted those with the same tokenizer and saved them in `shop_counts.csv`.

the totals were:

- english: 68 tokens
- roman urdu: 94 tokens
- urdu: 117 tokens

here urdu used the most tokens. so my guess can change depending on the sentences.

## task 4: 4 words

i compared 4 words in all 3 forms. that is 12 entries. the counts are in `spelling_comparison.csv`.

| word | english | roman urdu | urdu |
| --- | ---: | ---: | ---: |
| yes | yes: 1 | haan: 1 | ہاں: 2 |
| no | no: 1 | nahi: 2 | نہیں: 2 |
| water | water: 1 | paani: 2 | پانی: 2 |
| tomorrow | tomorrow: 2 | kal: 1 | کل: 1 |

short english words were often 1 token. roman urdu and urdu were not always higher. it depended on the word. like `kal` and `کل` were 1 token, but `tomorrow` was 2.

## task 5: second tokenizer

i counted the same sentences again with `cl100k_base`. i did not change the text, so the comparison stays fair.

| set | english | roman urdu | urdu |
| --- | ---: | ---: | ---: |
| my sentences, o200k_base | 62 | 100 | 89 |
| my sentences, cl100k_base | 63 | 110 | 270 |
| shop sentences, o200k_base | 68 | 94 | 117 |
| shop sentences, cl100k_base | 69 | 100 | 300 |

english stayed almost the same. urdu went up a lot with `cl100k_base`. so the tokenizer matters, especially for urdu script.

## task 6: next tokens

i used the small `distilgpt2` model in `next_words.py`. i did not type the guesses myself. the results are in `next_word_predictions.csv`.

these are next tokens, not always full words. many of them start with a space.

| prompt | top 5 next tokens |
| --- | --- |
| I want to buy | ` a` (0.205), ` the` (0.072), ` my` (0.040), ` this` (0.038), ` something` (0.035) |
| What is the price | ` of` (0.380), ` you` (0.106), ` that` (0.074), ` for` (0.056), `?` (0.051) |
| Please deliver | ` to` (0.113), `.` (0.062), ` a` (0.055), ` your` (0.048), ` the` (0.048) |

i noticed the model sometimes just picks a space, a mark like `?`, or a small piece of text.

## task 7: daily and monthly tokens

the shop gets 200 messages a day. i used the average input length from the 10 shop sentences with `o200k_base`. for output i counted 3 sample shop replies and used that average. i used 30 days for a month.

| language | avg input | avg output | daily total | monthly total |
| --- | ---: | ---: | ---: | ---: |
| english | 6.8 | 6.33 | 2627 | 78800 |
| roman urdu | 9.4 | 9.33 | 3747 | 112400 |
| urdu | 11.7 | 12.0 | 4740 | 142200 |

daily total = 200 x (avg input + avg output). monthly total = daily total x 30. the full numbers are in `daily_token_calculation.csv`.

## what i learned

the same meaning can take a different number of tokens in each language. my first guess was right for my own sentences, but the shop sentences used more tokens in urdu. the second tokenizer made urdu much more expensive. i also saw that a model predicts the next token, and that token is not always a complete word.

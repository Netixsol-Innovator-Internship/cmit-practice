# day-02 complete notes

### what this file is
these notes explain my day-02 work in simple words.
i only wrote what i actually did, from my scripts, csv files and results.
models do not read words directly. models read tokens, so this day was about tokenization and next-token prediction.

### technologies i used
i used python 3.12 in a local `.venv`.
i used the `csv` library to read and write csv files.
i used `tiktoken` to count tokens. this library does not generate text. it only splits text into tokens.
i used `o200k_base` as the first tokenizer and `cl100k_base` as the second tokenizer.
i used `transformers` and `torch` to load `distilgpt2` and get next-token guesses.
day-02 does not have a `requirements.txt`. the packages are installed in `.venv`.

### how tokenization works
a tokenizer splits text into tokens. a token can be a full word, a word piece, a space plus a word, or punctuation.
example from my first everyday sentence with `o200k_base`:
`Where are you right now?` became 6 tokens: `Where`, ` are`, ` you`, ` right`, ` now`, `?`

the same meaning in roman urdu used more tokens:
`Aap is waqt kahan hain?` became 8 tokens. `Aap` was split into `A` and `ap`.

tokenization depends on vocabulary. if a word is common, it may stay as one token. if a word is uncommon, it may split into smaller pieces.
my code counted tokens like this: `len(encoding.encode(text))`.
i did not call the openai api. i only counted tokens locally.

### which data i used
i used different data for different tasks.
- `data.csv`: 10 everyday sentences, for task 2 and task 5
- `shop.csv`: 10 shop sentences, for task 3, task 5 and task 7 input
- 4 words in `count_tokens.py`: for task 4
- 3 shop replies in `count_tokens.py`: for task 7 output
- 3 english prompts in `next_words.py`: for distilgpt-2

### task 2 and task 3
on my 10 everyday sentences with `o200k_base`:
- english: 62
- roman urdu: 100
- urdu: 89

roman urdu used the most tokens here. this matched my first guess.

on the 10 shop sentences with `o200k_base`:
- english: 68
- roman urdu: 94
- urdu: 117

here urdu used the most tokens. so the result can change with the sentences.

### task 4
i compared yes, no, water and tomorrow in all 3 languages.
short english words were often 1 token, but not always.
`tomorrow` was 2 tokens. `kal` and `کل` were 1 token with `o200k_base`.
the counts are in `spelling_comparison.csv`.

### task 5
i counted the same sentences again with `cl100k_base`. i did not change the text.

| set | english | roman urdu | urdu |
| --- | ---: | ---: | ---: |
| my sentences, o200k_base | 62 | 100 | 89 |
| my sentences, cl100k_base | 63 | 110 | 270 |
| shop sentences, o200k_base | 68 | 94 | 117 |
| shop sentences, cl100k_base | 69 | 100 | 300 |

english stayed almost the same. urdu went up a lot with `cl100k_base`.
this happened because that tokenizer splits some urdu text into more pieces.
token count always belongs to a specific tokenizer.

### my counting code
`count_tokens.py` does the counting tasks.
it reads `data.csv` and `shop.csv`.
it counts each language with both tokenizers.
it writes `my_token_counts.csv`, `shop_counts.csv`, `spelling_comparison.csv` and `daily_token_calculation.csv`.

### distilgpt-2
after tokenization, i used `distilgpt2` in `next_words.py`.
the model first turns the prompt into tokens.
then it predicts what token is likely to come next.
i saved the top 5 next tokens in `next_word_predictions.csv`.

| prompt | top next token |
| --- | --- |
| I want to buy | ` a` (0.205) |
| What is the price | ` of` (0.380) |
| Please deliver | ` to` (0.113) |

these predictions are not always complete words. a token can also be a word piece or punctuation.
this helped me understand how language models use tokens to predict what comes next.

### shop usage
the shop gets 200 messages a day. i used 30 days for a month.
i used average shop input from `shop.csv` and average output from 3 sample replies.
with `o200k_base`, monthly totals were:
- english: 78800
- roman urdu: 112400
- urdu: 142200

this is an estimate. it helps me think about cost. more tokens usually means more usage.

### why this matters
in real ai work, tokens affect cost, context length and speed.
if urdu uses more tokens for the same meaning, urdu messages can become more expensive.
in rag, chunk size is often counted in tokens, so the tokenizer matters.
in an agent, each tool result adds more tokens, and the model still writes by predicting the next token.

### what i learned
the same meaning can take a different number of tokens in each language.
my first guess was right for my own sentences, but the shop sentences used more tokens in urdu.
the second tokenizer made urdu much more expensive.
a model predicts the next token, and that token is not always a complete word.

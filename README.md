# cmit-practice
CM IT Internship – Python practice and data cleaning tasks

## Week 01

- **day 01 — Data cleaning:** Inspected and cleaned the TWCS sample, masked account details and phone numbers, kept reply links, and checked the work with 13 passing tests.

### my understanding of data cleaning
first i inspected the raw twcs sample. it has 93 tweets.
then i cleaned the messages, wrote a cleaned csv, and ran tests.
i hid mentions, links and phone numbers, but i kept the reply links.
i did not guess missing ids. if a reply link was blank, i left it blank.
cleaning is not only about making text look tidy. i also need to keep the conversation structure and check the actual cleaned messages.

- **day 02 — How an LLM reads text:** I compared token counts for English, Roman Urdu and Urdu, tried two tokenizers, and used DistilGPT-2 to predict the next token.

### my understanding of tokenization
first i made a prediction by myself about which language would use more tokens: English, Urdu or Roman Urdu.
then i tested my prediction using real data of my everyday used words. i separated the same type of sentences into three languages: English, Urdu and Roman Urdu.
i used different tokenizers to check which language uses more tokens and how token counts change with each tokenizer.
models do not read words directly. models read tokens, so we use tokenization before processing text.
i used the `tiktoken` OpenAI library to compare different tokenizers, including `o200k_base` and `cl100k_base`.
tokenization also depends on vocabulary. if a word or its pieces are common in a tokenizer's vocabulary, it may not split the word further. if a word is uncommon, it may split it into smaller pieces.
both tokenizers gave different token counts. `cl100k_base` used more tokens for Urdu and Roman Urdu in my results because it splits some text into more pieces.
token count always belongs to a specific tokenizer. the same text can have different token counts with different tokenizers.
### distilgpt-2
after tokenization, i used `distilgpt-2` to predict the next token based on the given text.
it predicts what token is likely to come next. these predictions are not always complete words because a token can also be a word piece or punctuation.
this helped me understand how language models use tokens to predict what comes next.
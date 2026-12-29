# day-02 data notes

### how i used data
i did not put all text into one file. i used different data for different tasks.
input data is the text i counted or gave to the model.
result files are what the scripts wrote after counting or predicting.

### my everyday sentences
i wrote 10 everyday sentences in `data.csv`.
each row has the same meaning in english, roman urdu and urdu.
example:
- english: Where are you right now?
- roman urdu: Aap is waqt kahan hain?
- urdu: آپ اس وقت کہاں ہیں؟

i used this file for task 2. i counted the tokens and saved the result in `my_token_counts.csv`.
i used the same file again in task 5, when i counted with the second tokenizer.
i did not use this file for distilgpt-2 or for the shop monthly estimate.

### shop sentences
i wrote 10 clothing shop customer sentences in `shop.csv`.
i kept them separate from my personal messages.
i used this file for task 3. i saved the result in `shop_counts.csv`.
i used the same file again in task 5.
i also used this file in task 7, to get the average input length of a shop message.

### 4 words
the 4 words were not in a csv. i wrote them inside `count_tokens.py`.
i compared yes, no, water and tomorrow in english, roman urdu and urdu. that is 12 entries.
i saved the counts in `spelling_comparison.csv`.

### shop replies
the 3 shop replies were also written inside `count_tokens.py`.
they are sample answers from the shop, like `Your order is confirmed.`
i used them only in task 7, to estimate average output length.
`shop.csv` is customer input. the replies are assumed shop output.

### distilgpt-2 prompts
distilgpt-2 did not read `data.csv` or `shop.csv`.
i gave it 3 short english prompts in `next_words.py`:
- I want to buy
- What is the price
- Please deliver

the model guesses were saved in `next_word_predictions.csv`.

### shop usage numbers
for task 7 i used:
- average input from the 10 shop sentences
- average output from the 3 shop replies
- 200 messages a day
- 30 days in a month

i saved the estimate in `daily_token_calculation.csv`.
i did not use my everyday sentences for this shop estimate.

### result files
these files are outputs. i did not use them as new input:
- `my_token_counts.csv`
- `shop_counts.csv`
- `spelling_comparison.csv`
- `daily_token_calculation.csv`
- `next_word_predictions.csv`

# day-02 distilgpt-2 notes

### what i did
after tokenization, i used `distilgpt2` to predict the next token based on the given text.
i loaded the model in `next_words.py`. i did not type the guesses myself.
the results are in `next_word_predictions.csv`.

### the prompts
i used 3 short english prompts:
- I want to buy
- What is the price
- Please deliver

distilgpt-2 is an english model, so i only used english prompts for this task.
it did not read my sentence csv files.

### how the model works
the model first turns the prompt into tokens.
then it looks at the tokens so far and predicts what token is likely to come next.
it gives a score to every token in its vocabulary. then the scores become probabilities.
i saved the top 5 next tokens for each prompt.
this is next-token prediction. a language model writes by predicting the next token, then the next one, and so on.

### what it predicted
| prompt | top 5 next tokens |
| --- | --- |
| I want to buy | ` a` (0.205), ` the` (0.072), ` my` (0.040), ` this` (0.038), ` something` (0.035) |
| What is the price | ` of` (0.380), ` you` (0.106), ` that` (0.074), ` for` (0.056), `?` (0.051) |
| Please deliver | ` to` (0.113), `.` (0.062), ` a` (0.055), ` your` (0.048), ` the` (0.048) |

### what i noticed
these predictions are not always complete words. a token can also be a word piece or punctuation.
many of them start with a space, like ` a` and ` of`.
after `What is the price`, the model was more sure about ` of`.
after `Please deliver`, the model was less sure. a full stop `.` was also in the top guesses.
i noticed the model sometimes just picks a space, a mark like `?`, or a small piece of text.

### what this helped me understand
this helped me understand how language models use tokens to predict what comes next.
distilgpt-2 uses its own tokenizer. that tokenizer is not the same as `o200k_base` or `cl100k_base`.

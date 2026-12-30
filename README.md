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

- **day 03 — Running a local LLM:** I loaded Qwen3.5-2B and Qwen3.5-4B on a Kaggle Tesla T4, compared speed and GPU memory, tested temperature, recovered from an invalid temperature, and checked business research answers.

### my understanding of running the model
first i checked the gpu. then i loaded qwen3.5-2b and asked it a simple business question.
i wanted to see how the model actually answers, how long it takes, and how much gpu memory it uses.
after that i loaded the bigger qwen3.5-4b model and asked the same question.
then i tested both models with 10 business questions in english, roman urdu and urdu.
i also tried different temperature values, and i planted a wrong temperature on purpose to see if the code can recover.
i ran this on kaggle with a tesla t4 gpu. pytorch showed about 14.56 gb of gpu memory.

### loading and comparing the models
qwen3.5-2b used 9.19 gb of gpu memory after the float16 load. one clothing business question took 9.64 seconds.
qwen3.5-4b used 14.13 gb, which is almost the full t4. the same question took 13.0 seconds.
4b started with a thinking process, and because the limit was 150 new tokens, it never reached the actual business advice.
on the 10 questions, 2b averaged 9.75 seconds and 4b averaged 13.06 seconds.
a bigger model is not always better for my setup. 2b was lighter and in this test it answered more directly.

### temperature and faults
i used 2b for the temperature test. at 0.1 the answers looked more stable. at 1.2 the wording got looser and sometimes strange.
so higher temperature made the reply more random. lower temperature felt safer for business advice.
then i tested an invalid temperature of -1 on purpose. the model failed with a valueerror.
the code caught the error, changed the temperature to 0.7, and ran the question again. this time it gave a normal answer.

### business research
i saved 10 clothing businesses from faisalabad myself. these were shops i collected, not names made by the model.
then i asked 2b to find 10 business opportunities in faisalabad and not invent real names or contact details.
the model said it could not verify real businesses, so it gave general types. it also wrote some local details that did not look right.
so i would not trust the model by itself for real business names or local facts. i still need to check the information myself.
i also noticed language mistakes in 4b thinking notes, like calling a roman urdu question hindi, and treating kapron as saree.
i should check the model output myself, especially for roman urdu, urdu and local business research.
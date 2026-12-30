# day-03

### my understanding of running the model
first i checked the gpu. then i loaded qwen3.5-2b and asked it a simple business question.
i wanted to see how the model actually answers, how long it takes, and how much gpu memory it uses.
after that i loaded the bigger qwen3.5-4b model and asked the same question.
then i tested both models with 10 business questions in english, roman urdu and urdu.
i also tried different temperature values, and i planted a wrong temperature on purpose to see if the code can recover.

the work is in `day-03-task.ipynb`. i ran it on kaggle with a tesla t4 gpu. pytorch showed about 14.56 gb of gpu memory.
`nvidia-smi` also showed 2 tesla t4 gpus, and nothing was running on them at the start.

### checking the model config
before loading the full model, i downloaded the qwen3.5-2b config file and looked at it.
the architecture is `Qwen3_5ForConditionalGeneration`.
it has 24 layers, hidden size 2048, 8 attention heads, and a vocab size of 248320.
the layers use both linear attention and full attention. the max sequence length is 262144.
this model can also take images, but today i only used text.

i installed transformers, accelerate, bitsandbytes and sentencepiece. transformers version was 5.20.2.

### loading qwen3.5-2b
first i loaded the 2b model with bfloat16. it loaded successfully.
then i loaded it again with float16, and i used that for the rest of the tests.
after this load, the model used 9.19 gb of gpu memory. it was running on cuda:0.

i asked: how can a small clothing business attract more customers?
the model gave a long guide about online presence, community and customer experience.
the answer stopped after 150 new tokens, so i did not see the full reply.
generation also showed warnings that `causal_conv1d` and `flash-linear-attention` were not installed, so it used a slower fallback.

i ran the same question again and also measured time and memory.
this time the answer took 9.64 seconds. peak gpu memory was 9.22 gb.
the second answer was similar, but not exactly the same. that makes sense because i used sampling with temperature 0.7.

### loading qwen3.5-4b
then i loaded qwen3.5-4b. it used 14.13 gb of gpu memory, which is almost the full t4.
i asked the same clothing business question.
this time the 4b model did not start with a normal answer. it started with "here's a thinking process" and then listed how it was analysing the question.
because the limit was 150 tokens, it never reached the actual business advice.
the reply took 13.0 seconds. peak gpu memory was 14.17 gb.

so 4b was slower and used more memory. on this short token limit, 2b actually gave a more useful answer for me.

### 10 business questions
i wrote 10 questions. 4 in english, 3 in roman urdu and 3 in urdu.
they were about attracting customers, increasing sales, keeping customers and promoting on social media.

first i ran all 10 on 4b.
every answer started with a thinking process. the times stayed around 13 seconds. gpu memory stayed at 14.17 gb.
i also noticed two language mistakes in the thinking text.
for the roman urdu question `Chotay business ke customers kaise barhayein?`, it said the question was in hindi.
for `Online kapron ka business zyada sales kaise kar sakta hai?`, it treated kapron as saree.
i saved the 4b results in `qwen_4b_results.csv` on kaggle.

after that i deleted the 4b model and cleared gpu memory. allocated memory went down to 3.07 gb.
then i ran the same 10 questions on 2b.
each answer took around 9.5 to 9.8 seconds.
this time the gpu memory number was 3.09 gb, not 9.19 gb like the first 2b load.
i noticed the difference, but i did not fully work out why the later number was lower.
i saved the 2b results in `qwen_2b_results.csv`.

| metric | qwen 2b | qwen 4b |
| --- | ---: | ---: |
| total answers | 10 | 10 |
| average response time (s) | 9.75 | 13.06 |
| average gpu memory (gb) | 3.09 | 14.17 |

### temperature test
i used 2b for this test, because 4b was already removed.
i asked 3 questions, and for each one i tried temperature 0.1 and 1.2.
so i got 6 answers.

at 0.1 the answers looked more stable and organised. they started with a clear point and then listed steps.
at 1.2 the wording got looser.
for the clothing sales question it said "less about scaling the business and all the time into a giant", which did not sound natural.
for the customer satisfaction question it even said "generic emails scream transactional, not molecular", which is a strange phrase.
so higher temperature made the reply more random. lower temperature felt safer for business advice.
i saved these answers in `temperature_results.csv`.

### a fault i planted
then i tested an invalid temperature of -1 on purpose.
the model failed with a `ValueError`.
the code caught the error, changed the temperature to 0.7, and ran the question again.
this time it gave a normal answer. i saved the recovery note in `fault_recovery.txt`.

### business research
i first made an empty csv template for potential businesses.
then i saved 10 clothing businesses from faisalabad, with name, type, location, phone, email, website and a possible opportunity.
these were shops i collected myself, not names made by the model.
i saved them in `potential_businesses.csv`.

i also asked 2b to act as a business research assistant and find 10 opportunities in faisalabad.
i told it not to invent real names or contact details.
the model said it could not verify real businesses, so it gave general types like a small food place, a repair shop and an e-waste centre.
it also wrote some details that did not look right, like people in faisalabad commuting to karachi daily, and urdu/persian language support.
so i would not trust the model by itself for real business names or local facts. i still need to check the information myself.

### what i learned
a bigger model is not always better for my setup. 4b used almost all of the t4 memory and was slower.
with only 150 new tokens, 4b spent the reply on thinking notes and did not give the actual advice.
2b was lighter and in this test it answered more directly.
temperature changes how random the answer is.
i should check the model output myself, especially for roman urdu, urdu and local business research.
screenshots of the outputs are in `outpus-screenshots`.

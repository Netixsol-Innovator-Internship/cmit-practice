# day-04 capstone draft

### what this task is about
on day 04 i tested small local models on a real business. i did not start by building an ai product.
the business i used is hayaam. it is an online modest fashion brand in pakistan. they sell handcrafted scarves, hijabs and fashion accessories. website is https://thehayaam.store/
my main question was simple. can a small local model actually help a real business like hayaam, or does it just sound useful without being reliable?

### the business problem
from what i understood, hayaam is facing a few real problems.
they spend a lot on ads to get orders. even after getting those orders, profit can still be low. product returns are also high, but i still do not know the actual reason behind the returns.
the owner is handling marketing, designing, stitching, orders and daily work almost alone, and also has other professional work. money is limited, so they cannot just hire people or keep increasing ad spend.
so the real question for me is not "how to add ai". the real question is how hayaam can grow without spending more money and putting more load on the owner.
there are still things i do not know, like monthly revenue, order count, return percentage, and how they actually manage production after an order comes in. i did not want to fill those gaps with guesses.

### what i did
i collected the hayaam business information myself. then i asked 20 questions to both qwen3.5-2b and qwen3.5-4b. the questions were in english, roman urdu and urdu.
i mixed hayaam questions, missing-information questions, and unrelated questions like the capital of japan, python list vs tuple, and the formula of water. after that i scored every answer myself from 0 to 2.
i ran both models on kaggle with a tesla t4. generation was set to 500 new tokens, with sampling off.

### how i tested the models
i loaded the hayaam notes into the prompt. the instruction was to use the business context when it is relevant, say if the information is missing, answer general questions normally, and not invent facts or figures.
then i read every answer, gave a score, and wrote the reason myself. the full sheet is in `scoring-sheet.xlsx`.

| model | total score | full answers (2) | partial answers (1) | wrong answers (0) |
| --- | ---: | ---: | ---: | ---: |
| qwen3.5-2b | 28 / 40 | 9 | 10 | 1 |
| qwen3.5-4b | 32 / 40 | 14 | 4 | 2 |

4b scored higher, but the gap is not huge. both models could talk about hayaam. both models also failed in ways that would be a problem if a business actually used them.

### what the models did well
when the answer was already in the hayaam notes, both models were often useful.
they explained the business model, the owner's workload, and how high ad cost can hurt profit. they also said the exact monthly revenue, net profit, order count and return percentage are not available, and they did not make up those numbers.
4b was better at staying closer to the given information. for example, on the target audience question it said women in pakistan looking at modest fashion, and it also said age and income details are not in the notes. 2b gave the audience, but some preferences were just assumed.
both models also picked high advertising cost as the first problem to check, and they gave a practical way to investigate it.

### where they failed
i wrote the main failures in `failures.md`. these are the ones that stood out.

wrong language  
2b answered many urdu and roman urdu questions in english. 4b did better with urdu, but some roman urdu questions still came back in english. the prompt and the business notes were in english, so the model followed that language instead of the question language.

repeated old answer  
on "what is the capital of japan?", 2b did not answer the question. it repeated the previous hayaam answer about order count and return percentage. it got stuck on the last reply and did not notice the new question was different.

wrong refusal  
on the brand awareness question, the model said hayaam cannot increase awareness without spending money, and it did not give a proper way. it depended too much on the notes. if a solution was not written there, it treated it as not possible.

made up assumptions  
when i asked how ai and automation can help, the model gave ideas, but some of them were based on things that were not mentioned about hayaam. if the information was missing, it filled the gap from general knowledge.

weak urdu  
4b did answer in urdu, but some words were wrong, like embroidery and silk, so the answer was not clear. these small models are not as strong in urdu as they are in english.

there were other issues too. some 4b answers got cut off at 500 tokens. 2b sometimes added return reasons that were not given in the notes. on unrelated questions, the models also got confused about when to use hayaam context and when to use general knowledge.

### what this means
right now i would not put these models in front of hayaam customers.
they can help with reading notes and listing known problems. they are not reliable enough for customer replies, urdu support, or business decisions. they can change language, repeat an old answer, refuse a useful question, or add things that were never said.
also, i still do not know enough about hayaam to decide the actual solution.

before building anything, i still need to ask the owner things like:
- how much they spend on ads, and which platform actually brings orders
- why customers return products, and which products come back the most
- how orders, messages and production are managed right now
- what one order actually costs after ads, packaging, delivery and returns

### what i did myself, and where i used ai
i collected the hayaam information myself. i wrote the questions, ran both models, read every answer, scored them, and wrote the reasons.
i used ai to organize the business notes, refine the question language, and get the first code snippets. after that i checked the code, ran it, and changed it until it worked.

### what i learned
a small local model can talk about a real business if the notes are given to it. that is not the same as being ready to use.
i need to check the answer myself, especially for urdu, roman urdu, missing numbers, and anything that sounds too sure.
for hayaam, the next useful step is to understand the business properly, then decide if technology is even needed.

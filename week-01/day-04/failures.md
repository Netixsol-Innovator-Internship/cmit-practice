# failures

### 1. wrong language
**failure:** it gives the answer in english when the question is in urdu or roman urdu. 2b does this many times and 4b gives urdu answer in urdu but in some roman urdu questions it also replies in english

**cause:** the system prompt and business information are in english so the model follows that language instead of the question language

### 2. repeated old answer
**failure:** it does not answer what is the capital of japan and gives the same hayaam answer again

**cause:** it gets stuck on the previous answer and does not understand that the new question is different

### 3. wrong refusal
**failure:** it says brand awareness cannot be increased without spending money and does not give any proper way

**cause:** it depends too much on the business information and thinks if the solution is not written there then it is not possible

### 4. made up assumptions
**failure:** it gives AI ideas but some of them are based on things which are not mentioned about hayaam

**cause:** when the information is missing it adds things from its own general knowledge

### 5. weak urdu
**failure:** it answers in urdu but some words are wrong like embroidery and silk so the answer is not clear

**cause:** the model is small and it is not as strong in urdu as it is in english

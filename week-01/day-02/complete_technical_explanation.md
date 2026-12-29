# Day 02 complete technical explanation

This document explains the Day 02 work in `week-01/day-02/`. Every result below comes from the files, scripts, and installed packages in this folder. Token counts were recomputed with the same encodings. DistilGPT-2 predictions were recomputed from the local cached model. Existing scripts and result files were left unchanged.

Day 02 asked one practical question: **does the same meaning cost the same number of tokens in English, Roman Urdu, and Urdu?** Then it asked a second question: **what does a language model actually predict as the next piece of text?**

The short answer from this project:

- Token cost depends on the language **and** on the tokenizer.
- With `o200k_base`, Roman Urdu used the most tokens on the personal sentences. Urdu used the most tokens on the shop sentences.
- With `cl100k_base`, Urdu token counts jumped sharply because that encoding splits many Urdu characters into incomplete byte pieces.
- DistilGPT-2 predicted **next tokens**, such as ` a` or `?`. Those are vocabulary items. They are often smaller than a full word.

---

## 1. What is in this folder

| File | Role |
| --- | --- |
| `day2.md` | Your own notes, prediction, and results |
| `data.csv` | 10 everyday sentences in English, Roman Urdu, and Urdu |
| `shop.csv` | 10 clothing-shop customer sentences in the same 3 languages |
| `count_tokens.py` | Counts tokens for tasks 2, 3, 4, 5, and 7, then writes the result CSVs |
| `my_token_counts.csv` | Token counts for `data.csv` |
| `shop_counts.csv` | Token counts for `shop.csv` |
| `spelling_comparison.csv` | Token counts for 4 words in 3 languages |
| `daily_token_calculation.csv` | Estimated daily and monthly shop token usage |
| `next_words.py` | Loads DistilGPT-2 and saves the top 5 next tokens |
| `next_word_predictions.csv` | Actual DistilGPT-2 next-token results |
| `.venv/` | Local Python 3.12.2 environment with the installed packages |
| `.vscode/settings.json` | Tells the editor to use the local virtual environment |

There is **no** `requirements.txt` in Day 02. The packages exist because they were installed into `.venv`. Day 01 used `pytest`. Day 02 did not.

`day2.md` starts numbered work at **task 2**. The prediction comes first. There is no separate written task 1 in the notes.

---

## 2. The full pipeline

```mermaid
flowchart TD
    A[Write 10 everyday sentences] --> B[data.csv]
    C[Write 10 shop sentences] --> D[shop.csv]
    B --> E[count_tokens.py]
    D --> E
    E --> F[tiktoken o200k_base]
    E --> G[tiktoken cl100k_base]
    F --> H[my_token_counts.csv]
    G --> H
    F --> I[shop_counts.csv]
    G --> I
    E --> J[spelling_comparison.csv]
    E --> K[daily_token_calculation.csv]
    L[3 English shop-style prompts] --> M[next_words.py]
    M --> N[DistilGPT-2 tokenizer]
    N --> O[DistilGPT-2 model]
    O --> P[next_word_predictions.csv]
```

Two different tokenizers appear in this project. That is important:

1. **tiktoken** counts tokens. It does not generate text.
2. **DistilGPT-2** generates next-token guesses. Its own GPT-2 tokenizer is different from both tiktoken encodings.

So a token count from `o200k_base` is not the same measurement as a DistilGPT-2 token.

---

## 3. Technologies and libraries actually used

### 3.1 Python 3.12

**What it is:** The programming language used for both scripts.

**Why it was used:** Token counting, CSV reading, and model inference are all ordinary Python jobs.

**How it was used here:** The local environment is Python `3.12.2`. The scripts are plain `.py` files. They are meant to be run from the `day-02` folder, because they open files such as `data.csv` by relative name.

### 3.2 Virtual environment (`.venv`)

**What it is:** A private Python install for this project. Packages go into `.venv`, not into the whole computer.

**Why it was used:** Day 02 needs extra libraries (`tiktoken`, `transformers`, `torch`). A virtual environment keeps those versions local to this work.

**How it works:** `.venv\Scripts\python.exe` is the interpreter that has the Day 02 packages. `.vscode/settings.json` only sets the editor to use that kind of environment:

```json
{
    "python-envs.defaultEnvManager": "ms-python.python:venv"
}
```

### 3.3 `csv` (Python standard library)

**What it is:** Built-in Python support for reading and writing comma-separated files.

**Why it was used:** All input and output tables in this project are CSV files.

**How it works in your code:**

- `csv.DictReader` reads each row as a dictionary, so the code can say `row["english"]`.
- `csv.writer` writes rows as lists of values.
- Files are opened with `encoding="utf-8-sig"`. UTF-8 can store Urdu script. The `-sig` part lets Python ignore a BOM if Excel added one, and it writes a BOM so Excel is more likely to open Urdu text correctly.

Practical example: `data.csv` row 1 becomes:

```text
id = 1
english = Where are you right now?
roman_urdu = Aap is waqt kahan hain?
urdu = آپ اس وقت کہاں ہیں؟
```

### 3.4 `tiktoken`

**What it is:** OpenAI’s fast tokenizer library. In this environment the installed version is `tiktoken==0.14.0`.

**Why it was used:** Day 02 needed a real token count, not a word count. `tiktoken` can load the same encodings used by OpenAI models and split text the way those models see it.

**How it works:**

```python
import tiktoken

encoding = tiktoken.get_encoding("o200k_base")
token_ids = encoding.encode("Where are you right now?")
count = len(token_ids)
```

- `get_encoding(...)` loads a named encoding.
- `encode(text)` turns text into a list of integer token IDs.
- `len(...)` is the token count.
- `decode(...)` can turn IDs back into text.

Your helper does exactly that:

```6:7:week-01/day-02/count_tokens.py
def count_tokens(text, encoding):
    return len(encoding.encode(text))
```

`tiktoken` does **not** call the OpenAI API in this project. It only splits text locally.

### 3.5 `o200k_base`

**What it is:** An OpenAI tokenizer encoding. In this environment it has **200,019** vocabulary entries (`n_vocab`). The name roughly reflects that vocabulary size: about 200k tokens.

**Why it was used:** This was the first tokenizer. `day2.md` uses it for the main sentence counts and for the shop usage estimate.

**How it works:** It is a **Byte Pair Encoding (BPE)** tokenizer. BPE starts from small pieces, often bytes, and learns common pairs. Frequent English words often become one token. Rare words get split.

From OpenAI’s public mapping, `o200k_base` is the encoding used by models such as `gpt-4o` and `gpt-4o-mini`. Your project loaded it by name. It did not call those models.

Example from your own first personal sentence, recomputed with the installed encoding:

```text
Where are you right now?
→ ['Where', ' are', ' you', ' right', ' now', '?']
→ 6 tokens
```

The leading spaces are part of the tokens. That is normal for these tokenizers.

### 3.6 `cl100k_base`

**What it is:** An older OpenAI tokenizer encoding. In this environment it has **100,277** vocabulary entries.

**Why it was used:** Task 5 needed a second tokenizer so you could see whether the same text looks cheaper or more expensive under a different vocabulary.

**How it works:** Same idea as `o200k_base`: BPE, integer IDs, then a count. Different vocabulary, so different splits.

From OpenAI’s public mapping, `cl100k_base` is used by models such as `gpt-4`, `gpt-3.5-turbo`, and the `text-embedding-3-*` models. Again, your project only counted tokens.

Same English sentence:

```text
Where are you right now?
→ ['Where', ' are', ' you', ' right', ' now', '?']
→ 6 tokens
```

Same Urdu sentence:

```text
o200k_base  → 7 tokens
cl100k_base → 22 tokens
```

That jump is the main Day 02 finding about tokenizers.

### 3.7 `transformers`

**What it is:** Hugging Face’s library for loading pretrained models and tokenizers. Installed version: `transformers==5.27.1`.

**Why it was used:** Task 6 needed a real language model, not hand-typed guesses. `day2.md` says the guesses were produced by the model.

**How it was used:**

```python
from transformers import AutoModelForCausalLM, AutoTokenizer

tokenizer = AutoTokenizer.from_pretrained("distilgpt2")
model = AutoModelForCausalLM.from_pretrained("distilgpt2")
```

- `AutoTokenizer` loads the tokenizer that belongs to the model.
- `AutoModelForCausalLM` loads a **causal language model**. “Causal” means the model predicts the next token from the tokens before it.
- `from_pretrained("distilgpt2")` downloads or reuses the cached model files. Those files are now in the Hugging Face cache, including `model.safetensors`, `vocab.json`, and `config.json`.

`transformers` itself depends on other installed packages that your scripts do not import directly:

| Package | Version in this `.venv` | Why it is present |
| --- | --- | --- |
| `tokenizers` | 0.23.3 | Fast tokenizer backend used by Transformers |
| `huggingface_hub` | 2.8.0 | Downloads and caches model files |
| `safetensors` | 0.8.0 | Stores the DistilGPT-2 weights in `model.safetensors` |
| `numpy` | 2.6.0 | Numeric support used by the ML stack |

### 3.8 `torch` (PyTorch)

**What it is:** The tensor and neural-network library that actually runs DistilGPT-2. Installed version: `torch==2.16.0+cpu`. This machine’s environment reported `cuda False`, so the model ran on CPU.

**Why it was used:** Transformers returns PyTorch tensors for DistilGPT-2. Your script then uses PyTorch math to turn model scores into probabilities and pick the top 5.

**How it works in `next_words.py`:**

- `tokenizer(..., return_tensors="pt")` returns PyTorch tensors (`pt` means PyTorch).
- `model(**inputs).logits` returns raw scores.
- `torch.softmax(...)` turns scores into probabilities.
- `torch.topk(..., 5)` keeps the 5 highest probabilities.
- `torch.no_grad()` tells PyTorch to skip gradient tracking, because this script only runs inference.

### 3.9 DistilGPT-2

**What it is:** A smaller English GPT-2 style language model from Hugging Face. The local files identify it as `GPT2LMHeadModel`.

Measured from the cached model used by this project:

| Property | Actual value |
| --- | --- |
| Architecture | GPT-2 causal language model |
| Layers | 6 |
| Attention heads | 12 |
| Hidden size | 768 |
| Vocabulary size | 50,257 |
| Maximum positions | 1,024 |
| Parameters counted from the loaded weights | 81,912,576 |
| Device in this environment | CPU |

Hugging Face’s model card describes DistilGPT-2 as a distilled, lighter GPT-2 model with about 82 million parameters. Distillation means a smaller student model was trained to imitate a larger teacher model.

**Why it was used:** It is small enough to run locally and still shows real next-token prediction.

**Important limit:** DistilGPT-2 is an **English** model. Task 6 used only English prompts. Its tokenizer also handles Urdu poorly. A sample Urdu sentence that is 7 tokens in `o200k_base` became 28 DistilGPT-2 tokens, many of them broken byte pieces.

Its tokenizer is **byte-level BPE**, the same family as GPT-2. In tokenizer debug output, a leading space often appears as `Ġ`, for example `Ġwant`. After `tokenizer.decode(...)`, that becomes a normal leading space, which is what `next_word_predictions.csv` stores.

---

## 4. Key concepts

### 4.1 Tokenization

A language model does not read a sentence as letters or as whole words. It reads a sequence of **tokens**.

A token can be:

- a whole word: `water`
- part of a word: `tom` + `orrow`
- a word plus a leading space: ` are`
- punctuation: `?`
- a byte fragment of a character, which happens often for Urdu in weaker tokenizers

This is why “10 words” and “10 tokens” are different measurements.

ASCII picture of your first English sentence with `o200k_base`:

```text
Where | are | you | right | now | ?
  1      2     3      4      5    6
```

The same meaning in Roman Urdu:

```text
A | ap | is | waqt | k | ahan | hain | ?
1   2    3     4     5    6      7     8
```

`Aap` became `A` + `ap`. `kahan` became `k` + `ahan`. That is the tokenizer failing to keep those Roman Urdu words as single units.

### 4.2 Why token count matters

In real LLM systems, tokens affect:

1. **Cost.** Many APIs charge by input and output tokens.
2. **Context window.** A model can only read a limited number of tokens at once.
3. **Speed.** More tokens usually means more compute.
4. **RAG chunking.** A chunk limit such as “500 tokens” depends on the tokenizer.
5. **Fairness across languages.** If Urdu uses more tokens for the same meaning, Urdu users can hit limits and costs sooner.

### 4.3 Vocabulary

A tokenizer has a fixed vocabulary: a list of known token IDs. If a whole word is in that vocabulary, it can stay as one token. If it is missing, the tokenizer falls back to smaller pieces.

That is why your prediction mentioned Roman Urdu spellings such as `kya`, `kia`, and `kiya`. Recomputed with the installed encodings:

| Text | `o200k_base` | `cl100k_base` |
| --- | --- | --- |
| `kya` | 2 (`k` + `ya`) | 2 (`k` + `ya`) |
| `kia` | 1 (`kia`) | 2 (`k` + `ia`) |
| `kiya` | 2 (`ki` + `ya`) | 2 (`ki` + `ya`) |

Even a one-letter spelling change can change the split. `kia` is 1 token in `o200k_base` and 2 tokens in `cl100k_base`.

### 4.4 Next-token prediction

A causal language model answers one question:

> Given the tokens so far, what is the most likely next token?

For the prompt `I want to buy`, DistilGPT-2 first tokenized the prompt as:

```text
I | want | to | buy
```

Then it produced a score for every token in its 50,257-token vocabulary. Softmax turned those scores into probabilities. The highest one was ` a` with probability `0.205293`.

The model is **not** choosing a full sentence. It is choosing one next vocabulary item. After that item is added, the model can be asked again. Repeating that loop is how text generation works.

Your top 5 probabilities for `I want to buy` add up to about `0.390`. The other 49,000+ tokens share the remaining probability. The model is unsure. ` a` is only the most likely next piece, not a certainty.

### 4.5 Logits, softmax, and top-k

```mermaid
flowchart LR
    A[Prompt text] --> B[Tokenizer IDs]
    B --> C[Model]
    C --> D[Logits: one score per vocab token]
    D --> E[Softmax: scores become probabilities]
    E --> F[Top-k: keep the 5 largest]
    F --> G[Decode IDs back to text]
```

- **Logit:** a raw model score. Higher means more likely, but logits are not yet probabilities.
- **Softmax:** converts the full list of logits into probabilities that add up to 1.
- **Top-k:** keeps only the k best candidates. Your script used `k = 5`.

---

## 5. Task by task: what you did

### Starting prediction

Before counting, `day2.md` records this guess:

Roman Urdu may use the most tokens, because people spell it in different ways, mix English words into it, and many of those words are missing from the tokenizer vocabulary.

That guess was a hypothesis. The later counts tested it.

### Task 2: 10 everyday sentences

**Goal:** Compare token cost for the same meaning in 3 languages, using your own messages.

**What you did:**

1. Wrote 10 sentences in `data.csv`.
2. Each row has `id`, `english`, `roman_urdu`, and `urdu`.
3. Ran `count_tokens.py`.
4. Saved counts in `my_token_counts.csv`.

Your sentences:

| id | English |
| --- | --- |
| 1 | Where are you right now? |
| 2 | I will call you later. |
| 3 | Please send me the notes. |
| 4 | I reached home safely. |
| 5 | What time is the class? |
| 6 | I forgot my charger at home. |
| 7 | Let's meet after maghrib. |
| 8 | Can you pick me up? |
| 9 | The food was really good. |
| 10 | Message me when you get there. |

`count_tokens.py` actually stores **both** tokenizer counts in the CSV. `day2.md` reports the `o200k_base` totals for this task.

Verified `o200k_base` totals:

| Language | Total tokens |
| --- | ---: |
| English | 62 |
| Roman Urdu | 100 |
| Urdu | 89 |

**What this means:** On these 10 personal sentences, Roman Urdu used the most tokens. The first guess matched this set. Row 10 is a clear example: English 7, Roman Urdu 18, Urdu 13.

The Roman Urdu split for that row with `o200k_base` was:

```text
J | ab | a | ap | w | ahan | poh | anch | j | aye | in | to | muj | he | message | kar | dein | .
```

Many Roman Urdu words were broken into pieces. The English version stayed close to one token per word:

```text
Message | me | when | you | get | there | .
```

### Task 3: 10 shop sentences

**Goal:** Repeat the same comparison on clothing-shop customer messages, kept separate from the personal sentences.

**What you did:**

1. Wrote 10 shop sentences in `shop.csv`.
2. Counted them with the same script and tokenizers.
3. Saved counts in `shop_counts.csv`.

Verified `o200k_base` totals:

| Language | Total tokens |
| --- | ---: |
| English | 68 |
| Roman Urdu | 94 |
| Urdu | 117 |

**What this means:** On the shop sentences, **Urdu** used the most tokens. The first guess did not hold for every dataset. Token cost depends on the actual wording, not only on the language name.

A shop example, row 2, `o200k_base`:

```text
English:     Do | you | have | this | dress | in | a | medium | size | ?     → 10
Roman Urdu:  K | ya | a | ap | ke | paas | ye | dress | medium | size | mein | hai | ? → 13
Urdu:        ک | یا | آپ | کے | پاس | یہ | لباس | می | ڈ | یم | س | ائز | میں | ہے | ؟ → 15
```

Urdu shop wording such as `براہِ کرم` also split into several tokens:

```text
برا | ہ | ِ | کر | م | می | را | آر | ڈر | آج | ڈی | لی | ور | کریں | ۔
```

That is one reason shop Urdu totals rose.

### Task 4: 4 words in 3 languages

**Goal:** Look at individual words, not only full sentences.

**What you did:** Compared `yes`, `no`, `water`, and `tomorrow` in English, Roman Urdu, and Urdu. That is 12 entries. Results are in `spelling_comparison.csv`.

Verified `o200k_base` counts from `day2.md`:

| Word | English | Roman Urdu | Urdu |
| --- | --- | --- | --- |
| yes | `yes`: 1 | `haan`: 1 | `ہاں`: 2 |
| no | `no`: 1 | `nahi`: 2 | `نہیں`: 2 |
| water | `water`: 1 | `paani`: 2 | `پانی`: 2 |
| tomorrow | `tomorrow`: 2 | `kal`: 1 | `کل`: 1 |

The same file also stores `cl100k_base` counts:

| Text | o200k_base | cl100k_base | Actual o200k split |
| --- | ---: | ---: | --- |
| `yes` | 1 | 1 | `yes` |
| `haan` | 1 | 2 | `haan` |
| `ہاں` | 2 | 5 | `ہ` + `اں` |
| `no` | 1 | 1 | `no` |
| `nahi` | 2 | 2 | `n` + `ahi` |
| `نہیں` | 2 | 6 | `ن` + `ہیں` |
| `water` | 1 | 1 | `water` |
| `paani` | 2 | 2 | `p` + `aani` |
| `پانی` | 2 | 3 | `پ` + `انی` |
| `tomorrow` | 2 | 2 | `tom` + `orrow` |
| `kal` | 1 | 1 | `kal` |
| `کل` | 1 | 2 | `کل` |

**What this means:** Short English words were often 1 token, but the rule is not “English is always cheapest.” `tomorrow` is 2 tokens, while `kal` and `کل` are 1 token in `o200k_base`. Token cost follows the tokenizer vocabulary, not the dictionary length of the idea.

### Task 5: second tokenizer

**Goal:** Count the same sentences again with `cl100k_base`, without changing the text.

**What you did:** `count_tokens.py` loads both encodings and writes both counts into `my_token_counts.csv` and `shop_counts.csv`.

Verified totals:

| Set | English | Roman Urdu | Urdu |
| --- | ---: | ---: | ---: |
| My sentences, `o200k_base` | 62 | 100 | 89 |
| My sentences, `cl100k_base` | 63 | 110 | 270 |
| Shop sentences, `o200k_base` | 68 | 94 | 117 |
| Shop sentences, `cl100k_base` | 69 | 100 | 300 |

**What this means:**

- English barely changed: 62 → 63, and 68 → 69.
- Roman Urdu rose a little: 100 → 110, and 94 → 100.
- Urdu rose a lot: 89 → 270, and 117 → 300.

Why Urdu jumped: `cl100k_base` often splits Urdu characters into separate UTF-8 bytes. One Urdu character is commonly 2 bytes. If each byte becomes its own token, the count roughly doubles or more, and some tokens are not even complete characters.

Example: `ہاں`

```text
o200k_base:
  ہ     bytes [219, 129]
  اں    bytes [216, 167, 218, 186]
  → 2 complete pieces

cl100k_base:
  byte [219]     incomplete
  byte [129]     incomplete
  ا     bytes [216, 167]
  byte [218]     incomplete
  byte [186]     incomplete
  → 5 tokens
```

When a token is only half of a UTF-8 character, `decode([id])` can show ``. The original text is still recoverable if you join the bytes. The high token count is real. The broken display is a decoding artifact.

For engineering, this means: **always count tokens with the tokenizer of the model you will actually use.** A cheaper-looking language in one tokenizer can become expensive in another.

### Task 6: next-token prediction

**Goal:** See what a real model predicts after a short shop-style prompt.

**What you did:**

1. Loaded `distilgpt2` in `next_words.py`.
2. Used 3 prompts:
   - `I want to buy`
   - `What is the price`
   - `Please deliver`
3. Took the model’s top 5 next tokens and probabilities.
4. Saved them in `next_word_predictions.csv`.

Verified prompts after DistilGPT-2 tokenization:

| Prompt | Token IDs | Pieces |
| --- | --- | --- |
| `I want to buy` | `[40, 765, 284, 2822]` | `I`, ` want`, ` to`, ` buy` |
| `What is the price` | `[2061, 318, 262, 2756]` | `What`, ` is`, ` the`, ` price` |
| `Please deliver` | `[5492, 5203]` | `Please`, ` deliver` |

Verified top 5 results, matching the CSV exactly:

| Prompt | Rank 1 | Rank 2 | Rank 3 | Rank 4 | Rank 5 |
| --- | --- | --- | --- | --- | --- |
| I want to buy | ` a` (0.205293) | ` the` (0.071848) | ` my` (0.040299) | ` this` (0.038121) | ` something` (0.034902) |
| What is the price | ` of` (0.380498) | ` you` (0.105598) | ` that` (0.074191) | ` for` (0.056261) | `?` (0.051361) |
| Please deliver | ` to` (0.113045) | `.` (0.061953) | ` a` (0.054782) | ` your` (0.048410) | ` the` (0.047843) |

**What this means:**

- After `I want to buy`, the model most expects a determiner such as ` a` or ` the`. That can lead toward phrases like “I want to buy a dress.”
- After `What is the price`, ` of` is much more likely than the others. “What is the price of ...” is a common English pattern.
- After `Please deliver`, the model is less sure. ` to` is only 0.113. A period `.` is second. The prompt can already look finished, so the model sometimes predicts end punctuation.
- Many predicted tokens start with a space. DistilGPT-2 stores `" a"` as one token, different from `"a"`.
- These are DistilGPT-2 results. A larger modern chat model would use a different tokenizer and usually give stronger guesses.

### Task 7: daily and monthly shop tokens

**Goal:** Turn the shop token counts into a simple usage estimate.

**Assumptions written in the code and notes:**

- 200 customer messages per day
- 30 days per month
- average **input** length = average of the 10 shop sentences, using `o200k_base`
- average **output** length = average of 3 sample shop replies, also using `o200k_base`

The 3 replies are hardcoded in `count_tokens.py`. They are not stored in `shop.csv`.

| Language | Reply 1 | Reply 2 | Reply 3 |
| --- | --- | --- | --- |
| English | Your order is confirmed. | The dress is available in medium. | We will deliver your parcel today. |
| Roman Urdu | Aap ka order confirm ho gaya hai. | Dress medium size mein available hai. | Hum aaj aap ka parcel deliver kar denge. |
| Urdu | آپ کا آرڈر کنفرم ہو گیا ہے۔ | لباس میڈیم سائز میں دستیاب ہے۔ | ہم آج آپ کا پارسل ڈیلیور کر دیں گے۔ |

Verified reply token counts with `o200k_base`:

| Language | Reply tokens | Average output |
| --- | --- | ---: |
| English | 5, 7, 7 | 6.333... → saved as 6.33 |
| Roman Urdu | 9, 7, 12 | 9.333... → saved as 9.33 |
| Urdu | 11, 12, 13 | 12.0 |

Verified averages and totals from `daily_token_calculation.csv`:

| Language | Avg input | Avg output | Daily total | Monthly total |
| --- | ---: | ---: | ---: | ---: |
| English | 6.8 | 6.33 | 2627 | 78800 |
| Roman Urdu | 9.4 | 9.33 | 3747 | 112400 |
| Urdu | 11.7 | 12.0 | 4740 | 142200 |

The formula in the code is:

```text
avg_input  = shop_total_o200k / 10
avg_output = (reply1 + reply2 + reply3) / 3
daily_input  = avg_input  * 200
daily_output = avg_output * 200
daily_total  = daily_input + daily_output
monthly_total = daily_total * 30
```

Then the CSV stores rounded values.

One detail is easy to miss when explaining this: the monthly number is **not** always `rounded daily total × 30`. The code multiplies the unrounded daily total, then rounds.

English example:

```text
unrounded daily total = 1360 + 1266.666... = 2626.666...
CSV daily total       = round(2626.666...) = 2627
CSV monthly total     = round(2626.666... * 30) = 78800
```

`2627 * 30` would be `78810`. The saved monthly value is `78800` because of that rounding order. Roman Urdu has the same pattern: monthly `112400`, while `3747 * 30` would be `112410`. Urdu is exact because its averages land on whole numbers.

**What this means:** Under these assumptions, Urdu shop traffic used the most tokens per month, then Roman Urdu, then English. This is an estimate from 10 short shop sentences and 3 sample replies. It is useful for reasoning about cost. It is not a measurement of a real shop’s live traffic.

---

## 6. Your actual code and logic

### 6.1 `count_tokens.py`

This one script does tasks 2, 3, 4, 5, and 7.

**Load both tokenizers once:**

```68:69:week-01/day-02/count_tokens.py
first = tiktoken.get_encoding("o200k_base")
second = tiktoken.get_encoding("cl100k_base")
```

**Read a CSV of sentences:**

```10:12:week-01/day-02/count_tokens.py
def read_rows(filename):
    with open(filename, "r", encoding="utf-8-sig", newline="") as source:
        return list(csv.DictReader(source))
```

**Count every language, add to totals, and write one output row:**

```40:50:week-01/day-02/count_tokens.py
        for row in rows:
            counts = {
                "english_o200k": count_tokens(row["english"], first),
                "english_cl100k": count_tokens(row["english"], second),
                "roman_urdu_o200k": count_tokens(row["roman_urdu"], first),
                "roman_urdu_cl100k": count_tokens(row["roman_urdu"], second),
                "urdu_o200k": count_tokens(row["urdu"], first),
                "urdu_cl100k": count_tokens(row["urdu"], second),
            }
            for key in totals:
                totals[key] += counts[key]
```

The same function is reused twice:

```71:77:week-01/day-02/count_tokens.py
# task 2: my everyday sentences
my_rows = read_rows("data.csv")
my_totals = write_counts("my_token_counts.csv", my_rows, first, second)

# task 3: shop sentences, kept separate from my personal messages
shop_rows = read_rows("shop.csv")
shop_totals = write_counts("shop_counts.csv", shop_rows, first, second)
```

Keeping `data.csv` and `shop.csv` separate is part of the method. Personal chat and shop chat are different writing styles, so they can produce different winners.

**Task 4 loop:** the 12 word forms are a Python list. Each form is counted with both encodings and written to `spelling_comparison.csv`.

**Task 7 loop:** for each language, the script uses the already computed shop totals, counts the 3 replies, then writes the usage row.

At the end, the script prints the 4 total tables: my sentences and shop sentences, each with both tokenizers.

### 6.2 `next_words.py`

**Load the model, and stop if loading fails:**

```13:19:week-01/day-02/next_words.py
try:
    tokenizer = AutoTokenizer.from_pretrained(model_name)
    model = AutoModelForCausalLM.from_pretrained(model_name)
    model.eval()
except Exception as error:
    print("Could not load the model:", error)
    raise
```

`model.eval()` puts the model in evaluation mode. DistilGPT-2 uses dropout during training. Evaluation mode turns that training behavior off so predictions are stable.

**For each prompt, score the next token and save the top 5:**

```26:37:week-01/day-02/next_words.py
        for prompt in prompts:
            inputs = tokenizer(prompt, return_tensors="pt")
            logits = model(**inputs).logits[0, -1, :]
            probabilities = torch.softmax(logits, dim=-1)
            top_probabilities, top_ids = torch.topk(probabilities, 5)

            for rank, (token_id, probability) in enumerate(
                zip(top_ids.tolist(), top_probabilities.tolist()), start=1
            ):
                # keep the token as the model produced it, including spaces
                token = tokenizer.decode([token_id])
                writer.writerow([prompt, rank, token, f"{probability:.6f}"])
```

Line-by-line meaning of the important tensor step:

```text
model(**inputs).logits     shape: [batch=1, prompt_tokens, vocab=50257]
[0, -1, :]                 take the last prompt position
                           because that position predicts the next token
softmax                    convert 50,257 scores into probabilities
topk 5                     keep the 5 best token IDs
decode([token_id])         turn one ID back into text, keeping spaces
```

For `I want to buy`, the logits shape was `(1, 4, 50257)`: 1 prompt, 4 tokens, 50,257 possible next tokens.

The script does **not** generate a full reply. It only inspects the first next-token distribution.

---

## 7. How to read the result files

### `my_token_counts.csv` and `shop_counts.csv`

Each row keeps the original text and 6 counts:

- English with `o200k_base` and `cl100k_base`
- Roman Urdu with both encodings
- Urdu with both encodings

That layout makes task 2/3 and task 5 comparable on the same sentences.

### `spelling_comparison.csv`

One row is one word form. Example: `yes / roman_urdu / haan / 1 / 2`.

### `next_word_predictions.csv`

One row is one ranked guess. Rank 1 is the most likely next token for that prompt.

### `daily_token_calculation.csv`

One row is one language. It stores averages, daily totals, and the monthly total.

All token-count CSVs were recomputed and matched the saved files. DistilGPT-2 predictions were also recomputed and matched `next_word_predictions.csv`, including the 6-decimal probabilities.

---

## 8. Real-world applications

### 8.1 LLM apps and chatbots

If you build a clothing-shop assistant, every customer message and every model reply consumes tokens. Your Day 02 estimate is the same kind of calculation a team uses before choosing a model:

```text
monthly tokens ≈ messages per day × (average input + average output) × 30
```

If the shop serves Urdu customers, the tokenizer choice can change cost more than a small English prompt tweak. On your shop sentences, Urdu was 117 tokens with `o200k_base` and 300 tokens with `cl100k_base`.

### 8.2 Prompt design

Shorter prompts are not only a style choice. They are a token-budget choice. Your shop English messages averaged 6.8 `o200k_base` tokens. The Urdu versions averaged 11.7. A system that truncates “the last 100 tokens of chat history” will keep fewer Urdu turns than English turns if Urdu is more token-heavy.

### 8.3 RAG

RAG means Retrieval-Augmented Generation: search documents, put the useful pieces into the prompt, then ask the model to answer.

Tokenization matters in RAG because:

- chunk size is usually counted in tokens
- retrieved passages plus the user question must fit in the context window
- embedding models also have token limits

If a product manual is stored in Urdu and the embedding tokenizer splits Urdu poorly, each chunk holds less meaning, retrieval gets noisier, and more chunks are needed. Day 02 is the measurement habit behind that decision: count tokens on real sample text before building the pipeline.

### 8.4 AI agents

An agent loop often looks like this:

```mermaid
flowchart TD
    A[User message] --> B[Model predicts next tokens]
    B --> C{Need a tool?}
    C -->|yes| D[Call search, database, or calculator]
    D --> E[Put tool result back into the prompt]
    E --> B
    C -->|no| F[Return final answer]
```

Two Day 02 ideas show up directly:

1. **Next-token prediction** is how the model writes tool calls and answers, one token at a time.
2. **Token counting** is how the agent stays inside context and budget. Each tool result is more text. In a multilingual agent, Urdu or Roman Urdu tool traces can fill the window faster.

Agents also need the correct tokenizer. Counting with `o200k_base` while the model uses a different encoding gives the wrong budget.

### 8.5 Model evaluation and multilingual products

Day 02 is a small evaluation:

- same meaning
- 3 languages
- 2 tokenizers
- one generation model

That is the start of multilingual QA. Before shipping a Pakistan-facing assistant, a team should measure token cost, truncation, and answer quality on English, Roman Urdu, and Urdu separately. Your results already show why one average score is not enough: the winner changed between the personal sentences and the shop sentences.

### 8.6 Why DistilGPT-2 was still useful

DistilGPT-2 is not the model you would ship for a shop chatbot. It is still useful as a teaching model because the mechanism is the same as larger GPT-style models:

```text
text → tokens → transformer → next-token probabilities → chosen token → repeat
```

Once that loop is clear, larger models, chat templates, and agent tool calling are easier to explain.

---

## 9. Limits of this Day 02 work

These limits are visible from the files themselves:

- Only 10 personal sentences and 10 shop sentences were counted. That is enough to learn the method. It is not a full language study.
- The first prediction was tested on these samples only.
- Token counts used `tiktoken` encodings. DistilGPT-2 used a different tokenizer. Those numbers should not be mixed.
- Task 6 used 3 English prompts and a small English model.
- Task 7 assumed 200 messages/day, 3 sample replies, and 30-day months.
- No OpenAI API call was made. No live shop logs were used.
- Day 02 has no automated test file. The check used here was recomputation against the saved CSVs.

---

## 10. How to explain this work in one minute

I compared the same messages in English, Roman Urdu, and Urdu. I counted tokens with OpenAI’s `tiktoken` library, first with `o200k_base` and then with `cl100k_base`. On my 10 personal sentences, Roman Urdu used the most tokens. On the 10 shop sentences, Urdu used the most. When I switched to `cl100k_base`, Urdu became much more expensive because that tokenizer split many Urdu characters into byte pieces. Then I loaded DistilGPT-2 and asked for the top 5 next tokens after shop-style prompts such as “I want to buy”. The model predicted pieces like ` a` and ` of`, which showed that generation happens token by token. Finally I estimated shop usage at 200 messages a day and found Urdu used the most monthly tokens under those assumptions.

---

## 11. What I checked while writing this

- Read `day2.md`, both Python scripts, all input CSVs, and all result CSVs.
- Confirmed the Day 02 `.venv` packages, including `tiktoken 0.14.0`, `transformers 5.27.1`, and `torch 2.16.0+cpu`.
- Recomputed every saved tiktoken count. All matched.
- Loaded the cached DistilGPT-2 model and recomputed the top 5 predictions. All matched `next_word_predictions.csv`.
- Did not modify the existing Day 02 scripts, CSVs, or notes.

# day-02 shop usage notes

### what i wanted to estimate
after counting shop tokens, i wanted a simple daily and monthly estimate.
the shop gets 200 messages a day. i used 30 days for a month.

### which data i used
for input i used the average length of the 10 shop sentences in `shop.csv`.
i used `o200k_base` for this estimate.
for output i counted 3 sample shop replies from `count_tokens.py` and used that average.
i did not use my everyday sentences from `data.csv`.

### the formula
daily total = 200 x (avg input + avg output)
monthly total = daily total x 30

### my results
| language | avg input | avg output | daily total | monthly total |
| --- | ---: | ---: | ---: | ---: |
| english | 6.8 | 6.33 | 2627 | 78800 |
| roman urdu | 9.4 | 9.33 | 3747 | 112400 |
| urdu | 11.7 | 12.0 | 4740 | 142200 |

the full numbers are in `daily_token_calculation.csv`.

### what this means
under these assumptions, urdu used the most tokens, then roman urdu, then english.
this is an estimate from 10 short shop sentences and 3 sample replies.
it helps me think about cost. more tokens usually means more usage.

### what i learned
token count is useful for more than comparison. i can also use it to estimate how much a shop assistant might use in a day or a month.

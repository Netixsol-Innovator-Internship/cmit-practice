import csv

import tiktoken


def count_tokens(text, encoding):
    return len(encoding.encode(text))


def read_rows(filename):
    with open(filename, "r", encoding="utf-8-sig", newline="") as source:
        return list(csv.DictReader(source))


def write_counts(filename, rows, first, second):
    totals = {
        "english_o200k": 0,
        "roman_urdu_o200k": 0,
        "urdu_o200k": 0,
        "english_cl100k": 0,
        "roman_urdu_cl100k": 0,
        "urdu_cl100k": 0,
    }

    with open(filename, "w", encoding="utf-8-sig", newline="") as target:
        writer = csv.writer(target)
        writer.writerow([
            "id",
            "english",
            "english_o200k_base",
            "english_cl100k_base",
            "roman_urdu",
            "roman_urdu_o200k_base",
            "roman_urdu_cl100k_base",
            "urdu",
            "urdu_o200k_base",
            "urdu_cl100k_base",
        ])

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

            writer.writerow([
                row["id"],
                row["english"],
                counts["english_o200k"],
                counts["english_cl100k"],
                row["roman_urdu"],
                counts["roman_urdu_o200k"],
                counts["roman_urdu_cl100k"],
                row["urdu"],
                counts["urdu_o200k"],
                counts["urdu_cl100k"],
            ])

    return totals


first = tiktoken.get_encoding("o200k_base")
second = tiktoken.get_encoding("cl100k_base")

# task 2: my everyday sentences
my_rows = read_rows("data.csv")
my_totals = write_counts("my_token_counts.csv", my_rows, first, second)

# task 3: shop sentences, kept separate from my personal messages
shop_rows = read_rows("shop.csv")
shop_totals = write_counts("shop_counts.csv", shop_rows, first, second)

# task 4: 4 words in english, roman urdu and urdu
words = [
    ("yes", "english", "yes"),
    ("yes", "roman_urdu", "haan"),
    ("yes", "urdu", "ہاں"),
    ("no", "english", "no"),
    ("no", "roman_urdu", "nahi"),
    ("no", "urdu", "نہیں"),
    ("water", "english", "water"),
    ("water", "roman_urdu", "paani"),
    ("water", "urdu", "پانی"),
    ("tomorrow", "english", "tomorrow"),
    ("tomorrow", "roman_urdu", "kal"),
    ("tomorrow", "urdu", "کل"),
]

with open("spelling_comparison.csv", "w", encoding="utf-8-sig", newline="") as target:
    writer = csv.writer(target)
    writer.writerow(["word", "language", "text", "o200k_base_tokens", "cl100k_base_tokens"])
    for word, language, text in words:
        writer.writerow([
            word,
            language,
            text,
            count_tokens(text, first),
            count_tokens(text, second),
        ])

# task 7: shop replies used as assumed output length
shop_replies = [
    {
        "english": "Your order is confirmed.",
        "roman_urdu": "Aap ka order confirm ho gaya hai.",
        "urdu": "آپ کا آرڈر کنفرم ہو گیا ہے۔",
    },
    {
        "english": "The dress is available in medium.",
        "roman_urdu": "Dress medium size mein available hai.",
        "urdu": "لباس میڈیم سائز میں دستیاب ہے۔",
    },
    {
        "english": "We will deliver your parcel today.",
        "roman_urdu": "Hum aaj aap ka parcel deliver kar denge.",
        "urdu": "ہم آج آپ کا پارسل ڈیلیور کر دیں گے۔",
    },
]

messages_per_day = 200
days_per_month = 30
languages = ["english", "roman_urdu", "urdu"]

with open("daily_token_calculation.csv", "w", encoding="utf-8-sig", newline="") as target:
    writer = csv.writer(target)
    writer.writerow([
        "language",
        "avg_input_tokens",
        "avg_output_tokens",
        "messages_per_day",
        "daily_input_tokens",
        "daily_output_tokens",
        "daily_total_tokens",
        "days_per_month",
        "monthly_total_tokens",
    ])

    for language in languages:
        avg_input = shop_totals[f"{language}_o200k"] / 10
        reply_total = sum(count_tokens(reply[language], first) for reply in shop_replies)
        avg_output = reply_total / len(shop_replies)
        daily_input = avg_input * messages_per_day
        daily_output = avg_output * messages_per_day
        daily_total = daily_input + daily_output
        monthly_total = daily_total * days_per_month

        writer.writerow([
            language,
            round(avg_input, 2),
            round(avg_output, 2),
            messages_per_day,
            round(daily_input),
            round(daily_output),
            round(daily_total),
            days_per_month,
            round(monthly_total),
        ])

print("my sentences o200k:", {
    "english": my_totals["english_o200k"],
    "roman_urdu": my_totals["roman_urdu_o200k"],
    "urdu": my_totals["urdu_o200k"],
})
print("my sentences cl100k:", {
    "english": my_totals["english_cl100k"],
    "roman_urdu": my_totals["roman_urdu_cl100k"],
    "urdu": my_totals["urdu_cl100k"],
})
print("shop sentences o200k:", {
    "english": shop_totals["english_o200k"],
    "roman_urdu": shop_totals["roman_urdu_o200k"],
    "urdu": shop_totals["urdu_o200k"],
})
print("shop sentences cl100k:", {
    "english": shop_totals["english_cl100k"],
    "roman_urdu": shop_totals["roman_urdu_cl100k"],
    "urdu": shop_totals["urdu_cl100k"],
})

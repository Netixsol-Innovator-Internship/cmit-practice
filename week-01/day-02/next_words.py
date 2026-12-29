import csv

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

model_name = "distilgpt2"
prompts = [
    "I want to buy",
    "What is the price",
    "Please deliver",
]

try:
    tokenizer = AutoTokenizer.from_pretrained(model_name)
    model = AutoModelForCausalLM.from_pretrained(model_name)
    model.eval()
except Exception as error:
    print("Could not load the model:", error)
    raise

with open("next_word_predictions.csv", "w", encoding="utf-8-sig", newline="") as target:
    writer = csv.writer(target)
    writer.writerow(["prompt", "rank", "next_token", "probability"])

    with torch.no_grad():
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

print("predictions saved to next_word_predictions.csv")

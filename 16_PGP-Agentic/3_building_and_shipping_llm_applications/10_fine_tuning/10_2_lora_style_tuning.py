# 10_2 - Fine-tune a small open model on our chats, with LoRA. Run 10_1 first.
# Qwen2.5-0.5B-Instruct is a small chat model (0.5 billion numbers, ~1 GB download once).
# LoRA freezes it and trains small extra parts on our 12 chats, so it learns the shop's
# reply style. Runs on a laptop CPU in a few minutes. No API key needed.

import json
import os
import torch
from peft import LoraConfig, get_peft_model
from transformers import AutoModelForCausalLM, AutoTokenizer

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL = "Qwen/Qwen2.5-0.5B-Instruct"
torch.manual_seed(0)

# Step 1: Load the training chats from 10_1
with open(os.path.join(BASE_DIR, "shop_style_train.jsonl"), encoding="utf-8") as f:
    chats = [json.loads(line)["messages"] for line in f]

# Step 2: Load the model and turn each chat into token numbers
tokenizer = AutoTokenizer.from_pretrained(MODEL)
model = AutoModelForCausalLM.from_pretrained(MODEL)
examples = [tokenizer.apply_chat_template(chat, return_tensors="pt", return_dict=True)["input_ids"] for chat in chats]

# Step 3: Add LoRA to the attention layers - only these small parts will learn
model = get_peft_model(model, LoraConfig(r=8, lora_alpha=16, target_modules=["q_proj", "v_proj"], task_type="CAUSAL_LM"))
model.print_trainable_parameters()

# Step 4: Train - show each chat to the model, measure how wrong it was (loss), nudge the LoRA parts
optimizer = torch.optim.AdamW(model.parameters(), lr=1e-3)
model.train()
for epoch in range(1, 4):
    total = 0
    for input_ids in examples:
        loss = model(input_ids=input_ids, labels=input_ids).loss
        loss.backward()
        optimizer.step()
        optimizer.zero_grad()
        total += loss.item()
    print(f"Pass {epoch}: average loss {total / len(examples):.2f}   (lower = closer to our replies)")

# Step 5: Save just the adapter (a few MB)
model.save_pretrained(os.path.join(BASE_DIR, "shop_style_adapter"))
print("Saved the adapter to shop_style_adapter/")

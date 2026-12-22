# 10_3 - Base model vs fine-tuned model. Run 10_2 first.
# Same questions to both - none of them were in the training chats.
# The tuned model should answer in the shop's style: "Hi there! ... - Team TechShop".
# Check its facts too: fine-tuning teaches style, not facts - those still come from RAG.

import os
import torch
from peft import PeftModel
from transformers import AutoModelForCausalLM, AutoTokenizer

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL = "Qwen/Qwen2.5-0.5B-Instruct"

tokenizer = AutoTokenizer.from_pretrained(MODEL)

# Step 1: Ask a model one question and return its reply
def reply(model, question):
    chat = [{"role": "system", "content": "You are TechShop's support assistant."}, {"role": "user", "content": question}]
    inputs = tokenizer.apply_chat_template(chat, add_generation_prompt=True, return_tensors="pt", return_dict=True)
    with torch.no_grad():
        output = model.generate(**inputs, max_new_tokens=60, do_sample=False)
    return tokenizer.decode(output[0][inputs["input_ids"].shape[1]:], skip_special_tokens=True).strip()

# Step 2: The base model, and the same model with our adapter on top
base = AutoModelForCausalLM.from_pretrained(MODEL)
questions = ["Can I change my delivery address?", "my new mobile screen has a line on it"]
base_replies = [reply(base, q) for q in questions]
tuned = PeftModel.from_pretrained(base, os.path.join(BASE_DIR, "shop_style_adapter"))

# Step 3: Compare
for question, base_reply in zip(questions, base_replies):
    print(f"Customer: {question}")
    print(f"  base:  {base_reply}")
    print(f"  tuned: {reply(tuned, question)}\n")

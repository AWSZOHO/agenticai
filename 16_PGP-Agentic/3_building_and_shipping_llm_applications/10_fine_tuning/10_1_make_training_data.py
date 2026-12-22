# 10_1 - Training data for fine-tuning.
# Fine-tuning teaches a model a STYLE or a FORMAT by example - here, the shop's way of replying:
# start with "Hi there!", at most two short sentences, end with "- Team TechShop".
# (Facts still come from RAG; fine-tuning is not a good way to teach facts.)
# Each example is one chat: system message, customer message, the ideal reply. Saved as JSONL -
# the standard format for chat fine-tuning (10_2 trains on it).

import json
import os
import tiktoken

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SYSTEM = "You are TechShop's support assistant."

# Step 1: Customer messages and the replies we would like the model to give
EXAMPLES = [
    ("where is my order??", "Hi there! You can track it any time in My Orders with your order number. - Team TechShop"),
    ("How long is the warranty on a mouse?", "Hi there! Mice come with a 6-month warranty from delivery. - Team TechShop"),
    ("can i return my keyboard after a week", "Hi there! Yes, keyboards can be returned within 10 days of delivery. - Team TechShop"),
    ("Do you take UPI?", "Hi there! Yes, we accept UPI, cards, net banking and cash on delivery. - Team TechShop"),
    ("my payment failed but money got deducted!!", "Hi there! Sorry about that - failed payments go back to your account within 5-7 working days. - Team TechShop"),
    ("Is delivery free?", "Hi there! Delivery is free above Rs 999; below that it is Rs 49. - Team TechShop"),
    ("I want to cancel my order", "Hi there! You can cancel it free of charge in My Orders before it ships. - Team TechShop"),
    ("The mouse arrived broken", "Hi there! So sorry! Report it within 48 hours with photos and we will send a free replacement. - Team TechShop"),
    ("how do i reset my password", "Hi there! Tap Forgot Password on the login page and follow the link we email you. - Team TechShop"),
    ("Do you deliver on Sunday?", "Hi there! We deliver on Saturdays in most cities, but not on Sundays. - Team TechShop"),
    ("Can I pay in EMIs for a laptop?", "Hi there! Yes - no-cost EMI for 3 or 6 months on credit cards for orders above Rs 10,000. - Team TechShop"),
    ("my coupon isnt working", "Hi there! Please check the minimum order value, expiry date and eligible categories. - Team TechShop"),
]

# Step 2: Write one chat per line (JSONL)
path = os.path.join(BASE_DIR, "shop_style_train.jsonl")
with open(path, "w", encoding="utf-8") as f:
    for question, reply in EXAMPLES:
        chat = {"messages": [
            {"role": "system", "content": SYSTEM},
            {"role": "user", "content": question},
            {"role": "assistant", "content": reply},
        ]}
        f.write(json.dumps(chat) + "\n")
print(f"Wrote {len(EXAMPLES)} examples to shop_style_train.jsonl")

# Step 3: Check the file before training: right roles in every chat, and how big it is
encoding = tiktoken.get_encoding("o200k_base")
tokens = 0
with open(path, encoding="utf-8") as f:
    for line in f:
        chat = json.loads(line)
        assert [m["role"] for m in chat["messages"]] == ["system", "user", "assistant"]
        tokens += sum(len(encoding.encode(m["content"])) for m in chat["messages"])

print(f"All {len(EXAMPLES)} chats have system -> user -> assistant. Size: {tokens} tokens.")
print("\nFirst line:\n" + open(path, encoding="utf-8").readline())

# 10_5 - Use the LoRA adapter. Run 10_4 first.
# The adapter is tiny: load the original base model, put the adapter on top, and route new messages.
# One base model can carry different adapters for different jobs.
# It still makes mistakes: check its accuracy on test messages (10_4) before you rely on it.

import os
import torch
from peft import PeftModel
from transformers import AutoModelForSequenceClassification, AutoTokenizer

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ADAPTER_DIR = os.path.join(BASE_DIR, "shop_router_adapter")
CATEGORIES = ["shipping", "payments", "returns", "orders", "account", "warranty", "offers"]

# Step 1: Base model + adapter
tokenizer = AutoTokenizer.from_pretrained("distilbert-base-uncased")
base = AutoModelForSequenceClassification.from_pretrained("distilbert-base-uncased", num_labels=len(CATEGORIES))
model = PeftModel.from_pretrained(base, ADAPTER_DIR)

# Step 2: How big is the adapter compared with the base model?
adapter_mb = sum(os.path.getsize(os.path.join(ADAPTER_DIR, f)) for f in os.listdir(ADAPTER_DIR)) / 1e6
base_mb = sum(p.numel() for p in base.parameters()) * 4 / 1e6
print(f"Base model: about {base_mb:.0f} MB.  Adapter: {adapter_mb:.1f} MB.\n")

# Step 3: Route messages the model has never seen
messages = [
    "Hi, it's Asha - the mouse from order 102 double-clicks by itself, can I send it back?",
    "the mouse I got double-clicks by itself, I want to send it back",
    "why does my card keep getting declined at checkout",
    "parcel stuck at Pune hub since monday",
    "I never got the OTP to log in",
]
for message in messages:
    with torch.no_grad():
        scores = model(**tokenizer(message, return_tensors="pt")).logits.softmax(-1)[0]
    best = int(scores.argmax())
    print(f"{CATEGORIES[best]:9} ({scores[best]:.0%})  {message}")
